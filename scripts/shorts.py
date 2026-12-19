"""Rough cuts of the Shorts (config/shorts.json; production log 67; human interventions 53: "Make me rough cuts of the
shorts for now").

Each Short is one unbroken stretch of the release (config/release.json, its render renders/final/<name>.mp4), from its
"from" shot's first event to the end of its "to" shot, with the video's own sound and picture, cards and all:
1080x1920, the release's frame at full width in the middle over a blurred, darkened copy of itself, the Short's
title as a carol card above it (its second line the video's title), the foot line under it. Not yet: the picture
enlarged and cropped to what matters in each shot, and the sung line as a caption (config/shorts.json "layout").
-> renders/shorts/<id>_rough.mp4

Usage: .venv/bin/python -I scripts/shorts.py [id ...]   (from the repo root; all five by default)
"""
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).parent))
import carol_cards as cc  # noqa: E402

REL = json.loads(Path("config/release.json").read_text())
SH = json.loads(Path("config/shorts.json").read_text())
VIDEO = Path("renders/final") / f"{REL['name']}.mp4"
TITLE = " ".join(next(e["title"] for e in REL["events"] if "title" in e))
OUT = Path("renders/shorts")
W, H = SH["layout"]["size"]
PIC_H = round(W * 9 / 16)  # the release's frame at full width
PIC_Y = 640  # its top: the title card above it, the foot line well below


def span(sh):
    evs = REL["events"]
    i0 = next(i for i, e in enumerate(evs) if e["tm"] == sh["from"])
    i1 = max(i for i, e in enumerate(evs) if e["tm"] == sh["to"])
    t1 = evs[i1 + 1]["t"] if i1 + 1 < len(evs) else REL["end"]
    return evs[i0]["t"], t1


def frame_layer(sh):
    """The title card and the foot line on a transparent 1080x1920 layer."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    s = 1.3
    while True:
        cc.set_scale(s)
        card, _ = cc.layout("title", {"lines": [sh["title"], f"from {TITLE}"], "_id": f"short_{sh['id']}"})
        if card.width <= W - 60:
            break
        s -= 0.05
    im.alpha_composite(card, ((W - card.width) // 2, (PIC_Y - card.height) // 2 + 20))
    cc.set_scale(1.0)
    d = ImageDraw.Draw(im)
    f = cc.face("body", 30, italic=True)
    lines = cc.wrap(d, SH["layout"]["foot"], f, W - 120)
    y = H - 150 - 44 * len(lines)
    for ln in lines:
        w = d.textlength(ln, font=f, features=cc.FEAT)
        d.text(((W - w) / 2, y), ln, font=f, fill=(236, 228, 210, 235), features=cc.FEAT)
        y += 44
    return im


def make(sh):
    a, b = span(sh)
    OUT.mkdir(parents=True, exist_ok=True)
    png = OUT / f"{sh['id']}_layer.png"
    frame_layer(sh).save(png)
    out = OUT / f"{sh['id']}_rough.mp4"
    graph = (f"[0:v]split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
             f"gblur=sigma=28,eq=brightness=-0.16:saturation=0.8[bg];[b]scale={W}:{PIC_H}:flags=lanczos[fg];"
             f"[bg][fg]overlay=0:{PIC_Y}[v0];[v0][1:v]overlay=0:0,format=yuv420p,"
             f"setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv[v];"
             f"[0:a]afade=t=out:st={b - a - 0.25:.3f}:d=0.25[au]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", str(VIDEO),
                    "-loop", "1", "-i", str(png), "-filter_complex", graph, "-map", "[v]", "-map", "[au]",
                    "-t", f"{b - a:.3f}", "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-r", "25",
                    "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", str(out)], check=True)
    print(f"{sh['id']:14s} {sh['from']}-{sh['to']}  {a:7.2f}-{b:7.2f} s  ({b - a:5.1f} s)  -> {out}")


ids = sys.argv[1:] or [s["id"] for s in SH["shorts"]]
for sh in SH["shorts"]:
    if sh["id"] in ids:
        make(sh)
