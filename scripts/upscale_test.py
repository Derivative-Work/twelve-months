"""The upscaling test (production log 67; human interventions 53: "Suggest some other options for upscaling ... perhaps
local AI upscaling models? This will need to be run prior to any compositing and pan/zooms").

SeedVR2 (ByteDance's one-step video restoration model, Apache-2.0), through ComfyUI v0.42.1's own nodes
(comfy_extras/nodes_seedvr.py) in the graph of Comfy-Org's template "Upscale Video (SeedVR2 3B Int8)", weights
from Comfy-Org/SeedVR2 at a31b4bb: the 3B and the 7B "sharp" models, int8 as in the template. Each test segment is a
49-frame stretch of a source the cut is made from, upscaled x2 before any effect, as the release would need it:
   v05_open  the five carolers lip-synced on "FIVE HUNDREDS!" (1280x720): five faces, the mouths
   v11_open  the lead's close-up on "ten percent a-fail-" (1280x720): one face, large
   g1f_m     the fallen tree with its lanterns (1280x736): fine branches, snow
   street_l  the street plate the opening pans across (1920x672): the signs, the house's siding
Frames -> assets/gen/upscale_test/<segment>/<model>/<model>_<n>.png (the ComfyUI outputs), and beside them the same
frames scaled x2 with Lanczos (the release's own filter) for comparison. Existing outputs are skipped. (The first
run, production log 67, also kept LoadVideo's preview of the input as frame 1, shifting the rest by one: its folders
are in archive/assets/upscale_test_misnumbered/, and the frames were copied again from ComfyUI's output folder.)

Usage: .venv/bin/python -I scripts/upscale_test.py   (inside scripts/comfy_batch.sh)
"""
import json
import subprocess
import sys
import time
import uuid
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import comfy_client as cc  # noqa: E402

SEED = json.load(open("config/seeds.json"))["main"]
OUT = Path("assets/gen/upscale_test")
TMP = OUT / "_in"
FRAMES = 49  # 4n+1, SeedVR2's frame rule
SEGMENTS = {  # id: (file, first frame)
    "v05_open": ("assets/gen/lipsync/faces/verse_05/v05_open/comp_s1225_puffs.mp4", 40),
    "v11_open": ("assets/gen/lipsync/faces/verse_11/v11_open/comp_s1225_puffs.mp4", 60),
    "g1f_m": ("assets/gen/clips/g1f_m/g1f_m_s1227.mp4", 0),
    "street_l": ("assets/gen/clips/street_l/street_l_s1225.mp4", 60),
}
MODELS = {"3b": "seedvr2_3b_int8_convrot.safetensors", "7b_sharp": "seedvr2_7b_sharp_int8_convrot.safetensors"}
VAE = "seedvr2_ema_vae_fp16.safetensors"


def cut(seg, src, first):
    """The segment, losslessly, as the file ComfyUI's LoadVideo reads; and its Lanczos x2 frames."""
    TMP.mkdir(parents=True, exist_ok=True)
    f = TMP / f"upscale_test_{seg}.mkv"
    if not f.exists():
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", f"select=between(n\\,{first}\\,{first + FRAMES - 1})",
                        "-vsync", "0", "-frames:v", str(FRAMES), "-an", "-c:v", "ffv1", "-pix_fmt", "rgb24", str(f)],
                       check=True)
    lz = OUT / seg / "lanczos"
    if not lz.exists():
        lz.mkdir(parents=True)
        subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-vf", "scale=iw*2:ih*2:flags=lanczos+accurate_rnd",
                        str(lz / "lanczos_%05d.png")], check=True)
    return f


def upload(path):
    boundary = uuid.uuid4().hex
    body = (f"--{boundary}\r\nContent-Disposition: form-data; name=\"image\"; filename=\"{path.name}\"\r\n"
            f"Content-Type: video/x-matroska\r\n\r\n").encode() + path.read_bytes() + \
        (f"\r\n--{boundary}\r\nContent-Disposition: form-data; name=\"overwrite\"\r\n\r\ntrue\r\n"
         f"--{boundary}--\r\n").encode()
    return json.loads(cc._req("/upload/image", body, {"Content-Type": f"multipart/form-data; boundary={boundary}"}))["name"]


def graph(video, unet, prefix):
    """The template's subgraph with its temporal-chunk switch on (auto: the largest chunk that fits the free VRAM)."""
    return {
        "1": {"class_type": "LoadVideo", "inputs": {"file": video}},
        "2": {"class_type": "GetVideoComponents", "inputs": {"video": ["1", 0]}},
        "3": {"class_type": "ResizeImageMaskNode",
              "inputs": {"input": ["2", 0], "resize_type": "scale by multiplier", "resize_type.multiplier": 2.0,
                         "scale_method": "lanczos"}},
        "4": {"class_type": "SeedVR2Preprocess", "inputs": {"resized_images": ["3", 0]}},
        "5": {"class_type": "VAELoader", "inputs": {"vae_name": VAE}},
        "6": {"class_type": "UNETLoader", "inputs": {"unet_name": unet, "weight_dtype": "default"}},
        "7": {"class_type": "VAEEncodeTiled",
              "inputs": {"pixels": ["4", 0], "vae": ["5", 0], "tile_size": 512, "overlap": 128, "temporal_size": 64,
                         "temporal_overlap": 8}},
        "8": {"class_type": "SeedVR2TemporalChunk",
              "inputs": {"latent": ["7", 0], "temporal_overlap": 0, "chunking_mode": "auto"}},
        "9": {"class_type": "SeedVR2Conditioning", "inputs": {"model": ["6", 0], "vae_conditioning": ["8", 0]}},
        "10": {"class_type": "KSampler",
               "inputs": {"model": ["6", 0], "positive": ["9", 0], "negative": ["9", 1], "latent_image": ["8", 0],
                          "seed": SEED, "steps": 1, "cfg": 1.0, "sampler_name": "euler", "scheduler": "simple",
                          "denoise": 1.0}},
        "11": {"class_type": "SeedVR2TemporalMerge", "inputs": {"latents": ["10", 0], "temporal_overlap": ["8", 1]}},
        "12": {"class_type": "VAEDecodeTiled",
               "inputs": {"samples": ["11", 0], "vae": ["5", 0], "tile_size": 512, "overlap": 128, "temporal_size": 64,
                          "temporal_overlap": 8}},
        "13": {"class_type": "SeedVR2PostProcessing",
               "inputs": {"images": ["12", 0], "original_resized_images": ["3", 0], "color_correction_method": "lab"}},
        "14": {"class_type": "SaveImage", "inputs": {"images": ["13", 0], "filename_prefix": prefix}},
    }


log = []
for model, unet in MODELS.items():
    for seg, (src, first) in SEGMENTS.items():
        dest = OUT / seg / model
        if dest.exists() and len(list(dest.glob("*.png"))) >= FRAMES:
            print(f"{seg} {model}: exists, skipped")
            continue
        name = upload(cut(seg, src, first))
        t0 = time.time()
        outs, secs = cc.run(graph(name, unet, f"twelve-months/upscale_test/{seg}_{model}"), timeout=7200)
        imgs = outs["14"]["images"]  # the saved frames only: LoadVideo's preview of the input is an output too
        for i, im in enumerate(imgs):
            cc.download(im, dest / f"{model}_{i + 1:05d}.png")
        row = {"segment": seg, "model": model, "frames": len(imgs), "seconds": round(secs, 1),
               "s_per_frame": round(secs / max(1, len(imgs)), 2), "src": src, "first": first, "seed": SEED}
        log.append(row)
        print(json.dumps(row), flush=True)
    cc.free()
p = OUT / "timings.jsonl"
with p.open("a") as fh:
    for r in log:
        fh.write(json.dumps(r) + "\n")
