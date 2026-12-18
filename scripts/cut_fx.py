"""Code layers for the rough cut's picture (decisions 22; production log 47), applied frame by frame in RGB:

- windows: the old house's windows, each a mask found where its lit still and its dark edit differ, dimmed toward the
  dark still's light by a share per window: the storm's windows going dark, G10's one window in ten flickering
  (brief, Recurring shots, W). The camera of the clips held within a pixel (decisions 20), so the masks fit every frame.
- signatures: one ruled line in ten of the guestbook's page signed (G9; the brief: "the pen skips nine lines in ten"),
  scribbles, not words, drawn on the page through its corners and inked only where the page is bright (not on the pen).
- push: a slow push-in, a crop growing tighter over the shot, for a shot that comes back unchanged.
- snow: falling flakes in front of the shot, heavier as the year goes on (the brief's verse 12: "in heavy snow").

Every random draw is seeded from config/seeds.json "main" and the event's index.
"""
import json
import math
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
W, H = 1280, 720
SEED = json.load(open(ROOT / "config/seeds.json"))["main"]


def fit_cut(img):
    """A still as the cut sees its clip: scaled to cover 1280x736 and centre-cropped (scripts/shot_clips.py fit), then
    the cut's own centre crop to 1280x720."""
    h, w = img.shape[:2]
    s = max(1280 / w, 736 / h)
    img = cv2.resize(img, (round(w * s), round(h * s)), interpolation=cv2.INTER_AREA)
    x, y = (img.shape[1] - 1280) // 2, (img.shape[0] - 736) // 2
    return img[y + 8:y + 728, x:x + 1280]


def align(moving, fixed):
    """moving warped onto fixed by ORB features and a RANSAC similarity (an edit drifts a pixel or two from its pick)."""
    a, b = (cv2.cvtColor(i, cv2.COLOR_RGB2GRAY) for i in (fixed, moving))
    orb = cv2.ORB_create(4000)
    ka, da = orb.detectAndCompute(a, None)
    kb, db = orb.detectAndCompute(b, None)
    m = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True).match(da, db)
    pa = np.float32([ka[x.queryIdx].pt for x in m])
    pb = np.float32([kb[x.trainIdx].pt for x in m])
    M, _ = cv2.estimateAffinePartial2D(pb, pa, method=cv2.RANSAC, ransacReprojThreshold=2)
    return cv2.warpAffine(moving, M, (fixed.shape[1], fixed.shape[0]), flags=cv2.INTER_LINEAR,
                          borderMode=cv2.BORDER_REPLICATE)


def rgb(path):
    return cv2.cvtColor(cv2.imread(str(path)), cv2.COLOR_BGR2RGB)


class Windows:
    """The windows of one framing of the old house: ids in reading order (top row first, left to right)."""

    def __init__(self, lit, dark, cache, thresh=34, min_area=120, roi=None):
        cache = Path(cache)
        if cache.exists():
            z = np.load(cache)
            self.labels, self.ratio = z["labels"], z["ratio"]
        else:
            L, D = rgb(lit), rgb(dark)
            D = align(D, L)
            L, D = fit_cut(L).astype(np.float32), fit_cut(D).astype(np.float32)
            diff = cv2.GaussianBlur(L.mean(2) - D.mean(2), (0, 0), 1.2)
            m = (diff > thresh).astype(np.uint8)
            if roi:  # [x0, y0, x1, y1]: the house only, not the tree's lanterns
                keep = np.zeros_like(m)
                keep[roi[1]:roi[3], roi[0]:roi[2]] = 1
                m &= keep
            m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
            m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
            n, lab, stats, cent = cv2.connectedComponentsWithStats(m, 8)
            ok = [i for i in range(1, n) if stats[i, cv2.CC_STAT_AREA] >= min_area]
            # one window split by a porch column or a branch: side by side, or one above the other, a gap apart
            box = {i: stats[i, :4].astype(int) for i in ok}

            def near(p, q):
                (x1, y1, w1, h1), (x2, y2, w2, h2) = box[p], box[q]
                ov_y = min(y1 + h1, y2 + h2) - max(y1, y2)
                ov_x = min(x1 + w1, x2 + w2) - max(x1, x2)
                return (ov_y > 0.5 * min(h1, h2) and ov_x > -16) or (ov_x > 0.5 * min(w1, w2) and ov_y > -16)
            changed = True
            while changed:
                changed = False
                for p in ok:
                    q = next((q for q in ok if q != p and near(p, q)), None)
                    if q:
                        lab[lab == q] = p
                        x, y = min(box[p][0], box[q][0]), min(box[p][1], box[q][1])
                        box[p] = np.array([x, y, max(box[p][0] + box[p][2], box[q][0] + box[q][2]) - x,
                                           max(box[p][1] + box[p][3], box[q][1] + box[q][3]) - y])
                        cent[p] = (box[p][0] + box[p][2] / 2, box[p][1] + box[p][3] / 2)
                        ok.remove(q)
                        changed = True
                        break
            # reading order: rows by centre height in bands of a window's height, then left to right
            hgt = np.median([stats[i, cv2.CC_STAT_HEIGHT] for i in ok]) if ok else 1
            ok.sort(key=lambda i: (round(cent[i][1] / hgt), cent[i][0]))
            self.labels = np.zeros(lab.shape, np.int16)
            for k, i in enumerate(ok, 1):
                self.labels[lab == i] = k
            self.ratio = np.clip((D + 6) / (L + 6), 0, 1).astype(np.float32)
            cache.parent.mkdir(parents=True, exist_ok=True)
            np.savez_compressed(cache, labels=self.labels, ratio=self.ratio)
        self.n = int(self.labels.max())
        self._soft = {}

    def soft(self, k):
        if k not in self._soft:
            m = cv2.dilate((self.labels == k).astype(np.uint8), np.ones((5, 5), np.uint8)).astype(np.float32)
            self._soft[k] = cv2.GaussianBlur(m, (0, 0), 1.5)[..., None]
        return self._soft[k]

    def apply(self, frame, amounts):
        """amounts: {window id: 0 (lit) .. 1 (as dark as the dark still)}"""
        if not amounts:
            return frame
        f = frame.astype(np.float32)
        mult = np.ones_like(f)
        for k, a in amounts.items():
            if a > 0:
                mult -= self.soft(k) * a * (1 - self.ratio)
        return np.clip(f * mult, 0, 255).astype(np.uint8)

    def review(self, lit, out):
        im = cv2.cvtColor(fit_cut(rgb(lit)), cv2.COLOR_RGB2BGR)
        for k in range(1, self.n + 1):
            ys, xs = np.nonzero(self.labels == k)
            cv2.rectangle(im, (int(xs.min()), int(ys.min())), (int(xs.max()), int(ys.max())), (0, 255, 255), 1)
            cv2.putText(im, str(k), (int(xs.min()), int(ys.min()) - 2), cv2.FONT_HERSHEY_SIMPLEX, 0.45,
                        (0, 255, 255), 1, cv2.LINE_AA)
        cv2.imwrite(str(out), im, [cv2.IMWRITE_JPEG_QUALITY, 90])


def flicker(n, seed):
    """A failing light's darkness, frame by frame: mostly on, with bursts of flicker and short drop-outs."""
    rng = np.random.default_rng(seed)
    out, i = np.zeros(n, np.float32), 0
    while i < n:
        if rng.random() < 0.45:  # a burst
            for _ in range(rng.integers(3, 9)):
                if i >= n:
                    break
                out[i:i + rng.integers(1, 3)] = rng.choice([1.0, 0.85, 0.55, 0.15])
                i += 1
        else:
            i += int(rng.integers(2, 8))
    return out


class Signatures:
    """Scribbles on one ruled line in ten of a page given by its four corners (top-left, top-right, bottom-right,
    bottom-left in the frame; the top edge along the lines). The lines are found on the page itself."""

    def __init__(self, frame, quad, every=10, first=4, seed=SEED, pw=900, ph=1200):
        quad = np.float32(quad)
        page = np.float32([[0, 0], [pw, 0], [pw, ph], [0, ph]])
        self.to_page = cv2.getPerspectiveTransform(quad, page)
        self.to_frame = cv2.getPerspectiveTransform(page, quad)
        flat = cv2.warpPerspective(frame, self.to_page, (pw, ph)).astype(np.float32).mean(2)
        prof = flat[:, int(pw * 0.25):int(pw * 0.85)].mean(1)
        base = np.convolve(prof, np.ones(31) / 31, mode="same")
        dip = base - prof
        lines = [y for y in range(20, ph - 20) if dip[y] > 1.2 and dip[y] == dip[y - 6:y + 7].max()]
        self.lines = lines
        rng = np.random.default_rng(seed)
        ink = np.zeros((ph, pw), np.uint8)
        gap = np.median(np.diff(lines)) if len(lines) > 2 else 30
        for y in lines[first::every]:
            self._scribble(ink, rng, y, gap, pw)
        ink = cv2.GaussianBlur(ink, (0, 0), 0.8)
        self.ink = cv2.warpPerspective(ink, self.to_frame, (W, H)).astype(np.float32)[..., None] / 255

    @staticmethod
    def _scribble(img, rng, y, gap, pw):
        """A signature's shape: a run of loops along the line, rising off it, no letters."""
        h = gap * rng.uniform(1.1, 1.4)  # the page is foreshortened: its lines' gap reads small
        x = pw * rng.uniform(0.06, 0.16)
        ctrl = [(x - h * 0.4, y - 2), (x + h * 0.2, y - 2 - h * rng.uniform(1.6, 2.0)),
                (x - h * 0.2, y - 2 - h * 0.9)]  # a capital's tall loop
        for _ in range(int(rng.integers(7, 12))):
            x += h * rng.uniform(0.45, 0.8)
            ctrl.append((x, y - 2 + (h * 0.55 if rng.random() < 0.12 else h * rng.uniform(-0.1, 0.06))))
            x += h * rng.uniform(0.25, 0.5)
            if rng.random() < 0.45:  # a loop: up, then back down a little to the left of its way up
                top = rng.uniform(0.9, 1.6)
                ctrl += [(x, y - 2 - h * top), (x - h * 0.28, y - 2 - h * top * 0.5)]
            else:  # a hump
                ctrl.append((x, y - 2 - h * rng.uniform(0.35, 0.65)))
        c = np.float32([ctrl[0]] + ctrl + [ctrl[-1]])
        pts = []
        for i in range(1, len(c) - 2):  # Catmull-Rom through the strokes' ends
            p0, p1, p2, p3 = c[i - 1], c[i], c[i + 1], c[i + 2]
            for s in np.linspace(0, 1, 9)[:-1]:
                pts.append(0.5 * (2 * p1 + (p2 - p0) * s + (2 * p0 - 5 * p1 + 4 * p2 - p3) * s * s
                                  + (3 * p1 - p0 - 3 * p2 + p3) * s ** 3))
        pts = np.array(pts)
        pts[:, 0] += 0.35 * (y - pts[:, 1])  # the slant
        cv2.polylines(img, [np.int32(pts * 4)], False, 255, 3, cv2.LINE_AA, 2)
        a, b = pts[0][0] + h * 0.4, pts[-1][0] + h * rng.uniform(0.5, 1.2)  # a stroke under it
        cv2.line(img, (int(a * 4), int((y + 3) * 4)), (int(b * 4), int((y - 1) * 4)), 255, 2, cv2.LINE_AA, 2)

    def apply(self, frame):
        f = frame.astype(np.float32)
        bright = np.clip((f.mean(2, keepdims=True) - 120) / 50, 0, 1)  # the page, not the pen
        a = self.ink * bright * 0.85
        inkc = np.float32([28, 30, 52])
        return np.clip(f * (1 - a) + inkc * a, 0, 255).astype(np.uint8)


def push(frame, z, cx=W / 2, cy=H / 2):
    M = np.float32([[z, 0, (1 - z) * cx], [0, z, (1 - z) * cy]])
    return cv2.warpAffine(frame, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)


class Snow:
    """Flakes falling in front of the shot: density flakes per frame, near ones big and soft, far ones small."""

    def __init__(self, density, seed, wind=12.0):
        rng = np.random.default_rng(seed)
        n = int(density)
        self.z = rng.uniform(0.0, 1.0, n) ** 1.6  # most far
        self.x0 = rng.uniform(0, W, n)
        self.y0 = rng.uniform(-40, H + 40, n)
        self.v = 30 + 150 * self.z
        self.r = 0.8 + 4.2 * self.z
        self.amp = rng.uniform(4, 22, n) * (0.4 + self.z)
        self.w = rng.uniform(0.6, 1.8, n)
        self.ph = rng.uniform(0, 2 * math.pi, n)
        self.a = 0.35 + 0.55 * self.z
        self.wind = wind

    def apply(self, frame, t):
        far = np.zeros((H, W), np.float32)
        near = np.zeros((H, W), np.float32)
        span = H + 80
        y = (self.y0 + self.v * t + 40) % span - 40
        x = (self.x0 + self.wind * t * (0.5 + self.z) + self.amp * np.sin(self.w * t + self.ph)) % W
        for i in range(len(x)):
            tgt = near if self.z[i] > 0.6 else far
            cv2.circle(tgt, (int(x[i] * 4), int(y[i] * 4)), max(1, int(self.r[i] * 4)), float(self.a[i]), -1,
                       cv2.LINE_AA, 2)
        layer = cv2.GaussianBlur(far, (0, 0), 0.7) + cv2.GaussianBlur(near, (0, 0), 2.2)
        layer = np.clip(layer, 0, 1)[..., None]
        f = frame.astype(np.float32)
        tint = np.float32([226, 234, 248])
        return np.clip(f + (tint - f) * layer, 0, 255).astype(np.uint8)
