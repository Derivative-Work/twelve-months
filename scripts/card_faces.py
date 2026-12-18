"""The faces for the cards, side by side (human interventions 44: "Suggest other serif fonts"): the title, a month
card and a fact card in each candidate of config/cards.json, over one frame of the cut -> review/m5/card_faces.jpg.
Usage: .venv/bin/python -I scripts/card_faces.py
"""
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
import carol_cards as cc  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
BG = ROOT / "review/m5/rough_cut_v6.mp4"
ROWS = [("imfellenglish", "librecaslontext", "IM Fell English + Libre Caslon Text (rough cut 7)"),
        ("imfellenglish", "imfellenglish", "IM Fell English"),
        ("librecaslontext", "librecaslontext", "Libre Caslon Text"),
        ("ebgaramond", "ebgaramond", "EB Garamond"),
        ("sortsmillgoudy", "sortsmillgoudy", "Sorts Mill Goudy"),
        ("alegreya", "alegreya", "Alegreya"),
        ("fraunces", "fraunces", "Fraunces"),
        ("dejavuserif", "dejavuserif", "DejaVu Serif (rough cuts 1-6)")]


def frame_at(t):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-ss", str(t), "-i", str(BG), "-frames:v", "1", "-f",
                          "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout
    return Image.frombytes("RGB", (1280, 720), raw).convert("RGBA")


def main():
    fact = next(c for c in json.load(open(ROOT / "config/fact_cards.json"))["cards"] if c["id"] == "F08")
    bg = frame_at(100.0)  # no card on screen there in rough cut 6
    lab = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30)
    tiles = []
    for head, body, name in ROWS:
        cc.CFG["head"], cc.CFG["body"] = head, body
        cards = [cc.Card("title", {"lines": ["The Twelve Months", "(of Outage)"]}, 0, 99, 0, "title", "title"),
                 cc.Card("month", {"month": "AUGUST", "count": "5 incidents"}, 0, 99, 0, "bottom", "m8"),
                 cc.Card("fact", fact, 0, 99, 0, "bottom", fact["id"])]
        row = []
        for c in cards:
            cv = cc.from_image(Image.new("RGBA", (1280, 720), (0, 0, 0, 0)))
            c.draw(cv, 50)
            im = Image.alpha_composite(bg, cc.to_image(cv)).convert("RGB")
            box = (int(c.cx - c.w / 2) - 20, int(c.top) - 16, int(c.cx + c.w / 2) + 24, int(c.top + c.h) + 22)
            row.append(im.crop(box))
        w = sum(r.width for r in row) + 20 * len(row)
        h = max(r.height for r in row) + 48
        t = Image.new("RGB", (w, h), (24, 24, 28))
        ImageDraw.Draw(t).text((12, 6), name, font=lab, fill=(240, 240, 240))
        x = 0
        for r in row:
            t.paste(r, (x, 46))
            x += r.width + 20
        tiles.append(t)
    sheet = Image.new("RGB", (max(t.width for t in tiles), sum(t.height for t in tiles)), (24, 24, 28))
    y = 0
    for t in tiles:
        sheet.paste(t, (0, y))
        y += t.height
    out = ROOT / "review/m5/card_faces.jpg"
    sheet.save(out, quality=90)
    print(out, sheet.size)


if __name__ == "__main__":
    main()
