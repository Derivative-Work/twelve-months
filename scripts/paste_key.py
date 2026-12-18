"""Lay a prop back from another take of the same set: the envelopes' heap from a closed-door still onto its open-door
edit, which dropped it (production log 47). The source is aligned to the target by ORB features and a RANSAC similarity
(the edits sit within a few px), the prop keyed by colour inside a box of the source (Lab b* above a threshold and L
above another: the envelopes are cream against blue snow and white paint), closed, its holes filled (the shadows
between envelopes), its largest part kept, and laid in feathered.

Usage: .venv/bin/python -I scripts/paste_key.py <target.png> <source.png> <out.png> x0,y0,x1,y1 [b_min L_min close feather]
  defaults 12 120 15 3; the box in the source's pixels. Writes <out.png> and a before/after sheet beside it (_paste.jpg).
"""
import sys

import cv2
import numpy as np
from scipy import ndimage

tgt_p, src_p, out_p, box = sys.argv[1:5]
b_min, l_min, close, feather = (list(map(float, sys.argv[5:9])) + [12, 120, 15, 3][len(sys.argv[5:9]):])
x0, y0, x1, y1 = map(int, box.split(","))
tgt, src = cv2.imread(tgt_p), cv2.imread(src_p)

orb = cv2.ORB_create(4000)
kt, dt = orb.detectAndCompute(cv2.cvtColor(tgt, cv2.COLOR_BGR2GRAY), None)
ks, ds = orb.detectAndCompute(cv2.cvtColor(src, cv2.COLOR_BGR2GRAY), None)
m = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True).match(ds, dt)
ps = np.float32([ks[x.queryIdx].pt for x in m])
pt = np.float32([kt[x.trainIdx].pt for x in m])
M, inl = cv2.estimateAffinePartial2D(ps, pt, method=cv2.RANSAC, ransacReprojThreshold=3)

lab = cv2.cvtColor(src, cv2.COLOR_BGR2LAB).astype(int)
key = (lab[..., 2] - 128 > b_min) & (lab[..., 0] > l_min)
inbox = np.zeros(key.shape, bool)
inbox[y0:y1, x0:x1] = True
key &= inbox
k = int(close) | 1
key = cv2.morphologyEx(key.astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))
key = ndimage.binary_fill_holes(key)
lbl, n = ndimage.label(key)
if n > 1:
    sizes = ndimage.sum(key, lbl, range(1, n + 1))
    key = lbl == (1 + int(np.argmax(sizes)))
mask = cv2.GaussianBlur(key.astype(np.float32), (0, 0), feather) if feather > 0 else key.astype(np.float32)

h, w = tgt.shape[:2]
src_w = cv2.warpAffine(src, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
mask_w = cv2.warpAffine(mask, M, (w, h), flags=cv2.INTER_LINEAR)[..., None]
out = (tgt * (1 - mask_w) + src_w * mask_w).round().clip(0, 255).astype(np.uint8)
cv2.imwrite(out_p, out)

ys, xs = np.nonzero(mask_w[..., 0] > 0.5)
bx0, by0, bx1, by1 = max(xs.min() - 60, 0), max(ys.min() - 60, 0), min(xs.max() + 60, w), min(ys.max() + 60, h)
sheet = np.hstack([tgt[by0:by1, bx0:bx1], out[by0:by1, bx0:bx1]])
cv2.imwrite(out_p.rsplit(".", 1)[0] + "_paste.jpg", sheet, [cv2.IMWRITE_JPEG_QUALITY, 90])
s = np.hypot(M[0, 0], M[1, 0])
print(out_p, f"aligned: scale {s:.4f}, shift {M[0, 2]:.1f},{M[1, 2]:.1f} ({int(inl.sum())}/{len(m)} inliers); "
      f"prop {int((mask_w > 0.5).sum())} px at x {xs.min()}-{xs.max()}, y {ys.min()}-{ys.max()}")
