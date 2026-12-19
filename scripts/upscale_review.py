"""The upscaled sources reviewed (production log 70; decisions 35): what the agent looks at before the 1440p render.

For each source of scripts/upscale_sources.py (its assets/gen/upscaled/<path>.json), the middle frame of each of its
pieces, upscaled, against the same frame scaled x2 with Lanczos:
- detail: the high-frequency energy (the frame less a 3-px blur), upscaled over Lanczos;
- marks: where the upscaler drew strong edges on what the source shows flat (local deviation under 2 grey levels in
  the Lanczos frame, over 10 in the upscaled one, in blobs of 300 px or more at x2): letter-like marks on a blank
  surface would break "words on screen come from code"; the largest such blob of each source is cropped;
- faces: for a lip-synced verse, each face's head (the top of its crop in config/lipsync_verse/<id>.json), Lanczos |
  upscaled at 100%;
- changed: where the upscaler added the most (its high frequencies over Lanczos's, averaged over 65 px), cropped
  Lanczos | upscaled, four sources a sheet; where an invented finger, face or mark would be;
- the lettered surfaces (surfaces()): each blank surface the code writes on, Lanczos above the upscaled;
- kept (kept()): each place scripts/upscale_keep.py kept at Lanczos, Lanczos | SeedVR2's | as the cut takes it.
Out: review/m6/upscale_sources/review.md (a row a source), marks/<source>.jpg (the flagged crops, Lanczos | upscaled),
faces/<verse>.jpg, changed/sheet_<n>.jpg, surfaces/<surface>.jpg, keep/<source>_<n>.jpg.
Usage: .venv/bin/python -I scripts/upscale_review.py   (CPU)
"""
import json
import subprocess
from pathlib import Path

import cv2
import numpy as np
from scipy import ndimage

ROOT = Path(__file__).resolve().parents[1]
UP = ROOT / json.load(open(ROOT / "config/upscale.json"))["dir"]
OUT = ROOT / "review/m6/upscale_sources"
F = 2


def frame(video, k, w, h):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-vf", f"select=eq(n\\,{k})", "-vsync", "0",
                        "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.uint8).reshape(h, w, 3)


def local_std(g, r=3):
    m = cv2.blur(g, (2 * r + 1, 2 * r + 1))
    return np.sqrt(np.maximum(cv2.blur(g * g, (2 * r + 1, 2 * r + 1)) - m * m, 0))


def hf(g):
    return np.abs(g - cv2.GaussianBlur(g, (0, 0), 3)).mean()


def label(img, text):
    img = img.copy()
    cv2.putText(img, text, (8, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 4, cv2.LINE_AA)
    cv2.putText(img, text, (8, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 1, cv2.LINE_AA)
    return img


def surfaces():
    """The blank surfaces the code letters (config/lettering.json's tracked quads, the guestbook's "sign" quads in
    config/release.json): the quad's box and 48 px round it (720p px), at the middle and the last of the tracked
    frames the upscale covers (outside its pieces the file is Lanczos), Lanczos above, upscaled below, to
    surfaces/<name>.jpg. An upscaler's letters there would sit under the code's."""
    (OUT / "surfaces").mkdir(parents=True, exist_ok=True)
    jobs = []
    for name, spec in json.load(open(ROOT / "config/lettering.json"))["letters"].items():
        tr = json.load(open(ROOT / f"timing/surfaces/{spec['surface']}.json"))
        jobs.append((name, tr["clip"], {int(k): q for k, q in tr["frames"].items()}))
    picks = json.load(open(ROOT / "config/picks.json"))["clips"]
    for key, src in json.load(open(ROOT / "config/release.json"))["sources"].items():
        if "sign" in src:  # a fixed quad; the pages settle by frame 80
            jobs.append((f"guestbook_{key}", picks[src["pick"]], {k: src["sign"] for k in range(80, 400)}))
    rows = []
    for name, clip, frames in jobs:  # frames: clip frame -> its quad (720p px)
        found = sorted((ROOT / "assets/gen/clips").rglob(f"{clip}.mp4"))
        side = UP / found[0].relative_to(ROOT / "assets/gen").with_suffix(".json") if found else None
        if not side or not side.exists():
            rows.append((name, clip, "not upscaled yet"))
            continue
        e = json.loads(side.read_text())
        w, h = e["size"]
        tiles = []
        covered = sorted({f for a, b in e["pieces"] for f in range(a, b)})  # outside the pieces the file is Lanczos
        both = [f for f in covered if f in frames] or covered
        for k in (both[len(both) // 2], both[-1]):
            q = np.float32(frames[min(frames, key=lambda f: abs(f - k))])
            x0, y0 = np.maximum(q.min(0) - 48, 0).astype(int)
            x1, y1 = np.minimum(q.max(0) + 48, [w, h]).astype(int)
            src = frame(ROOT / e["file"], k, w, h)
            u = frame(side.with_suffix(".mp4"), k, w * F, h * F)
            lz = cv2.resize(src, (w * F, h * F), interpolation=cv2.INTER_LANCZOS4)
            box = (slice(y0 * F, y1 * F), slice(x0 * F, x1 * F))
            tiles.append(np.vstack([label(lz[box], f"{name} Lanczos f{k}"), label(u[box], e["model"])]))
        hmax = max(t.shape[0] for t in tiles)
        img = np.hstack([np.pad(t, ((0, hmax - t.shape[0]), (0, 8), (0, 0))) for t in tiles])
        cv2.imwrite(str(OUT / "surfaces" / f"{name}.jpg"), img, [cv2.IMWRITE_JPEG_QUALITY, 90])
        rows.append((name, clip, f"surfaces/{name}.jpg"))
        print(rows[-1], flush=True)
    return rows


def kept():
    """Each place scripts/upscale_keep.py kept at Lanczos (config/upscale_keep.json): its box and 40 px round it, at
    the spot's frame, Lanczos x2 | SeedVR2's (the file in archive/upscaled/) | the source as the cut takes it, to
    keep/<source>_<n>.jpg."""
    (OUT / "keep").mkdir(parents=True, exist_ok=True)
    rows = []
    for key, spots in json.load(open(ROOT / "config/upscale_keep.json")).items():
        if key.startswith("_"):
            continue
        if not (UP / "_keep" / f"{key}.json").exists():
            print(f"{key}: not kept yet", flush=True)
            continue
        e = json.loads((UP / f"{key}.json").read_text())
        w, h = e["size"]
        rec = json.loads((UP / "_keep" / f"{key}.json").read_text())
        for i, (s, boxes) in enumerate(zip(spots, rec["boxes"])):
            k = s["frame"]
            x0, y0, x1, y1, _ = boxes[str(k)]
            x0, y0 = max(0, x0 - 40), max(0, y0 - 40)
            x1, y1 = min(w, x1 + 40), min(h, y1 + 40)
            box = (slice(y0 * F, y1 * F), slice(x0 * F, x1 * F))
            lz = cv2.resize(frame(ROOT / e["file"], k, w, h), (w * F, h * F), interpolation=cv2.INTER_LANCZOS4)
            sv = frame(ROOT / "archive/upscaled" / f"{key}.mp4", k, w * F, h * F)
            now = frame(UP / f"{key}.mp4", k, w * F, h * F)
            name = f"{key.rsplit('/', 1)[1]}_{i}"
            img = np.hstack([label(lz[box], f"Lanczos f{k}"), label(sv[box], e["model"]), label(now[box], "kept")])
            if img.shape[1] > 1800:
                img = cv2.resize(img, None, fx=1800 / img.shape[1], fy=1800 / img.shape[1], interpolation=cv2.INTER_AREA)
            cv2.imwrite(str(OUT / "keep" / f"{name}.jpg"), img, [cv2.IMWRITE_JPEG_QUALITY, 90])
            rows.append((key, s["what"], f"keep/{name}.jpg"))
    return rows


def main():
    (OUT / "marks").mkdir(parents=True, exist_ok=True)
    (OUT / "faces").mkdir(parents=True, exist_ok=True)
    (OUT / "changed").mkdir(parents=True, exist_ok=True)
    rows, changed = [], []
    verses = {json.load(open(p))["out"]: p.stem for p in (ROOT / "config/lipsync_verse").glob("v*.json")}
    for side in sorted(UP.rglob("*.json")):
        if {"_frames", "_probe", "_keep"} & set(side.parts):
            continue
        e = json.loads(side.read_text())
        key = str(side.relative_to(UP).with_suffix(""))
        if e["kind"] == "still":
            continue
        w, h = e["size"]
        up = side.with_suffix(".mp4")
        gains, marks, best, most = [], 0, None, None
        for a, b in e["pieces"]:
            k = (a + b) // 2
            src = frame(ROOT / e["file"], k, w, h)
            u = frame(up, k, w * F, h * F)
            lz = cv2.resize(src, (w * F, h * F), interpolation=cv2.INTER_LANCZOS4)
            gl, gu = (cv2.cvtColor(x, cv2.COLOR_BGR2GRAY).astype(np.float32) for x in (lz, u))
            gains.append(hf(gu) / max(hf(gl), 1e-3))
            # where it added the most: its high frequencies over Lanczos's, averaged over 65 px
            add = cv2.blur(np.abs(gu - cv2.GaussianBlur(gu, (0, 0), 3)) - np.abs(gl - cv2.GaussianBlur(gl, (0, 0), 3)),
                           (65, 65))
            cy, cx = np.unravel_index(int(np.argmax(add)), add.shape)
            if most is None or add[cy, cx] > most[0]:
                most = (float(add[cy, cx]), k, int(cx), int(cy), lz, u)
            new = (local_std(gl) < 2) & (local_std(gu) > 10)
            lab, n = ndimage.label(ndimage.binary_closing(new, iterations=2))
            if n:
                sizes = ndimage.sum(np.ones_like(gl), lab, range(1, n + 1))
                big = np.nonzero(sizes >= 300)[0]
                marks += len(big)
                if len(big):
                    j = int(big[np.argmax(sizes[big])]) + 1
                    if best is None or sizes[j - 1] > best[0]:
                        ys, xs = np.nonzero(lab == j)
                        best = (sizes[j - 1], k, int(xs.mean()), int(ys.mean()), lz, u)
            if key.startswith("lipsync/") and k == (e["pieces"][len(e["pieces"]) // 2][0] +
                                                      e["pieces"][len(e["pieces"]) // 2][1]) // 2:
                out_dir = key.split("lipsync/faces/")[1].rsplit("/", 1)[0]
                vid = verses.get(out_dir)
                if vid:
                    cfg = json.load(open(ROOT / f"config/lipsync_verse/{vid}.json"))
                    tiles = []
                    for fc in cfg["faces"]:
                        x0, y0, x1, y1 = (v * F for v in fc["crop"])
                        side_ = min(x1 - x0, 560)
                        cx = (x0 + x1) // 2
                        xa = max(0, min(w * F - side_, cx - side_ // 2))
                        ya = y0
                        tiles.append(np.hstack([label(lz[ya:ya + side_, xa:xa + side_], f"{fc['name']} Lanczos"),
                                                label(u[ya:ya + side_, xa:xa + side_], f"{e['model']} f{k}")]))
                    wmax = max(t.shape[1] for t in tiles)
                    tiles = [np.pad(t, ((0, 0), (0, wmax - t.shape[1]), (0, 0))) for t in tiles]
                    cv2.imwrite(str(OUT / "faces" / f"{vid}.jpg"), np.vstack(tiles), [cv2.IMWRITE_JPEG_QUALITY, 90])
        if best:
            _, k, cx, cy, lz, u = best
            x0 = max(0, min(w * F - 640, cx - 320))
            y0 = max(0, min(h * F - 400, cy - 200))
            cv2.imwrite(str(OUT / "marks" / f"{key.replace('/', '__')}.jpg"),
                        np.hstack([label(lz[y0:y0 + 400, x0:x0 + 640], f"Lanczos f{k}"),
                                   label(u[y0:y0 + 400, x0:x0 + 640], e["model"])]), [cv2.IMWRITE_JPEG_QUALITY, 90])
        _, k, cx, cy, lz, u = most
        x0 = max(0, min(w * F - 640, cx - 320))
        y0 = max(0, min(h * F - 400, cy - 200))
        changed.append(np.hstack([label(lz[y0:y0 + 400, x0:x0 + 640], f"{key.rsplit('/', 1)[1]} f{k}"),
                                  label(u[y0:y0 + 400, x0:x0 + 640], e["model"])]))
        rows.append((key, e["model"], len(e["pieces"]), round(float(np.mean(gains)), 2), marks))
        print(rows[-1], flush=True)
    for i in range(0, len(changed), 4):  # four sources a sheet, in the table's order
        cv2.imwrite(str(OUT / "changed" / f"sheet_{i // 4:02d}.jpg"), np.vstack(changed[i:i + 4]),
                    [cv2.IMWRITE_JPEG_QUALITY, 88])
    md = ["# The upscaled sources reviewed", "",
          "`scripts/upscale_review.py`: per source, the middle frame of each piece upscaled against Lanczos x2. Detail: "
          "high-frequency energy over Lanczos's. Marks: blobs of 300 px or more (at x2) where the upscaler drew strong "
          "edges on what the source shows flat; the largest of each source in `marks/`. Faces: `faces/<verse>.jpg`. "
          "Where each source gained the most detail (its high frequencies over Lanczos's, over 65 px), Lanczos | "
          "upscaled, four sources a sheet in the table's order: `changed/sheet_<n>.jpg`.",
          "", "| Source | Model | Pieces | Detail | Marks |", "| --- | --- | --- | --- | --- |"]
    md += [f"| {k} | {m} | {p} | x{g} | {n} |" for k, m, p, g, n in rows]
    md += ["", "## The lettered surfaces", "", "The tracked quad and 48 px round it, at the middle and the last of the "
           "tracked frames the upscale covers: Lanczos above, upscaled below.", "",
           "| Surface | Clip | Crops |", "| --- | --- | --- |"]
    md += [f"| {n} | {c} | {s} |" for n, c, s in surfaces()]
    md += ["", "## Kept at Lanczos (scripts/upscale_keep.py)", "",
           "Each place, Lanczos x2 | SeedVR2's | as the cut takes it.", "", "| Source | What | Crops |",
           "| --- | --- | --- |"]
    md += [f"| {k} | {w} | {c} |" for k, w, c in kept()]
    (OUT / "review.md").write_text("\n".join(md) + "\n")


if __name__ == "__main__":
    main()
