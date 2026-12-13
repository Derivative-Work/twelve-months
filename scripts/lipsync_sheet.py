"""Review sheets for the lip-sync takes: for each take, the frames at the test line's three lip closures (the m of
"month", "my", "me") and two frames either side of each, the start frame and a frame from each rest, labelled with
time and frame number. The agent checks closures from these; the human judges motion and timing by playing the takes.
Times come from config/lipsync.json's clip (the WhisperX onsets of the m words, and the rests), relative to the clip's start.
Writes review/m2/<take>.jpg.
Usage: .venv/bin/python -I scripts/lipsync_sheet.py [--config config/lipsync.json] [take.mp4 ...]   (default: every take in assets/gen/lipsync/longcat)
"""
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

CONFIG = sys.argv[sys.argv.index("--config") + 1] if "--config" in sys.argv else "config/lipsync.json"
CFG = json.load(open(CONFIG))
FPS = 25
OUT = Path("review/m2")
FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 18)


def frame(video, t, w):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0, t):.3f}", "-i", str(video), "-frames:v", "1",
                          "-vf", f"scale={w}:-2", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True, check=True).stdout
    from io import BytesIO
    return Image.open(BytesIO(raw)).convert("RGB")


def sheet(video):
    c = CFG["clip"]
    marks = [("start", 0.0)]
    for word, t in c["m_onsets"].items():
        rel = t - c["start"]
        marks += [(f"{word} −2f", rel - 2 / FPS), (f"{word} m", rel), (f"{word} +2f", rel + 2 / FPS)]
    marks += [(name, t - c["start"]) for name, t in c.get("rests", {}).items()]
    w = 384
    tiles = []
    for label, t in marks:
        im = frame(video, t, w)
        d = ImageDraw.Draw(im)
        txt = f"{label}  {t:.2f} s  f{round(t * FPS)}"
        d.rectangle([0, 0, w, 24], fill=(0, 0, 0))
        d.text((6, 2), txt, font=FONT, fill=(255, 255, 255))
        tiles.append(im)
    cols = 3 if len(tiles) > 4 else len(tiles)
    rows = -(-len(tiles) // cols)
    th = tiles[0].height
    out = Image.new("RGB", (cols * w, rows * th + 30), (24, 24, 24))
    ImageDraw.Draw(out).text((6, 4), f"{Path(video).name}: \"{c['line']}\" (song {c['start']:.2f}–{c['end']:.2f} s)",
                             font=FONT, fill=(255, 255, 255))
    for i, im in enumerate(tiles):
        out.paste(im, ((i % cols) * w, 30 + (i // cols) * th))
    OUT.mkdir(parents=True, exist_ok=True)
    dest = OUT / f"{Path(video).stem}.jpg"
    out.save(dest, quality=88)
    print(dest)


if __name__ == "__main__":
    args = [a for i, a in enumerate(sys.argv[1:]) if a != "--config" and (i == 0 or sys.argv[i] != "--config")]
    vids = [Path(v) for v in args] or sorted(p for p in Path("assets/gen/lipsync/longcat").glob("*.mp4")
                                                     if not p.stem.endswith("_song"))
    for v in vids:
        sheet(v)
