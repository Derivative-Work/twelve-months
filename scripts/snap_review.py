"""review/m4/snappers_v08_v09.jpg: ChatGPT's raised hand in verse 8's and 9's opening composites, every frame
through two bars and more, the snaps (timing/snaps.json) marked in red. Labels for review only (production log 41).

  .venv/bin/python -I scripts/snap_review.py
"""
import json
import subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 13)
H = json.load(open("timing/snaps.json"))["clips"]
rows = []
for cid, box, rng in (("v08_open", (270, 40, 570, 400), range(58, 114)), ("v09_open", (760, 90, 1040, 430), range(34, 90))):
    cfg = json.load(open(f"config/lipsync_verse/{cid}.json"))
    t0 = cfg["clip"]["start"]
    hits = [round((t - t0) * 25) for t in H[cid]]
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f"assets/gen/lipsync/faces/{cfg['out']}/comp_s1225.mp4", "-f",
                          "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    V = np.frombuffer(raw, np.uint8).reshape(-1, 720, 1280, 3)
    x0, y0, x1, y1 = box
    tiles = []
    for i in rng:
        im = Image.fromarray(np.ascontiguousarray(V[i, y0:y1, x0:x1])).resize((120, round(120 * (y1 - y0) / (x1 - x0))))
        d = ImageDraw.Draw(im)
        hit = i in hits
        d.rectangle([0, 0, 119, 15], fill=(200, 30, 30) if hit else (0, 0, 0))
        d.text((3, 1), f"{cid[:3]} {i}" + (" snap" if hit else ""), font=FONT, fill=(255, 255, 255))
        tiles.append(np.asarray(im))
    for k in range(0, len(tiles), 14):
        rows.append(np.concatenate(tiles[k:k + 14], 1))
    rows.append(np.full((8, rows[-1].shape[1], 3), 255, np.uint8))
Image.fromarray(np.concatenate(rows[:-1], 0)).save("review/m4/snappers_v08_v09.jpg", quality=86)
print("review/m4/snappers_v08_v09.jpg")
