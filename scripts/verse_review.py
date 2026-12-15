"""Review copies of the verse clips (config/verse_clips.json, made by scripts/lipsync_faces.py; production log 37).

  frames  five frames a clip, in three sheets: review/m4/verse_clips_frames_{a,b,c}.jpg
  reel    the clips in song order, each with the song and a label, in one file: review/m4/verse_clips_reel.mp4

An opening is its breath-puff copy (comp_s1225_puffs.mp4, scripts/breath_puffs.py), a shout its composite. The labels
are for review only: words on screen in the video come from code at the edit.

  .venv/bin/python -I scripts/verse_review.py frames reel
"""
import json
import subprocess
import sys
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FACES = Path("assets/gen/lipsync/faces")
OUT = Path("review/m4")
V = json.load(open("config/verse_clips.json"))
IDS = [c["id"] for c in sorted(V["clips"], key=lambda c: c["start"])]


def clip(id, song=False):
    cfg = json.load(open(f"config/lipsync_verse/{id}.json"))
    stem = "comp_s1225_puffs" if id.endswith("_open") else "comp_s1225"
    return cfg, FACES / cfg["out"] / f"{stem}{'_song' if song else ''}.mp4"


def frame(video, t, w):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1", "-vf",
                          f"scale={w}:-2", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True, check=True).stdout
    return Image.open(BytesIO(raw)).convert("RGB")


def frames():
    f = ImageFont.truetype(FONT, 16)
    w, h, cols = 480, 270, 5
    order = [i for i in IDS if i.endswith("_open")] + [i for i in IDS if i.endswith("_shout")]
    for group, name in ((order[:5], "a"), (order[5:9], "b"), (order[9:], "c")):
        sheet = Image.new("RGB", (cols * w + (cols - 1) * 4, len(group) * (h + 4)), (20, 20, 20))
        d = ImageDraw.Draw(sheet)
        for r, id in enumerate(group):
            cfg, video = clip(id)
            dur = cfg["clip"]["end"] - cfg["clip"]["start"]
            for k in range(cols):
                t = 0.2 + (dur - 0.5) * k / (cols - 1)
                sheet.paste(frame(video, t, w), (k * (w + 4), r * (h + 4)))
                d.text((k * (w + 4) + 6, r * (h + 4) + 4), f"{id} {t:.1f}s", font=f, fill=(255, 255, 0),
                       stroke_width=2, stroke_fill=(0, 0, 0))
        dest = OUT / f"verse_clips_frames_{name}.jpg"
        sheet.save(dest, quality=86)
        print(dest, sheet.size)


def reel():
    args, chains = [], []
    for k, id in enumerate(IDS):
        cfg, video = clip(id, song=True)
        c = cfg["clip"]
        args += ["-i", str(video)]
        label = f"{id}   {c['shot']}   song {c['start']:.1f}-{c['end']:.1f} s   (review copy)".replace(":", "\\:")
        chains.append(f"[{k}:v]drawtext=fontfile={FONT}:text='{label}':x=16:y=14:fontsize=22:fontcolor=yellow:"
                      f"borderw=2:bordercolor=black,setsar=1[v{k}];[{k}:a]aresample=48000[a{k}]")
    cat = "".join(f"[v{k}][a{k}]" for k in range(len(IDS))) + f"concat=n={len(IDS)}:v=1:a=1[v][a]"
    dest = OUT / "verse_clips_reel.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *args, "-filter_complex", ";".join(chains) + ";" + cat,
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "16", "-preset", "slow", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", str(dest)], check=True)
    dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(dest)],
                         capture_output=True, text=True).stdout.strip()
    print(dest, f"{float(dur):.2f} s, {len(IDS)} clips")


if __name__ == "__main__":
    for step in sys.argv[1:] or ["frames", "reel"]:
        {"frames": frames, "reel": reel}[step]()
