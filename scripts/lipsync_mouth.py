"""Mouth strips for the lip-sync takes: every frame around each m closure of the test line (8 before the WhisperX onset
to 3 after) and around each rest (4 either side), cropped to the mouth and enlarged, one row per moment, so a closure
that lands a frame or two off the onset still shows. The agent reads closures from these; the human judges by playing.
Times come from config/lipsync.json's clip; the crop is fractions of the frame (centre x, centre y, width, height),
measured on the test still. Writes review/m2/<take>_mouth.jpg.
Usage: .venv/bin/python -I scripts/lipsync_mouth.py [--config <json>] [--crop cx,cy,w,h] [--tag <face>] [take.mp4 ...]
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

CONFIG = sys.argv[sys.argv.index("--config") + 1] if "--config" in sys.argv else "config/lipsync.json"
CFG = json.load(open(CONFIG))
FPS = 25
OUT = Path("review/m2")
FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14)
CROP = (0.48, 0.60, 0.16, 0.12)
TILE = 128


def frames(video):
    probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                            "-of", "csv=p=0", str(video)], capture_output=True, text=True, check=True).stdout
    w, h = (int(x) for x in probe.strip().split(",")[:2])
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)


def strip(video, crop, tag=""):
    c = CFG["clip"]
    fr = frames(video)
    n, h, w, _ = fr.shape
    cx, cy, cw, ch = crop
    x0, x1 = int((cx - cw / 2) * w), int((cx + cw / 2) * w)
    y0, y1 = int((cy - ch / 2) * h), int((cy + ch / 2) * h)
    th = round(TILE * (y1 - y0) / (x1 - x0))
    rows = [(f"{word} m", round((t - c["start"]) * FPS), range(-8, 4)) for word, t in c["m_onsets"].items()]
    rows += [(name, round((t - c["start"]) * FPS), range(-4, 5)) for name, t in c.get("rests", {}).items()]
    lw = 110
    cols = max(len(r[2]) for r in rows)
    out = Image.new("RGB", (lw + cols * TILE, 26 + len(rows) * (th + 18)), (24, 24, 24))
    d = ImageDraw.Draw(out)
    d.text((6, 4), f"{Path(video).name}: mouth, frame by frame (0 = the onset or the rest)", font=FONT, fill=(255, 255, 255))
    for r, (label, f0, offs) in enumerate(rows):
        y = 26 + r * (th + 18)
        d.text((6, y + th // 2), f"{label}\nf{f0}", font=FONT, fill=(255, 255, 255))
        for i, o in enumerate(offs):
            f = f0 + o
            if not 0 <= f < n:
                continue
            im = Image.fromarray(np.ascontiguousarray(fr[f, y0:y1, x0:x1])).resize((TILE, th), Image.LANCZOS)
            out.paste(im, (lw + i * TILE, y + 16))
            d.text((lw + i * TILE + 4, y), f"{o:+d}", font=FONT, fill=(255, 220, 120) if o == 0 else (200, 200, 200))
    OUT.mkdir(parents=True, exist_ok=True)
    dest = OUT / f"{Path(video).stem}_mouth{tag}.jpg"
    out.save(dest, quality=90)
    print(dest)


if __name__ == "__main__":
    args = [a for i, a in enumerate(sys.argv[1:]) if a != "--config" and (i == 0 or sys.argv[i] != "--config")]
    crop, tag = CROP, ""
    if args[:1] == ["--crop"]:
        crop = tuple(float(x) for x in args[1].split(","))
        args = args[2:]
    if args[:1] == ["--tag"]:
        tag, args = "_" + args[1], args[2:]
    vids = [Path(v) for v in args] or sorted(p for p in Path("assets/gen/lipsync/longcat").glob("*.mp4")
                                             if not p.stem.endswith("_song"))
    for v in vids:
        strip(v, crop, tag)
