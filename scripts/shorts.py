"""The Shorts (config/shorts.json; production logs 67 and 80; human interventions 53 and 61: "Reformat the shorts so the
text is legible -- see Chapter One's implementation, which handles separated cards").

Each Short is one unbroken stretch of the release (config/release.json), from its "from" shot's first event to the end
of its "to" shot, with the release's own sound (renders/final/<name>.mp4). After Chapter One's Shorts
(../chapter-one/remotion/src/Shorts.tsx), the words are taken out of the 16:9 frame and set at the Short's size,
1080x1920, top to bottom:
- the Short's title in the cards' head face, its second line the video's title;
- the picture: the release's picture before its words (pass 1, renders/rough/release_1440p/picture.mkv; the words
  on surfaces, the signs, the stopwatch, the banner, the calendar, are part of it), at full width;
- the sung line, from the subtitles (timing/lines.json, scripts/srt.py), an aside in italic; over TM65's frozen frame
  its caption, the ghost text typing into it;
- the cards, each drawn again at the Short's size and moving as in the video (landing, then blown away): a card on
  black (a slate's) over the picture, as large as fits it; a month or fact card in the band under the picture, a fact
  card laid out at the width that lets its words be largest; TM65's four updates stacked in that band;
- the foot line (config/shorts.json layout.foot).
Everything sits between y = 140 and 1500, clear of the platforms' buttons and titles at the top and bottom.

-> renders/shorts/<id>.mp4 (H.264, BT.709, AAC 256 kb/s), with its layers in renders/shorts/work/<id>/.
Usage: .venv/bin/python -I scripts/shorts.py [id ...]   (from the repo root; all five by default)
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
_argv, sys.argv = sys.argv, [sys.argv[0], "release"]
import rough_cut as rc  # noqa: E402  (the release's configuration, its cards and fact windows)
sys.argv = _argv
cc = rc.cc

ROOT = rc.ROOT
REL = rc.CFG
SH = json.loads((ROOT / "config/shorts.json").read_text())
LINES = json.loads((ROOT / "timing/lines.json").read_text())["lines"]
FPS = rc.FPS
VIDEO = ROOT / "renders/final" / f"{REL['name']}.mp4"
PICTURE = rc.WORK / "picture.mkv"
TITLE = " ".join(next(e["title"] for e in REL["events"] if "title" in e))
OUT = ROOT / "renders/shorts"
W, H = SH["layout"]["size"]
# the layout, top to bottom (y in the Short's pixels)
TITLE_Y, PIC_Y = 150, 318
PIC_H = round(W * 9 / 16)  # 608: the picture at full width
CAP_Y, CAP_LH = PIC_Y + PIC_H + 22, 54  # the sung line, up to two lines
ZONE_Y = CAP_Y + 2 * CAP_LH + 16  # the band for the month and fact cards and TM65's updates
ZONE_H = 1418 - ZONE_Y
FOOT_Y = 1428
CARD_W = W - 40
PAPER, DIM, GHOST = (243, 235, 216), (200, 192, 176), (150, 150, 150)
BG_TOP, BG_BOTTOM = (16, 20, 34), (7, 9, 16)  # a winter night, no brand's colour


def font_px(role, px, italic=False):
    """A face at px of the Short's pixels (carol_cards scales by its S, left as it was)."""
    s, cc.S = cc.S, 1.0
    try:
        return cc.face(role, px, italic=italic)
    finally:
        cc.S = s


def dejavu(px):
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", px)


def span(sh, evs, starts):
    i0 = next(i for i, e in enumerate(evs) if e["tm"] == sh["from"])
    i1 = max(i for i, e in enumerate(evs) if e["tm"] == sh["to"])
    return starts[i0], starts[i1 + 1]


def base_layer(sh):
    """The background, the title and the foot line: everything that holds still."""
    y = np.linspace(0, 1, H)[:, None, None]
    bg = (np.array(BG_TOP) * (1 - y) + np.array(BG_BOTTOM) * y) * np.ones((1, W, 1))
    im = Image.fromarray(bg.astype(np.uint8), "RGB")
    d = ImageDraw.Draw(im)
    px = 78
    while d.textlength(sh["title"], font=font_px("head", px), features=cc.FEAT) > W - 80:
        px -= 2
    f1, f2 = font_px("head", px), font_px("body", 32, italic=True)
    for text, f, yy, col in ((sh["title"], f1, TITLE_Y, PAPER), (f"from {TITLE}", f2, TITLE_Y + 100, DIM)):
        d.text(((W - d.textlength(text, font=f, features=cc.FEAT)) / 2, yy), text, font=f, fill=col, features=cc.FEAT)
    f = font_px("body", 27, italic=True)
    lines = [ln.strip() for ln in SH["layout"]["foot"].split("·")]  # its two halves, a line each
    for k, ln in enumerate(lines):
        d.text(((W - d.textlength(ln, font=f, features=cc.FEAT)) / 2, FOOT_Y + 36 * k), ln, font=f, fill=DIM,
               features=cc.FEAT)
    return im


class Recorder:
    """Stands in for carol_cards.Card while rough_cut lists the release's cards: what, when and where each is."""
    made = []

    def __init__(self, kind, content, a, hold_end, enter, pos, cid):
        Recorder.made.append(dict(kind=kind, content=content, a=a, hold_end=hold_end, enter=enter, pos=pos, cid=cid))


def release_cards():
    evs = REL["events"]
    starts = [rc.frame(e["t"]) for e in evs] + [rc.frame(REL["end"])]
    card_len = round(2.4 * FPS)
    facts = rc.fact_windows(evs, starts, card_len)
    real, cc.Card = cc.Card, Recorder
    try:
        rc.carol_cards(evs, starts, facts, card_len)
    finally:
        cc.Card = real
    return evs, starts, Recorder.made


def short_card(r):
    """The card again at the Short's size: a slate's over the picture, the rest in the band under it."""
    box_w, box_h = (CARD_W, PIC_H - 40) if r["pos"] != "bottom" else (CARD_W, ZONE_H)
    widths = [cc.CFG["fact_width"]] if r["kind"] != "fact" else range(520, 961, 40)
    fw0, best = cc.CFG["fact_width"], None
    try:
        for fw in widths:  # a fact card: the width at which its words come out largest
            cc.CFG["fact_width"] = fw
            cc.set_scale(1.0)
            spr, _ = cc.layout(r["kind"], dict(r["content"], _id=r["cid"]))
            s = min(box_w / spr.width, box_h / spr.height, 2.2)
            if best is None or s > best[0] + 1e-6:
                best = (s, fw)
        s, fw = best
        cc.CFG["fact_width"] = fw
        cc.set_scale(s)
        c = cc.Card(r["kind"], r["content"], r["a"], r["hold_end"], r["enter"], r["pos"], r["cid"])
    finally:
        cc.CFG["fact_width"] = fw0
    c.scale = s
    c.cx = W / 2
    c.cy = PIC_Y + PIC_H / 2 if r["pos"] != "bottom" else ZONE_Y + c.h / 2
    c.top = c.cy - c.h / 2
    return c


def cue_at(t):
    return next((ln for ln in LINES if ln["start"] <= t < ln["cue_end"]), None)


def draw_caption(d, text, ghost=None):
    lines = []
    for part in text.split("\n"):
        f = font_px("body", 44, italic=part.startswith("("))
        lines += [(ln, f) for ln in cc.wrap(d, part, f, W - 80)]
    lines = lines[:2]
    y = CAP_Y + (CAP_LH if len(lines) == 1 else 0) / 2
    for ln, f in lines:
        w = d.textlength(ln, font=f, features=cc.FEAT)
        g = d.textlength(ghost, font=f, features=cc.FEAT) if ghost else 0
        x = (W - w - g) / 2
        d.text((x, y), ln, font=f, fill=PAPER, features=cc.FEAT)
        if ghost:
            d.text((x + w, y), ghost, font=f, fill=GHOST, features=cc.FEAT)
        y += CAP_LH


def draw_updates(d, ex, n):
    """TM65's updates, as in the video (scripts/rough_cut.py draw_tm65), stacked in the band at the Short's size."""
    f = dejavu(34)
    for k in range(n):
        s = f"{ex['stamps'][k]}   {ex['line']}"
        tw = d.textlength(s, font=f)
        x, y = (W - tw - 40) / 2, ZONE_Y + 10 + k * 66
        d.rounded_rectangle((x, y, x + tw + 40, y + 54), radius=9, fill=(250, 250, 248, 235))
        d.text((x + 20, y + 8), s, font=f, fill=(30, 30, 30))


def make(sh, evs, starts, recorded):
    fa, fb = span(sh, evs, starts)
    cards = [short_card(r) for r in recorded if r["a"] < fb and r["hold_end"] + round(cc.CFG["exit_s"] * FPS) > fa]
    tm65 = {}
    for i, ev in enumerate(evs):
        if "tm65" in ev and starts[i] < fb and starts[i + 1] > fa:
            n = starts[i + 1] - starts[i]
            tm65 = dict(ex=ev["tm65"], a=starts[i], b=starts[i + 1],
                        marks=[starts[i] + round(n * x) for x in (0.38, 0.53, 0.68, 0.84)])
    work = OUT / "work" / sh["id"]
    (work / "layer").mkdir(parents=True, exist_ok=True)
    base_layer(sh).save(work / "base.png")
    cc.W, cc.H = W, H  # the cards' frame: where they are clipped, how far they blow
    entries, last, made = [], None, {}  # the layer's images, named by their content (as rough_cut's overlay)
    for f in range(fa, fb):
        vis = [c for c in cards if c.visible(f)]
        cue = cue_at(f / FPS)
        phase = sum(f >= m for m in tm65["marks"]) if tm65 and tm65["a"] <= f < tm65["b"] else -1
        key = (tuple((c.a, c.kind, "rest" if c.static(f) else f) for c in vis), cue["text"] if cue else None, phase)
        if key == last:
            entries[-1][1] += 1
            continue
        last = key
        if key not in made:
            canvas = np.zeros((H, W, 4), np.float32)
            for c in vis:
                cc.S = c.scale
                c.draw(canvas, f)
            im = cc.to_image(canvas)
            d = ImageDraw.Draw(im)
            if phase >= 0:
                draw_caption(d, tm65["ex"]["caption"], tm65["ex"]["ghost"] if phase == 0 else None)
                draw_updates(d, tm65["ex"], phase)
            elif cue:
                draw_caption(d, cue["text"])
            p = work / "layer" / (hashlib.sha1(im.tobytes()).hexdigest()[:16] + ".png")
            if not p.exists():
                im.save(p)
            made[key] = p
        entries.append([made[key], 1])
    lines = ["ffconcat version 1.0"] + [x for p, n in entries for x in (f"file '{p}'", f"duration {n / FPS:.6f}")]
    lines.append(lines[-2])
    (work / "layer.ffconcat").write_text("\n".join(lines) + "\n")
    n = fb - fa
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(work / "layer.ffconcat"),
                    "-vf", f"fps={FPS},format=argb", "-frames:v", str(n), "-c:v", "qtrle", str(work / "layer.mov")],
                   check=True)
    a, dur = fa / FPS, n / FPS
    graph = (f"[0:v]scale={W}:{PIC_H}:flags=lanczos+accurate_rnd+full_chroma_int,format=gbrp[p];"
             f"[1:v]format=gbrp[b];[b][p]overlay=0:{PIC_Y}:format=gbrp[bp];[2:v]format=gbrap[o];"
             f"[bp][o]overlay=0:0:format=gbrp,"
             f"scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p,"
             f"setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv[v];"
             f"[3:a]afade=t=out:st={dur - 0.25:.3f}:d=0.25[au]")
    out = OUT / f"{sh['id']}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-i", str(PICTURE), "-loop", "1", "-framerate",
                    str(FPS), "-i", str(work / "base.png"), "-i", str(work / "layer.mov"), "-ss", f"{a:.3f}", "-i",
                    str(VIDEO), "-filter_complex", graph, "-map", "[v]", "-map", "[au]", "-frames:v", str(n),
                    "-t", f"{dur:.3f}", "-r", str(FPS), "-c:v", "libx264", "-preset", "slow", "-crf", "18",
                    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
                    "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-movflags", "+faststart", str(out)], check=True)
    sizes = ", ".join(f"{c.kind} {c.scale:.2f}x" for c in cards)
    print(f"{sh['id']:14s} {sh['from']}-{sh['to']}  {a:7.2f}-{fb / FPS:7.2f} s  ({dur:5.1f} s)  {len(entries)} layers;"
          f" cards: {sizes or 'none'}  -> {out.relative_to(ROOT)}")


if __name__ == "__main__":
    evs, starts, recorded = release_cards()
    ids = sys.argv[1:] or [s["id"] for s in SH["shorts"]]
    for sh in SH["shorts"]:
        if sh["id"] in ids:
            make(sh, evs, starts, recorded)
