"""M2 lip-sync test, candidate 1: LongCat-Video-Avatar 1.6 (int8 ConvRot, the distilled 8-step path) via ComfyUI.

The test line is cut from the take (config/lipsync.json "clip": song seconds) twice: from the lead stem, which drives
the mouth, and from the song, for review. The C2 still is the start image. Each run (a size) makes one take per seed
with the node pack's "LongCat Avatar Video (distilled, 8 steps)" node (decisions 3): segment n of a take draws its
noise from seed + n. Outputs assets/gen/lipsync/longcat/<run>_s<seed>.mp4 (the lead stem muxed in, as the node makes
it) and <run>_s<seed>_song.mp4 (the same picture with the song); the prompt verbatim in log/prompts/lipsync/, one row
per take in log/prompts/lipsync.md. Existing takes are skipped, so the same command resumes a stopped batch.
A run with "gate": true drives the mouth from the lead clip silenced outside the clip's "voice" span (song seconds, read
off the stem's level), with 20 ms fades, as the Claudia recipe cuts its sung takes' vocal: the stem's breaths and tails
between lines are not left to the model.
A config with "drive" (a list of stems) drives the mouth from their sum instead of "lead_stem": the group take of the
four from the front (config/lipsync_front.json) is driven by the lead and backing vocals together.
Usage: .venv/bin/python -I scripts/lipsync_test.py [run ...] [--seeds 1225,1226] [--config config/lipsync.json]
       (run inside scripts/comfy_batch.sh: one process, one job at a time)
"""
import argparse
import datetime
import json
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

sys.path.insert(0, str(Path(__file__).parent))
import comfy_client as cc  # noqa: E402

CONFIG = sys.argv[sys.argv.index("--config") + 1] if "--config" in sys.argv else "config/lipsync.json"
CFG = json.load(open(CONFIG))
SEEDS = json.load(open("config/seeds.json"))["lipsync_test"]
OUT, PROMPTS, LOG = Path("assets/gen/lipsync/longcat"), Path("log/prompts/lipsync"), Path("log/prompts/lipsync.md")
CLIPS = Path("audio/test")
COMFY_INPUT = Path.home() / "ComfyUI/input"


def cut_clips():
    """The test line from the lead stem and from the song, 24-bit WAV at the take's rate."""
    c = CFG["clip"]
    CLIPS.mkdir(parents=True, exist_ok=True)
    out = {}
    for name, srcs in (("lead", CFG.get("drive", [CFG.get("lead_stem")])), ("song", [CFG["song"]])):
        dest = CLIPS / f"lipsync_{c['id']}_{name}.wav"
        if not dest.exists():
            x = None
            for src in srcs:
                info = sf.info(src)
                y, sr = sf.read(src, start=round(c["start"] * info.samplerate), stop=round(c["end"] * info.samplerate),
                                dtype="float32", always_2d=True)
                x = y if x is None else x + y
            sf.write(dest, np.clip(x, -1, 1), sr, subtype="PCM_24")
        out[name] = dest
    if "voice" in c:
        dest = CLIPS / f"lipsync_{c['id']}_lead_gated.wav"
        if not dest.exists():
            x, sr = sf.read(out["lead"], dtype="float32", always_2d=True)
            a, b = (round((t - c["start"]) * sr) for t in c["voice"])
            f = round(0.02 * sr)
            g = np.zeros(len(x), np.float32)
            g[a:b] = 1.0
            g[a:a + f] = np.linspace(0, 1, f)
            g[b - f:b] = np.linspace(1, 0, f)
            sf.write(dest, x * g[:, None], sr, subtype="PCM_24")
        out["lead_gated"] = dest
    return out


def stage_input(path, name):
    """Copy a file into ComfyUI's input folder under a project prefix; returns the name the loaders use."""
    dest = COMFY_INPUT / f"twelve-months_{name}"
    shutil.copyfile(path, dest)
    return dest.name


def graph(prompt, image, audio, seed, w, h, prefix):
    m = CFG["model"]
    return {
        "model": {"class_type": "LongCatAvatarModelLoader", "inputs": {"unet_name": m["unet"]}},
        "clip": {"class_type": "CLIPLoader", "inputs": {"clip_name": m["clip"], "type": "wan", "device": "default"}},
        "text": {"class_type": "CLIPTextEncode", "inputs": {"text": prompt, "clip": ["clip", 0]}},
        "vae": {"class_type": "VAELoader", "inputs": {"vae_name": m["vae"]}},
        "image": {"class_type": "LoadImage", "inputs": {"image": image}},
        "audio": {"class_type": "LoadAudio", "inputs": {"audio": audio}},
        "whisper": {"class_type": "AudioEncoderLoader", "inputs": {"audio_encoder_name": m["audio_encoder"]}},
        "features": {"class_type": "LongCatAvatarAudioEncode", "inputs": {"audio_encoder": ["whisper", 0], "audio": ["audio", 0]}},
        "video": {"class_type": "LongCatAvatarVideo",
                  "inputs": {"model": ["model", 0], "positive": ["text", 0], "vae": ["vae", 0],
                             "audio_features": ["features", 0], "audio": ["audio", 0],
                             "dmd_lora": m["dmd_lora"], "opsd_lora": m["opsd_lora"], "seed": seed,
                             "width": w, "height": h, "start_image": ["image", 0], "max_segments": 0,
                             "sampler_name": "euler", "mix_steps": 4, "mix_alpha": 1.0, "ref_img_index": 10,
                             "encoder": "auto"}},
        "save": {"class_type": "SaveVideo", "inputs": {"video": ["video", 0], "filename_prefix": prefix,
                                                      "format": "auto", "codec": "auto"}},
    }


def with_song(video, song, dest):
    """The take's picture with the song's audio instead of the lead stem (video stream copied)."""
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-i", str(song), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", str(dest)], check=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", nargs="*")
    ap.add_argument("--seeds")
    ap.add_argument("--config")
    a = ap.parse_args()
    runs = [r for r in CFG["runs"] if not a.runs or r["name"] in a.runs]
    seeds = [int(s) for s in a.seeds.split(",")] if a.seeds else SEEDS
    clips = cut_clips()
    m, c = CFG["model"], CFG["clip"]
    PROMPTS.mkdir(parents=True, exist_ok=True)
    if not LOG.exists():
        LOG.write_text(
            "# Lip-sync test: prompts and takes\n\nAppend-only: every take, kept or rejected. LongCat-Video-Avatar 1.6 "
            f"through the ComfyUI node pack ComfyUI-LongCat-Avatar (decisions 3): transformer `{m['unet']}`, LoRAs "
            f"`{m['dmd_lora']}` and `{m['opsd_lora']}`, text encoder `{m['clip']}`, VAE `{m['vae']}`, audio encoder "
            f"`{m['audio_encoder']}`; the distilled node: 8 steps, euler, cfg 1, mix_steps 4, mix_alpha 1.0, "
            "ref_img_index 10; 25 fps, 93-frame segments continuing from 13. Prompts verbatim in "
            "`log/prompts/lipsync/<clip>.txt`; seeds from `config/seeds.json`.\n\n"
            "| Take | Clip (song s) | Seed | Size | Still | Output | Seconds | When |\n"
            "| --- | --- | --- | --- | --- | --- | --- | --- |\n")
    (PROMPTS / f"{c['id']}.txt").write_text(CFG["prompt"] + "\n")
    image = stage_input(CFG["still"], Path(CFG["still"]).name)
    for run in runs:
        w, h = run["size"]
        lead = clips["lead_gated" if run.get("gate") else "lead"]
        audio = stage_input(lead, lead.name)
        for seed in seeds:
            stem = f"{c['id']}_{run['name']}_s{seed}"
            dest = OUT / f"{stem}.mp4"
            if dest.exists():
                continue
            outputs, secs = cc.run(graph(CFG["prompt"], image, audio, seed, w, h, f"tm/lipsync/{stem}"), timeout=7200)
            vid = next(v for vs in outputs["save"].values() if isinstance(vs, list) for v in vs if isinstance(v, dict))
            cc.download(vid, dest)
            with_song(dest, clips["song"], OUT / f"{stem}_song.mp4")
            when = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
            with open(LOG, "a") as f:
                f.write(f"| {stem} | {c['start']:.2f}–{c['end']:.2f}{' (gated)' if run.get('gate') else ''} | {seed} | {w}×{h} | `{CFG['still']}` | `{dest}` | "
                        f"{secs:.1f} | {when} |\n")
            print(f"{stem}: {dest} ({secs:.1f} s)", flush=True)


if __name__ == "__main__":
    main()
