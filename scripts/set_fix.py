"""Small fixes on the set stills, in code, so each pick stays the picture it is (production log 33; decisions 13): what
a prompt asked for and the pick got wrong (a road sign with marks, December's tree in leaf, a sweat stain drawn brown).

Config config/set_fix.json: {"<take>": {"item": stills item, "out": its stem, "note", "clear": [shape, ...],
"stain": {...}}}. Shapes are ["rect" | "ellipse", x0, y0, x1, y1, sample] or ["poly", [[x, y], ...], sample] in the
take's pixels.

clear   each shape is filled from around it (OpenCV's TELEA), then, given a sample box [x0, y0, x1, y1] of the take
        beside it, with that box's own pixels, mirrored about the edge it shares with the shape (a pole or the bark
        runs on, and the night keeps its snow flecks and grain: a TELEA fill alone reads as a smooth blob at 1:1,
        production log 31), and laid back feathered by "feather" px (default 3).
stain   {"prompt": SAM 3.1's text, "like": [x0, y0, x1, y1] of clean cloth, "lift": f}: inside the matte, each pixel
        browner than the clean cloth (Lab b* above its by 3 to 13) takes the cloth's hue (chroma scaled by the square root
        of L / L_like), its lightness mapped from [0, L_like] to [f x L_like, L_like] (the cores lifted, their
        texture kept): sweat darkens a pale blue shirt to a deeper blue,
        and the takes drew it brown to black, which read as blood or soot. "drops": {"region", "keep"} boxes: inside
        region but outside keep (the damp patches), small compact drops darker than the cloth round them (6 to 600
        px, no longer than 4 to 1, filling a quarter of their box), away from the matte's edge, healed from round them
        (TELEA): scattered drops read as spatter, a blood cue (human interventions 29). "pits": [[px, py, rx, ry_up,
        ry_down, angle], ...] and "pit_dark": a pit stain at each armpit seam (px, py), its wet core darkest there and
        running down the side, its edge ragged (smooth noise from config/seeds.json main), a faint dried line at the
        edge, lightness down by up to pit_dark and the hue moved part way to the cloth's (its chroma times "pit_chroma",
        default 1: at 1.15 the pits looked dyed) (human interventions 30). "dark": d, also each pixel darker than the
        clean cloth by more than d (L), whatever its hue: D5's take drew the stain navy, like ink (production log 44);
        with "dark_box": [x0, y0, x1, y1], only inside that box (a negative d there takes the cloth round a stain too,
        its brown flecks and drips, to the stain's blue).
        "key": {"box": [x0, y0, x1, y1], "b_below": t}, the matte from colour instead of SAM 3.1, for a pale blue shirt
        against a warm door: in the box, Lab b* below t, closed, its holes filled, its largest part
        (assets/gen/set_fix/<take>/matte.png, written by fix). "hue": [x0, y0, x1, y1], the box whose a* b* the
        stain takes instead of the clean cloth's: under the warm light of a doorway the clean cloth reads near neutral,
        and the shirt's own blue damp patches give the blue (production log 44).
relight {"from": [item, take], "windows": [[x0, y0, x1, y1], ...]}: each window (its glass, bars and trim) taken from
        the other take of the same set (the new house with no light on, set_new_house_dark), aligned to this one by
        phase correlation over the whole picture (round a window alone, lit and dark glass differ too much: it found
        nothing) and its colours mapped by an affine RGB fit on a ring of siding
        round it, laid in feathered: FLUX.2 lit every window however many a prompt asked for (production log 38), and
        a threshold on the glass lost the sash bars.
matte   (run inside scripts/comfy_batch.sh) SAM 3.1 "<prompt>" on each take with a stain, the take letterboxed to a
        square as face_pass's measure does; the best mask: assets/gen/set_fix/<take>/matte.png.
fix     writes assets/gen/stills/<item>/<out>.png and review/m3/<out>.jpg (the take, then before and after at each fix).
Usage: .venv/bin/python -I scripts/set_fix.py matte | fix [take ...]
"""
import json
import sys
import tempfile
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

sys.path.insert(0, str(Path(__file__).parent))

CFG = json.load(open("config/set_fix.json"))
GEN = Path("assets/gen/stills")
WORK = Path("assets/gen/set_fix")
SAM3 = "sam3.1_multiplex_fp16.safetensors"
TAKES = [a for a in sys.argv[2:] if not a.startswith("-")] or [t for t in CFG if not t.startswith("_")]


def take_path(take):
    return GEN / CFG[take]["item"] / f"{take}.png"


def shape_mask(sh, size):
    m = Image.new("L", size, 0)
    d = ImageDraw.Draw(m)
    if sh[0] == "poly":
        d.polygon([tuple(p) for p in sh[1]], fill=255)
    else:
        (d.rectangle if sh[0] == "rect" else d.ellipse)(sh[1:5], fill=255)
    return np.asarray(m) > 0


def sample_of(sh):
    s = sh[2] if sh[0] == "poly" else (sh[5] if len(sh) > 5 else None)
    return s


def refl(i, n):  # periodic mirror: an index past the patch's edge comes back mirrored about that edge
    i = np.mod(i, 2 * n)
    return np.where(i < n, i, 2 * n - 1 - i)


def clear(img, shapes, feather):
    h, w = img.shape[:2]
    out = img.astype(np.float32)
    for sh in shapes:
        hole = shape_mask(sh, (w, h))
        grow = ndimage.binary_dilation(hole, iterations=2)
        filled = cv2.inpaint(np.clip(out + 0.5, 0, 255).astype(np.uint8), grow.astype(np.uint8) * 255, 15,
                             cv2.INPAINT_TELEA).astype(np.float32)
        s = sample_of(sh)
        if s:
            sx0, sy0, sx1, sy1 = s
            patch = out[sy0:sy1, sx0:sx1]
            tile = patch[refl(np.arange(h) - sy0, sy1 - sy0)][:, refl(np.arange(w) - sx0, sx1 - sx0)]
            filled = tile
        a = ndimage.gaussian_filter(grow.astype(np.float32), feather)[..., None]
        out = out * (1 - a) + filled * a
    return out


def stain(img, st, matte):
    lab = cv2.cvtColor(np.clip(img + 0.5, 0, 255).astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)
    L, b = lab[..., 0], lab[..., 2]
    x0, y0, x1, y1 = st["like"]
    ref = lab[y0:y1, x0:x1].reshape(-1, 3).mean(0)
    m = ndimage.gaussian_filter(ndimage.binary_erosion(matte, iterations=2).astype(np.float32), 1.5)
    w = ndimage.gaussian_filter(np.clip((b - ref[2] - 3) / 10, 0, 1), 3) * m
    if st.get("dark") is not None:  # a stain drawn navy, like ink: lift it whatever its hue (production log 44)
        wd = np.clip((ref[0] - st["dark"] - L) / 12, 0, 1)
        if st.get("dark_box"):
            bx = np.zeros_like(wd)
            bx[st["dark_box"][1]:st["dark_box"][3], st["dark_box"][0]:st["dark_box"][2]] = 1
            wd *= ndimage.gaussian_filter(bx, 6)
        w = np.maximum(w, ndimage.gaussian_filter(wd, 2) * m)
    new = lab.copy()
    lo = st.get("lift", 0.0) * ref[0]  # lightness mapped from [0, L_like] to [lo, L_like]: the cores lifted, their
    new[..., 0] = np.where(L < ref[0], lo + (ref[0] - lo) * L / ref[0], L)  # weave and grain kept (a floor flattened them)
    k = np.sqrt(np.clip(new[..., 0] / ref[0], 0, 1))[..., None]  # wet cloth is a deeper blue, not a greyer one
    hue = ref[1:]
    if st.get("hue"):
        hx0, hy0, hx1, hy1 = st["hue"]
        hue = lab[hy0:hy1, hx0:hx1].reshape(-1, 3).mean(0)[1:]
    new[..., 1:] = 128 + (hue - 128)[None, None, :] * k
    lab = lab * (1 - w[..., None]) + new * w[..., None]
    rgb = cv2.cvtColor(np.clip(lab + 0.5, 0, 255).astype(np.uint8), cv2.COLOR_LAB2RGB).astype(np.float32)
    if st.get("drops"):  # spatter reads as blood (human interventions 29): small compact dark drops outside the damp
        dr = st["drops"]  # patches healed from the cloth round them (TELEA); the matte's edge, seams and folds left
        orig = cv2.cvtColor(np.clip(img + 0.5, 0, 255).astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)
        Lo = orig[..., 0]
        cand = ((orig[..., 2] - ref[2] - 3) / 10 > 0.3) & (Lo < ndimage.median_filter(Lo, 25) - 10)
        cand &= ndimage.binary_erosion(matte, iterations=10)
        zone = np.zeros(cand.shape, bool)
        zone[dr["region"][1]:dr["region"][3], dr["region"][0]:dr["region"][2]] = True
        zone[dr["keep"][1]:dr["keep"][3], dr["keep"][0]:dr["keep"][2]] = False
        lbl, _ = ndimage.label(ndimage.binary_closing(cand & zone, iterations=1))
        drops = np.zeros_like(cand)
        for i, sl in enumerate(ndimage.find_objects(lbl)):
            comp = lbl[sl] == i + 1
            a, (ch, cw) = int(comp.sum()), comp.shape
            if 6 <= a <= 600 and max(ch, cw) / max(1, min(ch, cw)) <= 4 and a / (ch * cw) >= 0.25:
                drops[sl] |= comp
        drops = ndimage.binary_dilation(drops, iterations=2)
        rgb = cv2.inpaint(np.clip(rgb + 0.5, 0, 255).astype(np.uint8), drops.astype(np.uint8) * 255, 5,
                          cv2.INPAINT_TELEA).astype(np.float32)
        w = np.maximum(w, drops.astype(np.float32))
        print(f"  drops: {ndimage.label(drops)[1]} healed ({int(drops.sum())} px), outside {dr['keep']}")
    if st.get("pits"):  # pit stains (human interventions 30): a wet core darkest at the armpit seam, running down the
        rgb = pits(rgb, st, ref, matte)  # side, a ragged wet-to-dry edge and a faint dried line, in the cloth's blue
    print(f"  stain: like {st['like']} L a* b* {np.round(ref - [0, 128, 128], 1)}, {int((w > 0.5).sum())} px "
          f"recoloured, lift to {st.get('lift', 0.0) * ref[0]:.0f}")
    return rgb, w > 0.05


def pits(rgb, st, ref, matte):
    seed = json.load(open("config/seeds.json"))["main"]
    rng = np.random.default_rng(seed)
    lab = cv2.cvtColor(np.clip(rgb + 0.5, 0, 255).astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)
    h, w = lab.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)

    def noise(sigma):
        n = ndimage.gaussian_filter(rng.normal(size=(h, w)).astype(np.float32), sigma)
        return n / n.std()
    wt = np.zeros((h, w), np.float32)
    for px, py, rx, ry_up, ry_down, ang in st["pits"]:  # (px, py) the armpit seam; radii up and down from it
        t = np.deg2rad(ang)
        dx, dy = xx - px, yy - py
        u = (dx * np.cos(t) + dy * np.sin(t)) / rx
        v = -dx * np.sin(t) + dy * np.cos(t)
        v = np.where(v > 0, v / ry_down, v / ry_up)
        r = np.sqrt(u * u + v * v) * (1 + 0.20 * noise(16) + 0.08 * noise(5) + 0.04 * noise(2))
        body = np.clip((1 - r) / 0.3, 0, 1) ** 0.8 * (0.8 + 0.2 * np.clip(1 - r, 0, 1))
        rim = np.exp(-((r - 0.99) / 0.035) ** 2) * 0.22
        wt = np.maximum(wt, np.clip(body + rim, 0, 1))
    mt = ndimage.gaussian_filter(ndimage.binary_erosion(matte, iterations=2).astype(np.float32), 1.5)
    wt = ndimage.gaussian_filter(wt * mt, 1.0)
    lab[..., 0] *= 1 - st.get("pit_dark", 0.5) * wt
    lab[..., 1:] += ((128 + (ref[1:] - 128) * st.get("pit_chroma", 1.0)) - lab[..., 1:]) * wt[..., None] * 0.45
    print(f"  pits: {len(st['pits'])}, darkened by up to {st.get('pit_dark', 0.5):.0%} (seed {seed})")
    return cv2.cvtColor(np.clip(lab + 0.5, 0, 255).astype(np.uint8), cv2.COLOR_LAB2RGB).astype(np.float32)


def relight(img, rl):
    src = np.asarray(Image.open(GEN / rl["from"][0] / f"{rl['from'][1]}.png").convert("RGB")).astype(np.float32)
    h, w = img.shape[:2]
    out = img.copy()
    gray = lambda a: cv2.cvtColor(np.clip(a + 0.5, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32)
    (dx, dy), resp = cv2.phaseCorrelate(gray(img), gray(src), cv2.createHanningWindow((w, h), cv2.CV_32F))
    M = np.float32([[1, 0, -dx], [0, 1, -dy]])  # the other take moved onto this one
    moved = cv2.warpAffine(src, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    print(f"  relight from {rl['from'][1]}: shift ({dx:+.2f}, {dy:+.2f}) px, response {resp:.2f}")
    for x0, y0, x1, y1 in rl["windows"]:
        box = np.zeros((h, w), bool)
        box[y0:y1, x0:x1] = True
        ring = ndimage.binary_dilation(box, iterations=14) & ~ndimage.binary_dilation(box, iterations=4)
        A = np.c_[moved[ring], np.ones(int(ring.sum()))]
        coef, *_ = np.linalg.lstsq(A, img[ring], rcond=None)  # 4x3: the other take's colours to this one's
        fitted = (np.c_[moved.reshape(-1, 3), np.ones(h * w)] @ coef).reshape(h, w, 3)
        res = np.abs(np.c_[moved[ring], np.ones(int(ring.sum()))] @ coef - img[ring]).mean()
        a = ndimage.gaussian_filter(ndimage.binary_dilation(box, iterations=2).astype(np.float32), 1.5)[..., None]
        out = out * (1 - a) + fitted * a
        print(f"  window {[x0, y0, x1, y1]}: ring residual {res:.1f} levels")
    return out


def key_matte(img, key):
    lab = cv2.cvtColor(np.clip(img + 0.5, 0, 255).astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)
    x0, y0, x1, y1 = key["box"]
    m = np.zeros(lab.shape[:2], bool)
    m[y0:y1, x0:x1] = lab[y0:y1, x0:x1, 2] - 128 < key["b_below"]
    m = ndimage.binary_fill_holes(ndimage.binary_closing(m, iterations=2))
    lbl, n = ndimage.label(m)
    return lbl == 1 + int(np.argmax(ndimage.sum(m, lbl, range(1, n + 1)))) if n else m


def matte_step():
    import comfy_client as cc
    for take in TAKES:
        st = CFG[take].get("stain")
        if not st or st.get("key"):
            continue
        work = WORK / take
        work.mkdir(parents=True, exist_ok=True)
        im = Image.open(take_path(take)).convert("RGB")
        pw, ph = im.size
        square = Image.new("RGB", (max(pw, ph),) * 2)
        ox, oy = (square.width - pw) // 2, (square.height - ph) // 2
        square.paste(im, (ox, oy))
        sq = work / "matte_input.png"
        square.save(sq)
        g = {"ckpt": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": SAM3}},
             "image": {"class_type": "LoadImage", "inputs": {"image": cc.upload_image(sq)}},
             "t": {"class_type": "CLIPTextEncode", "inputs": {"text": st["prompt"], "clip": ["ckpt", 1]}},
             "d": {"class_type": "SAM3_Detect", "inputs": {"model": ["ckpt", 0], "image": ["image", 0],
                                                          "conditioning": ["t", 0], "threshold": 0.3,
                                                          "refine_iterations": 2, "individual_masks": True}},
             "i": {"class_type": "MaskToImage", "inputs": {"mask": ["d", 0]}},
             "save": {"class_type": "SaveImage", "inputs": {"images": ["i", 0],
                                                            "filename_prefix": f"tm/set_fix/{take}"}}}
        out, secs = cc.run(g)
        imgs = out["save"]["images"]
        with tempfile.TemporaryDirectory() as tmp:
            masks = [np.asarray(Image.open(cc.download(m, Path(tmp) / f"{k}.png")).convert("L"))[oy:oy + ph, ox:ox + pw]
                     for k, m in enumerate(imgs)]
        print(f"{take}: SAM 3.1 \"{st['prompt']}\": {len(masks)} masks ({secs:.1f} s), areas "
              f"{[int((m > 127).sum()) for m in masks]}")
        for k, m in enumerate(masks):
            Image.fromarray(m).save(work / f"matte_{k}.png")
        Image.fromarray(masks[0]).save(work / "matte.png")  # in score order: the best
        print(f"  matte: {work / 'matte.png'}")


def fix_step():
    F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 16)
    for take in TAKES:
        c = CFG[take]
        src = np.asarray(Image.open(take_path(take)).convert("RGB")).astype(np.float32)
        h, w = src.shape[:2]
        out = src.copy()
        boxes = []
        if c.get("clear"):
            out = clear(out, c["clear"], c.get("feather", 3))
            for sh in c["clear"]:
                ys, xs = np.nonzero(shape_mask(sh, (w, h)))
                boxes.append([xs.min(), ys.min(), xs.max() + 1, ys.max() + 1])
            print(f"{take}: cleared {len(c['clear'])} shapes")
        if c.get("stain"):
            if c["stain"].get("key"):
                matte = key_matte(src, c["stain"]["key"])
                (WORK / take).mkdir(parents=True, exist_ok=True)
                Image.fromarray(matte.astype(np.uint8) * 255).save(WORK / take / "matte.png")
                print(f"  matte by colour: {int(matte.sum())} px")
            else:
                matte = np.asarray(Image.open(WORK / take / "matte.png").convert("L")) > 127
            out, where = stain(out, c["stain"], matte)
            ys, xs = np.nonzero(where)
            boxes.append([xs.min(), ys.min(), xs.max() + 1, ys.max() + 1])
        if c.get("relight"):
            out = relight(out, c["relight"])
            boxes += [list(bx) for bx in c["relight"]["windows"]]
        dest = GEN / c["item"] / f"{c['out']}.png"
        Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8)).save(dest)
        print(f"  {dest}")
        th = 320
        row = []
        for x0, y0, x1, y1 in boxes:
            m = max(24, (x1 - x0) // 4, (y1 - y0) // 4)
            bx = (max(0, x0 - m), max(0, y0 - m), min(w, x1 + m), min(h, y1 + m))
            for arr, lab in ((src, "before"), (out, "after")):
                im = Image.fromarray(np.clip(arr + 0.5, 0, 255).astype(np.uint8)).crop(bx)
                im = im.resize((max(1, round(im.width * th / im.height)), th), Image.LANCZOS)
                ImageDraw.Draw(im).text((6, 6), lab, font=F, fill=(255, 230, 120))
                row.append(im)
        full = Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8)).resize((960, round(960 * h / w)))
        sheet = Image.new("RGB", (max(960, sum(i.width + 6 for i in row)), full.height + 6 + th), (20, 20, 20))
        sheet.paste(full, (0, 0))
        x = 0
        for im in row:
            sheet.paste(im, (x, full.height + 6))
            x += im.width + 6
        rev = Path(c.get("review", "review/m3")) / f"{c['out']}.jpg"
        sheet.save(rev, quality=88)
        print(f"  review: {rev}")


if __name__ == "__main__":
    {"matte": matte_step, "fix": fix_step}[sys.argv[1]]()
