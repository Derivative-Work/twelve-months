"""A contact sheet and two measures for each take of the M4 shot clips (production log 44): LTX-2.3 sometimes pulls
the focus partway through a locked-off shot, or slides the picture, so each take gets, per sampled frame,
- sharp: the variance of the Laplacian over the frame, as a share of the first frame's (1.0 = as sharp as the still;
  a defocus drops it to 0.3-0.5);
- move: the frame's offset from the first, in px, and its scale, from ORB features matched to the first frame and a
  RANSAC similarity (phase correlation failed here: the falling snow and the light changes left it no peak); a
  locked-off shot should stay within 2-3 px and 1.00 (LTX pushes in on some takes however the prompt asks).
Sheet: one row per take, five frames (first, 1/4, 1/2, 3/4, last), labelled with the take and its worst sharp and
largest shift. -> review/m4/clips/<id>_takes.jpg; the measures also in review/m4/clips/clip_check.json.
Usage: .venv/bin/python -I scripts/clip_check.py [id ...]     (CPU)
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
CLIPS, OUT = ROOT / "assets/gen/clips", ROOT / "review/m4/clips"
F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 18)
TH = 180


def frames(mp4):
    cap = cv2.VideoCapture(str(mp4))
    out = []
    while True:
        ok, f = cap.read()
        if not ok:
            break
        out.append(f)
    return out


ORB = cv2.ORB_create(2000)
BF = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)


def move(k0, d0, g):
    k, d = ORB.detectAndCompute(g, None)
    if d is None or d0 is None:
        return None
    m = BF.match(d0, d)
    if len(m) < 20:
        return None
    a = np.float32([k0[x.queryIdx].pt for x in m])
    b = np.float32([k[x.trainIdx].pt for x in m])
    H, _ = cv2.estimateAffinePartial2D(a, b, method=cv2.RANSAC, ransacReprojThreshold=3)
    return None if H is None else (float(np.hypot(H[0, 2], H[1, 2])), float(np.hypot(H[0, 0], H[1, 0])))


def measure(fs):
    g0 = cv2.cvtColor(fs[0], cv2.COLOR_BGR2GRAY)
    s0 = cv2.Laplacian(g0.astype(np.float32), cv2.CV_32F).var()
    k0, d0 = ORB.detectAndCompute(g0, None)
    sharp, shift, scale = [], [0.0], [1.0]
    for i, f in enumerate(fs[::4]):
        g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
        sharp.append(float(cv2.Laplacian(g.astype(np.float32), cv2.CV_32F).var() / s0))
        if i % 2 == 0 and i:
            mv = move(k0, d0, g)
            if mv:
                shift.append(mv[0])
                scale.append(mv[1])
    return sharp, shift, scale


def main():
    ids = sys.argv[1:] or sorted(p.name for p in CLIPS.iterdir() if p.is_dir() and not p.name.startswith("_"))
    OUT.mkdir(parents=True, exist_ok=True)
    jpath = OUT / "clip_check.json"
    allm = json.loads(jpath.read_text()) if jpath.exists() else {}
    for cid in ids:
        rows = []
        for mp4 in sorted((CLIPS / cid).glob("*.mp4")):
            fs = frames(mp4)
            sharp, shift, scale = measure(fs)
            zoom = max(scale, key=lambda z: abs(z - 1))
            allm[mp4.stem] = {"frames": len(fs), "sharp_min": round(min(sharp), 3), "shift_max": round(max(shift), 1),
                              "zoom": round(zoom, 3)}
            picks = [fs[int(round(k * (len(fs) - 1) / 4))] for k in range(5)]
            ims = [Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB)) for f in picks]
            ims = [i.resize((int(TH * i.width / i.height), TH)) for i in ims]
            row = Image.new("RGB", (sum(i.width for i in ims) + 4 * 4, TH), (20, 20, 20))
            x = 0
            for i in ims:
                row.paste(i, (x, 0))
                x += i.width + 4
            d = ImageDraw.Draw(row)
            d.text((6, 4), f"{mp4.stem}  sharp min {min(sharp):.2f}  move {max(shift):.0f}px  zoom {zoom:.2f}", fill=(255, 255, 0),
                   font=F, stroke_width=2, stroke_fill=(0, 0, 0))
            rows.append(row)
        if not rows:
            continue
        sheet = Image.new("RGB", (max(r.width for r in rows), sum(r.height + 4 for r in rows)), (20, 20, 20))
        y = 0
        for r in rows:
            sheet.paste(r, (0, y))
            y += r.height + 4
        sheet.save(OUT / f"{cid}_takes.jpg", quality=88)
        print(cid, [(k, v) for k, v in allm.items() if k.startswith(cid + "_s")], flush=True)
    jpath.write_text(json.dumps(allm, indent=1) + "\n")


if __name__ == "__main__":
    main()
