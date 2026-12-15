"""Seam check for a per-face composite (scripts/lipsync_faces.py; human interventions 12): where the face take's weight
is between 0 and 1, both takes show at once, and if they disagree there, the base take's version of the person shows
through. For each face with a saved alpha (comp_s<seed>_<face>_alpha.npz), per frame:
- ghost: the mean |base - face take| over the soft band, weighted by alpha * (1 - alpha), in 8-bit levels;
- band: how many pixels have 0.02 < alpha < 0.98;
- stray: outside the matte (alpha < 0.02) and off the other people (the base take's tracked people but this one,
  widened by 8 px), the pixels where the two takes differ by more than 40 levels, in blobs of at least 60 px: a held
  prop outside SAM's "person" matte that sits elsewhere in the face take, so the base take's copy of it shows beside
  the face take's (the maintainer's bells on verse 8, production log 37). Snowflakes fall in blobs smaller than that.
Prints the mean, the worst frames and their values. Writes review/m4/<out>_s<seed>_seam_<face>.jpg (<out>: the config's takes folder, "/" as "_"; by default the clip id): for the
sampled frames (every --every frames, plus the three worst), the composite around the face's point at 2x, with the
band's outer and inner edges drawn, beside the base take there and the face take there.
Usage: .venv/bin/python -I scripts/lipsync_seam.py --config config/lipsync_faces_v11b.json [--seed 1225] [--every 30]
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage


def frames(video):
    probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                            "-of", "csv=p=0", str(video)], capture_output=True, text=True, check=True).stdout
    w, h = (int(x) for x in probe.strip().split(",")[:2])
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)


def load_mattes(path):  # as scripts/lipsync_faces.py
    z = np.load(path)
    shape = tuple(int(v) for v in z["shape"])
    return np.unpackbits(z["masks"], axis=-1, count=shape[-1]).astype(bool).reshape(shape)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--seed", type=int, default=json.load(open("config/seeds.json"))["main"])
    ap.add_argument("--every", type=int, default=30)
    a = ap.parse_args()
    cfg = json.load(open(a.config))
    cid = cfg.get("out", cfg["clip"]["id"])
    out_dir = Path("assets/gen/lipsync/faces") / cid
    bs = cfg["base"].get("seed", a.seed)  # a retake of the base alone (scripts/lipsync_faces.py)
    base = frames(out_dir / f"base_s{bs}.mp4")
    comp = frames(out_dir / f"comp_s{a.seed}.mp4")
    F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 16)
    for face in cfg["faces"]:
        path = out_dir / f"comp_s{a.seed}_{face['name']}_alpha.npz"
        if not path.exists():
            print(f"{face['name']}: no alpha (not matted)")
            continue
        z = np.load(path)
        alphas = z["alpha"].astype(np.float32)
        x0, y0, x1, y1 = (int(v) for v in z["crop"])
        ft = frames(out_dir / f"{face['name']}_s{a.seed}.mp4")
        n = min(len(alphas), len(base), len(ft), len(comp))
        mb = load_mattes(out_dir / f"base_s{bs}_mattes.npz")
        px, py = face["point"]
        own = int(np.argmax([mb[k, :5, py - 6:py + 7, px - 6:px + 7].mean() for k in range(len(mb))]))
        others = np.delete(mb, own, axis=0).any(axis=0)[:, y0:y1, x0:x1]
        ghost, band, stray = [], [], []
        for i in range(n):
            al = alphas[i]
            f = np.asarray(Image.fromarray(ft[i]).resize((x1 - x0, y1 - y0), Image.LANCZOS), np.float32)
            b = base[i, y0:y1, x0:x1].astype(np.float32)
            w = al * (1 - al)
            d = np.abs(b - f).mean(axis=2)
            ghost.append(float((w * d).sum() / max(w.sum(), 1e-6)))
            band.append(int(((al > 0.02) & (al < 0.98)).sum()))
            off = (al < 0.02) & ~ndimage.binary_dilation(others[min(i, len(others) - 1)], iterations=8)
            lab, k = ndimage.label(ndimage.binary_opening((d > 40) & off, iterations=1))
            sizes = ndimage.sum(np.ones_like(d), lab, range(1, k + 1)) if k else np.array([])
            stray.append(int(sizes[sizes >= 60].sum()))
        ghost = np.array(ghost)
        stray = np.array(stray)
        print(f"{face['name']}: stray mean {stray.mean():.0f} px, max {stray.max()} at frame {int(stray.argmax())};"
              f" frames over 300 px: {int((stray > 300).sum())} of {n}")
        worst = [int(i) for i in np.argsort(ghost)[::-1][:3]]
        print(f"{face['name']}: ghost mean {ghost.mean():.1f} levels, max {ghost.max():.1f} at frame {int(ghost.argmax())};"
              f" worst frames {worst} ({', '.join(f'{ghost[i]:.1f}' for i in worst)}); band {int(np.mean(band))} px a frame")
        # the sheet: around the point, 2x
        px, py = face["point"]
        hw, hh = 130, 160
        bx0, by0 = max(x0, px - hw), max(y0, py - hh)
        bx1, by1 = min(x1, px + hw), min(y1, py + hh)
        sample = sorted(set(list(range(0, n, a.every)) + worst))
        tiles = []
        for i in sample:
            al = alphas[i]
            outer, inner = al > 0.02, al > 0.98
            edge = (outer ^ ndimage.binary_erosion(outer)) | (inner ^ ndimage.binary_erosion(inner))
            c = comp[i, y0:y1, x0:x1].copy()
            c[edge] = (255, 40, 40)
            f = np.asarray(Image.fromarray(ft[i]).resize((x1 - x0, y1 - y0), Image.LANCZOS))
            row = []
            for im, label in ((comp[i, y0:y1, x0:x1], f"comp f{i}"), (c, f"edges, ghost {ghost[i]:.1f}"),
                              (base[i, y0:y1, x0:x1], "base"), (f, "face take")):
                t = Image.fromarray(np.ascontiguousarray(im)).crop((bx0 - x0, by0 - y0, bx1 - x0, by1 - y0))
                t = t.resize((t.width * 2, t.height * 2), Image.LANCZOS)
                ImageDraw.Draw(t).text((6, 6), label, fill=(255, 255, 0), font=F)
                row.append(t)
            tiles.append(row)
        tw, th = tiles[0][0].size
        sheet = Image.new("RGB", (4 * (tw + 6), len(tiles) * (th + 6)), (20, 20, 20))
        for r, row in enumerate(tiles):
            for k, t in enumerate(row):
                sheet.paste(t, (k * (tw + 6), r * (th + 6)))
        dest = Path("review/m4") / f"{cid.replace('/', '_')}_s{a.seed}_seam_{face['name']}.jpg"
        dest.parent.mkdir(parents=True, exist_ok=True)
        sheet.save(dest, quality=88)
        print(f"review: {dest}")


if __name__ == "__main__":
    sys.exit(main())
