"""Per-face lip sync for a group shot (human interventions 10): the node pack drives one voice track per take, so a group
plate is made of several LongCat takes composited.

1. The base take: the whole plate, driven by the config's "base" stems (the backing vocals: the carolers who sing the
   backing part sing with it, and rest when it rests).
2. A take per face in "faces": a crop of the plate around that face (in plate pixels, scaled up by "scale" for the
   model), driven by that face's own stems (the lead's face by the lead vocal).
3. The composite: each face take is scaled back to its crop and laid over the base inside a feathered ellipse (plate
   pixels: centre x, centre y, radius x, radius y), so outside the ellipse everything is the base take's.

Takes go to assets/gen/lipsync/faces/<clip id>/ (base_s<seed>.mp4, <face>_s<seed>.mp4, the crops as PNG, and the
composite comp_s<seed>.mp4 with comp_s<seed>_song.mp4, the song muxed in); prompts verbatim in log/prompts/lipsync/,
one row per take in log/prompts/lipsync.md. Existing takes are skipped, so the same command resumes a stopped batch;
the composite is CPU-only and is redone with --composite-only.
Usage: .venv/bin/python -I scripts/lipsync_faces.py --config config/lipsync_faces.json [--seed 1225] [--composite-only]
       (the takes inside scripts/comfy_batch.sh: one process, one job at a time)
"""
import argparse
import datetime
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).parent))
import comfy_client as cc  # noqa: E402
import lipsync_test as lt  # noqa: E402

CLIPS = Path("audio/test")
FPS = 25


def cut(stems, c, dest):
    """The clip of the sum of the given stems, 24-bit WAV."""
    if not dest.exists():
        x = None
        for src in stems:
            info = sf.info(src)
            y, sr = sf.read(src, start=round(c["start"] * info.samplerate), stop=round(c["end"] * info.samplerate),
                            dtype="float32", always_2d=True)
            x = y if x is None else x + y
        sf.write(dest, np.clip(x, -1, 1), sr, subtype="PCM_24")
    return dest


def frames(video):
    probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                            "-of", "csv=p=0", str(video)], capture_output=True, text=True, check=True).stdout
    w, h = (int(x) for x in probe.strip().split(",")[:2])
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)


def take(cfg, image_path, audio_path, prompt, size, seed, dest, label):
    if dest.exists():
        return
    c = cfg["clip"]
    image = lt.stage_input(image_path, Path(image_path).name)
    audio = lt.stage_input(audio_path, Path(audio_path).name)
    w, h = size
    stem = dest.stem
    outputs, secs = cc.run(lt.graph(prompt, image, audio, seed, w, h, f"tm/lipsync/{c['id']}_{stem}"), timeout=7200)
    vid = next(v for vs in outputs["save"].values() if isinstance(vs, list) for v in vs if isinstance(v, dict))
    cc.download(vid, dest)
    (lt.PROMPTS / f"{c['id']}_{label}.txt").write_text(prompt + "\n")
    when = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
    with open(lt.LOG, "a") as f:
        f.write(f"| {c['id']}_{stem} ({label}) | {c['start']:.2f}–{c['end']:.2f} | {seed} | {w}×{h} | `{image_path}` | "
                f"`{dest}` | {secs:.1f} | {when} |\n")
    print(f"{c['id']} {stem}: {dest} ({secs:.1f} s)", flush=True)


def mask(shape, ellipse, feather):
    h, w = shape
    cx, cy, rx, ry = ellipse
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=255)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(feather)), np.float32)[..., None] / 255.0


def composite(cfg, out_dir, seed):
    c = cfg["clip"]
    base = frames(out_dir / f"base_s{seed}.mp4").copy()
    n, H, W, _ = base.shape
    for face in cfg["faces"]:
        ft = frames(out_dir / f"{face['name']}_s{seed}.mp4")
        x0, y0, x1, y1 = face["crop"]
        a = mask((H, W), face["ellipse"], face.get("feather", 10))[y0:y1, x0:x1]
        n = min(n, len(ft))
        for i in range(n):
            f = np.asarray(Image.fromarray(ft[i]).resize((x1 - x0, y1 - y0), Image.LANCZOS), np.float32)
            region = base[i, y0:y1, x0:x1].astype(np.float32) * (1 - a) + f * a
            base[i, y0:y1, x0:x1] = np.clip(region + 0.5, 0, 255).astype(np.uint8)
    dest = out_dir / f"comp_s{seed}.mp4"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "14", "-preset", "slow",
                          "-pix_fmt", "yuv420p", str(dest)], stdin=subprocess.PIPE)
    p.stdin.write(base[:n].tobytes())
    p.stdin.close()
    p.wait()
    song = cut([cfg["song"]], c, CLIPS / f"lipsync_{c['id']}_song.wav")
    lt.with_song(dest, song, out_dir / f"comp_s{seed}_song.mp4")
    print(f"composite: {dest} ({n} frames)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--seed", type=int, default=json.load(open("config/seeds.json"))["main"])
    ap.add_argument("--composite-only", action="store_true")
    a = ap.parse_args()
    cfg = json.load(open(a.config))
    lt.CFG = cfg  # lt.graph reads the model files from it
    c = cfg["clip"]
    out_dir = Path("assets/gen/lipsync/faces") / c["id"]
    out_dir.mkdir(parents=True, exist_ok=True)
    CLIPS.mkdir(parents=True, exist_ok=True)
    lt.PROMPTS.mkdir(parents=True, exist_ok=True)
    if not a.composite_only:
        base_audio = cut(cfg["base"]["drive"], c, CLIPS / f"lipsync_{c['id']}_base.wav")
        take(cfg, cfg["plate"], base_audio, cfg["base"]["prompt"], cfg["base"]["size"], a.seed,
             out_dir / f"base_s{a.seed}.mp4", "base")
        plate = Image.open(cfg["plate"]).convert("RGB")
        for face in cfg["faces"]:
            x0, y0, x1, y1 = face["crop"]
            s = face.get("scale", 2)
            crop_path = out_dir / f"{face['name']}_crop.png"
            plate.crop((x0, y0, x1, y1)).resize(((x1 - x0) * s, (y1 - y0) * s), Image.LANCZOS).save(crop_path)
            audio = cut(face["drive"], c, CLIPS / f"lipsync_{c['id']}_{face['name']}.wav")
            take(cfg, crop_path, audio, face["prompt"], [(x1 - x0) * s, (y1 - y0) * s], a.seed,
                 out_dir / f"{face['name']}_s{a.seed}.mp4", face["name"])
    composite(cfg, out_dir, a.seed)


if __name__ == "__main__":
    main()
