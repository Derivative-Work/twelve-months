"""Review copies of the picked M4 shot clips (config/picks.json "clips", made by scripts/shot_clips.py; production
log 44).

  frames  four frames a clip (first, a third, two thirds, last), one row a clip, in sheets of 12:
          review/m4/shot_clips_frames_{a,b,...}.jpg
  reel    the picks in cut order, each fitted to 1280x720 (the street letterboxed) with a label, silent, in one file:
          review/m4/shot_clips_reel.mp4, and a smaller copy to send (CRF 26): shot_clips_reel_send.mp4

The labels are for review only: words on screen in the video come from code at the edit.

  .venv/bin/python -I scripts/shot_review.py frames reel
"""
import json
import string
import subprocess
import sys
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
CLIPS = Path("assets/gen/clips")
OUT = Path("review/m4")
PICKS = json.load(open("config/picks.json"))["clips"]
CFG = json.load(open("config/shot_clips.json"))["clips"]


def path(take):
    return CLIPS / take.rsplit("_s", 1)[0] / f"{take}.mp4"


def info(video):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames", "-show_entries",
                          "stream=nb_read_frames", "-of", "csv=p=0", str(video)], capture_output=True, text=True)
    return int(out.stdout.strip())


def frame(video, n, h):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-vf", f"select=eq(n\\,{n}),scale=-2:{h}",
                          "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
    return Image.open(BytesIO(raw)).convert("RGB")


def frames():
    f = ImageFont.truetype(FONT, 16)
    items = list(PICKS.items())
    for s, k0 in enumerate(range(0, len(items), 12)):
        rows = []
        for shot, take in items[k0:k0 + 12]:
            v = path(take)
            n = info(v)
            ims = [frame(v, round(i * (n - 1) / 3), 160) for i in range(4)]
            row = Image.new("RGB", (sum(i.width + 4 for i in ims), 160), (20, 20, 20))
            x = 0
            for i in ims:
                row.paste(i, (x, 0))
                x += i.width + 4
            ImageDraw.Draw(row).text((6, 4), f"{shot}: {take}  ({CFG[take.rsplit('_s', 1)[0]]['for'][:70]})",
                                     font=f, fill=(255, 230, 0), stroke_width=2, stroke_fill=(0, 0, 0))
            rows.append(row)
        sheet = Image.new("RGB", (max(r.width for r in rows), sum(r.height + 4 for r in rows)), (20, 20, 20))
        y = 0
        for r in rows:
            sheet.paste(r, (0, y))
            y += r.height + 4
        dest = OUT / f"shot_clips_frames_{string.ascii_lowercase[s]}.jpg"
        sheet.save(dest, quality=88)
        print(dest, sheet.size)


def reel():
    args, chains = [], []
    for k, (shot, take) in enumerate(PICKS.items()):
        args += ["-i", str(path(take))]
        label = f"{shot}   {take}   (review copy)".replace(":", "\\:")
        chains.append(f"[{k}:v]scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,"
                      f"fps=25,setsar=1,drawtext=fontfile={FONT}:text='{label}':x=16:y=14:fontsize=22:"
                      f"fontcolor=yellow:borderw=2:bordercolor=black[v{k}]")
    cat = "".join(f"[v{k}]" for k in range(len(PICKS))) + f"concat=n={len(PICKS)}:v=1:a=0[v]"
    dest = OUT / "shot_clips_reel.mp4"
    for d, crf in ((dest, "16"), (OUT / "shot_clips_reel_send.mp4", "26")):
        subprocess.run(["ffmpeg", "-v", "error", "-y", *args, "-filter_complex", ";".join(chains) + ";" + cat,
                        "-map", "[v]", "-c:v", "libx264", "-crf", crf, "-preset", "slow", "-pix_fmt", "yuv420p",
                        "-movflags", "+faststart", str(d)], check=True)
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration,size", "-of", "csv=p=0",
                              str(d)], capture_output=True, text=True).stdout.strip()
        print(d, out, f"{len(PICKS)} clips")


if __name__ == "__main__":
    for step in sys.argv[1:] or ["frames", "reel"]:
        {"frames": frames, "reel": reel}[step]()
