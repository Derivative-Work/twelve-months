"""Cover a small patch of a still with texture from nearby (a Poisson blend, OpenCV's seamlessClone).

    clone_patch.py <in> <out> <cx,cy> <w,h,angle> <dx,dy>

The ellipse centred at (cx, cy), w by h px and turned by angle degrees, is replaced by the picture dx, dy px away
(so dy -100 takes the texture from 100 px above), its edge blended into what surrounds it. For a mark the generator
left on a surface it was asked to cover (production log 48: made-up handwriting on the snowed-over guestbook).
"""
import sys

import cv2
import numpy as np

src_path, out_path = sys.argv[1], sys.argv[2]
cx, cy = (int(v) for v in sys.argv[3].split(","))
w, h, ang = (float(v) for v in sys.argv[4].split(","))
dx, dy = (int(v) for v in sys.argv[5].split(","))

im = cv2.imread(src_path)
shifted = cv2.warpAffine(im, np.float32([[1, 0, -dx], [0, 1, -dy]]), (im.shape[1], im.shape[0]),
                         borderMode=cv2.BORDER_REFLECT)
mask = np.zeros(im.shape[:2], np.uint8)
cv2.ellipse(mask, ((cx, cy), (w, h), ang), 255, -1)
out = cv2.seamlessClone(shifted, im, mask, (cx, cy), cv2.NORMAL_CLONE)
cv2.imwrite(out_path, out)
print(f"{out_path}: an ellipse {w:.0f}x{h:.0f} at {cx},{cy} from {dx},{dy} away, "
      f"{100 * (mask > 0).mean():.1f}% of the picture")
