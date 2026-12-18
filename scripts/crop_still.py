"""Crop a still and scale it back to its size (Lanczos): a take whose framing is right but for its edge.

Usage: .venv/bin/python -I scripts/crop_still.py <in.png> <out.png> <x> <y> <w>
  the crop is w wide from (x, y), its height kept to the still's aspect ratio. The output goes beside the take,
  named for the crop (e.g. g8_watch_door_s1227_crop.png), and is logged with this command.
"""
import sys

from PIL import Image

src, dst, x, y, w = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:6])
im = Image.open(src).convert("RGB")
h = round(w * im.height / im.width)
assert x >= 0 and y >= 0 and x + w <= im.width and y + h <= im.height, (x, y, w, h, im.size)
im.crop((x, y, x + w, y + h)).resize(im.size, Image.LANCZOS).save(dst)
print(dst, f"crop {w}x{h} at {x},{y} of {im.width}x{im.height}, x{im.width / w:.3f}")
