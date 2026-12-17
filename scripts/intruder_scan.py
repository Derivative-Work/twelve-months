"""Per clip pick: the largest blob that differs from the clip's median frame, frame by frame (production log 45).

A locked-off shot should differ from its median only by falling snow; a passer-by LTX-2.3 invents is a large blob for
a run of frames. Picks whose action is the point (a door, a banner, a mover, a time-lapse) are flagged too: read the
runs against what each shot was asked for. Frames at 320x184, grey; a blob is the 7x7-blurred difference above 28,
and a run is where the largest blob passes 600 px.
-> review/m4/clips/intruders.json
Usage: .venv/bin/python -I scripts/intruder_scan.py
"""
import glob
import json
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
P = json.load(open(ROOT / "config/picks.json"))["clips"]
out = {}
for k, v in P.items():
    if k.startswith("_"):
        continue
    f = glob.glob(str(ROOT / f"assets/gen/clips/**/{v}.mp4"), recursive=True)[0]
    cap = cv2.VideoCapture(f)
    fr = []
    while True:
        ok, im = cap.read()
        if not ok:
            break
        fr.append(cv2.cvtColor(cv2.resize(im, (320, 184), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY))
    a = np.stack(fr).astype(np.float32)
    med = np.median(a, 0)
    areas = []
    for g in a:
        d = cv2.GaussianBlur(np.abs(g - med), (7, 7), 0) > 28
        n, _, st, _ = cv2.connectedComponentsWithStats(d.astype(np.uint8))
        areas.append(int(st[1:, cv2.CC_STAT_AREA].max()) if n > 1 else 0)
    areas = np.array(areas)
    big = np.where(areas > 600)[0]
    out[k] = {"clip": v, "frames": len(fr), "max_blob": int(areas.max()), "at": int(areas.argmax()),
              "run": [int(big.min()), int(big.max())] if len(big) else None}
    print(f"{k:14s} {v:24s} max {areas.max():6d} at {areas.argmax():3d}  run {out[k]['run']}")
json.dump(out, open(ROOT / "review/m4/clips/intruders.json", "w"), indent=1)
