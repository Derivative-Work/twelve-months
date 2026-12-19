"""Rough cut (production log 45): config/rough_cut.json's events, laid on the Suno take as it is.

Three passes, all CPU (ffmpeg and Pillow):
  1. the picture: each event's frames from its pick (config/picks.json "clips"), its verse clip (song-locked, so the
     lip sync holds), a still or black, scaled and cropped to 1280x720 at 25 fps, piped raw into one encoder ->
     renders/rough/<v>/picture.mp4 (segments joined by stream copy decoded wrong frames at the joins);
  2. a layer drawn in code over it: each event's label, the placeholder cards and slates, and the marks (AUDIO, CODE,
     CHECK, GAP), each mark held at least note_min_s -> renders/rough/<v>/overlay/*.png, then overlay.mov;
  3. both with the take (delayed by song_at, padded with silence past its end) and a running timecode ->
     review/m5/rough_cut_<v>.mp4 and a _send copy under the 30 MiB upload limit; the marks listed in review/m5/rough_cut_<v>_marks.md.
Rough cut 2 on (production log 47): the cut list in config/rough_cut_<v>.json (v1's stays config/rough_cut.json),
and code layers on the picture, frame by frame (scripts/cut_fx.py: the old house's windows going dark or flickering,
the guestbook's signatures, slow push-ins, falling snow heavier as the year goes on; decisions 22). The picture's
frames go to the encoder as raw RGB.
Rough cut 3 on (production log 53): the human's audio cut from the first frame ("song_at" 0, "clock" "cut"); the
events on the cut's clock, each lip-synced verse clip read by its event's take time ("take"), so the mouths stay on
the take's voices; an event's "title" drawn over its footage.
Rough cut 5 on (production log 55): the fact cards (config/fact_cards.json, named by the cut's "fact_cards"), one per
incident where it first comes up, each held its reading time (human interventions 42; decisions 25).
Rough cut 7 on (production log 57): the cards (the title, the month and fact cards, the slates' cards, the end cards)
drawn as carol cards that land and blow away (scripts/carol_cards.py, config/cards.json, named by the cut's "cards").
Every cut: the words on the surfaces read the clip frame ffmpeg shows (clip_frame), and a pan's crop is one even
position in both (pan_x, pan_filter) (human interventions 44: the lettering jumped).
Rough cut 8 on (production log 58): the cut's "wind", a bed on the cut's clock (scripts/wind.py), mixed under the master.
Release candidate 7 on (production log 79): the cut's "bells" too (scripts/bells.py), a bed on the same clock.
The release (production log 66): "release" reads config/release.json (scripts/build_release.py: the cut without its
review slates, placeholders and marks). The picture is made at 1280x720 as in the rough cuts, kept lossless (RGB),
then scaled to the cut's "out_size" (1920x1080, Lanczos); the cards and TM65's words are drawn at that size, not
scaled; no labels, marks or timecode; BT.709, tagged -> renders/final/<name>.mp4 and a _send copy.
The 1440p release (production log 69): the cut's "picture_size" (2560x1440) for pass 1, from the sources upscaled x2
("upscaled": scripts/upscale_sources.py), every code layer scaled to it (scripts/cut_fx.py set_size); the layout (the
cards, their places, the effects' positions in the config) stays in 1280x720 units; its work in
renders/rough/<v>_<height>p/.
Usage: .venv/bin/python -I scripts/rough_cut.py [v1|v2|v3|v4|v5|v6|v7|v8|v9|v10|release]
"""
import glob
import hashlib
import json
import math
import subprocess
import sys
import textwrap
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
import cut_fx  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
V = sys.argv[1] if len(sys.argv) > 1 else "v1"
RELEASE = V == "release"
CFG_NAME = ("config/release.json" if RELEASE else "config/rough_cut.json" if V == "v1" else
            f"config/rough_cut_{V}.json")
CFG = json.load(open(ROOT / CFG_NAME))
LOG = {"v1": 45, "v2": 50, "v3": 53, "v4": 54, "v5": 55, "v6": 56, "v7": 57, "v8": 58, "v9": 59, "v10": 65, "release": 66}  # the production log entry that made each cut
PICKS = json.load(open(ROOT / "config/picks.json"))["clips"]
VERSE = {c["id"]: c for c in json.load(open(ROOT / "config/verse_clips.json"))["clips"]}
FPS, (W, H) = CFG["fps"], CFG["size"]
AT = CFG["song_at"]
PW, PH = CFG.get("picture_size", [W, H])  # pass 1's picture; the layout stays in W x H units, scaled by S onto it
S = PW / W
UP = ROOT / CFG["upscaled"] if CFG.get("upscaled") else None  # the sources upscaled (scripts/upscale_sources.py)
if S != 1:
    cut_fx.set_size(PW, PH)
WORK = ROOT / "renders/rough" / (V if S == 1 else f"{V}_{PH}p")
OUT = ROOT / ("renders/final" if RELEASE else "review/m5")
OW, OH = CFG.get("out_size", [W, H])  # the output's size: the picture is scaled to it, the words drawn at it
FONT = "/usr/share/fonts/truetype/dejavu/"
FACTS = json.load(open(ROOT / CFG["fact_cards"])) if CFG.get("fact_cards") else None
CARDS = bool(CFG.get("cards"))  # the carol cards (rough cut 7 on)
if CARDS:
    import carol_cards as cc  # noqa: E402
    cc.set_scale(OH / H)
KIND = {"A": ("AUDIO", (232, 84, 72)), "C": ("CODE", (240, 178, 40)), "R": ("CHECK", (76, 170, 232)),
        "G": ("GAP", (204, 96, 204))}


def font(name, size):
    return ImageFont.truetype(FONT + name, size)


def frame(t):
    return round((t + AT) * FPS)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"failed: {' '.join(map(str, cmd))}\n{r.stderr[-2000:]}")


def clip_frame(inp, k, speed=1.0):
    """The clip frame the cut shows at its frame k: ffmpeg's accurate seek starts on the first frame at or after the
    in-point (an in-point on a half frame, 1.7 s = 42.5, starts on 43; round() went to 42 and every other frame lagged
    one behind: human interventions 44), then steps by speed."""
    return math.ceil(inp * FPS - 1e-6) + int(k * speed + 0.5)


def pan_x(x0, x1, k, n):
    """A pan's crop at frame k of n: an even pixel, computed the same here and in ffmpeg (pan_filter). Flooring
    420 * k / 105 in floating point gave one even pixel less on some frames than ffmpeg's crop, a 2 px jump (TM02)."""
    return 2 * int((x0 + (x1 - x0) * min(k / n, 1)) / 2 + 1e-4)


def pan_filter(x0, x1, n):
    return (f"crop=ih*16/9:ih:x=2*trunc(({x0}+({x1}-{x0})*min(n/{n}\\,1))/2+0.0001):y=0,"
            f"scale={PW}:{PH},setsar=1")


def tc(t):
    s = max(t, 0)
    return f"{int(s // 60)}:{s % 60:05.2f}"


# ---------- sources ----------
def pick_file(key):
    name = PICKS[key]
    found = glob.glob(str(ROOT / f"assets/gen/clips/**/{name}.mp4"), recursive=True)
    if not found:
        sys.exit(f"no clip for pick {key} ({name})")
    return Path(found[0]), name


def up(f):
    """A source under assets/gen/, or its copy upscaled x2 when the cut is made from those (scripts/upscale_sources.py:
    assets/gen/upscaled/<its path>.mp4, or .png for a still)."""
    f = Path(f)
    gen = ROOT / "assets/gen"
    if UP is None or not f.resolve().is_relative_to(gen):
        return f
    g = UP / f.resolve().relative_to(gen).with_suffix(".png" if f.suffix == ".png" else ".mp4")
    if not g.exists():
        sys.exit(f"no upscaled copy of {f} ({g})")
    return g


def verse_file(vid):
    c = json.load(open(ROOT / f"config/lipsync_verse/{vid}.json"))
    stem = "comp_s1225_puffs" if vid.endswith("_open") else "comp_s1225"
    return ROOT / f"assets/gen/lipsync/faces/{c['out']}/{stem}.mp4"


def clean_loop(key, src):
    """A source's clean frame ranges, joined and played forward then back, as a seamless loop."""
    f, name = pick_file(src["pick"])
    f = up(f)
    out = WORK / f"src/{key}_clean.mp4"
    if not out.exists():
        out.parent.mkdir(parents=True, exist_ok=True)
        parts = [f"[0:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[p{i}]"
                 for i, (a, b) in enumerate(src["clean"])]
        n = len(src["clean"])
        graph = ";".join(parts) + ";" + "".join(f"[p{i}]" for i in range(n)) + \
            f"concat=n={n}:v=1:a=0,split[f][r0];[r0]reverse[r];[f][r]concat=n=2:v=1:a=0[v]"
        run(["ffmpeg", "-v", "error", "-y", "-i", f, "-filter_complex", graph, "-map", "[v]", "-c:v", "libx264",
             "-crf", "14", "-preset", "veryfast", "-pix_fmt", "yuv420p", out])
    return out, name + " (clean frames " + ", ".join(f"{a}-{b - 1}" for a, b in src["clean"]) + ", looped)"


def resolve(ev):
    """-> (kind, file, in-point s, opts, label)"""
    s = ev["src"]
    if s == "slate":
        return "black", None, 0, {}, "slate (code)"
    if s.startswith("verse:"):
        vid = s[6:]
        inp = ev.get("take", ev["t"]) - VERSE[vid]["start"]
        return ("freeze" if ev.get("freeze") else "clip"), verse_file(vid), inp, {}, \
            f"{vid} (lip-synced, take {VERSE[vid]['start']:.2f}-{VERSE[vid]['end']:.2f} s) · in {inp:.2f} s"
    src = CFG["sources"][s]
    if "still" in src:
        return "still", ROOT / src["still"], 0, {}, Path(src["still"]).stem + " (still)"
    if "clean" in src:
        f, label = clean_loop(s, src)
        return "clip", f, 0, {"loop": True}, label
    f, name = pick_file(src["pick"])
    inp = ev.get("in", src.get("in", 0))
    opts = {k: src[k] for k in ("loop", "speed", "pan") if k in src}
    extra = f" · x{src['speed']:g}" if "speed" in src else ""
    return "clip", f, inp, opts, f"{name} · in {inp:.2f} s{extra}"


# ---------- pass 1: the picture ----------
def raw(cmd, n, sink, fx=()):
    """Run an ffmpeg that writes raw RGB frames to stdout; copy exactly n frames into sink, through the code layers."""
    size = PW * PH * 3
    p = subprocess.Popen([str(c) for c in cmd], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    got = 0
    while got < n:
        buf = p.stdout.read(size)
        if len(buf) < size:
            break
        if fx:
            fr = np.frombuffer(buf, np.uint8).reshape(PH, PW, 3)
            for fn in fx:
                fr = fn(fr, got)
            buf = np.ascontiguousarray(fr).tobytes()
        sink.write(buf)
        got += 1
    p.stdout.close()
    err = p.stderr.read().decode(errors="replace")
    p.wait()
    if got < n:
        sys.exit(f"{got}/{n} frames from {' '.join(map(str, cmd))}\n{err[-2000:]}")


WINDOWS = {}


def windows(name):
    if name not in WINDOWS:
        w = CFG["windows"][name]
        WINDOWS[name] = cut_fx.Windows(ROOT / w["lit"], ROOT / w["dark"], WORK / f"src/windows_{name}.npz",
                                       roi=w.get("roi"))
    return WINDOWS[name]


def snow_density(ev, src):
    """The snow layer's flakes a frame: the event's own, else by the take's time, on outdoor shots only."""
    if "snow" in ev:
        return ev["snow"]
    lay = CFG.get("snow_layer")
    if not lay or ev["src"] == "slate" or ev["src"].startswith("verse:") or src.get("indoor"):
        return 0
    return max((d for t, d in lay["steps"] if t <= ev["t"]), default=0)


LETTERS = json.load(open(ROOT / "config/lettering.json"))["letters"]


def lettering(ev, n, inp, src):
    """The words drawn on the event's surfaces (config/lettering.json), each corner-pinned to its tracked quad in the
    clip frame the cut shows at frame k (25 fps both; "speed"; a loop wraps); a plate the cut pans across ("pan")
    takes the pan's crop as ffmpeg makes it (x rounded down to an even pixel) and its scale."""
    out = []
    for name, spec in LETTERS.items():
        if spec["source"] != ev["src"]:
            continue
        tr = json.load(open(ROOT / f"timing/surfaces/{spec['surface']}.json"))["frames"]
        lo, hi = min(map(int, tr)), max(map(int, tr))
        let = cut_fx.Lettering(spec)
        speed = src.get("speed", 1)
        pan = src.get("pan") if spec.get("pan") else None

        show = spec.get("show")  # [clip frame, frames]: the words fade in from that frame (the banner coming down)
        if "clean" in src:  # clean_loop(): the clean ranges forward, then all of it backward
            seq = [f for a, b in src["clean"] for f in range(a, b)]
            seq += seq[::-1]
        else:
            seq = None
        cap = cv2.VideoCapture(str(pick_file(src["pick"])[0]))
        nclip = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        cap.release()
        wrap = nclip if src.get("loop") else 0

        def fx(fr, k, tr=tr, lo=lo, hi=hi, let=let, speed=speed, pan=pan, show=show, seq=seq, wrap=wrap):
            if seq:
                raw_cf = seq[k % len(seq)]
            else:
                raw_cf = clip_frame(inp, k, speed)
                raw_cf = raw_cf % wrap if wrap else raw_cf
            cf = min(max(raw_cf, lo), hi)
            gain = float(np.clip((raw_cf - show[0] + 1) / show[1], 0, 1)) if show else 1.0
            q = np.float32(tr[str(cf)]) * np.float32(S)  # the clip's 720p pixels, on the picture
            if pan:
                ih = 672 * S  # the street plate's height (1920x672), at the picture's scale
                cw = int(ih * 16 / 9)
                q = (q - [pan_x(pan[0] * S, pan[1] * S, k, n), 0]) * [PW / cw, PH / ih]
            return let.apply(fr, q, gain)
        out.append(fx)
    return out


def effects(i, ev, n, inp=0.0):
    """The event's code layers, in order: windows, signatures, lettering, push-in, snow. Each is fn(frame, k) ->
    frame."""
    src = CFG["sources"].get(ev["src"], {})
    out, seed = [], cut_fx.SEED + 7919 * i
    w = {**src.get("windows", {}), **ev.get("windows", {})}
    if w:
        win = windows(w["set"])
        base = {k: 1.0 for k in w.get("dark", [])}
        flick = {k: cut_fx.flicker(n, seed + k) for k in w.get("flicker", [])}
        fade = {}
        rng = np.random.default_rng(seed)
        for k in w.get("fade", []):  # goes out during the shot, flickering first
            at = int(rng.uniform(0.25, 0.75) * n)
            seq = np.zeros(n, np.float32)
            seq[at:] = 1.0
            a0 = max(0, at - 8)
            seq[a0:at] = cut_fx.flicker(8, seed + 100 + k)[8 - (at - a0):]
            fade[k] = seq

        def win_fx(fr, k, win=win, base=base, flick=flick, fade=fade):
            am = dict(base)
            am.update({j: float(s[k]) for j, s in flick.items()})
            am.update({j: float(s[k]) for j, s in fade.items()})
            return win.apply(fr, am)
        out.append(win_fx)
    if "sign" in src:
        box = {}

        def sign_fx(fr, k, quad=src["sign"], box=box):
            if "s" not in box:
                box["s"] = cut_fx.Signatures(fr, quad, seed=cut_fx.SEED)
            return box["s"].apply(fr)
        out.append(sign_fx)
    out += lettering(ev, n, inp, src)
    if "lift" in ev:  # a pool of light: gain g at (cx, cy), falling off over r px (production log 65: TM75's tag)
        g, cx, cy, r = ev["lift"]
        cx, cy, r = cx * S, cy * S, r * S
        yy, xx = np.mgrid[0:PH, 0:PW].astype(np.float32)
        m = np.exp(-(((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * r * r)))[..., None]
        gain = 1 + (g - 1) * m
        out.append(lambda fr, k, gain=gain: np.clip(fr.astype(np.float32) * gain, 0, 255).astype(np.uint8))
    if "push" in ev:
        z0, z1 = ev["push"][:2]
        c = [v * S for v in (ev["push"][2:] or [W / 2, H / 2])]
        out.append(lambda fr, k: cut_fx.push(fr, z0 + (z1 - z0) * k / max(n - 1, 1), *c))
    d = snow_density(ev, src)
    if d:
        sn = cut_fx.Snow(d, seed)
        out.append(lambda fr, k: sn.apply(fr, k / FPS))
    return out


def fx_label(ev):
    src = CFG["sources"].get(ev["src"], {})
    parts = []
    w = {**src.get("windows", {}), **ev.get("windows", {})}
    for key, word in (("dark", "dark"), ("fade", "going out"), ("flicker", "flickering")):
        if w.get(key):
            parts.append(f"windows {','.join(map(str, w[key]))} {word}")
    if "sign" in src:
        parts.append("signatures")
    lets = [n for n, sp in LETTERS.items() if sp["source"] == ev["src"]]
    if lets:
        parts.append("lettering " + ", ".join(lets))
    if "lift" in ev:
        parts.append(f"light x{ev['lift'][0]:g}")
    if "push" in ev:
        parts.append(f"push-in {ev['push'][0]:g}-{ev['push'][1]:g}")
    d = snow_density(ev, src)
    if d:
        parts.append(f"snow {d}")
    return (" · code: " + "; ".join(parts)) if parts else ""


def segment(i, ev, n, sink):
    """One event's n frames, raw, into the picture's encoder (one encode, so no joins to mend)."""
    kind, f, inp, opts, _ = resolve(ev)
    if f is not None:
        f = up(f)  # a clean loop is in WORK, made from the upscaled pick already
    fx = effects(i, ev, n, inp)
    enc = ["-frames:v", str(n), "-an", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"]
    fit = f"scale={PW}:{PH}:force_original_aspect_ratio=increase,crop={PW}:{PH},setsar=1"
    if kind == "black":
        raw(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=black:s={PW}x{PH}:r={FPS}"] + enc, n, sink)
    elif kind == "still":
        raw(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", f, "-vf", f"{fit},fps={FPS}"] + enc, n, sink, fx)
    elif kind == "freeze":
        png = WORK / f"src/freeze_{i:04d}.png"
        png.parent.mkdir(parents=True, exist_ok=True)
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{inp:.3f}", "-i", f, "-frames:v", "1", png])
        raw(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", png, "-vf", f"{fit},fps={FPS}"] + enc, n, sink, fx)
    else:
        vf = []
        if "speed" in opts:
            vf.append(f"setpts=(PTS-STARTPTS)/{opts['speed']}")
        if "pan" in opts:  # a 16:9 window moving across a wide plate, by frame number (pan_x)
            assert "speed" not in opts and not inp, "a pan counts the clip's frames from its first"
            vf.append(pan_filter(*([v * S for v in opts["pan"]] if S != 1 else opts["pan"]), n))
        else:
            vf.append(fit)
        vf += [f"fps={FPS}", "tpad=stop_mode=clone:stop_duration=60"]
        pre = ["-ss", f"{inp:.3f}"] + (["-stream_loop", "-1"] if opts.get("loop") else [])
        raw(["ffmpeg", "-v", "error", "-y"] + pre + ["-i", f, "-vf", ",".join(vf)] + enc, n, sink, fx)


# ---------- pass 2: the layer drawn in code ----------
F_LABEL, F_SMALL = font("DejaVuSans-Bold.ttf", 19), font("DejaVuSansMono.ttf", 14)
F_NOTE, F_TAG = font("DejaVuSans.ttf", 17), font("DejaVuSans-Bold.ttf", 14)


def box(d, xy, fill):
    d.rounded_rectangle(xy, radius=6, fill=fill)


def centered(d, y, text, f, fill):
    w = d.textlength(text, font=f)
    d.text(((W - w) / 2, y), text, font=f, fill=fill)


def draw_slate(d, sl, carol=False):
    style, lines = sl["style"], sl["lines"]
    if style == "legend":
        y = 90
        d.text((120, y), lines[0], font=font("DejaVuSerif-Bold.ttf", 32), fill=(245, 238, 220))
        y += 62
        names = {n: c for n, c in KIND.values()}
        for ln in lines[1:]:
            head = ln.split("  ")[0]
            if not ln:
                y += 14
            elif head in names:
                box(d, (120, y, 196, y + 24), names[head] + (255,))
                d.text((120 + (76 - d.textlength(head, font=F_TAG)) / 2, y + 4), head, font=F_TAG, fill=(0, 0, 0))
                d.text((212, y), ln[len(head):].strip(), font=font("DejaVuSans.ttf", 20), fill="white")
                y += 36
            else:
                for part in textwrap.wrap(ln, 96):
                    d.text((120, y), part, font=font("DejaVuSans.ttf", 20), fill="white")
                    y += 28
    elif style == "title":
        centered(d, 270, lines[0], font("DejaVuSerif-Bold.ttf", 64), (245, 238, 220))
        centered(d, 360, lines[1], font("DejaVuSerif.ttf", 44), (245, 238, 220))
    elif style == "card" and not carol:  # one line at 330, as before; more lines centred round it (rough cut 6's end cards)
        for k, ln in enumerate(lines):
            centered(d, 330 + (k - (len(lines) - 1) / 2) * 54, ln, font("DejaVuSerif.ttf", 36), (245, 238, 220))
    elif style in ("closing", "power") and not carol:
        centered(d, 330, sl["head"], font("DejaVuSerif.ttf", 36), (245, 238, 220))
    elif style == "series" and not carol:
        centered(d, 330, sl["title"], font("DejaVuSerif.ttf", 36), (245, 238, 220))
    elif style == "gap":
        d.rectangle((150, 200, W - 150, 460), outline=KIND["G"][1] + (255,), width=3)
        y = 270
        for i, ln in enumerate(lines):
            centered(d, y, ln, font("DejaVuSans-Bold.ttf" if i == 0 else "DejaVuSans.ttf", 26 if i == 0 else 22),
                     "white")
            y += 44


CARD_Y = H - 48 - 92  # the month's card at the bottom, off the singers' faces (human interventions 40); it was at 78


def draw_card(d, card):
    f1, f2 = font("DejaVuSerif-Bold.ttf", 30), font("DejaVuSerif.ttf", 21)
    w = max(d.textlength(card[0], font=f1), d.textlength(card[1], font=f2)) + 60
    x0, y0 = (W - w) / 2, CARD_Y
    box(d, (x0, y0, x0 + w, y0 + 92), (245, 238, 220, 225))
    centered(d, y0 + 12, card[0], f1, (40, 30, 30))
    centered(d, y0 + 54, card[1], f2, (60, 45, 40))


FACT_W, FACT_PAD, FACT_BOTTOM = 900, 20, H - 40


def wrap(d, text, f, width):
    """Lines of text no wider than width at font f, broken at spaces."""
    out, cur = [], ""
    for word in text.split():
        t = f"{cur} {word}".strip()
        if cur and d.textlength(t, font=f) > width:
            out.append(cur)
            cur = word
        else:
            cur = t
    return out + [cur] if cur else out


def draw_fact(d, fc):
    """A fact card at the foot of the frame (rough: its design is M5's): the date (or, for a verse's own card, the month
    and its count), the fact, and its source in small type. Returns its top, for the marks to stack above."""
    fh, fs_, fb, fsrc = (font("DejaVuSerif-Bold.ttf", 30 if "month" in fc else 24), font("DejaVuSerif.ttf", 21),
                         font("DejaVuSerif.ttf", 21), font("DejaVuSans.ttf", 14))
    inner = FACT_W - 2 * FACT_PAD
    body = wrap(d, fc["body"], fb, inner)
    rows = ([(fc["month"][0], fh, 40), (fc["month"][1], fs_, 34)] if "month" in fc else [(fc["head"], fh, 34)])
    rows += [(ln, fb, 28) for ln in body] + [(fc["source"], fsrc, 24)]
    h = 2 * FACT_PAD - 4 + sum(r[2] for r in rows) + 6
    w = max(d.textlength(t, font=f) for t, f, _ in rows) + 2 * FACT_PAD
    x0, y0 = (W - w) / 2, FACT_BOTTOM - h
    box(d, (x0, y0, x0 + w, FACT_BOTTOM), (245, 238, 220, 232))
    y = y0 + FACT_PAD - 2
    for k, (t, f, lh) in enumerate(rows):
        if k == len(rows) - 1:
            y += 6
        col = (40, 30, 30) if f is fh else (110, 96, 84) if f is fsrc else (60, 45, 40)
        if "month" in fc and k < 2:
            centered(d, y, t, f, col)
        else:
            d.text((x0 + FACT_PAD, y), t, font=f, fill=col)
        y += lh
    return y0


def fact_windows(evs, starts, card_len):
    """Each fact card's frames [a, b): from its anchor event (+ offset), its reading time, giving way gap_s before the
    next month card, slate, freeze or fact card."""
    if not FACTS:
        return []
    out = []
    for fc in FACTS["cards"]:
        i = next(i for i, e in enumerate(evs) if e["tm"] == fc["tm"] and e.get("src") == fc["src"])
        a = starts[i] + round(fc.get("offset", 0) * FPS)
        words = len(fc["body"].split()) + len(" ".join(fc.get("month") or [fc["head"]]).split())
        need = round((FACTS["lead_s"] + words * 60 / FACTS["wpm"]) * FPS)
        out.append(dict(fc, a=a, need=need, i=i, words=words))
    out.sort(key=lambda x: x["a"])
    blocks = sorted({starts[i] for i, e in enumerate(evs) if "card" in e or e["src"] == "slate" or "tm65" in e}
                    | {x["a"] for x in out})
    gap = round(FACTS["gap_s"] * FPS)
    for x in out:
        nxt = min((b for b in blocks if b > x["a"]), default=starts[-1])
        x["b"] = min(x["a"] + round(x.get("hold", 0) * FPS) if x.get("hold") else x["a"] + x["need"], nxt - gap)
        prev_card = [starts[i] for i, e in enumerate(evs) if "card" in e and starts[i] <= x["a"]]
        if prev_card and x["a"] < prev_card[-1] + card_len:
            sys.exit(f"fact card {x['id']} starts under a month card")
        print(f"fact card {x['id']:5s} {tc((x['a'] - starts[0]) / FPS)}-{tc((x['b'] - starts[0]) / FPS)} "
              f"{(x['b'] - x['a']) / FPS:4.1f} s for {x['words']} words (reading time {x['need'] / FPS:.1f} s)"
              + ("  SHORT" if x["b"] - x["a"] < x["need"] else ""))
    return out


def draw_title(d, lines):
    """The title over footage (rough: its design is M5's): two lines, centred, on a soft dark band."""
    f1, f2 = font("DejaVuSerif-Bold.ttf", 64), font("DejaVuSerif.ttf", 44)
    w = max(d.textlength(lines[0], font=f1), d.textlength(lines[1], font=f2)) + 80
    box(d, ((W - w) / 2, 250, (W + w) / 2, 420), (0, 0, 0, 110))
    centered(d, 270, lines[0], f1, (245, 238, 220))
    centered(d, 352, lines[1], f2, (245, 238, 220))


def draw_tm65(d, ex, phase, k_=1.0):
    """TM65's caption, its ghost text and the stacked updates; k_ the output's pixels per design pixel."""
    f = font("DejaVuSerif.ttf", round(32 * k_))
    cap = ex["caption"]
    w = d.textlength(cap, font=f)
    x = (W * k_ - w - d.textlength(ex["ghost"], font=f)) / 2
    y = 455 * k_
    rr = round(6 * k_)
    d.rounded_rectangle((x - 16 * k_, y - 8 * k_, x + w + d.textlength(ex["ghost"], font=f) + 16 * k_, y + 46 * k_),
                        radius=rr, fill=(0, 0, 0, 150))
    d.text((x, y), cap, font=f, fill="white")
    if phase == 0:
        d.text((x + w, y), ex["ghost"], font=f, fill=(150, 150, 150, 200))
    for k in range(max(0, phase)):
        ty = (150 + k * 46) * k_
        s = f"{ex['stamps'][k]}   {ex['line']}"
        fs = font("DejaVuSans.ttf", round(22 * k_))
        d.rounded_rectangle((360 * k_, ty, 360 * k_ + d.textlength(s, font=fs) + 28 * k_, ty + 38 * k_), radius=rr,
                            fill=(250, 250, 248, 235))
        d.text((374 * k_, ty + 6 * k_), s, font=fs, fill=(30, 30, 30))


def draw_notes(d, notes, bottom=H - 14, most=9):
    """The marks, the last "most" lines, stacked up from "bottom" (above the month's card while it shows)."""
    lines = []
    for n in notes:
        k, text = n["kind"], n["text"]
        wrapped = textwrap.wrap(f"{n['tm']} · {text}", 118)
        lines.append((k, wrapped[0]))
        lines += [(None, w) for w in wrapped[1:]]
    lines = lines[-most:]
    y = bottom - 25 * len(lines)
    for k, ln in lines:
        tx = 96
        tw = d.textlength(ln, font=F_NOTE)
        box(d, (tx - 6, y - 1, tx + tw + 8, y + 23), (0, 0, 0, 170))
        if k:
            name, col = KIND[k]
            box(d, (12, y, 88, y + 22), col + (255,))
            centered_x = 12 + (76 - d.textlength(name, font=F_TAG)) / 2
            d.text((centered_x, y + 3), name, font=F_TAG, fill=(0, 0, 0))
        d.text((tx, y + 1), ln, font=F_NOTE, fill="white")
        y += 25


def carol_cards(evs, starts, facts, card_len):
    """Every card as a carol card (rough cut 7 on): the title (there from the first frame, gone with its shot), each
    month's card (2.4 s from its verse, then blown away), the fact cards (their windows, then blown away), the
    slates' cards (there on the cut to black, or landing after another card; gone with the slate, a short slate's
    blown away over the next shot)."""
    enter, ex = round(cc.CFG["enter_s"] * FPS), round(cc.CFG["exit_s"] * FPS)
    out = []
    for i, ev in enumerate(evs):
        a, b = starts[i], starts[i + 1]
        if "title" in ev:
            out.append(cc.Card("title", {"lines": ev["title"]}, a, b - ex, 0, "title", f"title{i}"))
        if "card" in ev:
            out.append(cc.Card("month", {"month": ev["card"][0], "count": ev["card"][1]}, a, a + card_len, enter,
                               "bottom", f"month{i}"))
        if ev["src"] == "slate" and ev["slate"]["style"] in ("card", "closing", "power", "series"):
            sl = ev["slate"]
            hold = b - ex if b - a >= 2 * FPS else b  # a short slate (TM29, 1.27 s) keeps its card to the cut
            after = i > 0 and evs[i - 1]["src"] == "slate" and evs[i - 1]["slate"]["style"] in ("card", "closing",
                                                                                                "power", "series")
            if sl["style"] == "closing":  # the credit, disclosure and fairness cards (production log 65)
                kind, content = "closing", {"head": sl["head"], "paras": sl["paras"], "foot": sl.get("foot")}
            elif sl["style"] == "power":  # TM84a, what it took (production log 67)
                kind, content = "power", {k: sl[k] for k in ("head", "columns", "table", "headline", "note")}
            elif sl["style"] == "series":  # TM85d, the series card (production log 77)
                kind, content = "series", {"title": sl["title"], "socials": sl["socials"]}
            else:
                kind, content = "slate", {"lines": sl["lines"], "source": sl.get("source")}
            out.append(cc.Card(kind, content, a, hold, enter if after else 0, "center",
                               f"slate{i}"))  # on a cut it is simply there; after another card it lands
    for x in facts:
        out.append(cc.Card("fact", x, x["a"], x["b"], enter, "bottom", x["id"]))
    return out


def layer(ev, label, card, notes, tm65_phase, fact=None, cards=(), f=0):
    if RELEASE:  # the cards and TM65's words only, drawn at the output's size
        canvas = np.zeros((OH, OW, 4), np.float32)
        for c in cards:
            c.draw(canvas, f)
        im = cc.to_image(canvas)
        if "tm65" in ev:
            draw_tm65(ImageDraw.Draw(im), ev["tm65"], tm65_phase, OH / H)
        return im
    if cards:
        canvas = np.zeros((H, W, 4), np.float32)
        for c in cards:
            c.draw(canvas, f)
        im = cc.to_image(canvas)
    else:
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if ev["src"] == "slate":
        draw_slate(d, ev["slate"], CARDS)
    if "title" in ev and not CARDS:
        draw_title(d, ev["title"])
    if card:
        draw_card(d, card)
    if "tm65" in ev:
        draw_tm65(d, ev["tm65"], tm65_phase)
    head = f"{ev['tm']} · {ev.get('what', '')}".rstrip(" ·")
    w = max(d.textlength(head, font=F_LABEL), d.textlength(label, font=F_SMALL))
    box(d, (8, 8, 8 + w + 20, 60), (0, 0, 0, 160))
    d.text((18, 12), head, font=F_LABEL, fill="white")
    d.text((18, 38), label, font=F_SMALL, fill=(200, 200, 200))
    if fact:
        top = draw_fact(d, fact)
    low = [c.top for c in cards if c.pos == "bottom"]
    if low:
        draw_notes(d, notes, min(low) - 10, 5)
    else:
        draw_notes(d, notes, *((top - 10, 5) if fact else (CARD_Y - 10, 5) if card else (H - 14, 9)))
    return im


def release(pic, total):
    """Pass 3 for the release: the picture scaled to the output's size (Lanczos), the layer over it in RGB, then
    BT.709 limited-range 4:2:0, tagged; AAC 384 kb/s. A _send copy at 1280x720 under the 30 MiB upload limit."""
    TAGS = ["-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"]
    graph = (f"[0:v]scale={OW}:{OH}:flags=lanczos+accurate_rnd+full_chroma_int,format=gbrp[p];[1:v]format=gbrap[o];"
             f"[p][o]overlay=0:0:eof_action=pass:format=gbrp,"
             f"scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p,"
             f"setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv[v]")  # the frames' own tags win
    # over the encoder's options (release candidate 1 came out with its primaries and transfer unknown)
    (WORK / "final.fc").write_text(graph)
    out = OUT / f"{CFG['name']}.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-i", pic, "-i", WORK / "overlay.mov", "-i", WORK / "audio.wav",
         "-filter_complex_script", WORK / "final.fc", "-map", "[v]", "-map", "2:a", "-t", f"{total:.3f}",
         "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-profile:v", "high"] + TAGS +
        ["-c:a", "aac", "-b:a", "384k", "-ar", "48000", "-movflags", "+faststart", out])
    send = OUT / f"{CFG['name']}_send.mp4"
    for crf in range(27, 40):
        run(["ffmpeg", "-v", "error", "-y", "-i", out, "-vf",
             "scale=1280:720:flags=lanczos:in_color_matrix=bt709:out_color_matrix=bt709", "-c:v", "libx264",
             "-preset", "slow", "-crf", str(crf)] + TAGS + ["-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart",
                                                            send])
        if send.stat().st_size < 30 * 2 ** 20 - 2 ** 18:
            break


def main():
    WORK.mkdir(parents=True, exist_ok=True)
    (WORK / "overlay").mkdir(exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    evs = CFG["events"]
    starts = [frame(e["t"]) for e in evs] + [frame(CFG["end"])]
    f0, f_end = starts[0], starts[-1]

    # pass 1: every event's frames, raw, into one encoder
    pic = WORK / ("picture.mkv" if RELEASE else "picture.mp4")
    codec = (["-c:v", "libx264rgb", "-preset", "ultrafast", "-crf", "0"] if RELEASE else  # lossless RGB
             ["-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-pix_fmt", "yuv420p"])
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{PW}x{PH}",
                            "-r", str(FPS), "-i", "-"] + codec + [str(pic)], stdin=subprocess.PIPE)
    for i, ev in enumerate(evs):
        segment(i, ev, starts[i + 1] - starts[i], enc.stdin)
        print(f"\r{i + 1}/{len(evs)} events", end="", flush=True)
    print()
    enc.stdin.close()
    if enc.wait():
        sys.exit("the picture's encoder failed")

    # pass 2: every mark becomes a note held at least note_min_s
    notes = []
    for i, ev in enumerate(evs):
        for m in ev.get("marks", []):
            k, text = m.split(": ", 1)
            a = starts[i]
            notes.append({"kind": k, "text": text, "tm": ev["tm"], "a": a,
                          "b": max(starts[i + 1], a + round(CFG["note_min_s"] * FPS)),
                          "t": ev.get("take", ev["t"] if CFG.get("clock") != "cut" else None)})
    cut_points = set(starts)
    for n in notes:
        cut_points |= {n["a"], min(n["b"], f_end)}
    card_len = round(2.4 * FPS)
    tm65 = {}
    for i, ev in enumerate(evs):
        if "card" in ev:
            cut_points.add(min(starts[i] + card_len, starts[i + 1]))
        if "tm65" in ev:  # the ghost text, then the four updates stacking
            span = starts[i + 1] - starts[i]
            marks = [starts[i] + round(span * x) for x in (0.38, 0.53, 0.68, 0.84)]
            tm65[i] = marks
            cut_points |= set(marks)
    facts = fact_windows(evs, starts, card_len)
    for x in facts:
        cut_points |= {x["a"], x["b"]}
    cards = carol_cards(evs, starts, facts, card_len) if CARDS else []
    for c in cards:  # each frame a card moves on is a span of its own
        cut_points |= {c.a, c.a + c.enter, c.hold_end, c.end} | set(c.frames())
    cuts = sorted(p for p in cut_points if f0 <= p <= f_end)
    lines = ["ffconcat version 1.0"]
    for a, b in zip(cuts, cuts[1:]):
        i = max(j for j in range(len(evs)) if starts[j] <= a)
        ev = evs[i]
        card = ev["card"] if "card" in ev and a < starts[i] + card_len else None
        if card is None and i > 0 and "card" not in ev:  # a card keeps its bar across a cutaway
            j = max((j for j in range(i) if "card" in evs[j]), default=None)
            if j is not None and a < starts[j] + card_len and all(evs[k]["tm"] == evs[j]["tm"] for k in range(j, i + 1)):
                card = evs[j]["card"]
        phase = sum(a >= m for m in tm65[i]) if i in tm65 else -1
        active = [n for n in notes if n["a"] <= a < n["b"]]
        fact = next((x for x in facts if x["a"] <= a < x["b"]), None)
        if CARDS:
            card = fact = None
        im = layer(ev, resolve(ev)[4] + fx_label(ev), card, active, phase, fact,
                   [c for c in cards if c.visible(a)], a)
        h = hashlib.sha1(im.tobytes()).hexdigest()[:16]
        p = WORK / f"overlay/{h}.png"
        if not p.exists():
            im.save(p)
        lines += [f"file '{p}'", f"duration {(b - a) / FPS:.6f}"]
    lines.append(lines[-2])
    (WORK / "overlay.ffconcat").write_text("\n".join(lines) + "\n")
    # the layer as a video of its own (overlaying the image list directly dropped frames)
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", WORK / "overlay.ffconcat", "-vf",
         f"fps={FPS},format=argb", "-frames:v", str(f_end - f0), "-c:v", "qtrle", WORK / "overlay.mov"])

    # pass 3
    total = (f_end - f0) / FPS
    off = (frame(0) - f0) / FPS  # the cut's time of the take's 0 s
    song = f"adelay=delays={round(off * 1000)}:all=1,apad=whole_dur={total:.3f}"
    if CFG.get("wind") and CFG.get("bells"):  # and the bells (scripts/bells.py) with it (production log 79)
        run(["ffmpeg", "-v", "error", "-y", "-i", ROOT / CFG["song"], "-i", ROOT / CFG["wind"], "-i", ROOT / CFG["bells"],
             "-filter_complex", f"[0:a]{song}[s];[1:a]aresample=48000,{song}[w];[2:a]aresample=48000,{song}[b];"
             f"[s][w][b]amix=inputs=3:normalize=0:duration=first",
             "-ar", "48000", "-t", f"{total:.3f}", WORK / "audio.wav"])
    elif CFG.get("wind"):  # the wind's bed (scripts/wind.py) under the master, both on the cut's clock
        run(["ffmpeg", "-v", "error", "-y", "-i", ROOT / CFG["song"], "-i", ROOT / CFG["wind"], "-filter_complex",
             f"[0:a]{song}[s];[1:a]aresample=48000,{song}[w];[s][w]amix=inputs=2:normalize=0:duration=first",
             "-ar", "48000", "-t", f"{total:.3f}", WORK / "audio.wav"])
    else:
        run(["ffmpeg", "-v", "error", "-y", "-i", ROOT / CFG["song"], "-af", song,
             "-ar", "48000", "-t", f"{total:.3f}", WORK / "audio.wav"])
    if RELEASE:
        release(pic, total)
        print(f"{len(evs)} events, {len(cuts) - 1} overlay spans, {total:.2f} s -> {OUT / CFG['name']}.mp4")
        return
    graph = (f"[0:v][1:v]overlay=0:0:eof_action=pass:format=auto,"
             f"drawtext=fontfile={FONT}DejaVuSansMono.ttf:fontsize=15:fontcolor=white:box=1:boxcolor=black@0.6:"
             f"boxborderw=6:x=w-tw-14:y=14:text='" +
             ("cut %{pts\\:hms}" if CFG.get("clock") == "cut" else f"cut %{{pts\\:hms}}   take %{{pts\\:hms\\:{-off:.3f}}}") + "'[v]")
    (WORK / "final.fc").write_text(graph)
    main_out = OUT / f"rough_cut_{V}.mp4"
    common = ["-filter_complex_script", WORK / "final.fc", "-map", "[v]", "-map", "2:a", "-pix_fmt", "yuv420p",
              "-movflags", "+faststart", "-t", f"{total:.3f}"]
    ins = ["-i", WORK / "picture.mp4", "-i", WORK / "overlay.mov", "-i", WORK / "audio.wav"]
    run(["ffmpeg", "-v", "error", "-y"] + ins + common + ["-c:v", "libx264", "-preset", "medium", "-crf", "18",
                                                          "-c:a", "aac", "-b:a", "192k", main_out])
    send = OUT / f"rough_cut_{V}_send.mp4"
    for crf in range(29, 40):  # the send copy under the 30 MiB upload limit, with a margin (rough cut 4 at 29: 20 KB over)
        run(["ffmpeg", "-v", "error", "-y", "-i", main_out, "-c:v", "libx264", "-preset", "slow", "-crf", str(crf),
             "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", send])
        if send.stat().st_size < 30 * 2 ** 20 - 2 ** 18:
            break

    # the marks, listed
    md = [f"# Rough cut {V[1:]}: the marks", "",
          f"`review/m5/rough_cut_{V}.mp4` ({tc(total)}), from `{CFG_NAME}` by `scripts/rough_cut.py`: every " +
          (f"shot made so far on the human's audio cut, post-filtered (production log {LOG[V]}). Cut time is the video's and "
           "the audio's; take time is the Suno take's, where a shot plays the take (timing/edit_map.json)."
           if CFG.get("clock") == "cut" else
           f"shot made so far on the Suno take as it is (production log {LOG[V]}). Cut time is the video's; take time is "
           f"the Suno take's (the take starts at {tc(off)})."), ""]
    for k, (name, _) in KIND.items():
        n = sum(1 for x in notes if x["kind"] == k)
        md.append(f"- **{name}** ({n}): " + {"A": "the brief needs room or a change in the take here: the audio edit",
                                             "C": "words, digits, window states and lanterns still to make in code (M5)",
                                             "R": "for the human: a flagged take, a deviation from the brief, or a choice",
                                             "G": "nothing made yet: a placeholder"}[k])
    md += ["", "| Cut | Take | Shot | Kind | Mark |", "| --- | --- | --- | --- | --- |"]
    for x in notes:
        take = f"{x['t']:.1f} s" if x["t"] is not None and 0 <= x["t"] <= 283.6 else "—"
        md.append(f"| {tc((x['a'] - f0) / FPS)} | {take} | {x['tm']} | {KIND[x['kind']][0]} | {x['text']} |")
    if facts:
        md += ["", f"## The fact cards ({len(facts)}; `{CFG['fact_cards']}`)", "",
               "| Cut | Shot | Line | Card | Held (reading time) |", "| --- | --- | --- | --- | --- |"]
        for x in facts:
            head = " · ".join(x["month"]) if "month" in x else x["head"]
            md.append(f"| {tc((x['a'] - f0) / FPS)} | {x['tm']} | {x['line']} | **{head}.** {x['body']} ({x['source']}) | "
                      f"{(x['b'] - x['a']) / FPS:.1f} s ({x['need'] / FPS:.1f} s) |")
    (OUT / f"rough_cut_{V}_marks.md").write_text("\n".join(md) + "\n")
    print(f"{len(evs)} events, {len(cuts) - 1} overlay spans, {len(notes)} marks, {total:.2f} s -> {main_out}")


if __name__ == "__main__":
    main()
