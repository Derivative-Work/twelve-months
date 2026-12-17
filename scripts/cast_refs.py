"""The carolers from behind as one reference image (production log 44): their full-length backs from the character
sheets (decisions 8), side by side on their own grey, so a still of the group from behind takes one reference, not
five. FLUX.2 scales each reference to about 1 MP, so five references would cost five times the tokens of one.
Order, left to right: the lead (Claude), the pilot (Copilot), the prim one (ChatGPT), the twin (Gemini), the
maintainer (open-source agents); cast_backs4 leaves the maintainer out, for "four April fools" (G4: the fact card's
four fools are the four makers' agents).
Outputs assets/gen/refs/cast_backs5.png, cast_backs4.png.
Usage: .venv/bin/python -I scripts/cast_refs.py
"""
from pathlib import Path

from PIL import Image

S = Path("assets/gen/stills")
BACKS = [S / "sheet_claude_full_back/sheet_claude_full_back_s1225.png",
         S / "sheet_copilot_full_back/sheet_copilot_full_back_s1225.png",
         S / "sheet_chatgpt_full_back/sheet_chatgpt_full_back_s1225.png",
         S / "sheet_gemini_full_back/sheet_gemini_full_back_s1227.png",
         S / "sheet_oss_full_back/sheet_oss_full_back_v2_s1226.png"]
OUT = Path("assets/gen/refs")


def strip(paths, dest):
    ims = [Image.open(p).convert("RGB") for p in paths]
    # each sheet view is 832x1248 with the figure in its middle half: keep the middle 560 px of each
    ims = [im.crop(((im.width - 560) // 2, 0, (im.width + 560) // 2, im.height)) for im in ims]
    out = Image.new("RGB", (sum(i.width for i in ims), ims[0].height))
    x = 0
    for im in ims:
        out.paste(im, (x, 0))
        x += im.width
    out.save(dest)
    print(dest, out.size)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    strip(BACKS, OUT / "cast_backs5.png")
    strip(BACKS[:4], OUT / "cast_backs4.png")
