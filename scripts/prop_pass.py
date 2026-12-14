"""Prop pass on a verse plate: regions of the plate where a prop is wrong (bells that are not the prop's, a lantern that
floats with no hand, a lantern too many) edited again at about 1 MP with FLUX.2, the region's crop as image 1 and the
prop's picked still as image 2, then laid back with feathered edges (production log 23; the face pass's method,
production log 13, for props: human interventions 20).

Config config/prop_pass/<plate>.json: "plate", "take" (the plate take), "out", "regions": {name: {"box": [x0, y0, x1,
y1] in plate pixels, "props": [prop items, images 2...], "edit": what changes}}. "ramp" px of feather at a box's inner
edges. "passes" {name: denoise}: img2img from the crop at that strength, one item a pass (pp_<plate>_<region>_<pass>);
without "passes", one item pp_<plate>_<region> at full strength from noise (the first test: hands and bells came out
right, but the crop's background, light and people were redrawn, production log 23). A region's "mask", a list of
["rect" | "ellipse", x0, y0, x1, y1] in plate pixels, limits the redraw to those shapes (feathered by "mask_feather"
px): crops writes <region>_mask.png and the items inpaint (scripts/stills.py "mask"). A pass whose name starts with
"n" leaves the crop out of the references (the props are images 1...). An edit names a prop's image as {prop_bells},
{prop_lantern}. A region's own "passes" replace the config's. A region's "clear" (shapes as "mask") is filled from
around it (OpenCV's inpainting) before the pass, into <region>_clear.png, the pass's image 1 and init, and joins the
mask: a pass that has to remove or replace something (old bells, a lantern too many, a hand too many) first clears it,
then only adds (production log 23). compose lays a masked pass back through its mask, in place; others by the box. A region with "skip" (a note) is
left out of both.

crops    cuts each region from the plate take into assets/gen/prop_pass/<take>/<region>_crop.png and writes the stills
         items pp_<plate>_<region> (stage prop_pass, "takes" seeds) into config/stills.json: no init, refs [the crop,
         the props], the box's aspect at about 1 MP. Make them with `scripts/stills.py --stage prop_pass`.
compose  lays each region's picked take back (config/picks.json; with none, seed 1225): scaled to its box, aligned to
         the crop by phase correlation, ramped over "ramp" px at the box's inner edges. Writes
         assets/gen/stills/<plate>/<out>.png and review/m3/<out>.jpg (each region before and after).
Usage: .venv/bin/python -I scripts/prop_pass.py crops | compose --config config/prop_pass/<plate>.json
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).parent))

CFG_PATH = Path(sys.argv[sys.argv.index("--config") + 1])
CFG = json.load(open(CFG_PATH))
GEN = Path("assets/gen/stills")
STILLS_PATH = Path("config/stills.json")
PLATE = GEN / CFG["plate"] / f"{CFG['take']}.png"
WORK = Path("assets/gen/prop_pass") / CFG["take"]
PREFACE = ("Image 1 is a photograph: keep it exactly as it is, the people, their faces, hair, clothes and poses, the "
           "framing, the snow and the warm lantern light, except for what follows. {refs} {edit}")
# a pass named n...: inpainting with the props as the only references. With the crop as image 1 ("keep it exactly"),
# the masked part came back as it was wherever the edit replaced something (production log 23)
PREFACE_NOCROP = ("A night photograph of carolers on a snowy porch, lit warmly by glowing paper lanterns. {refs} "
                  "{edit}")
PROP_REF = {"prop_bells": "the strap of sleigh bells: keep its design exactly, a dark leather strap with a loop handle "
                          "and seven round brass sleigh bells riveted in one row",
            "prop_lantern": "the paper lantern: keep its design exactly, white paper panels on a thin dark wire frame "
                            "with an arched wire handle"}


def item(region, ps=None):
    return f"pp_{CFG['plate']}_{region}" + (f"_{ps}" if ps else "")


def gen_size(w, h, mp=1.0):
    s = (mp * 1e6 / (w * h)) ** 0.5
    return [int(round(w * s / 16)) * 16, int(round(h * s / 16)) * 16]


def shapes(spec, box):
    """An L image the size of the box: white inside each ["rect" | "ellipse", x0, y0, x1, y1] (plate pixels)."""
    x0, y0, x1, y1 = box
    mk = Image.new("L", (x1 - x0, y1 - y0), 0)
    d = ImageDraw.Draw(mk)
    for shape, a0, b0, a1, b1 in spec:
        (d.rectangle if shape == "rect" else d.ellipse)((a0 - x0, b0 - y0, a1 - x0, b1 - y0), fill=255)
    return mk


def crops():
    plate = Image.open(PLATE).convert("RGB")
    WORK.mkdir(parents=True, exist_ok=True)
    cfg = json.load(open(STILLS_PATH))
    for name, r in CFG["regions"].items():
        if r.get("skip"):
            continue
        x0, y0, x1, y1 = r["box"]
        crop = WORK / f"{name}_crop.png"
        plate.crop((x0, y0, x1, y1)).save(crop)
        if r.get("clear"):  # what must go is filled from around it first, so image 1 no longer shows it
            import cv2
            hole = np.asarray(shapes(r["clear"], r["box"]))
            raw = np.asarray(plate.crop((x0, y0, x1, y1)))
            crop = WORK / f"{name}_clear.png"
            Image.fromarray(cv2.inpaint(raw, hole, 15, cv2.INPAINT_TELEA)).save(crop)
        mask_path = None
        if r.get("mask") or r.get("clear"):
            from scipy import ndimage
            mk = np.maximum(np.asarray(shapes(r.get("mask", []), r["box"])), np.asarray(shapes(r.get("clear", []), r["box"])))
            mk = ndimage.gaussian_filter(mk.astype(np.float32), CFG.get("mask_feather", 6))
            mask_path = WORK / f"{name}_mask.png"
            Image.fromarray(np.clip(mk, 0, 255).astype(np.uint8)).convert("RGB").save(mask_path)
        for ps, denoise in (r.get("passes") or CFG.get("passes") or {None: 1.0}).items():
            first = 1 if ps and ps.startswith("n") else 2  # image number of the first prop
            refs = " ".join(f"Image {i + first} is a studio photograph, only a reference for {PROP_REF[p]}; its "
                            f"backdrop and studio light are not used." for i, p in enumerate(r["props"]))
            text = r.get("edit_n", r["edit"]) if first == 1 else r["edit"]  # "edit_n": the wording without the crop
            edit = text.format(**{p: f"image {i + first}" for i, p in enumerate(r["props"])})
            spec = {"stage": "prop_pass", "style": "film", "size": gen_size(x1 - x0, y1 - y0),
                    "takes": CFG.get("takes", 2), "refs": ([] if first == 1 else [str(crop)]) + r["props"],
                    "_note": f"Prop pass on {CFG['take']}, box {r['box']} ({CFG_PATH}; scripts/prop_pass.py crops).",
                    "subject": (PREFACE_NOCROP if first == 1 else PREFACE).format(refs=refs, edit=edit).rstrip(".")}
            if ps:
                spec.update({"init": str(crop), "denoise": denoise, "v": CFG.get("v", 1)})
                if mask_path:
                    spec["mask"] = str(mask_path)
            cfg["items"][item(name, ps)] = spec
            print(f"{item(name, ps)}: {crop} {x1 - x0}x{y1 - y0} -> {spec['size']}, denoise {denoise}")
    STILLS_PATH.write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n")


def compose():
    from face_pass import phase_shift
    picks = json.load(open("config/picks.json"))["stills"]
    plate = np.asarray(Image.open(PLATE).convert("RGB")).astype(np.float32)
    H, W = plate.shape[:2]
    out = plate.copy()
    rr = CFG.get("ramp", 24)
    cells = []
    for name, r in CFG["regions"].items():
        if r.get("skip"):  # superseded (the note says why): its takes stay, compose leaves it out
            print(f"{name}: skipped ({r['skip']})")
            continue
        x0, y0, x1, y1 = r["box"]
        bw, bh = x1 - x0, y1 - y0
        its = [item(name, ps) for ps in (r.get("passes") or CFG.get("passes") or {None: 1})]
        it = next((i for i in its if i in picks), its[0])
        stem = picks.get(it, f"{it}_s1225")
        new = np.asarray(Image.open(GEN / it / f"{stem}.png").convert("RGB").resize((bw, bh), Image.LANCZOS))
        new = new.astype(np.float32)
        spec = json.load(open(STILLS_PATH))["items"][it]
        if spec.get("mask"):  # inpainted: in place, and only the mask goes back (the rest is the plate's own)
            dy = dx = 0
        else:
            dy, dx = phase_shift(plate[y0:y1, x0:x1].mean(2), new.mean(2), CFG.get("max_shift", 16))
        placed = np.zeros_like(plate)
        ya, yb, xa, xb = max(0, y0 + dy), min(H, y0 + dy + bh), max(0, x0 + dx), min(W, x0 + dx + bw)
        placed[ya:yb, xa:xb] = new[ya - y0 - dy:yb - y0 - dy, xa - x0 - dx:xb - x0 - dx]
        yy, xx = np.arange(H)[:, None].astype(np.float32), np.arange(W)[None, :].astype(np.float32)
        big = np.full((H, W), 1e9, np.float32)
        dist = np.minimum.reduce([big if ya == 0 else yy - ya + 0.5 + 0 * xx, big if yb == H else yb - 0.5 - yy + 0 * xx,
                                  big if xa == 0 else xx - xa + 0.5 + 0 * yy, big if xb == W else xb - 0.5 - xx + 0 * yy])
        inside = (yy >= ya) & (yy < yb) & (xx >= xa) & (xx < xb)
        a = np.where(inside, np.clip(dist / rr, 0, 1), 0)[..., None]
        if spec.get("mask"):
            a = np.zeros((H, W, 1), np.float32)
            a[y0:y1, x0:x1, 0] = np.asarray(Image.open(spec["mask"]).convert("L"), np.float32) / 255
        out = out * (1 - a) + placed * a
        print(f"{name}: {stem}, box {r['box']}, shift dx {dx} dy {dy}")
        cells.append((name, Image.fromarray(plate[y0:y1, x0:x1].astype(np.uint8)),
                      Image.fromarray(np.clip(out[y0:y1, x0:x1] + 0.5, 0, 255).astype(np.uint8))))
    dest = GEN / CFG["plate"] / f"{CFG['out']}.png"
    Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8)).save(dest)
    print(f"plate: {dest}")
    F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 18)
    th = 360
    row = []
    for name, b, a in cells:
        for im, lab in ((b, f"{name} before"), (a, "after")):
            im = im.resize((round(im.width * th / im.height), th), Image.LANCZOS)
            ImageDraw.Draw(im).text((6, 6), lab, font=F, fill=(255, 230, 120))
            row.append(im)
    full = Image.open(dest).convert("RGB").resize((960, 540))
    sheet = Image.new("RGB", (max(960, sum(i.width + 6 for i in row)), 540 + 6 + th), (20, 20, 20))
    sheet.paste(full, (0, 0))
    x = 0
    for im in row:
        sheet.paste(im, (x, 546))
        x += im.width + 6
    rev = Path("review/m3") / f"{CFG['out']}.jpg"
    sheet.save(rev, quality=88)
    print(f"review: {rev}")


if __name__ == "__main__":
    {"crops": crops, "compose": compose}[sys.argv[1]]()
