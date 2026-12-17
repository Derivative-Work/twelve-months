"""Prop pass on a verse plate: regions of the plate where a prop is wrong (bells that are not the prop's, a lantern that
floats with no hand, a lantern too many) edited again at about 1 MP with FLUX.2, the region's crop as image 1 and the
prop's picked still as image 2, then laid back with feathered edges (production log 23; the face pass's method,
production log 13, for props: human interventions 20).

Config config/prop_pass/<plate>.json: "plate", "take" (the plate take), "out", "regions": {name: {"box": [x0, y0, x1,
y1] in plate pixels, "props": [prop items, images 2...], "edit": what changes}}. "ramp" px of feather at a box's inner
edges. "passes" {name: denoise}: img2img from the crop at that strength, one item a pass (pp_<plate>_<region>_<pass>);
without "passes", one item pp_<plate>_<region> at full strength from noise (the first test: hands and bells came out
right, but the crop's background, light and people were redrawn, production log 23). A region's "mask", a list of
["rect" | "ellipse", x0, y0, x1, y1] or ["poly", [[x, y], ...]] in plate pixels, limits the redraw to those shapes (feathered by "mask_feather"
px): crops writes <region>_mask.png and the items inpaint (scripts/stills.py "mask"). A pass whose name starts with
"n" leaves the crop out of the references (the props are images 1...). An edit names a prop's image as {prop_bells},
{prop_lantern}. A region's own "passes" replace the config's. A region's "clear" (shapes as "mask") is filled from
around it (OpenCV's inpainting) before the pass, into <region>_clear.png, the pass's image 1 and init, and joins the
mask: a pass that has to remove or replace something (old bells, a lantern too many, a hand too many) first clears it,
then only adds (production log 23). A clear shape's sixth item, a box of the plate, fills it with that patch's median
colour and a matched grain in place of the blur (a dark coat where a lantern's light would bleed in); with a
seventh item "clone", the patch itself, tiled mirrored (a coat's snow flecks: a flat fill came back as a smooth block;
a patch ending at the shape's top edge is mirrored about it), and with an eighth, a box beside the shape, each row's
colour from that box's columns at the same height. But what it cleared comes back as the blur it was given, so a pass named "t..."
(texture) follows: no references at all, the init (the cleared crop) at that strength (0.55, 0.70) inside the mask,
and the region's "tex" says what is there (wool coat, skin) so the model draws its texture back. A region's
"init_from" (another region with the same box) starts from that region's picked take instead of the plate (cleared
again where its "clear" says), for a second pass over the first. But the texture pass mostly kept the blur too, read as out of focus
(production log 25). A pass named "e..." (edit) draws from noise, the region's original crop as image 1 and the props
after it, with "edit_e" saying what goes and what shows where it was: FLUX.2's own editing, which removes; it redraws
the whole crop a little differently, so compose takes only its mask ("compose_mask"), aligned by phase correlation and
its colours mapped to the plate's by an RGB transform fitted in a ring around the mask (colour_match). compose lays a masked pass back through its mask, in
place; others by the box; regions in order, so a later one lies over an earlier. A region with "skip" (a note) is left
out of both. With "edit_from_clear", an edit's image 1 is its own (or its "ref_out") crop with the "clear" shapes
filled: hands and props held in the wrong place, which an edit otherwise copies back where they were (production log 30).
A region's "unmask" (shapes) is cut from its mask after the takes are made: where a clear came back as a blur
and the plate's own pixels read better (production log 30). A config's "preface" and "style" replace the pass's own (a set
with nobody in it: the "set" style, and a preface that names no people; production log 38). A region's "ref_images" ({name: {"image": a file, "desc": what it is a reference for}}) follow its props as
images, named in its edit as {name}: the human's own hand, ready to snap, for a caroler who snaps (production log 41).
A region's "recolour", [[shape, box], ...]: inside the shape (feathered) its
mean Lab hue moved to the box's, its chroma to the box's scaled by their lightness, its lightness kept: a hand
drawn red, in its owner's skin (production log 31).

crops    cuts each region from the plate take into assets/gen/prop_pass/<take>/<region>_crop.png and writes the stills
         items pp_<plate>_<region> (stage prop_pass, "takes" seeds) into config/stills.json: no init, refs [the crop,
         the props], the box's aspect at about 1 MP. Make them with `scripts/stills.py --stage prop_pass`.
compose  lays each region's picked take back (config/picks.json; with none, seed 1225): scaled to its box, aligned to
         the crop by phase correlation (or, with the region's "fit", by a similarity transform: see fit_take), ramped
         over "ramp" px at the box's inner edges. Writes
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
# a pass named t...: only texture, where a clear left a blur; no references, so nothing is copied back
PREFACE_TEX = "A close photograph at night in warm golden light, fine film grain, sharp natural texture: {edit}"
PROP_REF = {"prop_bells": "the strap of sleigh bells: keep its design exactly, a dark leather strap with a loop handle "
                          "and seven round brass sleigh bells riveted in one row",
            "prop_lantern": "the paper lantern: keep its design exactly, white paper panels on a thin dark wire frame "
                            "with an arched wire handle"}


def item(region, ps=None):
    return f"pp_{CFG['plate']}_{region}" + (f"_{ps}" if ps else "")


def picked(region):
    """The region's picked item and take (config/picks.json; with none, its first pass at seed 1225)."""
    picks = json.load(open("config/picks.json"))["stills"]
    r = CFG["regions"][region]
    its = [item(region, ps) for ps in (r.get("passes") or CFG.get("passes") or {None: 1})]
    it = next((i for i in its if i in picks), its[0])
    return it, picks.get(it, f"{it}_s1225")


def gen_size(w, h, mp=1.0):
    s = (mp * 1e6 / (w * h)) ** 0.5
    return [int(round(w * s / 16)) * 16, int(round(h * s / 16)) * 16]


def shapes(spec, box):
    """An L image the size of the box: white inside each ["rect" | "ellipse", x0, y0, x1, y1] or ["poly", [[x, y],
    ...]] (plate pixels)."""
    x0, y0, x1, y1 = box
    mk = Image.new("L", (x1 - x0, y1 - y0), 0)
    d = ImageDraw.Draw(mk)
    for sh in spec:
        if sh[0] == "poly":  # an arm's path, shoulder to hand
            d.polygon([(x - x0, y - y0) for x, y in sh[1]], fill=255)
            continue
        shape, a0, b0, a1, b1 = sh[:5]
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
        base = plate.crop((x0, y0, x1, y1))
        if r.get("init_from"):  # a second pass: the other region's picked take (the same box) is the start
            src = CFG["regions"][r["init_from"]]
            assert src["box"] == r["box"], f"{name}: init_from {r['init_from']} needs the same box"
            it, stem = picked(r["init_from"])
            base = Image.open(GEN / it / f"{stem}.png").convert("RGB").resize((x1 - x0, y1 - y0), Image.LANCZOS)
            crop = WORK / f"{name}_from.png"
            base.save(crop)
            print(f"{name}: from {stem}")
        orig = WORK / f"{name}_crop.png"
        if r.get("ref_out"):  # image 1 of an edit is the plate as the regions before this one compose it; written
            orig = WORK / f"{name}_out.png"  # once, as its takes were made from it (a rerun would put the fix in it)
            if not orig.exists():
                ref = layered(upto=name)[y0:y1, x0:x1]
                Image.fromarray(np.clip(ref + 0.5, 0, 255).astype(np.uint8)).save(orig)
        if r.get("clear"):  # what must go is filled from around it first, so image 1 no longer shows it
            import cv2
            hole = np.asarray(shapes(r["clear"], r["box"]))
            if r.get("edit_from_clear"):  # an edit's own image 1 is cleared (hands and props that must move)
                base = Image.open(orig).convert("RGB")
            raw = np.asarray(base)
            crop = WORK / f"{name}_clear.png"
            filled = cv2.inpaint(raw, hole, 15, cv2.INPAINT_TELEA).astype(np.float32)
            src = np.asarray(plate, np.float32)
            for sh in r["clear"]:
                if len(sh) >= 7 and sh[6] == "clone":  # the patch itself, tiled mirrored (no joins): rows and
                    from scipy import ndimage  # columns from their own, or, with the patch right above the shape,
                    sx0, sy0, sx1, sy1 = sh[5]  # rows mirrored about the shape's top edge, so they meet seamlessly
                    patch = src[sy0:sy1, sx0:sx1]  # (snow on a coat: a flat fill came back as a smooth block, log 31)
                    ph, pw = patch.shape[:2]

                    def refl(i, n):
                        i = np.mod(i, 2 * n)
                        return np.where(i < n, i, 2 * n - 1 - i)
                    rows = np.arange(y0, y1)
                    top = sh[2]
                    ri = refl(2 * top - 1 - rows - sy0 if sy1 == top else rows - sy0, ph)
                    tile = patch[ri][:, refl(np.arange(x0, x1) - sx0, pw)]
                    if len(sh) == 8:  # each row's colour from a strip of the plate beside the shape: a coat lit
                        ax0, _, ax1, _ = sh[7]  # warmer lower down, which a patch from one height gets wrong (log 31)
                        want = ndimage.gaussian_filter1d(np.median(src[y0:y1, ax0:ax1], 1), 8, axis=0)
                        have = ndimage.gaussian_filter1d(np.median(tile, 1), 8, axis=0)
                        tile = tile + (want - have)[:, None, :]
                elif len(sh) == 6:  # the colour of a patch of the plate (sample box) in place of the blur, with grain
                    from scipy import ndimage
                    sx0, sy0, sx1, sy1 = sh[5]
                    patch = src[sy0:sy1, sx0:sx1].reshape(-1, 3)
                    rng = np.random.default_rng(1225)
                    grain = ndimage.gaussian_filter(rng.normal(size=(y1 - y0, x1 - x0)), 1.0)
                    grain = grain / (grain.std() + 1e-6) * min(4.0, float(patch.std(0).mean()))
                    tile = np.median(patch, 0)[None, None, :] + grain[..., None]
                else:
                    continue
                a = ndimage.gaussian_filter(np.asarray(shapes([sh], r["box"]), np.float32) / 255, 2)[..., None]
                filled = filled * (1 - a) + tile * a
            Image.fromarray(np.clip(filled + 0.5, 0, 255).astype(np.uint8)).save(crop)
        mask_path = None
        if r.get("mask") or r.get("clear"):
            from scipy import ndimage
            mk = np.maximum(np.asarray(shapes(r.get("mask", []), r["box"])), np.asarray(shapes(r.get("clear", []), r["box"])))
            if r.get("unmask"):  # shapes the take leaves to the plate after all (a clear that came back as a blur)
                mk = np.where(np.asarray(shapes(r["unmask"], r["box"])) > 0, 0, mk)
            mk = ndimage.gaussian_filter(mk.astype(np.float32), r.get("mask_feather", CFG.get("mask_feather", 6)))
            mask_path = WORK / f"{name}_mask.png"
            Image.fromarray(np.clip(mk, 0, 255).astype(np.uint8)).convert("RGB").save(mask_path)
        for ps, denoise in (r.get("passes") or CFG.get("passes") or {None: 1.0}).items():
            tex = bool(ps and ps.startswith("t"))
            edit_mode = bool(ps and ps.startswith("e"))
            props = [] if tex else r.get("props", [])
            extra = {} if tex else r.get("ref_images", {})  # images of the region's own, after the props
            names = props + list(extra)
            first = 1 if ps and ps.startswith("n") else 2  # image number of the first prop
            refs = " ".join(f"Image {i + first} is a studio photograph, only a reference for "
                            f"{PROP_REF[p] if p in PROP_REF else extra[p]['desc']}; its "
                            f"backdrop and studio light are not used." for i, p in enumerate(names))
            if tex:
                subject = PREFACE_TEX.format(edit=r["tex"])
            else:
                text = r.get("edit_n", r.get("edit")) if first == 1 else r.get("edit_e" if edit_mode else "edit", r.get("edit"))
                edit = text.format(**{p: f"image {i + first}" for i, p in enumerate(names)})
                subject = (PREFACE_NOCROP if first == 1 else CFG.get("preface", PREFACE)).format(refs=refs, edit=edit)
            spec = {"stage": "prop_pass", "style": CFG.get("style", "film"), "size": gen_size(x1 - x0, y1 - y0),
                    "takes": CFG.get("takes", 2),
                    "refs": ([] if first == 1 or tex else
                             [str((crop if r.get("edit_from_clear") else orig) if edit_mode else crop)])
                    + props + [extra[p]["image"] for p in extra],
                    "_note": f"Prop pass on {CFG['take']}, box {r['box']} ({CFG_PATH}; scripts/prop_pass.py crops).",
                    "subject": subject.rstrip(".")}
            if edit_mode:  # from noise; compose takes only the mask
                spec.update({"v": CFG.get("v", 1), "compose_mask": str(mask_path)})
            elif ps:
                spec.update({"init": str(crop), "denoise": denoise, "v": CFG.get("v", 1)})
                if mask_path:
                    spec["mask"] = str(mask_path)
            cfg["items"][item(name, ps)] = spec
            print(f"{item(name, ps)}: {crop} {x1 - x0}x{y1 - y0} -> {spec['size']}, denoise {denoise}")
    STILLS_PATH.write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n")


def colour_match(new, ref, mask_path, dy, dx, ring_px=30, ridge=0.05, boxes=(), highlights=None):
    """The take's colours mapped to the plate's by an affine RGB transform (3x3 and an offset), fitted by least squares
    on the pixels of a ring around the mask, where the take and the plate show the same thing; pulled towards no change
    by a small ridge. The edits come back cooler and bluer than the plate (production log 26), and a mean shift alone
    turned a violet scarf orange. With boxes (box pixels; a region's "match_boxes"), the fit uses only the ring inside
    them: where the ring is mostly other things (a wall, a scarf, someone else's coat), the person's own coat beside
    the mask; a region's "match_ring" widens the ring (ring_px) to reach it (verse 8's snap arm: his shirt fills the
    first 30 px beside it). The fit, learnt on mid-tones, turns a lantern's light orange: with highlights [lo, hi] (a region's
    "keep_highlights"), the take's own colours come back where its brightest channel passes lo, wholly by hi."""
    from scipy import ndimage
    m = np.asarray(Image.open(mask_path).convert("L"), np.float32) / 255
    ring = ndimage.binary_dilation(m > 0.05, iterations=ring_px) & (m <= 0.05)
    if boxes:
        inb = np.zeros_like(ring)
        for a0, b0, a1, b1 in boxes:
            inb[max(0, b0):b1, max(0, a0):a1] = True
        ring &= inb
    ring_new = np.roll(ring, (-dy, -dx), (0, 1))  # the take moves by (dy, dx) onto the plate
    if ring.sum() < 200:
        return new
    X = np.concatenate([new[ring_new] / 255, np.ones((int(ring.sum()), 1), np.float32)], 1)
    Y = ref[ring] / 255
    eye = np.vstack([np.eye(3), np.zeros((1, 3))]).astype(np.float32)
    lam = ridge * len(X)
    M = np.linalg.solve(X.T @ X + lam * np.eye(4), X.T @ Y + lam * eye)
    flat = np.concatenate([new.reshape(-1, 3) / 255, np.ones((new.shape[0] * new.shape[1], 1), np.float32)], 1)
    fitted = np.clip(flat @ M * 255, 0, 255).reshape(new.shape).astype(np.float32)
    if highlights:
        lo, hi = highlights
        w = np.clip((new.max(2, keepdims=True) - lo) / (hi - lo), 0, 1)
        fitted = fitted * (1 - w) + new * w
    return fitted


def fit_take(path, r):
    """A take fitted to the plate by a similarity transform (scale, turn, shift) from SIFT matches between r["fit"]'s
    "plate" rect (plate px) and its "take" rect (the take's own px), both on its owner's face and coat, away from what
    the take changes: for a take FLUX reframed (verse 8's snap arm s1226 drew him 1.07x larger and 40 px higher, so
    the plain fit to the box gave his arm the wrong size; production log 41). Returned in the box's pixels."""
    import cv2
    x0, y0, x1, y1 = r["box"]
    plate = cv2.cvtColor(cv2.imread(str(PLATE)), cv2.COLOR_BGR2GRAY)
    take_c = cv2.imread(str(path))
    sift = cv2.SIFT_create(4000)
    kps = []
    for im, (a, b, c, d) in ((cv2.cvtColor(take_c, cv2.COLOR_BGR2GRAY), r["fit"]["take"]), (plate, r["fit"]["plate"])):
        m = np.zeros(im.shape, np.uint8)
        m[b:d, a:c] = 255
        kps.append(sift.detectAndCompute(im, m))
    (k1, d1), (k2, d2) = kps
    good = [a for a, b in cv2.BFMatcher().knnMatch(d1, d2, k=2) if a.distance < 0.75 * b.distance]
    A, inl = cv2.estimateAffinePartial2D(np.float32([k1[g.queryIdx].pt for g in good]),
                                         np.float32([k2[g.trainIdx].pt for g in good]),
                                         method=cv2.RANSAC, ransacReprojThreshold=3)
    print(f"fit: {len(good)} matches, {int(inl.sum())} inliers; scale {np.hypot(A[0, 0], A[1, 0]):.4f} "
          f"(the box's {(x1 - x0) / take_c.shape[1]:.4f}), turn {np.degrees(np.arctan2(A[1, 0], A[0, 0])):.2f} deg, "
          f"shift {A[:, 2].round(1).tolist()}")
    A[:, 2] -= [x0, y0]
    rgb = cv2.cvtColor(take_c, cv2.COLOR_BGR2RGB)
    return cv2.warpAffine(rgb, A, (x1 - x0, y1 - y0), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REFLECT)


def lab_match(new, ref, rects, box):
    """The take's Lab channels each mapped by a gain and an offset, fitted by least squares on pixel pairs (both blurred
    3 px) inside rects (plate px) where the take and the plate show the same thing (a region's "match_lab"): verse 8's
    snap arm, whose FLUX take came back warmer, brighter and more contrasty throughout (b +9 to +18 on his face and
    coat; production log 41), fitted on his face and lit lapel. colour_match's affine RGB fit on the mask's ring, mostly
    the night there, greyed it, or lifted its darks to orange."""
    import cv2
    x0, y0 = box[:2]

    def to_lab(im):
        return cv2.cvtColor(np.clip(im + 0.5, 0, 255).astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)

    bt, br = to_lab(cv2.GaussianBlur(new, (0, 0), 3)), to_lab(cv2.GaussianBlur(ref, (0, 0), 3))
    sel = np.zeros(new.shape[:2], bool)
    for a, b, c, d in rects:
        sel[b - y0:d - y0, a - x0:c - x0] = True
    lab = to_lab(new)
    fits = []
    for ch in range(3):
        g, o = np.linalg.lstsq(np.stack([bt[sel, ch], np.ones(int(sel.sum()), np.float32)], 1), br[sel, ch],
                               rcond=None)[0]
        lab[..., ch] = lab[..., ch] * g + o
        fits.append(f"{g:.3f} x + {o:.1f}")
    print(f"lab_match on {int(sel.sum())} px: L {fits[0]}, a {fits[1]}, b {fits[2]}")
    return cv2.cvtColor(np.clip(lab + 0.5, 0, 255).astype(np.uint8), cv2.COLOR_LAB2RGB).astype(np.float32)


def layered(upto=None, cells=None):
    """The plate with each region's picked take laid back, in order; with upto, only the regions before that one."""
    from face_pass import phase_shift
    plate = np.asarray(Image.open(PLATE).convert("RGB")).astype(np.float32)
    H, W = plate.shape[:2]
    out = plate.copy()
    rr = CFG.get("ramp", 24)
    for name, r in CFG["regions"].items():
        if name == upto:
            break
        if r.get("skip"):  # superseded (the note says why): its takes stay, compose leaves it out
            if cells is not None:
                print(f"{name}: skipped ({r['skip']})")
            continue
        x0, y0, x1, y1 = r["box"]
        bw, bh = x1 - x0, y1 - y0
        it, stem = picked(name)
        if upto and not (GEN / it / f"{stem}.png").exists():  # a region not made yet, building another's image 1
            continue
        if r.get("fit"):  # a reframed take, fitted to the plate (fit_take)
            new = fit_take(GEN / it / f"{stem}.png", r).astype(np.float32)
        else:
            new = np.asarray(Image.open(GEN / it / f"{stem}.png").convert("RGB").resize((bw, bh), Image.LANCZOS))
            new = new.astype(np.float32)
        spec = json.load(open(STILLS_PATH))["items"][it]
        if spec.get("mask") or r.get("fit"):  # inpainted, or fitted: in place (an inpaint's mask alone goes back)
            dy = dx = 0
        else:
            dy, dx = phase_shift(out[y0:y1, x0:x1].mean(2), new.mean(2), CFG.get("max_shift", 16))
        if r.get("match_lab"):  # the take's Lab fitted to the plate's where both show the same thing (lab_match)
            new = lab_match(new, out[y0:y1, x0:x1], r["match_lab"], r["box"])
        if spec.get("compose_mask") and r.get("match", True):  # an edit from noise: its colours mapped to the plate's
            # around the mask ("match": false keeps the take's own, where they already agree and no ring fits: verse 8's
            # snap arm, its ring the night and his shirt)
            new = colour_match(new, out[y0:y1, x0:x1], spec["compose_mask"], dy, dx, ring_px=r.get("match_ring", 30),
                               boxes=[[a - x0, b - y0, c - x0, d - y0] for a, b, c, d in r.get("match_boxes", [])],
                               highlights=r.get("keep_highlights"))
        placed = np.zeros_like(plate)
        ya, yb, xa, xb = max(0, y0 + dy), min(H, y0 + dy + bh), max(0, x0 + dx), min(W, x0 + dx + bw)
        placed[ya:yb, xa:xb] = new[ya - y0 - dy:yb - y0 - dy, xa - x0 - dx:xb - x0 - dx]
        yy, xx = np.arange(H)[:, None].astype(np.float32), np.arange(W)[None, :].astype(np.float32)
        big = np.full((H, W), 1e9, np.float32)
        dist = np.minimum.reduce([big if ya == 0 else yy - ya + 0.5 + 0 * xx, big if yb == H else yb - 0.5 - yy + 0 * xx,
                                  big if xa == 0 else xx - xa + 0.5 + 0 * yy, big if xb == W else xb - 0.5 - xx + 0 * yy])
        inside = (yy >= ya) & (yy < yb) & (xx >= xa) & (xx < xb)
        a = np.where(inside, np.clip(dist / rr, 0, 1), 0)[..., None]
        if spec.get("mask") or spec.get("compose_mask"):
            a = np.zeros((H, W, 1), np.float32)
            a[y0:y1, x0:x1, 0] = np.asarray(Image.open(spec.get("mask") or spec["compose_mask"]).convert("L"),
                                            np.float32) / 255
        out = out * (1 - a) + placed * a
        for shape, like in r.get("recolour", []):  # a take's skin in its owner's colour: inside the shape (feathered),
            import cv2  # its mean hue (Lab a*, b*) moved to that of the box "like" (her own skin), its chroma to the
            from scipy import ndimage  # box's scaled by their lightness (a hand in shadow beside one in lantern light)
            w = ndimage.gaussian_filter(np.asarray(shapes([shape], [0, 0, W, H]), np.float32) / 255, 3)
            lab = cv2.cvtColor(np.clip(out + 0.5, 0, 255).astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)
            lx0, ly0, lx1, ly1 = like
            ref = lab[ly0:ly1, lx0:lx1].reshape(-1, 3).mean(0)
            core = lab[w > 0.5].mean(0)  # the shape's core, not its feathered rim (a jacket round a hand)
            have = core[1:]
            want = 128 + (ref[1:] - 128) * min(1.0, core[0] / ref[0])
            lab[..., 1:] += (want - have)[None, None, :] * w[..., None]
            rgb = cv2.cvtColor(np.clip(lab + 0.5, 0, 255).astype(np.uint8), cv2.COLOR_LAB2RGB).astype(np.float32)
            out = out * (1 - w[..., None]) + rgb * w[..., None]
            if cells is not None:
                print(f"{name}: recoloured {shape[:5]} a*, b* {np.round(have - 128, 1)} -> {np.round(want - 128, 1)}")
        if cells is not None:
            print(f"{name}: {stem}, box {r['box']}, shift dx {dx} dy {dy}")
            cells.append((name, Image.fromarray(plate[y0:y1, x0:x1].astype(np.uint8)),
                          Image.fromarray(np.clip(out[y0:y1, x0:x1] + 0.5, 0, 255).astype(np.uint8))))
    return out


def compose():
    cells = []
    out = layered(cells=cells)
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
