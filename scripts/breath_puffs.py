"""Breath puffs on a lip-sync composite, for comparing (human interventions 17): a caroler whose part LongCat cannot
animate (the bass, the percussion: production logs 16 and 17) keeps lips closed, and a puff of cold breath leaves the
mouth on each of the part's notes or hits. A prototype only, in Python: the film's breath clouds are the brief's
code layer (Remotion, M5), one emitter per caroler driven by that caroler's part.

Per --puff caroler:drive (a drive named in config/verse_clips.json), the drive's clip is cut from the song's stems,
its onsets found (librosa, on a 5 ms envelope, at least 150 ms apart or the spec's gap in seconds; strength from the
envelope, scaled so the strongest hit is 1 and the weakest kept is no less than 0.4), and at each onset a
puff starts at the caroler's mouth (the config's "mouths"): a few soft overlapping blobs, warm white as if lit by the
lantern from below, growing from 10 to 46 plate px over 1.2 s, drifting 70 to 110 px to the darker side of the face and then about 30 px up (straight up, it smudged the face), swelling as it leaves the mouth, densest about halfway, broken by a rising noise field into wisps, and fading
out. Randomness from config/seeds.json main.
Writes <video stem>_puffs.mp4 beside the video, and _puffs_song.mp4 with the song.
Usage: .venv/bin/python -I scripts/breath_puffs.py --config config/lipsync_verse/<id>.json --video V [--puff copilot:bass:0.35 [--puff oss:perc]]
       (caroler:drive[:gap]: the bass's notes are long, and at 0.15 s its swells inside a note count as onsets)
"""
import argparse
import json
import subprocess
from pathlib import Path

import librosa
import numpy as np
import soundfile as sf
from scipy import ndimage

FPS = 25
LIFE, R0, R1, RISE = 1.2, 10.0, 46.0, 30.0
WARM = np.array([238, 240, 246], np.float32)  # cool white: warm white vanished against the lantern-lit skin


def frames(video):
    probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                            "-of", "csv=p=0", str(video)], capture_output=True, text=True, check=True).stdout
    w, h = (int(x) for x in probe.strip().split(",")[:2])
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)


def onsets(paths, start, end, gap=0.15):
    x = None
    for p in paths:
        info = sf.info(p)
        y, sr = sf.read(p, start=round(start * info.samplerate), stop=round(end * info.samplerate), dtype="float32",
                        always_2d=True)
        x = y.mean(1) if x is None else x + y.mean(1)
    hop = sr // 200
    n = len(x) // hop
    env = np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1))
    env = env / (np.percentile(env, 99) + 1e-9)
    hits = librosa.onset.onset_detect(onset_envelope=np.maximum(0, np.diff(env, prepend=env[0])), sr=sr,
                                      hop_length=hop, wait=round(gap * 200), units="frames")
    hits = [(h * hop / sr, float(env[min(n - 1, h + 6)])) for h in hits if env[min(n - 1, h + 6)] > 0.1]
    top = max((s for _, s in hits), default=1.0)
    return [(t, 0.4 + 0.6 * s / top) for t, s in hits]  # every hit shows; the strongest the most


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--video", required=True)
    ap.add_argument("--puff", action="append", help="caroler:drive[:gap]; default: the config's \"puffs\"")
    a = ap.parse_args()
    cfg = json.load(open(a.config))
    drives = json.load(open("config/verse_clips.json"))["drives"]
    rng = np.random.default_rng(json.load(open("config/seeds.json"))["main"])
    c = cfg["clip"]
    fr = frames(a.video).astype(np.float32)
    n, H, W, _ = fr.shape
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    puffs = []
    for spec in a.puff or cfg["puffs"]:
        who, drive, *gap = spec.split(":")
        mx, my = cfg["mouths"][who][0] * W, cfg["mouths"][who][1] * H
        # the puffs drift to the darker side of the face (first frame, 60-120 px out, mouth height -60 to +10 px):
        # white breath does not show against bright snow
        lum = fr[0].mean(axis=2)
        ys = slice(max(0, int(my) - 60), int(my) + 10)
        dark = [lum[ys, max(0, int(mx) - 120):max(0, int(mx) - 60)].mean(), lum[ys, int(mx) + 60:int(mx) + 120].mean()]
        toward = -1 if dark[0] < dark[1] else 1
        for t, s in onsets(drives[drive], c["start"], c["end"], float(gap[0]) if gap else 0.15):
            blobs = [(rng.normal(0, 4), rng.normal(0, 3), rng.uniform(0.6, 1.0)) for _ in range(4)]
            puffs.append((t, s, mx, my + 6, toward * rng.uniform(70, 110), blobs))  # out to one side, then up; it swells as it leaves the mouth (strongest at birth, it read as a smear on the lips)
        print(f"{who} on {drive}: {sum(1 for p in puffs if p[2] == mx)} puffs")
    # wisps: a soft noise field (features about 12 px) that rises through the puffs, so they read as vapour, not haze
    wisp = ndimage.gaussian_filter(rng.standard_normal((H * 2, W)).astype(np.float32), 6)
    wisp = np.clip(0.5 + wisp / (4 * wisp.std()), 0, 1)
    out = fr.copy()
    for i in range(n):
        t = i / FPS
        alpha = np.zeros((H, W), np.float32)
        for t0, s, mx, my, side, blobs in puffs:
            age = t - t0
            if not 0 <= age < LIFE:
                continue
            k = age / LIFE
            r = R0 + (R1 - R0) * k ** 0.5
            cx, cy = mx + side * k ** 0.7, my - RISE * k ** 1.5  # sideways first, rising as it slows
            for bx, by, ba in blobs:
                d2 = (xx - cx - bx * (1 + 3 * k)) ** 2 + (yy - cy - by * (1 + 3 * k)) ** 2
                alpha = np.maximum(alpha, 0.85 * s * ba * np.sin(np.pi * k ** 0.85) ** 1.5 * np.exp(-d2 / (2 * (r * 0.6) ** 2)))
        alpha *= 0.35 + 1.3 * wisp[H - (i * 2) % H:2 * H - (i * 2) % H]
        alpha = np.clip(alpha, 0, 0.85)
        out[i] = out[i] * (1 - alpha[..., None]) + WARM * alpha[..., None]
    video = Path(a.video)
    dest = video.with_name(video.stem + "_puffs.mp4")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r",
                          str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "14", "-preset", "slow", "-pix_fmt", "yuv420p",
                          str(dest)], stdin=subprocess.PIPE)
    p.stdin.write(np.clip(out + 0.5, 0, 255).astype(np.uint8).tobytes())
    p.stdin.close()
    p.wait()
    song = Path("audio/test") / f"lipsync_{c['id']}_song.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(dest), "-i", str(song), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest",
                    str(dest.with_name(dest.stem + "_song.mp4"))], check=True)
    print(f"{dest} ({n} frames, {len(puffs)} puffs)")


if __name__ == "__main__":
    main()
