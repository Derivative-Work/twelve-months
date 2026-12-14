"""Why did SAM 3.1 miss the leftmost person on four verse plates (production log 18)? Counts the detections, and the x
range of each mask, per variant of each plate: as it is, mirrored, its left half, and letterboxed to a square; "person:8"
at thresholds 0.5 and 0.1 and "face:8" at 0.1. Run inside scripts/comfy_batch.sh.
Usage: .venv/bin/python -I scripts/sam_diag.py <plate.png> ...
"""
import sys, tempfile
from pathlib import Path
import numpy as np
from PIL import Image, ImageOps
sys.path.insert(0, str(Path(__file__).parent))
import comfy_client as cc
SAM3 = "sam3.1_multiplex_fp16.safetensors"
D = Path("assets/gen/face_pass/_sam_diag")
D.mkdir(parents=True, exist_ok=True)
plates = sys.argv[1:]
def graph(image, text, thr, tag):
    return {"ckpt": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": SAM3}},
            "image": {"class_type": "LoadImage", "inputs": {"image": image}},
            "t": {"class_type": "CLIPTextEncode", "inputs": {"text": text, "clip": ["ckpt", 1]}},
            "d": {"class_type": "SAM3_Detect", "inputs": {"model": ["ckpt", 0], "image": ["image", 0], "conditioning": ["t", 0],
                  "threshold": thr, "refine_iterations": 2, "individual_masks": True}},
            "i": {"class_type": "MaskToImage", "inputs": {"mask": ["d", 0]}},
            "save": {"class_type": "SaveImage", "inputs": {"images": ["i", 0], "filename_prefix": f"tm/diag/{tag}"}}}
for plate in plates:
    im = Image.open(plate).convert("RGB"); W, H = im.size
    variants = {"orig": im, "flip": ImageOps.mirror(im), "lefthalf": im.crop((0, 0, W // 2 + 160, H)),
                "square": ImageOps.pad(im, (W, W), color=(0, 0, 0))}
    for vname, vim in variants.items():
        path = D / f"{Path(plate).stem}_{vname}.png"; vim.save(path)
        up = cc.upload_image(path)
        for text, thr in (("person:8", 0.5), ("person:8", 0.1), ("face:8", 0.1)):
            if vname != "orig" and thr != 0.5 and text == "person:8":
                continue
            try:
                out, secs = cc.run(graph(up, text, thr, f"{Path(plate).stem}_{vname}"))
                imgs = out.get("save", {}).get("images", [])
                xs = []
                with tempfile.TemporaryDirectory() as tmp:
                    for k, m in enumerate(imgs):
                        a = np.asarray(Image.open(cc.download(m, Path(tmp) / f"{k}.png")).convert("L")) > 127
                        ys, xx = np.nonzero(a)
                        if len(xx): xs.append(f"x{int(xx.min())}-{int(xx.max())}")
                print(f"{Path(plate).stem} {vname} {text} thr{thr}: {len(imgs)} [{', '.join(sorted(xs, key=lambda s: int(s[1:].split('-')[0])))}]", flush=True)
            except Exception as e:
                print(f"{Path(plate).stem} {vname} {text} thr{thr}: error {e}", flush=True)
