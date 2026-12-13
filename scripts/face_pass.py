"""Face pass on a group still: each person's head made again at about 1 MP, img2img from the crop with the caroler's
sheet hero as the reference, then laid back inside that person's SAM 3.1 matte (config/face_pass.json; human
interventions 11).

crops    cuts each person's box from the plate take into assets/gen/face_pass/<take>/<caroler>_crop.png and writes
         the stills items fp_<plate>_<caroler>_<pass> (stage face_pass2) into config/stills.json, one per "passes"
         denoise strength: init the crop, refs [the caroler's sheet hero], the box's aspect at about 1 MP. stills.py
         makes them like any other still: `scripts/stills.py --stage face_pass2`.
matte    SAM 3.1 person mattes of the plate take, through ComfyUI (run inside scripts/comfy_batch.sh):
         assets/gen/face_pass/<take>/mattes.npz, bool [person, height, width].
compose  lays each person's picked pass back (config/picks.json: the first of the person's pass items with a pick;
         with none, the first pass's seed 1225): scaled to its box, aligned
         to the crop by phase correlation (at most max_shift px), weighted by the person's matte ("dilate" px into the
         background, never into another person, or shrunk by a negative "dilate"; feathered), ramped at the box's inner edges, and faded out between
         the person's "fade" rows (plate pixels, just below the chin: the pass is for the head). Writes
         assets/gen/stills/<plate>/<out>.png and review/m3/<out>.jpg (before and after, then each caroler's hero,
         before and after). Prints each person's shift and matte size.
Usage: .venv/bin/python -I scripts/face_pass.py crops | matte | compose
"""
import json
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

sys.path.insert(0, str(Path(__file__).parent))

CFG = json.load(open("config/face_pass.json"))
SHEETS = json.load(open("config/sheets.json"))
STILLS_PATH = Path("config/stills.json")
GEN = Path("assets/gen/stills")
SAM3 = "sam3.1_multiplex_fp16.safetensors"
PLATE = GEN / CFG["plate"] / f"{CFG['take']}.png"
WORK = Path("assets/gen/face_pass") / CFG["take"]
MATTES = WORK / "mattes.npz"


def item(name, ps):
    return f"fp_{CFG['plate']}_{name}_{ps}"


def fill(text, c):
    return text.format(he=c["he"], his=c["his"], him=c["him"], noun=c["noun"])


def gen_size(w, h):
    s = (CFG["megapixels"] * 1e6 / (w * h)) ** 0.5
    return [int(round(w * s / 16)) * 16, int(round(h * s / 16)) * 16]


def crops():
    plate = Image.open(PLATE).convert("RGB")
    WORK.mkdir(parents=True, exist_ok=True)
    cfg = json.load(open(STILLS_PATH))
    for name, p in CFG["people"].items():
        c = SHEETS["carolers"][name]
        crop = WORK / f"{name}_crop.png"
        plate.crop(tuple(p["box"])).save(crop)
        x0, y0, x1, y1 = p["box"]
        for ps, denoise in CFG["passes"].items():
            cfg["items"][item(name, ps)] = {
                "stage": "face_pass2", "style": "film", "size": gen_size(x1 - x0, y1 - y0), "takes": 1,
                "v": CFG.get("v", 1),
                "init": str(crop), "denoise": denoise, "refs": [f"sheet_{name}_hero"],
                "_note": (f"Face pass on {CFG['take']}, box {p['box']}, img2img at denoise {denoise} "
                          "(config/face_pass.json; scripts/face_pass.py crops)."),
                "subject": (fill(CFG["preface"], c) + " " + fill(CFG["subject"], c) + ": " + c["identity"] + ", "
                            + c["costume"])}
            print(f"{item(name, ps)}: {crop} {x1 - x0}x{y1 - y0} -> {cfg['items'][item(name, ps)]['size']}, "
                  f"denoise {denoise}")
    STILLS_PATH.write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n")


def matte():
    import comfy_client as cc
    if MATTES.exists():
        return print(f"{MATTES} exists")
    image = cc.upload_image(PLATE)
    g = {
        "ckpt": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": SAM3}},
        "text": {"class_type": "CLIPTextEncode", "inputs": {"text": "person:8", "clip": ["ckpt", 1]}},  # :N, up to N people
        "image": {"class_type": "LoadImage", "inputs": {"image": image}},
        "detect": {"class_type": "SAM3_Detect",
                   "inputs": {"model": ["ckpt", 0], "image": ["image", 0], "conditioning": ["text", 0],
                              "threshold": 0.5, "refine_iterations": 2, "individual_masks": True}},
        "img": {"class_type": "MaskToImage", "inputs": {"mask": ["detect", 0]}},
        "save": {"class_type": "SaveImage", "inputs": {"images": ["img", 0], "filename_prefix": f"tm/mattes/{CFG['take']}"}},
    }
    outputs, secs = cc.run(g)
    with tempfile.TemporaryDirectory() as tmp:
        m = np.stack([np.asarray(Image.open(cc.download(im, Path(tmp) / f"{k}.png")).convert("L")) > 127
                      for k, im in enumerate(outputs["save"]["images"])])
    np.savez_compressed(MATTES, masks=m)
    print(f"mattes: {MATTES} {m.shape}, people found: {len(m)}, pixels {[int(v.sum()) for v in m]} ({secs:.1f} s)")


def person_at(m, x, y, r=6):
    cover = [m[k, max(0, y - r):y + r + 1, max(0, x - r):x + r + 1].mean() for k in range(len(m))]
    k = int(np.argmax(cover))
    if cover[k] < 0.5:
        raise SystemExit(f"no person under ({x}, {y}): cover {cover}")
    return k


def disk(r):
    y, x = np.ogrid[-r:r + 1, -r:r + 1]
    return x * x + y * y <= r * r


def phase_shift(a, b, max_shift):
    """(dy, dx) with a[y, x] ~ b[y - dy, x - dx]: where b's content sits relative to a's, negated."""
    w = np.outer(np.hanning(a.shape[0]), np.hanning(a.shape[1]))
    r = np.fft.fft2(a * w) * np.conj(np.fft.fft2(b * w))
    r = np.fft.ifft2(r / (np.abs(r) + 1e-9)).real
    sy = np.fft.fftfreq(a.shape[0], 1 / a.shape[0])[:, None]
    sx = np.fft.fftfreq(a.shape[1], 1 / a.shape[1])[None, :]
    r[(np.abs(sy) > max_shift) | (np.abs(sx) > max_shift)] = -np.inf
    dy, dx = np.unravel_index(np.argmax(r), r.shape)
    return int(sy[dy, 0]), int(sx[0, dx])


def compose():
    picks = json.load(open("config/picks.json"))["stills"]
    plate = np.asarray(Image.open(PLATE).convert("RGB")).astype(np.float32)
    H, W = plate.shape[:2]
    m = np.load(MATTES)["masks"]
    mc = CFG["matte"]
    out = plate.copy()
    report = []
    for name, p in CFG["people"].items():
        x0, y0, x1, y1 = p["box"]
        bw, bh = x1 - x0, y1 - y0
        its = [item(name, ps) for ps in CFG["passes"]]
        it = next((i for i in its if i in picks), its[0])
        stem = picks.get(it, f"{it}_s1225" if CFG.get("v", 1) == 1 else f"{it}_v{CFG['v']}_s1225")
        new = Image.open(GEN / it / f"{stem}.png").convert("RGB").resize((bw, bh), Image.LANCZOS)
        new = np.asarray(new).astype(np.float32)
        dy, dx = phase_shift(plate[y0:y1, x0:x1].mean(2), new.mean(2), mc["max_shift"])
        # new pixel (j, i) lands on plate (y0 + dy + j, x0 + dx + i)
        py0, px0 = y0 + dy, x0 + dx
        ya, yb, xa, xb = max(0, py0), min(H, py0 + bh), max(0, px0), min(W, px0 + bw)
        placed = np.zeros_like(plate)
        placed[ya:yb, xa:xb] = new[ya - py0:yb - py0, xa - px0:xb - px0]
        k = person_at(m, *p["point"])
        me, others = m[k], m[[j for j in range(len(m)) if j != k]].any(0)
        if mc["dilate"] >= 0:  # widened into the background, never into another person; the person stays at 1
            reach = me | (ndimage.binary_dilation(me, disk(mc["dilate"])) & ~others)
            a = np.maximum(ndimage.gaussian_filter(reach.astype(np.float32), mc["feather"]), me)
        else:  # shrunk: the outline stays the plate's own edge against its own background
            reach = ndimage.binary_erosion(me, disk(-mc["dilate"]))
            a = ndimage.gaussian_filter(reach.astype(np.float32), mc["feather"])
        ramp = np.zeros((H, W), np.float32)
        yy, xx = np.arange(H)[:, None], np.arange(W)[None, :]
        rr = mc["ramp"]
        dist = np.minimum.reduce([
            np.full((H, W), 1e9) if ya == 0 else yy - ya + 0.5 + np.zeros((1, W)),
            np.full((H, W), 1e9) if yb == H else yb - 0.5 - yy + np.zeros((1, W)),
            np.full((H, W), 1e9) if xa == 0 else xx - xa + 0.5 + np.zeros((H, 1)),
            np.full((H, W), 1e9) if xb == W else xb - 0.5 - xx + np.zeros((H, 1))])
        inside = (yy >= ya) & (yy < yb) & (xx >= xa) & (xx < xb)
        ramp[inside] = np.clip(dist[inside] / rr, 0, 1)
        if "fade" in p:  # the pass is for the head: it fades out below the chin, and the plate keeps scarf and coat
            f0, f1 = p["fade"]
            ramp *= np.clip((f1 - yy) / (f1 - f0), 0, 1).astype(np.float32)
        a = (a * ramp)[..., None]
        out = out * (1 - a) + placed * a
        report.append(f"{name}: {stem}, person {k} of {len(m)}, shift dx {dx} dy {dy}, matte {int(me.sum())} px, "
                      f"laid back {int((a[..., 0] > 0.5).sum())} px")
    dest = GEN / CFG["plate"] / f"{CFG['out']}.png"
    Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8)).save(dest)
    print("\n".join(report))
    print(f"plate: {dest}")
    review(Image.open(PLATE).convert("RGB"), Image.open(dest).convert("RGB"))


def review(before, after):
    F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 18)
    picks = json.load(open("config/picks.json"))["stills"]
    top = Image.new("RGB", (1920 + 8, 540), (20, 20, 20))
    top.paste(before.resize((960, 540)), (0, 0))
    top.paste(after.resize((960, 540)), (968, 0))
    th = 300
    cells = []
    for name, p in CFG["people"].items():
        hero = Image.open(GEN / f"sheet_{name}_hero" / f"{picks[f'sheet_{name}_hero']}.png").convert("RGB")
        hero = hero.crop((150, 60, 746, 820))
        for im, label in ((hero, f"{name} hero"), (before.crop(tuple(p["box"])), "before"),
                          (after.crop(tuple(p["box"])), "after")):
            cells.append((im.resize((round(im.width * th / im.height), th), Image.LANCZOS), label))
    rows, row, x = [], [], 0
    for c in cells:
        if x + c[0].width > 1928:
            rows.append(row)
            row, x = [], 0
        row.append(c)
        x += c[0].width + 8
    rows.append(row)
    sheet = Image.new("RGB", (1928, 548 + len(rows) * (th + 8)), (20, 20, 20))
    sheet.paste(top, (0, 0))
    d = ImageDraw.Draw(sheet)
    d.text((6, 6), "before", fill=(255, 255, 0), font=F)
    d.text((974, 6), "after", fill=(255, 255, 0), font=F)
    for r, row in enumerate(rows):
        x = 0
        for im, label in row:
            sheet.paste(im, (x, 548 + r * (th + 8)))
            d.text((x + 6, 548 + r * (th + 8) + 6), label, fill=(255, 255, 0), font=F)
            x += im.width + 8
    dest = Path("review/m3") / f"{CFG['out']}.jpg"
    sheet.save(dest, quality=90)
    print(f"review: {dest}")


if __name__ == "__main__":
    {"crops": crops, "matte": matte, "compose": compose}[sys.argv[1]]()
