"""M4's shots as LTX-2.3 clips, image to video, from the picked stills (config/shot_clips.json; production log 44): the
sets, the tree, the gifts, the doors, C1, the interlude and the coda (brief, Video generation plan: "LTX-2.3
image-to-video through ComfyUI, from the stills").

The graph is chapter-one's scripts/clips.py (from Sitting On It's and Sugar Push's ltx_graph; same author, MIT), as
this project's ltx_take.py has it: the distilled checkpoint, one stage, KSampler 8 steps at CFG 1, an empty audio latent
(the model is audio-video; the sound is dropped). The still is pinned as the first frame (LTXVImgToVideoInplace); a
clip's "last" (a pick, at "last_strength") guides the last frame (LTXVAddGuide, frame_idx -1): the door from closed to
open, the window from lit to dark, so a change lands where the stills say it ends. A clip's "loop" (a strength) guides
the last frame back to the first instead: LTX pushed in, tilted or pulled the focus on most takes of the locked-off set
shots, and the window states and the opening pan are laid over them in code (production log 44).
Sizes: LTX needs 8k+1 frames and sides in steps of 32, so a 16:9 still is scaled to cover 1280x736 and centred; the
cut crops it to 1280x720. The street (2560x896) runs at 1920x672, its pan made in code at M5.

Inputs: assets/gen/clips/_inputs/<id>.png (and <id>_last.png). Outputs: assets/gen/clips/<id>/<id>_s<seed>.mp4; the
prompt verbatim in log/prompts/clips/<id>.txt and one row a take in log/prompts/clips.md. Seeds: config/seeds.json
"clips". Existing takes are skipped (resumable).
Usage: .venv/bin/python -I scripts/shot_clips.py [id ...] [--group sets|shots|...] [--seeds 1225,1226]
       (inside scripts/comfy_batch.sh)
"""
import argparse
import datetime
import json
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import comfy_client as cc  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
CFG = json.load(open(ROOT / "config/shot_clips.json"))
PICKS = json.load(open(ROOT / "config/picks.json"))["stills"]
SEEDS = json.load(open(ROOT / "config/seeds.json"))["clips"]
OUT, PROMPTS, LOG = ROOT / "assets/gen/clips", ROOT / "log/prompts/clips", ROOT / "log/prompts/clips.md"
FPS = 25
MODEL = {"ckpt": "ltx-2.3-22b-distilled-fp8.safetensors", "text_encoder": "gemma_3_12B_it_fp4_mixed.safetensors",
         "steps": 8, "cfg": 1.0, "sampler": "euler_ancestral", "scheduler": "linear_quadratic"}  # ltx_take.py's


class G:
    def __init__(self):
        self.g, self.n = {}, 0

    def add(self, cls, **inputs):
        self.n += 1
        self.g[str(self.n)] = {"class_type": cls, "inputs": inputs}
        return str(self.n)


def o(k, i=0):
    return [k, i]


def still(ref):
    """A pick's item name, or a path in the repo."""
    if "/" in ref:
        return ROOT / ref
    if ref not in PICKS:
        raise SystemExit(f"{ref} is not picked yet (config/picks.json)")
    return ROOT / "assets/gen/stills" / ref / f"{PICKS[ref]}.png"


def fit(src, size, dest):
    """Scale to cover the clip's size and centre-crop (a 16:9 still loses 14 px a side at 1280x736)."""
    im = Image.open(src).convert("RGB")
    w, h = size
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    dest.parent.mkdir(parents=True, exist_ok=True)
    im.crop((x, y, x + w, y + h)).save(dest)
    return dest


def graph(prompt, seed, n, size, first, last=None, last_strength=0.7, prefix="tm/clip"):
    assert (n - 1) % 8 == 0, f"LTX needs 8k+1 frames, not {n}"
    assert size[0] % 32 == 0 and size[1] % 32 == 0, f"LTX needs sides in steps of 32, not {size}"
    M = MODEL
    g = G()
    ck = g.add("CheckpointLoaderSimple", ckpt_name=M["ckpt"])
    te = g.add("LTXAVTextEncoderLoader", text_encoder=M["text_encoder"], ckpt_name=M["ckpt"], device="default")
    pos = g.add("CLIPTextEncode", text=prompt, clip=o(te))
    neg = g.add("CLIPTextEncode", text=CFG["negative"], clip=o(te))
    cond = g.add("LTXVConditioning", positive=o(pos), negative=o(neg), frame_rate=float(FPS))
    p, ng, vae = o(cond, 0), o(cond, 1), o(ck, 2)
    lat = o(g.add("EmptyLTXVLatentVideo", width=size[0], height=size[1], length=n, batch_size=1))
    lat = o(g.add("LTXVImgToVideoInplace", vae=vae, image=o(g.add("LoadImage", image=first)), latent=lat,
                  strength=1.0, bypass=False))
    if last:
        ag = g.add("LTXVAddGuide", positive=p, negative=ng, vae=vae, latent=lat,
                   image=o(g.add("LoadImage", image=last)), frame_idx=-1, strength=last_strength)
        p, ng, lat = o(ag, 0), o(ag, 1), o(ag, 2)
    avae = g.add("LTXVAudioVAELoader", ckpt_name=M["ckpt"])
    alat = g.add("LTXVEmptyLatentAudio", frames_number=n, frame_rate=FPS, batch_size=1, audio_vae=o(avae))
    av = g.add("LTXVConcatAVLatent", video_latent=lat, audio_latent=o(alat))
    ks = g.add("KSampler", model=o(ck), seed=seed, steps=M["steps"], cfg=M["cfg"], sampler_name=M["sampler"],
               scheduler=M["scheduler"], positive=p, negative=ng, latent_image=o(av), denoise=1.0)
    sep = g.add("LTXVSeparateAVLatent", av_latent=o(ks))
    crop = g.add("LTXVCropGuides", positive=p, negative=ng, latent=o(sep, 0))
    dec = g.add("VAEDecodeTiled", samples=o(crop, 2), vae=vae, tile_size=768, overlap=64, temporal_size=4096,
                temporal_overlap=64)
    vid = g.add("CreateVideo", images=o(dec), fps=float(FPS))
    save = g.add("SaveVideo", video=o(vid), filename_prefix=prefix, format="auto", codec="auto")
    return g.g, save


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ids", nargs="*")
    ap.add_argument("--group")
    ap.add_argument("--seeds")
    a = ap.parse_args()
    PROMPTS.mkdir(parents=True, exist_ok=True)
    M = MODEL
    if not LOG.exists():
        LOG.write_text("# Clips: prompts and takes\n\nAppend-only: every clip, kept or rejected (scripts/shot_clips.py). "
                       f"LTX-2.3: `{M['ckpt']}`, text encoder `{M['text_encoder']}`; {M['steps']} steps, CFG {M['cfg']}, "
                       f"{M['sampler']}, {M['scheduler']}; {FPS} fps; ComfyUI v0.42.1. Prompts verbatim in "
                       "`log/prompts/clips/<id>.txt` (the camera sentence, then the clip's); the negative prompt in "
                       "`config/shot_clips.json` (without effect at CFG 1). Seeds from `config/seeds.json`.\n\n"
                       "| Clip | Seed | Frames | Size | First frame | Last frame (strength) | Output | Seconds | When |\n"
                       "| --- | --- | --- | --- | --- | --- | --- | --- | --- |\n")
    ids = a.ids or [k for k, c in CFG["clips"].items() if not a.group or c.get("group") == a.group]
    for cid in ids:
        c = CFG["clips"][cid]
        size = c.get("size", CFG["size"])
        prompt = c.get("camera", CFG["camera"]) + c["prompt"]
        (PROMPTS / f"{cid}.txt").write_text(prompt + "\n")
        seeds = [int(s) for s in a.seeds.split(",")] if a.seeds else SEEDS[:c.get("takes", CFG["takes"])]
        todo = [s for s in seeds if not (OUT / cid / f"{cid}_s{s}.mp4").exists()]
        if not todo:
            continue
        first = fit(still(c["image"]), size, OUT / "_inputs" / f"{cid}.png")
        last = fit(still(c["last"]), size, OUT / "_inputs" / f"{cid}_last.png") if c.get("last") else None
        fname, lname = cc.upload_image(first), cc.upload_image(last) if last else None
        ls = c.get("last_strength", CFG["last_strength"])
        if c.get("loop"):  # the last frame guided back to the first, so a locked-off shot ends where it began
            last, lname, ls = first, fname, c["loop"]
        for seed in todo:
            dest = OUT / cid / f"{cid}_s{seed}.mp4"
            g, save = graph(prompt, seed, c["frames"], size, fname, lname, ls, f"tm/clips/{cid}_s{seed}")
            outputs, secs = cc.run(g, timeout=7200)
            vid = next(v for k, vs in outputs[save].items() if k in ("images", "videos", "gifs") for v in vs)
            cc.download(vid, dest)
            when = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
            lastcol = "the first (loop, {})".format(ls) if c.get("loop") else f"`{c['last']}` ({ls})" if last else "—"
            with open(LOG, "a") as f:
                f.write(f"| {cid} | {seed} | {c['frames']} | {size[0]}x{size[1]} | `{c['image']}` | {lastcol} | "
                        f"`{dest.relative_to(ROOT)}` | {secs:.1f} | {when} |\n")
            print(f"{cid} seed {seed}: {dest.relative_to(ROOT)} ({secs:.1f} s)", flush=True)


if __name__ == "__main__":
    main()
