"""Mask scan of a tracked composite (scripts/lipsync_faces.py), every frame (human interventions 35: "Check the masks
throughout"). A mask fault leaves an edge in the composite that neither of its sources has there: a seam, a halo, a
stepped notch, a ghost from another frame, a doubled outline. Per frame, the gradient of the composite (Sobel, after
a Gaussian of 0.8) against the largest gradient of the base take and of each face take, laid as the composite laid
them (scaled into its crop and moved by the saved shift), each widened by 1 px; where the composite's exceeds it by
more than --thresh, the pixel is flagged. Flagged pixels in at least --min-frames frames, closed and grouped, are the
spots; each is scored by its excess summed over the clip. Patched base frames (a clip's "patch") and fills from other
frames show as spots too: the sheet says what each is.

Writes review/m4/mask_scan/<id>.json (the spots: box, frames flagged, peak frame, score), <id>_map.jpg (the clip's
heat map over its middle frame) and <id>_spots_<page>.jpg (the top spots, four to a page, at the peak frame at 2x: the
base take, the composite, its excess, the layers (each face take's weight in its own colour, its fill behind
dimmed) and the topmost face take there as laid).
Usage: .venv/bin/python -I scripts/mask_scan.py <id> [...] [--thresh 60] [--min-frames 4] [--top 12] [--from DIR]
       (--from: an archived composite of that clip, written as <id>_<DIR name>)
"""
import argparse
import json
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

sys.path.insert(0, str(Path(__file__).parent))
from lipsync_faces import FACES, fseed, frames, shifted  # noqa: E402

OUT = Path("review/m4/mask_scan")
SEED = 1225
COLOURS = ["red", "green", "blue", "magenta", "yellow"]
RGB = {"red": (255, 60, 60), "green": (60, 220, 60), "blue": (70, 110, 255), "magenta": (230, 60, 230), "yellow": (230, 220, 40)}


def grad(img):
    g = cv2.GaussianBlur(cv2.cvtColor(img, cv2.COLOR_RGB2GRAY).astype(np.float32), (0, 0), 0.8)
    return cv2.magnitude(cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(g, cv2.CV_32F, 0, 1, ksize=3))


def scan(cid, thresh, min_frames, top, src_dir=None):
    cfg = json.load(open(f"config/lipsync_verse/{cid}.json"))
    out_dir = FACES / cfg["out"]
    bs = cfg["base"].get("seed", SEED)
    base = frames(out_dir / f"base_s{bs}.mp4")
    cdir = Path(src_dir) if src_dir else out_dir  # an archived composite and its alphas, to test the scan
    name = cid + (f"_{cdir.name}" if src_dir else "")
    comp = frames(cdir / f"{cfg.get('comp', 'comp')}_s{SEED}.mp4")
    n, H, W, _ = comp.shape
    takes = []
    for face in cfg["faces"]:
        ap = cdir / f"{cfg.get('comp', 'comp')}_s{SEED}_{face['name']}_alpha.npz"
        if not ap.exists():
            continue
        z = np.load(ap)
        takes.append((face, z["crop"], z["shift"], frames(out_dir / f"{face['name']}_s{fseed(face, SEED)}.mp4")))
    count = np.zeros((H, W), np.int32)
    total = np.zeros((H, W), np.float32)
    ex_frames = []
    k3 = np.ones((3, 3), np.uint8)
    for i in range(n):
        src = grad(base[i])
        for face, (x0, y0, x1, y1), sh, ft in takes:
            f = np.asarray(Image.fromarray(ft[min(i, len(ft) - 1)]).resize((x1 - x0, y1 - y0), Image.LANCZOS))
            f = shifted(f, sh[min(i, len(sh) - 1)])
            src[y0:y1, x0:x1] = np.maximum(src[y0:y1, x0:x1], grad(f))
        ex = grad(comp[i]) - cv2.dilate(src, k3)
        hit = ex > thresh
        count += hit
        total += np.where(hit, ex, 0)
        ex_frames.append(np.where(hit, ex, 0).astype(np.float16))
    ex_frames = np.stack(ex_frames)
    keep = ndimage.binary_closing(count >= min_frames, structure=np.ones((5, 5)))
    lab, k = ndimage.label(keep)
    spots = []
    for j, sl in enumerate(ndimage.find_objects(lab), 1):
        m = lab[sl] == j
        if m.sum() < 15:
            continue
        per = ex_frames[(slice(None),) + sl][:, m].astype(np.float32).sum(1)
        ys, xs = sl
        spots.append({"box": [int(xs.start), int(ys.start), int(xs.stop), int(ys.stop)], "px": int(m.sum()),
                      "score": round(float(per.sum()) / 1000, 1), "frames flagged": int((per > 0).sum()),
                      "peak frame": int(per.argmax()), "first": int(np.argmax(per > 0)),
                      "last": int(n - 1 - np.argmax(per[::-1] > 0))})
    spots.sort(key=lambda s: -s["score"])
    OUT.mkdir(parents=True, exist_ok=True)
    json.dump({"clip": cid, "shot": cfg["clip"]["shot"], "frames": n, "thresh": thresh, "min_frames": min_frames,
               "spots": spots}, open(OUT / f"{name}.json", "w"), indent=1)
    # the sheets: the heat map over the middle frame (<name>_map.jpg), then the top spots four to a page
    # (<name>_spots_<page>.jpg): the base take, the composite, its excess, the layers (each face take's weight in
    # its own colour, its fill behind dimmed) and the topmost face take there as laid
    mid = comp[n // 2].astype(np.float32) * 0.45
    heat = np.clip(count / max(1, n) * 4, 0, 1)
    mid[..., 0] += heat * 255 * 0.55
    mid[..., 1] += heat * 120 * 0.55
    hm = Image.fromarray(np.clip(mid, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(hm)
    for q, s in enumerate(spots[:top]):
        d.rectangle(s["box"], outline=(0, 255, 255))
        d.text((s["box"][0], max(0, s["box"][1] - 11)), str(q + 1), fill=(0, 255, 255))
    d.text((6, 6), f"{cid} ({cfg['clip']['shot']}): {len(spots)} spots, flagged-frame share x4; faces "
           + ", ".join(f"{f['name']} {c}" for (f, *_), c in zip(takes, COLOURS)), fill=(255, 255, 0))
    for old in OUT.glob(f"{name}_spots_*.jpg"):
        old.unlink()  # review copies only: the run's JSON and the log keep the spots
    hm.save(OUT / f"{name}_map.jpg", quality=88)
    alphas = [(np.load(cdir / f"{cfg.get('comp', 'comp')}_s{SEED}_{f['name']}_alpha.npz"), c) for (f, *_), c in zip(takes, COLOURS)]
    tiles = []
    for q, s in enumerate(spots[:top]):
        x0, y0, x1, y1 = s["box"]
        cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
        hw, hh = min(100, max(40, (x1 - x0) // 2 + 14)), min(90, max(40, (y1 - y0) // 2 + 14))
        bx = (max(0, cx - hw), max(0, cy - hh), min(W, cx + hw), min(H, cy + hh))
        i = s["peak frame"]
        e = np.clip(ex_frames[i].astype(np.float32) / 200, 0, 1)
        em = (np.stack([e, e * 0.4, e * 0], -1) * 255).astype(np.uint8)
        lay = np.zeros((H, W, 3), np.float32)
        laid = None
        for (z, c), (face, (fx0, fy0, fx1, fy1), sh, ft) in zip(alphas, takes):
            a = np.zeros((H, W), np.float32)
            a[fy0:fy1, fx0:fx1] = z["alpha"][min(i, len(z["alpha"]) - 1)].astype(np.float32)
            b = np.zeros((H, W), bool)
            b[fy0:fy1, fx0:fx1] = np.unpackbits(z["behind"][min(i, len(z["behind"]) - 1)], axis=-1)[:, :fx1 - fx0].astype(bool)
            lay = lay * (1 - a[..., None]) + np.array(RGB[c], np.float32) * a[..., None]
            lay[b & (a < 0.5)] = lay[b & (a < 0.5)] * 0.5 + np.array(RGB[c], np.float32) * 0.25
            if fx0 <= cx < fx1 and fy0 <= cy < fy1:
                f = np.asarray(Image.fromarray(ft[min(i, len(ft) - 1)]).resize((fx1 - fx0, fy1 - fy0), Image.LANCZOS))
                laid = base[i].copy()
                laid[fy0:fy1, fx0:fx1] = shifted(f, sh[min(i, len(sh) - 1)])
        parts = [base[i], comp[i], em, lay.astype(np.uint8), laid if laid is not None else np.zeros_like(base[i])]
        row = [Image.fromarray(np.ascontiguousarray(p[bx[1]:bx[3], bx[0]:bx[2]])).resize(
            ((bx[2] - bx[0]) * 2, (bx[3] - bx[1]) * 2), Image.NEAREST) for p in parts]
        t = Image.new("RGB", (sum(r.width for r in row) + 16, row[0].height + 16), (20, 20, 20))
        x = 0
        for r in row:
            t.paste(r, (x, 16))
            x += r.width + 4
        ImageDraw.Draw(t).text((2, 2), f"{q + 1}: box {s['box']} frame {i}, flagged {s['frames flagged']}/{n} "
                               f"({s['first']}-{s['last']}), score {s['score']}  [base | comp | excess | layers | "
                               f"face take as laid]", fill=(255, 255, 0))
        tiles.append(t)
    for page in range(0, len(tiles), 4):
        group = tiles[page:page + 4]
        sheet = Image.new("RGB", (max(t.width for t in group), sum(t.height + 4 for t in group)), (0, 0, 0))
        y = 0
        for t in group:
            sheet.paste(t, (0, y))
            y += t.height + 4
        sheet.save(OUT / f"{name}_spots_{page // 4 + 1}.jpg", quality=88)
    print(f"{name}: {len(spots)} spots; top: " + "; ".join(f"{s['box']} score {s['score']} ({s['frames flagged']} fr)" for s in spots[:5]))
    return spots


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ids", nargs="+")
    ap.add_argument("--thresh", type=float, default=60)
    ap.add_argument("--min-frames", type=int, default=4)
    ap.add_argument("--top", type=int, default=12)
    ap.add_argument("--from", dest="src", help="read the composite and its alphas from this folder (an archived one)")
    a = ap.parse_args()
    for cid in a.ids:
        scan(cid, a.thresh, a.min_frames, a.top, a.src)


if __name__ == "__main__":
    sys.exit(main())
