"""Does each face's mouth follow its drive? A measure for the agent, who cannot watch motion (human interventions 14).

For each caroler in the config's "mouths" (plate fractions of the mouth's centre), per frame of the take: openness, the
darkness of the darkest tenth of the mouth's centre (36x20 plate px: the open mouth's cavity; a mean darkness counts a
smile's teeth as a closed mouth), normalised over the take. On faces_v11b each face matched its own drive best this
way: the three on the backing +0.63 to +0.69. For each stem in STEMS, the clip's loudness per frame (RMS over 40 ms, in dB, floored at
-60). The Pearson correlation of openness with each stem's loudness, at the best lag from 6 frames before to 6 after
(a positive lag: the mouth follows the sound), in a table; and a sheet per take: each face's mouth every 2nd frame,
with its openness and its own drive's loudness drawn under them.
Writes review/m4/<out>_<comp>_mouths.jpg (<out>: the config's takes folder, "/" as "_"; by default the clip id) and prints the table (markdown).
Usage: .venv/bin/python -I scripts/mouth_drive.py --config config/lipsync_verse/<id>.json [--seed 1225] [--video path]
"""
import argparse
import json
import subprocess
from pathlib import Path

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont

FPS = 25
STEMS = {"lead": ["audio/stems/suno/0 Lead Vocals.wav"], "backing": ["audio/stems/suno/1 Backing Vocals.wav"],
         "bass": ["audio/stems/suno/3 Bass.wav"], "sib": ["audio/stems/derived/sibilance_lead_backing.wav"],
         "perc": ["audio/stems/suno/2 Drums.wav", "audio/stems/suno/6 Percussion.wav"],
         "bass8va": ["audio/stems/derived/bass_8va.wav"], "pvoice": ["audio/stems/derived/perc_voice.wav"],
         "bsib": ["audio/stems/suno/3 Bass.wav", "audio/stems/derived/sibilance_lead_backing.wav"],
         "psyll": ["audio/stems/derived/perc_syll.wav"]}
F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14)


def frames(video):
    probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                            "-of", "csv=p=0", str(video)], capture_output=True, text=True, check=True).stdout
    w, h = (int(x) for x in probe.strip().split(",")[:2])
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)


def loudness(paths, start, n):
    x = None
    for p in paths:
        info = sf.info(p)
        y, sr = sf.read(p, start=round(start * info.samplerate), stop=round((start + n / FPS + 0.1) * info.samplerate),
                        dtype="float32", always_2d=True)
        y = y.mean(1)
        x = y if x is None else x[:len(y)] + y[:len(x)]
    win = round(0.04 * sr)
    out = []
    for i in range(n):
        c = round(i / FPS * sr + sr / FPS / 2)
        seg = x[max(0, c - win // 2):c + win // 2]
        out.append(max(-60.0, 20 * np.log10(np.sqrt((seg ** 2).mean()) + 1e-9)))
    return np.array(out)


def best_corr(a, b, max_lag=6):
    best = (0.0, 0)
    for lag in range(-max_lag, max_lag + 1):  # lag > 0: a (the mouth) at frame i + lag follows b at frame i
        x, y = (a[lag:], b[:len(b) - lag]) if lag >= 0 else (a[:lag], b[-lag:])
        if np.std(x) > 1e-6 and np.std(y) > 1e-6:
            r = float(np.corrcoef(x, y)[0, 1])
            if abs(r) > abs(best[0]):
                best = (r, lag)
    return best


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--seed", type=int, default=1225)
    ap.add_argument("--video")
    a = ap.parse_args()
    cfg = json.load(open(a.config))
    c = cfg["clip"]
    comp = cfg.get("comp", "comp")
    video = Path(a.video) if a.video else Path("assets/gen/lipsync/faces") / cfg.get("out", c["id"]) / f"{comp}_s{a.seed}.mp4"
    fr = frames(video)
    n, H, W, _ = fr.shape
    drive_of = {f.get("caroler", f["name"]): f["drive"] for f in cfg.get("faces", [])}
    loud = {k: loudness(v, c["start"], n) for k, v in STEMS.items() if all(Path(p).exists() for p in v)}
    rows, table = [], []
    for name, (fx, fy) in cfg["mouths"].items():
        cx, cy = round(fx * W), round(fy * H)
        lum = np.percentile(fr[:, cy - 10:cy + 10, cx - 18:cx + 18].astype(np.float32).mean(3).reshape(n, -1), 10, axis=1)
        open_ = -(lum - lum.mean()) / (lum.std() + 1e-6)
        corr = {k: best_corr(open_, v) for k, v in loud.items()}
        drive = drive_of.get(name, cfg["base"]["drive"])
        paths = [d["path"] if isinstance(d, dict) else d for d in drive]  # a gated drive (verse_clips.py "parts") is its stems'
        own = next((k for k, v in STEMS.items() if v == paths), "+".join(Path(p).stem for p in paths))
        table.append(f"| {name} | {own} | {lum.std():.1f} | " + " | ".join(f"{r:+.2f} ({lag:+d})" for r, lag in corr.values()) + " |")
        thumbs = [Image.fromarray(fr[i, cy - 22:cy + 22, cx - 32:cx + 32]).resize((64, 44)) for i in range(0, n, 2)]
        own_loud = loud.get(own)
        rows.append((name, own, thumbs, open_, own_loud))
    print(f"{video} ({n} frames): correlation of mouth openness with each stem's loudness (best lag, frames)\n")
    print("| Face | Driven by | Cavity s.d. | " + " | ".join(loud) + " |")
    print("| --- | --- | --- | " + " | ".join("---" for _ in loud) + " |")
    print("\n".join(table))
    per_row = 43
    th, plot_h = 44, 60
    lines = -(-len(rows[0][2]) // per_row)
    block = 22 + lines * (th + plot_h + 6)
    sheet = Image.new("RGB", (per_row * 64, 30 + block * len(rows)), (20, 20, 20))
    d = ImageDraw.Draw(sheet)
    d.text((6, 6), f"{video.name}: {c['line']} (song {c['start']:.2f}-{c['end']:.2f} s); every 2nd frame; under each row: "
                   "openness (yellow) and the face's drive's loudness (cyan)", fill=(255, 255, 255), font=F)
    y = 30
    for name, own, thumbs, open_, own_loud in rows:
        d.text((6, y + 2), f"{name}: driven by {own}", fill=(255, 255, 0), font=F)
        y += 22
        for li in range(lines):
            seg = thumbs[li * per_row:(li + 1) * per_row]
            for j, im in enumerate(seg):
                sheet.paste(im, (j * 64, y))
            f0 = li * per_row * 2
            for series, col, lo, hi in ((open_, (255, 220, 0), -3, 3), (own_loud, (0, 220, 255), -60, -10)):
                if series is None:
                    continue
                pts = [(j * 64 / 2 + 16, y + th + plot_h - 4 - (np.clip(series[f0 + j], lo, hi) - lo) / (hi - lo) * (plot_h - 8))
                       for j in range(min(per_row * 2, n - f0))]
                if len(pts) > 1:
                    d.line(pts, fill=col, width=2)
            y += th + plot_h + 6
    dest = Path("review/m4") / f"{cfg.get('out', c['id']).replace('/', '_')}_{comp}_s{a.seed}_mouths.jpg"
    dest.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(dest, quality=88)
    print(f"\nsheet: {dest}")


if __name__ == "__main__":
    main()
