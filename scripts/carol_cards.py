"""The cards as printed carol cards (production log 57; human interventions 44; decisions 27; config/cards.json).

Each card is a sprite drawn once with Pillow: opaque paper with a grain (seeded: config/seeds.json main and the card's
id), square corners, a printed double rule, the words in the head and body faces. In the frame it casts a soft drop
shadow. It lands on the wind from the left (enter_s) and, when its time is up, blows away to the right (exit_s), as the
snow drifts: lifting off its shadow, rolling, tumbling over (its blank back shows) and climbing out of the frame. A
moving card is drawn with a half-frame shutter, its samples no more than about 2 px apart, so it smears, never doubles.
It is opaque on every frame: it lands a little large, as if nearer, and settles onto its shadow.

Kinds: "title" (two lines and an ornament), "month" (the month in tracked capitals and its count), "fact" (a date or
the month and count, the fact, its source), "slate" (lines on a card in the middle of a black slate), "closing" and
"power" (the closing cards), "series" (the series' name, an ornament and its addresses: production log 77).
Usage (scripts/rough_cut.py): Card(kind, content, a, hold_end, enter, pos, cid); card.draw(canvas, frame).
Sizes are in the 1280x720 design's pixels; set_scale(1.5) draws everything at 1920x1080 for the release (production log
66), the same cards at 1.5 times the pixels, not an upscaled picture of them.
"""
import json
import math
import zlib
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
CFG = json.load(open(ROOT / "config/cards.json"))
SEED = json.load(open(ROOT / "config/seeds.json"))["main"]
W, H, FPS = 1280, 720, 25
S = 1.0  # pixels per design pixel (set_scale)


def set_scale(s):
    """Draw at s times the 1280x720 design (the release: 1.5, 1920x1080)."""
    global S, W, H
    S, W, H = s, round(1280 * s), round(720 * s)
FEAT = ["-liga", "-dlig", "-hlig"]  # no ligatures: Libre Caslon's italic sets "st" as a historical ligature


def face(role, size, bold=False, italic=False, which=None):
    """A face from config/cards.json: role "head" or "body" (or which= a face's key), its size scaled to match the
    others' x-heights, a variable face set to its weight and optical size."""
    spec = CFG["faces"][which or CFG[role]]
    path = spec["italic" if italic else "roman"]
    f = ImageFont.truetype(str(path if path.startswith("/") else ROOT / path), round(size * S * spec.get("scale", 1)))
    try:
        axes = f.get_variation_axes()
    except (OSError, AttributeError):
        return f
    vals = []
    for ax in axes:
        name = ax.get("name", b"")
        name = name.decode() if isinstance(name, bytes) else str(name)
        v = ax["default"]
        if "eight" in name or name == "wght":
            v = spec["bold"] if bold and spec.get("bold") else 400
        elif "ptical" in name or name == "opsz":
            v = size
        vals.append(min(max(v, ax["minimum"]), ax["maximum"]))
    f.set_variation_by_axes(vals)
    return f


def wrap(d, text, f, width):
    out, cur = [], ""
    for word in text.split():
        t = f"{cur} {word}".strip()
        if cur and d.textlength(t, font=f, features=FEAT) > width:
            out.append(cur)
            cur = word
        else:
            cur = t
    return out + [cur] if cur else out


def wrap_runs(d, text, f, fb, width):
    """wrap() for a text with **bold** spans: lines as lists of (text, font) runs, the space after a word in its face."""
    words = []
    for k, seg in enumerate(text.split("**")):
        if k % 2 and d.textlength(seg.strip(), font=fb, features=FEAT) <= width:
            words.append((seg.strip(), fb))  # a bold span that fits a line is not broken
        else:
            words += [(w, fb if k % 2 else f) for w in seg.split()]
    out, cur, x = [], [], 0.0
    for w, font in words:
        ww = d.textlength(w, font=font, features=FEAT)
        sp = d.textlength(" ", font=font, features=FEAT)
        if cur and x + ww > width:
            out.append(cur)
            cur, x = [], 0.0
        cur.append((w + " ", font))
        x += ww + sp
    if cur:
        out.append(cur)
    return [[(t.rstrip(), f_) if i == len(ln) - 1 else (t, f_) for i, (t, f_) in enumerate(ln)] for ln in out]


def tracked_width(d, text, f, track):
    if not track:
        return d.textlength(text, font=f, features=FEAT)
    return sum(d.textlength(c, font=f, features=FEAT) for c in text) + track * (len(text) - 1)


def draw_tracked(d, x, y, text, f, fill, track):
    for c in text:
        d.text((x, y), c, font=f, fill=fill, features=FEAT)
        x += d.textlength(c, font=f, features=FEAT) + track


def paper(w, h, seed, colour):
    """Opaque card stock: a fine grain, a slow mottle, the edges a little darker."""
    rng = np.random.default_rng(seed)
    base = np.float32(colour)
    fine = rng.normal(0, 2.0, (h, w, 1)).astype(np.float32)
    low = cv2.resize(cv2.GaussianBlur(rng.normal(0, 1, (h // 10 + 2, w // 10 + 2)).astype(np.float32), (0, 0), 2),
                     (w, h))[..., None] * 4.0
    yy, xx = np.mgrid[0:h, 0:w]
    edge = np.minimum(np.minimum(xx, w - 1 - xx), np.minimum(yy, h - 1 - yy)).astype(np.float32)
    vig = (1 - 0.06 * np.clip(1 - edge / (12 * S), 0, 1))[..., None]
    rgb = np.clip((base + fine + low) * vig, 0, 255).astype(np.uint8)
    return Image.fromarray(np.dstack([rgb, np.full((h, w), 255, np.uint8)]), "RGBA")


def rules(d, w, h):
    """The printed double rule round the card: a firm line, then a hairline inside it."""
    col = tuple(CFG["rule"])
    a, b = round(7 * S), round(11 * S)
    d.rectangle((a, a, w - 1 - a, h - 1 - a), outline=col, width=round(2 * S))
    d.rectangle((b, b, w - 1 - b, h - 1 - b), outline=col, width=round(S))


def ornament(d, cx, y, span, col):
    """A short rule, a lozenge, a short rule."""
    d.line((cx - span, y, cx - 9 * S, y), fill=col, width=round(S))
    d.line((cx + 9 * S, y, cx + span, y), fill=col, width=round(S))
    d.polygon([(cx - 6 * S, y), (cx, y - 4 * S), (cx + 6 * S, y), (cx, y + 4 * S)], fill=col)


def layout(kind, c):
    """The card's sprite (RGBA, opaque) and its blank back."""
    ink, ink2 = tuple(CFG["ink"]), tuple(CFG["ink2"])
    probe = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    rows = []  # (text, font, line height, colour, align, tracking)
    if kind == "title":
        f1, f2 = face("head", 62), face("head", 38, italic=True)
        rows = [(c["lines"][0], f1, 74, ink, "c", 0), ("~", None, 26, ink2, "c", 0), (c["lines"][1], f2, 50, ink, "c", 0)]
        pad_x, pad_y, width = 58, 30, None
    elif kind == "series":  # TM85d, the series card (production log 77): its name, the ornament, its addresses
        f1, f2 = face("head", 56), face("body", 24)
        rows = [(c["title"], f1, 68, ink, "c", 0), ("~", None, 26, ink2, "c", 0)]
        rows += [(s, f2, 36, ink2, "c", 0) for s in c["socials"]]
        pad_x, pad_y, width = 64, 30, None
    elif kind == "month":
        f1, f2 = face("head", 30), face("body", 21, italic=True)
        rows = [(c["month"].upper(), f1, 40, ink, "c", 5), ("~", None, 14, ink2, "c", 0), (c["count"], f2, 30, ink2, "c", 0)]
        pad_x, pad_y, width = 46, 20, None
    elif kind == "slate":
        f1 = face("body", 32)
        rows = [(ln, f1, 46, ink, "c", 0) for ln in c["lines"]]
        if c.get("source"):  # a small line under it saying whose words (production log 65: TM29, TM74)
            rows += [("", f1, 6, ink, "c", 0), (c["source"], face("body", 18, italic=True), 28, ink2, "c", 0)]
        pad_x, pad_y, width = 52, 30, None
    elif kind == "closing":  # the credit, the disclosure and the fairness cards (production log 65)
        fh, fb, ff = face("head", 34), face("body", 21), face("body", 16, italic=True)
        width = CFG.get("closing_width", 1080)
        pad_x, pad_y = 50, 30
        inner = (width - 2 * pad_x) * S
        rows = [(c["head"], fh, 46, ink, "c", 0), ("~", None, 24, ink2, "c", 0)]
        for k, para in enumerate(c["paras"]):
            if k:
                rows.append(("", fb, 11, ink, "l", 0))
            if "**" in para:  # a bold sentence (human interventions 54); runs drawn one after another
                rows += [(("runs", ln), None, 29, ink, "l", 0)
                         for ln in wrap_runs(probe, para, fb, face("body", 21, bold=True), inner)]
            else:
                rows += [(ln, fb, 29, ink, "l", 0) for ln in wrap(probe, para, fb, inner)]
        if c.get("foot"):
            rows += [("", fb, 8, ink, "l", 0), ("-", None, 14, ink2, "l", 0)]
            rows += [(ln, ff, 23, ink2, "l", 0) for ln in wrap(probe, c["foot"], ff, inner)]
    elif kind == "power":  # TM84a, what it took (human interventions 54): Ration Your RAM's table on a carol card
        fh, fc, fb, fbb = face("head", 34), face("body", 15, italic=True), face("body", 19), face("body", 19, bold=True)
        fl, ff = face("head", 27), face("body", 16, italic=True)
        width = CFG.get("closing_width", 1080)
        pad_x, pad_y = 50, 30
        inner = (width - 2 * pad_x) * S
        cols = [(inner - 330 * S, "l"), (80 * S, "r"), (100 * S, "r"), (150 * S, "r")]  # widths: what, runs, time, energy

        def cells(vals, font, col):
            x, out = 0.0, []
            for (cw, al), v in zip(cols, vals):
                out.append((v, font, x, x + cw, al, col))
                x += cw
            return ("cells", out)
        rows = [(c["head"], fh, 46, ink, "c", 0), ("~", None, 24, ink2, "c", 0),
                (cells(c["columns"], fc, ink2), None, 24, ink2, "l", 0), ("-", None, 8, ink2, "l", 0)]
        for k, r in enumerate(c["table"][:-1]):
            if k:
                rows.append((".", None, 6, ink2, "l", 0))
            rows.append((cells(r, fb, ink), None, 30, ink, "l", 0))
        rows += [("-", None, 10, ink2, "l", 0), (cells(c["table"][-1], fbb, ink), None, 31, ink, "l", 0),
                 ("=", None, 12, ink2, "l", 0), ("", fb, 10, ink, "l", 0)]
        rows += [(ln, fl, 37, ink, "c", 0) for ln in wrap(probe, c["headline"], fl, inner)]
        rows += [("", fb, 10, ink, "l", 0)]
        rows += [(ln, ff, 23, ink2, "l", 0) for ln in wrap(probe, c["note"], ff, inner)]
    else:  # fact
        fh, fb, fs = face("head", 26), face("body", 20), face("body", 14, italic=True)
        inner = (CFG["fact_width"] - 2 * 30) * S
        if "month" in c:
            rows = [(c["month"][0].upper(), face("head", 28), 36, ink, "c", 5), (c["month"][1], face("body", 19, italic=True), 28, ink2, "c", 0)]
        else:
            rows = [(c["head"], fh, 34, ink, "l", 0)]
        rows += [("-", None, 10, ink2, "l", 0)]
        rows += [(ln, fb, 28, ink, "l", 0) for ln in wrap(probe, c["body"], fb, inner)]
        rows += [(c["source"], fs, 24, ink2, "l", 0)]
        pad_x, pad_y, width = 30, 22, None
    rows = [(t, f, lh * S, col, al, tr * S) for t, f, lh, col, al, tr in rows]  # the design's pixels at scale
    pad_x, pad_y = pad_x * S, pad_y * S
    tw = max(tracked_width(probe, t, f, tr) for t, f, _, _, _, tr in rows if f is not None)
    w = int(math.ceil(tw + 2 * pad_x)) if width is None else round(width * S)
    h = int(2 * pad_y + sum(r[2] for r in rows) + 4 * S)
    seed = SEED + zlib.crc32(c["_id"].encode()) % 100000
    im = paper(w, h, seed, CFG["paper"])
    d = ImageDraw.Draw(im)
    rules(d, w, h)
    y = pad_y + 2 * S
    for t, f, lh, col, align, tr in rows:
        if f is None:
            if isinstance(t, tuple) and t[0] == "runs":  # words in two faces, one after another
                x = pad_x
                for txt, font in t[1]:
                    d.text((x, y), txt, font=font, fill=col, features=FEAT)
                    x += d.textlength(txt, font=font, features=FEAT)
            elif isinstance(t, tuple) and t[0] == "cells":  # a table row: each cell in its column
                for txt, font, x0, x1, al, col_ in t[1]:
                    xx = pad_x + (x1 - d.textlength(txt, font=font, features=FEAT) if al == "r" else x0)
                    d.text((xx, y), txt, font=font, fill=col_, features=FEAT)
            elif t == "~":
                ornament(d, w / 2, y + lh / 2, min(90 * S, w / 4), col)
            elif t == ".":  # a dashed line between a table's rows
                yy, dash = y + lh / 2, 6 * S
                for x in np.arange(pad_x, w - pad_x, 2 * dash):
                    d.line((x, yy, min(x + dash, w - pad_x), yy), fill=tuple(CFG["rule"]), width=max(1, round(S / 2)))
            elif t == "=":  # a double rule under a table's total
                for off in (-1.5 * S, 1.5 * S):
                    d.line((pad_x, y + lh / 2 + off, w - pad_x, y + lh / 2 + off), fill=tuple(CFG["rule"]),
                           width=max(1, round(S / 2)))
            else:  # a hairline under the head
                d.line((pad_x, y + lh / 2, w - pad_x, y + lh / 2), fill=tuple(CFG["rule"]), width=round(S))
        else:
            tw_ = tracked_width(d, t, f, tr)
            x = (w - tw_) / 2 if align == "c" else pad_x
            draw_tracked(d, x, y, t, f, col, tr) if tr else d.text((x, y), t, font=f, fill=col, features=FEAT)
        y += lh
    back = paper(w, h, seed + 1, CFG["back"])
    return im, back


def rot(rx, ry, rz):
    cx, sx, cy, sy, cz, sz = math.cos(rx), math.sin(rx), math.cos(ry), math.sin(ry), math.cos(rz), math.sin(rz)
    Rx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Rz = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    return Rz @ Ry @ Rx


def ease_out(p):
    return 1 - (1 - p) ** 3


class Card:
    def __init__(self, kind, content, a, hold_end, enter, pos, cid):
        self.kind, self.a, self.hold_end = kind, a, hold_end
        self.enter = enter
        self.exit = round(CFG["exit_s"] * FPS)
        self.sprite, self.back = layout(kind, dict(content, _id=cid))
        self.w, self.h = self.sprite.size
        if pos == "bottom":
            self.cx, self.cy = W / 2, H - CFG["bottom_margin"] * S - self.h / 2
        elif pos == "title":
            self.cx, self.cy = W / 2, 335 * S
        else:
            self.cx, self.cy = W / 2, H / 2
        self.pos = pos
        self.top = self.cy - self.h / 2
        self.spr = from_image(self.sprite)
        self.bk = from_image(self.back)
        self.src = np.float32([[0, 0], [self.w, 0], [self.w, self.h], [0, self.h]])
        self.cache = None

    @property
    def end(self):
        return self.hold_end + self.exit

    def visible(self, f):
        return self.a <= f < self.end

    def frames(self):
        """The frames on which the card moves (each its own overlay span)."""
        return list(range(self.a, self.a + self.enter)) + list(range(self.hold_end, self.end))

    def static(self, f):
        return self.a + self.enter <= f < self.hold_end

    def pose(self, f, sub=0.0):
        """(quad corners in the frame, lift 0..1, back facing) at frame f (+ sub of a frame)."""
        sc = 1.0
        dx = dy = 0.0
        rx = ry = rz = 0.0
        lift = 0.0
        if f < self.a + self.enter:  # landing from upwind, a little nearer the camera, onto its shadow
            p = (f - self.a + 1 + sub) / self.enter
            e = ease_out(min(max(p, 0), 1))
            sc, dx, dy, rz = 1 + 0.07 * (1 - e), -70 * S * (1 - e), -22 * S * (1 - e), math.radians(-5) * (1 - e)
            lift = 0.7 * (1 - e)
        elif f >= self.hold_end:  # blowing away
            p = min(max((f - self.hold_end + 0.5 + sub) / self.exit, 0), 1)
            lift = min(1.0, p * 3)
            dx = (W * 0.62 + self.w * 0.8) * p ** 2.1 + 30 * S * p
            dy = (-260 * p ** 1.6 + 16 * math.sin(p * math.pi * 2.2)) * S
            rz = math.radians(30) * p ** 1.3
            rx = math.radians(130) * p ** 1.4
            ry = math.radians(28) * math.sin(p * math.pi)
        corners = sc * np.array([[-self.w / 2, -self.h / 2, 0], [self.w / 2, -self.h / 2, 0],
                                 [self.w / 2, self.h / 2, 0], [-self.w / 2, self.h / 2, 0]], float)
        R = rot(rx, ry, rz)
        q = corners @ R.T
        fl = 1800.0 * S
        s = fl / (fl + q[:, 2])
        quad = np.stack([self.cx + dx + q[:, 0] * s, self.cy + dy + q[:, 1] * s], 1).astype(np.float32)
        facing_back = (R @ np.array([0, 0, -1.0]))[2] > 0
        return quad, lift, facing_back

    def shutter(self, f):
        """The sub-frame samples: one for a card at rest, else across half a frame, about 2 px apart at most."""
        if self.static(f):
            return [0.0]
        q0, q1 = self.pose(f, -0.25)[0], self.pose(f, 0.25)[0]
        n = int(min(32, max(1, math.ceil(np.abs(q1 - q0).max() / (2.0 * S)) + 1)))
        return list(np.linspace(-0.25, 0.25, n)) if n > 1 else [0.0]

    def _render(self, f):
        """(x0, y0, card, shadow): the card (premultiplied RGBA) and its shadow's alpha, in a box of the frame."""
        sh = CFG["shadow"]
        poses = [self.pose(f, s) for s in self.shutter(f)]
        lift_mid = poses[len(poses) // 2][1]
        sig = sh["blur"] * S * (1 + 2.5 * lift_mid)
        pts = []
        for quad, lift, _ in poses:
            off = np.float32([sh["dx"] + 46 * lift, sh["dy"] + 64 * lift]) * S
            pts += [quad, quad + off]
        pts = np.concatenate(pts)
        pad = 3 * sig + 2
        x0, y0 = int(max(0, math.floor(pts[:, 0].min() - pad))), int(max(0, math.floor(pts[:, 1].min() - pad)))
        x1, y1 = int(min(W, math.ceil(pts[:, 0].max() + pad))), int(min(H, math.ceil(pts[:, 1].max() + pad)))
        if x1 <= x0 or y1 <= y0:
            return None
        bw, bh = x1 - x0, y1 - y0
        card = np.zeros((bh, bw, 4), np.float32)
        shadow = np.zeros((bh, bw), np.float32)
        for quad, lift, back in poses:
            M = cv2.getPerspectiveTransform(self.src, quad - np.float32([x0, y0]))
            spr = self.bk if back else self.spr
            card += cv2.warpPerspective(spr, M, (bw, bh), flags=cv2.INTER_LINEAR, borderValue=0)
            Ms = M.copy()
            Ms[0] += Ms[2] * (sh["dx"] + 46 * lift) * S
            Ms[1] += Ms[2] * (sh["dy"] + 64 * lift) * S
            shadow += cv2.warpPerspective(spr[..., 3], Ms, (bw, bh), flags=cv2.INTER_LINEAR,
                                          borderValue=0) * (1 - 0.75 * lift)
        card /= len(poses)
        shadow = cv2.GaussianBlur(shadow / len(poses), (0, 0), sig) * sh["opacity"]
        return x0, y0, card, shadow

    def draw(self, canvas, f):
        """Composite the card (and its shadow) at frame f over canvas (H x W x 4 float, premultiplied)."""
        if self.static(f) and self.cache is not None:
            r = self.cache
        else:
            r = self._render(f)
            if self.static(f):
                self.cache = r
        if r is None:
            return canvas
        x0, y0, card, shadow = r
        roi = canvas[y0:y0 + card.shape[0], x0:x0 + card.shape[1]]
        roi *= (1 - shadow[..., None])
        roi[..., 3] += shadow
        roi *= (1 - card[..., 3:4])
        roi += card
        return canvas


def to_image(canvas):
    """Premultiplied float canvas -> PIL RGBA."""
    a = canvas[..., 3:4]
    rgb = np.where(a > 1e-4, canvas[..., :3] / np.maximum(a, 1e-4), 0)
    return Image.fromarray(np.clip(np.dstack([rgb, a]) * 255 + 0.5, 0, 255).astype(np.uint8), "RGBA")


def from_image(im):
    arr = np.asarray(im.convert("RGBA")).astype(np.float32) / 255
    arr[..., :3] *= arr[..., 3:4]
    return arr
