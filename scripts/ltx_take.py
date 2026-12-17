"""LTX-2.3 face takes for the verse clips, image and audio to video (production log 41): a clip config's faces with
"engine": "ltx" get their take from LTX-2.3 instead of LongCat-Video-Avatar, where the take asks for a gesture LongCat
will not make (human interventions 32: someone visibly snapping on verse 8's snaps; LongCat's two takes held the hand
at the chest and never snapped). The take goes where lipsync_faces.py looks for it, so its --takes-only run (which
skips takes that exist) adds the mattes and props, and --composite-only lays it in like any face take.

The graph is chapter-one's scripts/clips.py (from Sitting On It's and Sugar Push's ltx_graph; same author, MIT): the
distilled checkpoint, one stage, KSampler 8 steps at CFG 1, the plate crop pinned as the first frame
(LTXVImgToVideoInplace, strength 1), or a face's "start" image instead (scripts/snap_start.py: the snapper's hand
already raised in the snapping pose, since from the plate LTX raised it as an open palm). A face's "guide" adds the
union-control IC-LoRA with scripts/snap_guide.py's guide video, held only inside its mask (LTXVAddGuide's
attention mask), as Sugar Push's scripts/m4_look.py: the snapping hand's edges, from the human's own snaps. A face's
"end" (a strength) guides the last frame back to the first (LTXVAddGuide, frame_idx -1, as chapter-one's 'loop' and
Sugar Push's crowd_take with its IC guide): the guided snappers' takes pushed in on him by 21-31% over 7 s, and the
composite aligns takes by a shift only. Instead of an empty audio latent, the face's drive (lipsync_faces.cut) is
encoded by the model's audio VAE and frozen (SetLatentNoiseMask with a zero mask), as in the A2V example workflow of
ComfyUI-LTXVideo @44c8a36 (example_workflows/2.5): the video is generated to the song, not the song to the video.
LTX needs 8k+1 frames and sides in steps of 32: the take runs to the next 8k+1 frames (the audio's tail beyond the clip
is left for the model to fill; the composite uses the clip's frames only), and verse_clips.py gives an "ltx" face a
crop whose scaled sides are steps of 32.

Outputs: <out>/<face>_s<seed>.mp4 (with the drive as its sound, for review), <out>/<face>_crop.png; the prompt
verbatim in log/prompts/lipsync/<tag>_<face>.txt and a row in log/prompts/lipsync.md, as lipsync_faces.py's takes.
Usage: .venv/bin/python -I scripts/ltx_take.py --config config/lipsync_verse/<id>.json [--seed 1225]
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
import lipsync_faces as lf  # noqa: E402
import lipsync_test as lt  # noqa: E402

MODEL = {"ckpt": "ltx-2.3-22b-distilled-fp8.safetensors", "text_encoder": "gemma_3_12B_it_fp4_mixed.safetensors",
         "steps": 8, "cfg": 1.0, "sampler": "euler_ancestral", "scheduler": "linear_quadratic",
         "ic_lora": "ltx-2.3-22b-ic-lora-union-control-ref0.5.safetensors"}
NEGATIVE = "blurry, distorted hands, extra fingers, text, watermark"  # without effect at CFG 1, as in chapter-one


class G:
    def __init__(self):
        self.g, self.n = {}, 0

    def add(self, cls, **inputs):
        self.n += 1
        self.g[str(self.n)] = {"class_type": cls, "inputs": inputs}
        return str(self.n)


def o(k, i=0):
    return [k, i]


def graph(prompt, image, audio, seed, w, h, n, prefix, guide=None, guide_mask=None, guide_strength=1.0, ic_strength=1.0,
          end=None):
    assert (n - 1) % 8 == 0 and w % 32 == 0 and h % 32 == 0, (n, w, h)
    g, M = G(), MODEL
    ck = g.add("CheckpointLoaderSimple", ckpt_name=M["ckpt"])
    model = o(ck)
    if guide:  # the union-control IC-LoRA, as Sugar Push's scripts/m4_look.py wires it (same author, MIT)
        ic = g.add("LoraLoaderModelOnly", model=o(ck), lora_name=M["ic_lora"], strength_model=ic_strength)
        model, icp = o(ic), g.add("GetICLoRAParameters", iclora_model=o(ic))
    te = g.add("LTXAVTextEncoderLoader", text_encoder=M["text_encoder"], ckpt_name=M["ckpt"], device="default")
    pos = g.add("CLIPTextEncode", text=prompt, clip=o(te))
    neg = g.add("CLIPTextEncode", text=NEGATIVE, clip=o(te))
    cond = g.add("LTXVConditioning", positive=o(pos), negative=o(neg), frame_rate=float(lf.FPS))
    p, ng, vae = o(cond, 0), o(cond, 1), o(ck, 2)
    lat = o(g.add("EmptyLTXVLatentVideo", width=w, height=h, length=n, batch_size=1))
    lat = o(g.add("LTXVImgToVideoInplace", vae=vae, image=o(g.add("LoadImage", image=image)), latent=lat,
                  strength=1.0, bypass=False))
    if guide:  # a guide video (edges), held only where its mask is white
        frames = o(g.add("GetVideoComponents", video=o(g.add("LoadVideo", file=guide))))
        kw = dict(positive=p, negative=ng, vae=vae, latent=lat, image=frames, frame_idx=0, strength=guide_strength,
                  iclora_parameters=o(icp))
        if guide_mask:
            mframes = o(g.add("GetVideoComponents", video=o(g.add("LoadVideo", file=guide_mask))))
            kw["attention_mask"] = o(g.add("ImageToMask", image=mframes, channel="red"))
        ag = g.add("LTXVAddGuide", **kw)
        p, ng, lat = o(ag, 0), o(ag, 1), o(ag, 2)
    if end:  # the last frame guided back to the first (chapter-one's 'loop'; Sugar Push's crowd_take with its IC guide)
        ag = g.add("LTXVAddGuide", positive=p, negative=ng, vae=vae, latent=lat, image=o(g.add("LoadImage", image=image)),
                   frame_idx=-1, strength=end)
        p, ng, lat = o(ag, 0), o(ag, 1), o(ag, 2)
    avae = g.add("LTXVAudioVAELoader", ckpt_name=M["ckpt"])
    sound = g.add("LoadAudio", audio=audio)
    enc = g.add("LTXVAudioVAEEncode", audio=o(sound), audio_vae=o(avae))
    frozen = g.add("SetLatentNoiseMask", samples=o(enc), mask=o(g.add("SolidMask", value=0.0, width=1024, height=1024)))
    av = g.add("LTXVConcatAVLatent", video_latent=lat, audio_latent=o(frozen))
    ks = g.add("KSampler", model=model, seed=seed, steps=M["steps"], cfg=M["cfg"], sampler_name=M["sampler"],
               scheduler=M["scheduler"], positive=p, negative=ng, latent_image=o(av), denoise=1.0)
    sep = g.add("LTXVSeparateAVLatent", av_latent=o(ks))
    crop = g.add("LTXVCropGuides", positive=p, negative=ng, latent=o(sep, 0))
    dec = g.add("VAEDecodeTiled", samples=o(crop, 2), vae=vae, tile_size=768, overlap=64, temporal_size=4096,
                temporal_overlap=64)
    vid = g.add("CreateVideo", images=o(dec), fps=float(lf.FPS), audio=o(sound))
    save = g.add("SaveVideo", video=o(vid), filename_prefix=prefix, format="auto", codec="auto")
    return g.g, save


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--seed", type=int, default=json.load(open("config/seeds.json"))["main"])
    a = ap.parse_args()
    cfg = json.load(open(a.config))
    c = cfg["clip"]
    out_dir = lf.FACES / cfg["out"]
    plate = Image.open(cfg["plate"]).convert("RGB")
    n = int(round((c["end"] - c["start"]) * lf.FPS))
    n = -(-(n - 1) // 8) * 8 + 1  # the next 8k+1
    for face in [f for f in cfg["faces"] if f.get("engine") == "ltx"]:
        dest = out_dir / f"{face['name']}_s{a.seed}.mp4"
        if dest.exists():
            continue
        x0, y0, x1, y1 = face["crop"]
        s = face.get("scale", 2)
        size = [int(round((x1 - x0) * s)), int(round((y1 - y0) * s))]
        crop_path = out_dir / f"{face['name']}_crop.png"
        if face.get("start"):  # a start frame made for it (scripts/snap_start.py: the snapper's hand already raised)
            Image.open(face["start"]).convert("RGB").resize(tuple(size), Image.LANCZOS).save(crop_path)
        else:
            plate.crop((x0, y0, x1, y1)).resize(tuple(size), Image.LANCZOS).save(crop_path)
        audio = lf.cut(face["drive"], c, lf.CLIPS / f"lipsync_{c['id']}_{face['name']}.wav")
        tag = lf.out_tag(out_dir)
        gk = {}
        if face.get("guide"):  # scripts/snap_guide.py's guide and its mask
            gk = dict(guide=lt.stage_input(out_dir / f"{face['name']}_guide.mp4", f"{tag}_{face['name']}_guide.mp4"),
                      guide_mask=lt.stage_input(out_dir / f"{face['name']}_guide_mask.mp4",
                                                f"{tag}_{face['name']}_guide_mask.mp4"),
                      guide_strength=face["guide"].get("strength", 1.0), ic_strength=face["guide"].get("ic", 1.0))
        if face.get("end"):  # the last frame guided back to the start frame, at this strength
            gk["end"] = float(face["end"])
        g, save = graph(face["prompt"], lt.stage_input(crop_path, crop_path.name), lt.stage_input(audio, audio.name),
                        a.seed, size[0], size[1], n, f"tm/lipsync/{tag}_{dest.stem}", **gk)
        outputs, secs = cc.run(g, timeout=7200)
        vid = next(v for k, vs in outputs[save].items() if k in ("images", "videos", "gifs") for v in vs)
        cc.download(vid, dest)
        label = f"{face['name']}, LTX-2.3" + (f", union-control IC-LoRA on {face['name']}_guide.mp4 (strength "
                                              f"{gk['guide_strength']}, IC {gk['ic_strength']})" if "guide" in gk else "")
        label += f", the last frame guided back to the first (strength {gk['end']})" if gk.get("end") else ""
        (lt.PROMPTS / f"{tag}_{face['name']}.txt").write_text(face["prompt"] + "\n")
        when = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
        with open(lt.LOG, "a") as f:
            f.write(f"| {tag}_{dest.stem} ({label}; {n} frames, audio frozen) | {c['start']:.2f}–{c['end']:.2f} | {a.seed} | "
                    f"{size[0]}×{size[1]} | `{crop_path}` | `{dest}` | {secs:.1f} | {when} |\n")
        print(f"{tag} {dest.stem} (LTX-2.3): {dest} ({secs:.1f} s)", flush=True)


if __name__ == "__main__":
    main()
