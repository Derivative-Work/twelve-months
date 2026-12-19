"""The upscaling test's comparisons (production log 67): for each segment of scripts/upscale_test.py, the same region of
the x2 frames at 100% (what a 1440p screen shows), Lanczos (the release's filter) over SeedVR2 3B over SeedVR2 7B
sharp, labelled in code:
  review/m6/upscale_test/<segment>_f<n>.png   one frame, the three crops stacked (lossless)
  review/m6/upscale_test/<segment>.mp4        the 49 frames, the same stack, to judge flicker
  review/m6/upscale_test/sheet.jpg            every segment's frame side by side, scaled to half (in git)

Usage: .venv/bin/python -I scripts/upscale_compare.py [frame]   (from the repo root; frame 25 of 49 by default)
"""
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SRC = Path("assets/gen/upscale_test")
OUT = Path("review/m6/upscale_test")
N = int(sys.argv[1]) if len(sys.argv) > 1 else 25
CROPS = {  # segment: (x, y) of a 960x540 region of the x2 frame
    "v05_open": (560, 120),   # three faces: the twin, the pilot, the maintainer
    "v11_open": (400, 220),   # the lead's face, the maintainer's
    "g1f_m": (1100, 0),       # the lanterns and branches on the roof
    "street_l": (500, 300),   # the old house's windows, porch and the shed's sign
}
ROWS = [("lanczos", "Lanczos x2 (the release's filter now)"), ("3b", "SeedVR2 3B (int8)"),
        ("7b_sharp", "SeedVR2 7B sharp (int8)")]
CW, CH = 960, 540
FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)


def rows_for(seg):
    """The models this segment has (production log 67: the 7B on v05_open only)."""
    return [(m, lab) for m, lab in ROWS if (SRC / seg / m / f"{m}_{N:05d}.png").exists()]


def stack(seg, n):
    x, y = CROPS[seg]
    rows = rows_for(seg)
    im = Image.new("RGB", (CW, CH * len(rows)))
    d = ImageDraw.Draw(im)
    for k, (model, label) in enumerate(rows):
        f = SRC / seg / model / f"{model}_{n:05d}.png"
        im.paste(Image.open(f).convert("RGB").crop((x, y, x + CW, y + CH)), (0, k * CH))
        d.rectangle((0, k * CH, d.textlength(label, font=FONT) + 16, k * CH + 34), fill=(0, 0, 0))
        d.text((8, k * CH + 5), label, font=FONT, fill=(255, 255, 255))
    return im


OUT.mkdir(parents=True, exist_ok=True)
sheet = []
for seg in CROPS:
    if len(rows_for(seg)) < 2:
        print(f"{seg}: nothing to compare, skipped")
        continue
    im = stack(seg, N)
    im.save(OUT / f"{seg}_f{N}.png")
    sheet.append(im.resize((CW // 2, im.height // 2), Image.LANCZOS))
    tmp = OUT / f"_{seg}"
    tmp.mkdir(exist_ok=True)
    n = 1
    while all((SRC / seg / m / f"{m}_{n:05d}.png").exists() for m, _ in rows_for(seg)):
        stack(seg, n).save(tmp / f"{n:05d}.png", compress_level=1)
        n += 1
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "25", "-i", str(tmp / "%05d.png"), "-c:v", "libx264",
                    "-crf", "12", "-preset", "slow", "-pix_fmt", "yuv420p", "-colorspace", "bt709",
                    "-color_primaries", "bt709", "-color_trc", "bt709", "-vf", "scale=out_color_matrix=bt709",
                    str(OUT / f"{seg}.mp4")], check=True)
    for p in tmp.iterdir():
        p.unlink()
    tmp.rmdir()
    print(f"{seg}: {OUT / f'{seg}_f{N}.png'}, {OUT / f'{seg}.mp4'} ({n - 1} frames)")
if sheet:
    w = sum(s.width for s in sheet) + 10 * (len(sheet) - 1)
    S = Image.new("RGB", (w, max(s.height for s in sheet)), "white")
    x = 0
    for s in sheet:
        S.paste(s, (x, 0))
        x += s.width + 10
    S.save(OUT / "sheet.jpg", quality=90)
    print(OUT / "sheet.jpg")
