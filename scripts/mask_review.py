"""The flagged mask spots (human interventions 32), before and after the tracked composite: for each spot, the base
take, the composite before (archived in archive/lipsync/<out>/comp_growtop/) and the composite now, cropped to the spot
on one frame and shown at the same scale. A clip moved to another plate since (TM30 to verse 8's snap plate) takes its
"before" from the out dir it had (BEFORE_OUT); its base and "now" are the new plate's. Writes
review/m4/masks_before_after.jpg (production log 41).

Usage: .venv/bin/python -I scripts/mask_review.py
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

FACES = Path("assets/gen/lipsync/faces")
ARCHIVE = Path("archive/lipsync")
OUT = Path("review/m4/masks_before_after.jpg")
W, H = 1280, 720
# shot, clip, what, frame, crop (plate pixels)
SPOTS = [
    ("TM08", "v02_open", "the hand over ChatGPT's coat", 18, (800, 375, 935, 540)),
    ("TM08", "v02_open", "behind the twin", 114, (540, 160, 640, 420)),
    ("TM13", "v04_open", "the pilot's shoulder", 82, (290, 20, 410, 260)),
    ("TM13", "v04_open", "the pilot's hat", 118, (340, 40, 420, 180)),
    ("TM20", "v06_open", "behind the maintainer", 168, (370, 150, 480, 330)),
    ("TM30", "v08_open", "behind the lead's ear", 70, (620, 150, 720, 330)),
    ("TM49", "v09_shout", "above the lead's hair", 46, (330, 200, 460, 310)),
    ("TM54", "v10_open", "in front of the lead's face", 96, (740, 100, 900, 360)),
    ("TM62", "v11_open", "the twin's lantern", 144, (470, 300, 610, 460)),
    ("TM62", "v11_open", "the pilot's lantern", 80, (780, 380, 980, 640)),
    ("TM62", "v11_open", "ChatGPT's lantern", 128, (1030, 320, 1210, 520)),
    ("TM68", "v12_shout", "beside the lead's hair", 72, (220, 210, 410, 440)),
]
ROW = 260  # each panel's height in the sheet
BEFORE_OUT = {"v08_open": "verse_08/v08_open"}  # the out dir the spot was flagged on, where it has moved since


def frame(path, i):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"select=eq(n\\,{i})", "-vframes", "1",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W, 3)


def main():
    rows = []
    for shot, clip, what, i, (x0, y0, x1, y1) in SPOTS:
        out = json.load(open(f"config/lipsync_verse/{clip}.json"))["out"]
        panels = []
        for label, path in (("base take", FACES / out / "base_s1225.mp4"),
                            ("before", ARCHIVE / BEFORE_OUT.get(clip, out) / "comp_growtop" / "comp_s1225.mp4"),
                            ("now", FACES / out / "comp_s1225.mp4")):
            im = Image.fromarray(frame(path, i)[y0:y1, x0:x1])
            im = im.resize((round(im.width * ROW / im.height), ROW), Image.LANCZOS)
            ImageDraw.Draw(im).text((4, 4), label, fill=(255, 255, 0))
            panels += [np.asarray(im), np.full((ROW, 4, 3), 255, np.uint8)]
        cap = Image.new("RGB", (220, ROW), (20, 20, 20))
        ImageDraw.Draw(cap).multiline_text((8, 8), f"{shot}\n{clip}, frame {i}\n{what}", fill=(255, 255, 255), spacing=6)
        rows.append(np.concatenate([np.asarray(cap)] + panels[:-1], 1))
    w = max(r.shape[1] for r in rows)
    rows = [np.pad(r, ((0, 4), (0, w - r.shape[1]), (0, 0)), constant_values=255) for r in rows]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(np.concatenate(rows, 0)).save(OUT, quality=88)
    print(f"{OUT}: {len(SPOTS)} spots")


if __name__ == "__main__":
    sys.exit(main())
