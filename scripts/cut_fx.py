"""Code layers for the rough cut's picture (decisions 22; production log 47), applied frame by frame in RGB:

- windows: the old house's windows, each a mask found where its lit still and its dark edit differ, dimmed toward the
  dark still's light by a share per window: the storm's windows going dark, G10's one window in ten flickering
  (brief, Recurring shots, W). The camera of the clips held within a pixel (decisions 20), so the masks fit every frame.
- signatures: one ruled line in ten of the guestbook's page signed (G9; the brief: "the pen skips nine lines in ten"),
  scribbles, not words, drawn on the page through its corners and inked only where the page is bright (not on the pen).
- push: a slow push-in, a crop growing tighter over the shot, for a shot that comes back unchanged.
- snow: falling flakes in front of the shot, heavier as the year goes on (the brief's verse 12: "in heavy snow").
- lettering: words drawn flat in code (config/lettering.json), corner-pinned each frame onto a surface tracked through
  its clip (scripts/track_surfaces.py, timing/surfaces/): the signs, the plaque, the stopwatch's 7:47, the banner.

Every random draw is seeded from config/seeds.json "main" and the event's index.
The picture may be larger than the cut's 1280x720 layout (the 1440p release, production log 69: set_size): the layers
draw at the frame's own size, their positions given in 720p units and scaled; the windows' masks and the guestbook's
lines are still measured at 720p, so they fall where they did.
"""
import calendar
import json
import math
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
W, H = 1280, 720  # the picture's size (set_size); the layout's is 1280x720
S = 1.0  # the picture's size over the layout's
SEED = json.load(open(ROOT / "config/seeds.json"))["main"]


def set_size(w, h):
    """The picture's size, when it is larger than the layout's 1280x720 (the 1440p release)."""
    global W, H, S
    W, H, S = w, h, w / 1280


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
        mult = np.ones(self.ratio.shape, np.float32)
        for k, a in amounts.items():
            if a > 0:
                mult -= self.soft(k) * a * (1 - self.ratio)
        if mult.shape[:2] != f.shape[:2]:  # the masks are the 720p cut's; the picture is larger (set_size)
            mult = cv2.resize(mult, (f.shape[1], f.shape[0]), interpolation=cv2.INTER_LINEAR)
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
    bottom-left in the frame; the top edge along the lines). The lines are found on the page itself, at 720p (the
    quad's units), and the ink drawn at the picture's size."""

    def __init__(self, frame, quad, every=10, first=4, seed=SEED, pw=900, ph=1200):
        quad = np.float32(quad)
        page = np.float32([[0, 0], [pw, 0], [pw, ph], [0, ph]])
        self.to_page = cv2.getPerspectiveTransform(quad, page)
        self.to_frame = cv2.getPerspectiveTransform(page, quad * np.float32(S))
        if frame.shape[1] != 1280:
            frame = cv2.resize(frame, (1280, 720), interpolation=cv2.INTER_AREA)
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
    """cx, cy in the frame's pixels."""
    M = np.float32([[z, 0, (1 - z) * cx], [0, z, (1 - z) * cy]])
    return cv2.warpAffine(frame, M, (frame.shape[1], frame.shape[0]), flags=cv2.INTER_CUBIC,
                          borderMode=cv2.BORDER_REFLECT)


class Snow:
    """Flakes falling in front of the shot: density flakes per frame, near ones big and soft, far ones small. They move
    in 720p units and are drawn at the frame's size."""

    def __init__(self, density, seed, wind=12.0):
        rng = np.random.default_rng(seed)
        n = int(density)
        self.z = rng.uniform(0.0, 1.0, n) ** 1.6  # most far
        self.x0 = rng.uniform(0, 1280, n)
        self.y0 = rng.uniform(-40, 720 + 40, n)
        self.v = 30 + 150 * self.z
        self.r = 0.8 + 4.2 * self.z
        self.amp = rng.uniform(4, 22, n) * (0.4 + self.z)
        self.w = rng.uniform(0.6, 1.8, n)
        self.ph = rng.uniform(0, 2 * math.pi, n)
        self.a = 0.35 + 0.55 * self.z
        self.wind = wind

    def apply(self, frame, t):
        fh, fw = frame.shape[:2]
        s = fw / 1280
        far = np.zeros((fh, fw), np.float32)
        near = np.zeros((fh, fw), np.float32)
        span = 720 + 80
        y = (self.y0 + self.v * t + 40) % span - 40
        x = (self.x0 + self.wind * t * (0.5 + self.z) + self.amp * np.sin(self.w * t + self.ph)) % 1280
        for i in range(len(x)):
            tgt = near if self.z[i] > 0.6 else far
            cv2.circle(tgt, (int(x[i] * s * 4), int(y[i] * s * 4)), max(1, int(self.r[i] * s * 4)), float(self.a[i]),
                       -1, cv2.LINE_AA, 2)
        layer = cv2.GaussianBlur(far, (0, 0), 0.7 * s) + cv2.GaussianBlur(near, (0, 0), 2.2 * s)
        layer = np.clip(layer, 0, 1)[..., None]
        f = frame.astype(np.float32)
        tint = np.float32([226, 234, 248])
        return np.clip(f + (tint - f) * layer, 0, 255).astype(np.uint8)


FONTS = Path("/usr/share/fonts/truetype/dejavu")
SEGS = {"0": "abcdef", "1": "bc", "2": "abged", "3": "abgcd", "4": "fgbc", "5": "afgcd", "6": "afgedc", "7": "abc",
        "8": "abcdefg", "9": "abcdfg"}


def seven_segment(d, text, x0, y0, h, ink=255):
    """A stopwatch's digits: seven-segment shapes (slanted a little), a colon as two dots; h the digit's height."""
    w, t, gap, slant = h * 0.55, h * 0.165, h * 0.025, h * 0.08
    x = x0
    for ch in text:
        if ch == ":":
            for cy in (y0 + h * 0.3, y0 + h * 0.7):
                r = t * 0.55
                cx = x + t + slant * (1 - (cy - y0) / h)
                d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=ink)
            x += t * 2.6
            continue
        on = SEGS[ch]

        def P(px, py):  # the slant: the top leans right
            return (px + slant * (1 - (py - y0) / h), py)
        hs = {"a": (x + gap, y0, x + w - gap, y0 + t), "g": (x + gap, y0 + h / 2 - t / 2, x + w - gap, y0 + h / 2 + t / 2),
              "d": (x + gap, y0 + h - t, x + w - gap, y0 + h)}
        vs = {"f": (x, y0 + gap, x + t, y0 + h / 2 - gap), "b": (x + w - t, y0 + gap, x + w, y0 + h / 2 - gap),
              "e": (x, y0 + h / 2 + gap, x + t, y0 + h - gap), "c": (x + w - t, y0 + h / 2 + gap, x + w, y0 + h - gap)}
        for k, (a, b, c, e) in {**hs, **vs}.items():
            if k not in on:
                continue
            if k in hs:  # pointed ends
                m = (b + e) / 2
                pts = [(a, m), (a + t / 2, b), (c - t / 2, b), (c, m), (c - t / 2, e), (a + t / 2, e)]
            else:
                m = (a + c) / 2
                pts = [(m, b), (c, b + t / 2), (c, e - t / 2), (m, e), (a, e - t / 2), (a, b + t / 2)]
            d.polygon([P(*q) for q in pts], fill=ink)
        x += w + h * 0.16


class Lettering:
    """Words on a surface: drawn flat on a plate in code at 4x (config/lettering.json "items": text lines, seven-segment
    digits, a hand-drawn circle), then, each frame, area-filtered to the size the surface shows at and warped onto its
    corners (bicubic), the method of Ever Present's screen composite (its human notes: aliasing, then blur). The ink
    is multiplied in, so it takes the surface's own light and shading; it goes only where the surface is bright
    ("bright": [lo, hi] grey levels, a ramp), so what passes in front (a post, a finger, the banner still unrolling)
    stays on top."""

    def __init__(self, spec, ss=4):
        self.ink = np.float32(spec.get("ink", [30, 30, 34])) / 255
        self.opacity = spec.get("opacity", 0.92)
        self.bright = spec.get("bright", [90, 150])
        self.blur = spec.get("blur", 0.0)
        self.warm = spec.get("warm")  # the ink only where red less blue is below this (the cloth is moonlit blue)
        self.paper = spec.get("paper")  # {"close": px, "blur": px}: the surface wiped clean first (the model's marks)
        pw, ph = spec["plate"]
        im = Image.new("L", (pw * ss, ph * ss), 0)
        d = ImageDraw.Draw(im)
        for it in spec["items"]:
            if "text" in it:
                f = ImageFont.truetype(str(FONTS / it.get("font", "DejaVuSans-Bold.ttf")), int(it["size"] * ss))
                x, y = it.get("x", pw / 2) * ss, it["y"] * ss
                d.text((x, y), it["text"], font=f, fill=255, anchor=it.get("anchor", "mm"))
            elif "segments" in it:
                h = it["size"] * ss
                n = it["segments"]
                wid = sum(h * 0.165 * 2.6 if c == ":" else h * 0.71 for c in n) - h * 0.16
                seven_segment(d, n, it.get("x", pw / 2) * ss - wid / 2, it["y"] * ss - h / 2, h)
            elif "month" in it:  # a wall calendar's month: weeks from Sunday, a rule round each day, its date in the
                # top left of its box, "circle" round one day (a marker's loop); "grid" [x0, y0, x1, y1], "heads" above
                year, month = it["month"]
                gx0, gy0, gx1, gy1 = (v * ss for v in it["grid"])
                weeks = calendar.Calendar(firstweekday=6).monthdayscalendar(year, month)
                cw, rh = (gx1 - gx0) / 7, (gy1 - gy0) / len(weeks)
                lw = max(1, int(it.get("rule", 2) * ss))
                for j in range(len(weeks) + 1):
                    d.line((gx0, gy0 + j * rh, gx1, gy0 + j * rh), fill=255, width=lw)
                for i in range(8):
                    d.line((gx0 + i * cw, gy0, gx0 + i * cw, gy1), fill=255, width=lw)
                hf = ImageFont.truetype(str(FONTS / "DejaVuSans-Bold.ttf"), int(it.get("head_size", 30) * ss))
                for i, h in enumerate(it.get("heads", "SMTWTFS")):
                    d.text((gx0 + (i + 0.5) * cw, it["head_y"] * ss), h, font=hf, fill=255, anchor="mm")
                nf = ImageFont.truetype(str(FONTS / it.get("font", "DejaVuSans.ttf")), int(it.get("size", 34) * ss))
                for r, week in enumerate(weeks):
                    for c, day in enumerate(week):
                        if not day:
                            continue
                        x, y = gx0 + c * cw + cw * 0.08, gy0 + r * rh + rh * 0.08
                        d.text((x, y), str(day), font=nf, fill=255, anchor="lt")
                        if day == it.get("circle"):  # round the date itself, as a hand would
                            l, t, rr, b = nf.getbbox(str(day), anchor="lt")
                            em = it.get("size", 34) * ss
                            cx, cy = x + (l + rr) / 2, y + (t + b) / 2
                            rx, ry = (rr - l) / 2 + em * 0.62, (b - t) / 2 + em * 0.5
                            wd = int(it.get("circle_width", 6) * ss)
                            d.arc((cx - rx, cy - ry, cx + rx, cy + ry), -110, 245, fill=255, width=wd)
                            d.arc((cx - rx * 1.05, cy - ry * 0.94, cx + rx * 0.97, cy + ry * 1.05), 215, 300, fill=255, width=wd)
            elif "lines" in it:  # rules: [[x0, y0, x1, y1], ...] in plate px
                for x0, y0, x1, y1 in it["lines"]:
                    d.line((x0 * ss, y0 * ss, x1 * ss, y1 * ss), fill=255, width=max(1, int(it.get("width", 2) * ss)))
            elif "circle" in it:  # a marker's loop, drawn twice, not quite closed
                cx, cy, rx, ry = (v * ss for v in it["circle"])
                wd = int(it.get("width", 3) * ss)
                d.arc((cx - rx, cy - ry, cx + rx, cy + ry), -100, 250, fill=255, width=wd)
                d.arc((cx - rx * 1.06, cy - ry * 0.95, cx + rx * 0.98, cy + ry * 1.04), 200, 300, fill=255, width=wd)
        self.plate = np.asarray(im, np.float32) / 255
        self.pw, self.ph = pw * ss, ph * ss

    def apply(self, frame, quad, gain=1.0):
        """quad in the frame's pixels; the paper's and the blur's sizes in 720p units."""
        fh, fw = frame.shape[:2]
        s = fw / 1280
        q = np.float32(quad)
        ew = max(np.linalg.norm(q[1] - q[0]), np.linalg.norm(q[2] - q[3]))
        eh = max(np.linalg.norm(q[3] - q[0]), np.linalg.norm(q[2] - q[1]))
        k = max(ew / self.pw, eh / self.ph)
        pl = self.plate
        if k < 1:
            pl = cv2.resize(pl, (max(2, round(self.pw * k)), max(2, round(self.ph * k))), interpolation=cv2.INTER_AREA)
        if self.blur:
            pl = cv2.GaussianBlur(pl, (0, 0), self.blur * s)
        h, w = pl.shape
        M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), q)
        a = np.clip(cv2.warpPerspective(pl, M, (fw, fh), flags=cv2.INTER_CUBIC), 0, 1)
        f = frame.astype(np.float32)
        if self.paper:  # inside the corners, the surface as it would be with nothing on it: a grey closing takes out
            # marks thinner than "close" px, a blur smooths what is left, the light across it kept (clear, then add)
            x0, y0 = np.maximum(np.floor(q.min(0)).astype(int) - round(12 * s), 0)
            x1, y1 = np.minimum(np.ceil(q.max(0)).astype(int) + round(12 * s), [fw, fh])
            crop = frame[y0:y1, x0:x1]
            k = int(self.paper.get("close", 9) * s) | 1
            clean = cv2.morphologyEx(crop, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))
            clean = cv2.GaussianBlur(clean.astype(np.float32), (0, 0), self.paper.get("blur", 4) * s)
            m = np.zeros((y1 - y0, x1 - x0), np.float32)
            cv2.fillConvexPoly(m, np.int32(np.round((q - [x0, y0]) * 16)), 1.0, cv2.LINE_AA, 4)
            m = cv2.GaussianBlur(m, (0, 0), self.paper.get("feather", 1.5) * s)[..., None]
            f[y0:y1, x0:x1] = f[y0:y1, x0:x1] * (1 - m) + clean * m
        lum = f.mean(2)
        lo, hi = self.bright
        a = a * np.clip((lum - lo) / max(hi - lo, 1), 0, 1) * self.opacity * gain
        if self.warm is not None:  # a lit window behind a banner still coming down is bright, but warm (RGB frames)
            a = a * np.clip((self.warm - (f[..., 0] - f[..., 2])) / 15, 0, 1)
        mul = 1 - a[..., None] * (1 - self.ink)
        return np.clip(f * mul, 0, 255).astype(np.uint8)
