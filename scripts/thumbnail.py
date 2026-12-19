"""Thumbnail candidates (production log 66): a frame of the release's picture (renders/rough/release/picture.mkv,
lossless, before any card) with the title as a carol card, drawn by scripts/carol_cards.py at a larger scale and
placed where it covers no face. 1280x720, YouTube's size: PNG and a JPEG under 2 MB -> renders/final/thumbnail_<id>.

Usage: .venv/bin/python -I scripts/thumbnail.py   (from the repo root)
"""
import json
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import carol_cards as cc  # noqa: E402

REL = json.loads(Path("config/release.json").read_text())
TITLE = next(e["title"] for e in REL["events"] if "title" in e)
PIC = Path("renders/rough/release/picture.mkv")
OUT = Path("renders/final")
# id: (the cut's time, the card's scale, its centre in the 1280x720 frame)
CANDIDATES = {
    "tree": (265.0, 1.2, (420, 150)),  # the pear tree fallen on the old house, the lanterns still lit (TM73)
    "door": (227.5, 1.0, (640, 600)),   # the carolers at the door, frozen on "a-fail-" (TM65), the card under their faces
}


def frame_at(t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(PIC), "-frames:v", "1", "-f", "rawvideo",
                        "-pix_fmt", "rgb24", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.uint8).reshape(720, 1280, 3)


def compose(img, scale, centre):
    cc.set_scale(scale)
    spr, _ = cc.layout("title", {"lines": TITLE, "_id": "thumbnail"})
    a = np.asarray(spr, np.float32) / 255
    h, w = a.shape[:2]
    x0, y0 = round(centre[0] - w / 2), round(centre[1] - h / 2)
    assert x0 >= 0 and y0 >= 0 and x0 + w <= img.shape[1] and y0 + h <= img.shape[0], (x0, y0, w, h)
    f = img.astype(np.float32) / 255
    sh = cc.CFG["shadow"]
    shadow = np.zeros(f.shape[:2], np.float32)
    dx, dy = round(sh["dx"] * scale), round(sh["dy"] * scale)
    shadow[max(0, y0 + dy):y0 + dy + h, max(0, x0 + dx):x0 + dx + w] = 1
    shadow = cv2.GaussianBlur(shadow, (0, 0), sh["blur"] * scale) * sh["opacity"]
    f *= (1 - shadow[..., None])
    roi = f[y0:y0 + h, x0:x0 + w]
    roi[:] = roi * (1 - a[..., 3:4]) + a[..., :3] * a[..., 3:4]
    return Image.fromarray(np.clip(f * 255 + 0.5, 0, 255).astype(np.uint8))


OUT.mkdir(parents=True, exist_ok=True)
for cid, (t, scale, centre) in CANDIDATES.items():
    im = compose(frame_at(t), scale, centre)
    im.save(OUT / f"thumbnail_{cid}.png")
    q = 92
    while True:
        im.save(OUT / f"thumbnail_{cid}.jpg", quality=q)
        if (OUT / f"thumbnail_{cid}.jpg").stat().st_size < 2 * 10 ** 6 or q < 60:
            break
        q -= 4
    print(f"thumbnail_{cid}: {t} s, card x{scale} at {centre}, jpeg q{q} "
          f"{(OUT / f'thumbnail_{cid}.jpg').stat().st_size / 1e6:.2f} MB")
