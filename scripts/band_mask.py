"""A mask for scripts/stills.py's "mask" (inpainting: white is redrawn, black kept): one polygon, feathered.

Usage: .venv/bin/python -I scripts/band_mask.py <out.png> <width> <height> <feather px> x,y x,y ...
  The polygon in the still's pixels; a Gaussian blur of sigma feather / 2 softens its edge, so new snow banks into
  the old picture instead of ending on a line. The output is regenerable: log the command beside the item.
"""
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

out, w, h, feather = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
pts = [tuple(map(float, p.split(","))) for p in sys.argv[5:]]
im = Image.new("L", (w, h), 0)
ImageDraw.Draw(im).polygon(pts, fill=255)
if feather > 0:
    im = im.filter(ImageFilter.GaussianBlur(feather / 2))
Image.merge("RGB", (im, im, im)).save(out)
a = np.asarray(im) / 255
print(out, f"{w}x{h}, {len(pts)} points, feather {feather:g}, {a.mean():.1%} of the picture redrawn")
