"""Places in an upscaled source kept at Lanczos x2 (production log 71; decisions 36): where SeedVR2 made a blurred
mark into letters (the pilot's cap badge seen from behind: a mark the 720p clip shows as a soft blur, the upscaler drew
as a word; "words on screen come from code"), or the shirt's damp patches into a printed pattern (it must read as
sweat).

config/upscale_keep.json: {"<source key>": [{"what": ..., "frame": f, "box": [x0, y0, x1, y1], "running": bool,
"static": bool, "keys": {"<frame>": [x0, y0, x1, y1], ...}, "clear": bool, "dark": n, "paper": bool,
"frames": [a, b]}]}, the box in the source's own pixels at clip frame f ("static": the same box in every frame, for
where a mark turns away and a template loses it; "keys": boxes set by hand at some frames, moved in a straight line
between them, for a mark that moves too fast for the template (production log 74), the box only from the first key to
the last; "clear": a dark mark on a pale surface, a stray letter, taken out of the source's frame first: the pixels
"dark" grey levels under the box's median (80 by default), grown by 2 px, inpainted (OpenCV's Telea, radius 3), so the
Lanczos there shows the surface blank; with "paper", for a mark at the edge of an envelope with the dark night beside
it: the median that of the paper in the box (red over 140 and over blue by 20, or the [red, red over blue] given, for
paper in shadow), the mark only inside the outlines (convex hulls) of the box's pieces of paper, closed over 9 px so a
stamp's hatching goes too, and the inpainting drawing on the paper alone, so the paper's edge and what lies past it
stay as they were). Else the box is followed through the clip by
template matching on the source (its own frames, grey; normalised cross-correlation within 24 px a frame of its last
place, outward from f; the template the box at f, or with "running" the box as matched in the frame before, for a
thing that turns), and inside it, feathered over 12 px at x2, in clip frames a to b (all by default), each frame of
the upscale becomes the source's own frame scaled x2 with Lanczos: the mark as soft as in the 720p cut, the rest
SeedVR2's.

The source is assembled again from its SeedVR2 frames (assets/gen/upscaled/_frames/, as scripts/upscale_sources.py's
assemble(): the pieces cross-faded, Lanczos outside them), so the picture is encoded once; the file it replaces goes to
archive/upscaled/<key>.mp4, the boxes per frame to assets/gen/upscaled/_keep/<key>.json.
Usage: .venv/bin/python -I scripts/upscale_keep.py [key ...]   (CPU; every source in the config by default)
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
UCFG = json.load(open(ROOT / "config/upscale.json"))
UP = ROOT / UCFG["dir"]
F, FPS, SEARCH, FEATHER = UCFG["factor"], 25, 24, 12


def frames_dir(key, model, a, b):
    return UP / "_frames" / key / model / f"{a:05d}_{b:05d}"


def track(grey, f, box, running=False):
    """The box at every frame: matched to the box at frame f (or, running, to the box in the frame before), frame by
    frame outward from f."""
    x0, y0, x1, y1 = box
    bw, bh = x1 - x0, y1 - y0
    h, w = grey[0].shape
    at = {f: (x0, y0, 1.0)}
    for step in (1, -1):
        x, y = x0, y0
        tpl = grey[f][y0:y1, x0:x1]
        k = f + step
        while 0 <= k < len(grey):
            sx0, sy0 = max(0, x - SEARCH), max(0, y - SEARCH)
            sx1, sy1 = min(w, x + bw + SEARCH), min(h, y + bh + SEARCH)
            r = cv2.matchTemplate(grey[k][sy0:sy1, sx0:sx1], tpl, cv2.TM_CCOEFF_NORMED)
            _, score, _, (mx, my) = cv2.minMaxLoc(r)
            x, y = sx0 + mx, sy0 + my
            at[k] = (x, y, float(score))
            if running:
                tpl = grey[k][y:y + bh, x:x + bw]
            k += step
    return {k: (x, y, x + bw, y + bh, s) for k, (x, y, s) in sorted(at.items())}


def between(keys):
    """{frame: box} set by hand -> the box at every frame from the first key to the last, moved in a straight line."""
    ks = sorted((int(k), v) for k, v in keys.items())
    at = {}
    for (fa, ba), (fb, bb) in zip(ks, ks[1:]):
        for k in range(fa, fb + 1):
            u = (k - fa) / (fb - fa)
            at[k] = (*[int(round(p + (q - p) * u)) for p, q in zip(ba, bb)], 1.0)
    if len(ks) == 1:
        at[ks[0][0]] = (*ks[0][1], 1.0)
    return at


def clear_on_paper(rgb, dark, paper=(140, 20)):
    """A dark mark on paper cleared inside the paper's outline only (see "paper" above): paper the pixels whose red is
    over paper[0] and over their blue by paper[1]; the outline each piece of it of a tenth of the box or more, its convex
    hull; the mark closed over 9 px (a stamp's hatching is filled) and grown by 2 px, inside the outlines."""
    rgb = np.ascontiguousarray(rgb)
    r, b = rgb[..., 0].astype(int), rgb[..., 2].astype(int)
    pm = ((r > paper[0]) & (r - b > paper[1])).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(pm)
    big = [i for i in range(1, n) if st[i, 4] >= 0.1 * pm.size]
    if not big:
        return rgb
    hull = np.zeros_like(pm)
    for i in big:
        cv2.fillConvexPoly(hull, cv2.convexHull(np.argwhere(lab == i)[:, ::-1].astype(np.int32)), 1)
    on = np.isin(lab, big)
    g = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    m = (g < np.median(g[on]) - dark).astype(np.uint8) & hull
    m = cv2.dilate(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), np.ones((5, 5), np.uint8)) & hull
    if not m.any():
        return rgb
    fill = rgb.copy()
    fill[hull == 0] = np.median(rgb[on], axis=0).astype(np.uint8)  # the inpainting draws on paper only
    out = rgb.copy()
    done = cv2.inpaint(fill, m, 3, cv2.INPAINT_TELEA)
    out[m > 0] = done[m > 0]
    return out


def mask(W2, H2, boxes):
    m = np.zeros((H2, W2), np.float32)
    for x0, y0, x1, y1, _ in boxes:
        m[y0 * F:y1 * F, x0 * F:x1 * F] = 1.0
    m = cv2.GaussianBlur(m, (0, 0), FEATHER / 2)
    return np.clip(m * 2, 0, 1)[..., None]  # flat inside the box, falling to 0 within FEATHER px outside it


def keep(key, spots):
    side = json.loads((UP / f"{key}.json").read_text())
    w, h = side["size"]
    W2, H2 = w * F, h * F
    src = ROOT / side["file"]
    dec = subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    frames = np.frombuffer(dec, np.uint8).reshape(-1, h, w, 3)
    if len(frames) != side["n"]:
        sys.exit(f"{key}: {len(frames)} frames, {side['n']} expected")
    grey = [cv2.cvtColor(f, cv2.COLOR_RGB2GRAY) for f in frames]
    if any(s.get("clear") for s in spots):
        frames = frames.copy()
    tracks = []
    for s in spots:
        a, b = s.get("frames", [0, side["n"] - 1])
        if s.get("static"):
            t = {k: (*s["box"], 1.0) for k in range(a, b + 1)}
        elif s.get("keys"):
            t = {k: v for k, v in between(s["keys"]).items() if a <= k <= b}
        else:
            t = {k: v for k, v in track(grey, s["frame"], s["box"], s.get("running", False)).items() if a <= k <= b}
        tracks.append(t)
        if s.get("clear"):
            for k, (x0, y0, x1, y1, _) in t.items():
                if s.get("paper"):
                    pp = s["paper"] if isinstance(s["paper"], list) else (140, 20)
                    frames[k][y0:y1, x0:x1] = clear_on_paper(frames[k][y0:y1, x0:x1], s.get("dark", 80), pp)
                    continue
                g = grey[k][y0:y1, x0:x1]
                m = cv2.dilate((g < np.median(g) - s.get("dark", 80)).astype(np.uint8), np.ones((5, 5), np.uint8))
                frames[k][y0:y1, x0:x1] = cv2.inpaint(np.ascontiguousarray(frames[k][y0:y1, x0:x1]), m, 3,
                                                      cv2.INPAINT_TELEA)
        low = min(t.values(), key=lambda v: v[4])
        print(f"{key}: {s['what']}: frames {a}-{b}, lowest match {low[4]:.2f}", flush=True)

    wt = {}
    for a, b in side["pieces"]:
        for x in range(a, b + 1):
            wt.setdefault(x, []).append((min(x - a + 1, b - x + 1), frames_dir(key, side["model"], a, b)))
    dest = UP / f"{key}.mp4"
    arch = ROOT / "archive/upscaled" / f"{key}.mp4"
    arch.parent.mkdir(parents=True, exist_ok=True)
    if arch.exists():
        sys.exit(f"{key}: {arch.relative_to(ROOT)} exists already (run once a source; restore it to run again)")
    tmp = dest.with_suffix(".keep.mp4")
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W2}x{H2}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf",
                            str(UCFG["crf"]), "-pix_fmt", "yuv444p", str(tmp)], stdin=subprocess.PIPE)
    for x in range(side["n"]):
        lz = cv2.resize(frames[x], (W2, H2), interpolation=cv2.INTER_LANCZOS4)
        if x in wt:
            acc, tot = 0.0, 0
            for w_, fd in wt[x]:
                acc = acc + cv2.cvtColor(cv2.imread(str(fd / f"{x:05d}.png")), cv2.COLOR_BGR2RGB).astype(np.float32) * w_
                tot += w_
            im = acc / tot
            m = mask(W2, H2, [t[x] for t in tracks if x in t])
            im = im * (1 - m) + lz.astype(np.float32) * m
            im = np.clip(im + 0.5, 0, 255).astype(np.uint8)
        else:
            im = lz
        enc.stdin.write(np.ascontiguousarray(im).tobytes())
    enc.stdin.close()
    if enc.wait():
        sys.exit(f"{key}: the encoder failed")
    shutil.move(dest, arch)
    tmp.rename(dest)
    rec = UP / "_keep" / f"{key}.json"
    rec.parent.mkdir(parents=True, exist_ok=True)
    rec.write_text(json.dumps({"spots": spots, "archived": str(arch.relative_to(ROOT)), "feather": FEATHER,
                               "boxes": [{str(k): v for k, v in t.items()} for t in tracks]}) + "\n")
    print(f"{key}: {dest.relative_to(ROOT)} (was {arch.relative_to(ROOT)})", flush=True)


def main():
    cfg = {k: v for k, v in json.load(open(ROOT / "config/upscale_keep.json")).items() if not k.startswith("_")}
    for key in sys.argv[1:] or cfg:
        keep(key, cfg[key])


if __name__ == "__main__":
    main()
