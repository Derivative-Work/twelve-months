"""Face pass on a group still: each person's head made again at about 1 MP, img2img from the crop with the caroler's
sheet hero as the reference, then laid back inside that person's SAM 3.1 matte (config/face_pass.json; human
interventions 11).

measure  (new plates) SAM 3.1 through ComfyUI, run inside scripts/comfy_batch.sh: the plate take's people ("person:8")
         and faces ("face:8"), saved as assets/gen/face_pass/<take>/mattes.npz (the people, as `matte` writes) and
         faces.npz: at a low --threshold, masks that repeat a better one are dropped, --people keeps the N best
         people, and each person keeps one face, the best inside it. measure.json holds each face's box, centre and mouth, its person's box, and a draft of the config's
         person entry (box, point, fade); review/m3/<take>_measure.jpg numbers the faces left to right. --take names
         the plate take when there is no config yet; with --draft it also writes the config (--config), people keyed
         face0, face1, ... for renaming to the carolers.
crops    cuts each person's box from the plate take into assets/gen/face_pass/<take>/<caroler>_crop.png and writes
         the stills items fp_<plate>_<caroler>_<pass> (the config's "stage", by default face_pass2) into
         config/stills.json, one per pass: the person's "passes" (names), or else every one of the config's "passes"
         (denoise strengths). Each has init the crop, refs [the caroler's sheet hero], the box's aspect at about 1 MP.
         stills.py makes them like any other still: `scripts/stills.py --stage face_pass2`.
matte    SAM 3.1 person mattes of the plate take, through ComfyUI (run inside scripts/comfy_batch.sh):
         assets/gen/face_pass/<take>/mattes.npz, bool [person, height, width].
compose  lays each person's picked pass back (a person with "keep", a note, keeps the plate's own face) (config/picks.json: the first of the person's pass items with a pick;
         with none, the first pass's seed 1225): scaled to its box, aligned
         to the crop by phase correlation (at most max_shift px), weighted by the person's matte ("dilate" px into the
         background, never into another person, or shrunk by a negative "dilate"; feathered), ramped at the box's inner edges, and faded out between
         the person's "fade" rows (plate pixels, just below the chin: the pass is for the head). Writes
         assets/gen/stills/<plate>/<out>.png and review/m3/<out>.jpg (before and after, then each caroler's hero,
         before and after). Prints each person's shift and matte size. A person's "tone" [fl, fab] moves the pass's mean
         Lab, where it is laid back, towards the plate's there (L by fl, a* and b* by fab): a face the pass lit orange
         takes the plate's light.
lips     (run inside scripts/comfy_batch.sh) each measured face's lips on a plate take, by SAM 3.1: "lips" in measure.json.
Usage: .venv/bin/python -I scripts/face_pass.py crops | matte | measure [--take T --draft] [--threshold 0.5 --letterbox --people N] | lips [--take T] | compose [--config C]
       (the default config is the first group plate's, config/face_pass.json; verse plates: config/face_pass/<plate>.json)
"""
import json
import re
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

sys.path.insert(0, str(Path(__file__).parent))

CFG_PATH = Path(sys.argv[sys.argv.index("--config") + 1]) if "--config" in sys.argv else Path("config/face_pass.json")
CFG = json.load(open(CFG_PATH)) if CFG_PATH.exists() else None
SHEETS = json.load(open("config/sheets.json"))
STILLS_PATH = Path("config/stills.json")
GEN = Path("assets/gen/stills")
SAM3 = "sam3.1_multiplex_fp16.safetensors"
# measure's detection score threshold: at 0.5, four of the nine verse plates lost their leftmost person (the
# node squashes the plate to 1008x1008); 0.3 did not find them, 0.1 with the plate letterboxed did
THRESHOLD = float(sys.argv[sys.argv.index("--threshold") + 1]) if "--threshold" in sys.argv else 0.5
# --letterbox pads the plate to a square before detection; --people N keeps the N best people after duplicates go
LETTERBOX = "--letterbox" in sys.argv
KEEP = int(sys.argv[sys.argv.index("--people") + 1]) if "--people" in sys.argv else 0


def paths(cfg):
    global PLATE, WORK, MATTES
    PLATE = GEN / cfg["plate"] / f"{cfg['take']}.png"
    WORK = Path("assets/gen/face_pass") / cfg["take"]
    MATTES = WORK / "mattes.npz"


if CFG:
    paths(CFG)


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
        for ps in p.get("passes", list(CFG["passes"])):
            denoise = CFG["passes"][ps]
            cfg["items"][item(name, ps)] = {
                "stage": CFG.get("stage", "face_pass2"), "style": "film", "size": gen_size(x1 - x0, y1 - y0), "takes": 1,
                "v": CFG.get("v", 1),
                "init": str(crop), "denoise": denoise, "refs": [f"sheet_{name}_hero"],
                "_note": (f"Face pass on {CFG['take']}, box {p['box']}, img2img at denoise {denoise} "
                          f"({CFG_PATH}; scripts/face_pass.py crops)."),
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
                              "threshold": THRESHOLD, "refine_iterations": 2, "individual_masks": True}},
        "img": {"class_type": "MaskToImage", "inputs": {"mask": ["detect", 0]}},
        "save": {"class_type": "SaveImage", "inputs": {"images": ["img", 0], "filename_prefix": f"tm/mattes/{CFG['take']}"}},
    }
    outputs, secs = cc.run(g)
    with tempfile.TemporaryDirectory() as tmp:
        m = np.stack([np.asarray(Image.open(cc.download(im, Path(tmp) / f"{k}.png")).convert("L")) > 127
                      for k, im in enumerate(outputs["save"]["images"])])
    np.savez_compressed(MATTES, masks=m)
    print(f"mattes: {MATTES} {m.shape}, people found: {len(m)}, pixels {[int(v.sum()) for v in m]} ({secs:.1f} s)")


def detect_graph(image, prompts):
    g = {"ckpt": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": SAM3}},
         "image": {"class_type": "LoadImage", "inputs": {"image": image}}}
    for key, text in prompts.items():
        g[f"{key}_text"] = {"class_type": "CLIPTextEncode", "inputs": {"text": text, "clip": ["ckpt", 1]}}
        g[f"{key}_detect"] = {"class_type": "SAM3_Detect",
                              "inputs": {"model": ["ckpt", 0], "image": ["image", 0], "conditioning": [f"{key}_text", 0],
                                         "threshold": THRESHOLD, "refine_iterations": 2, "individual_masks": True}}
        g[f"{key}_img"] = {"class_type": "MaskToImage", "inputs": {"mask": [f"{key}_detect", 0]}}
        g[key] = {"class_type": "SaveImage", "inputs": {"images": [f"{key}_img", 0],
                                                        "filename_prefix": f"tm/mattes/{WORK.name}_{key}"}}
    return g


def bbox(mask):
    ys, xs = np.nonzero(mask)
    return [int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1]


def measure():
    """People and faces on a plate take, numbered left to right by face, with a draft person entry for each face."""
    import comfy_client as cc
    take = sys.argv[sys.argv.index("--take") + 1] if "--take" in sys.argv else CFG["take"]
    # verse_04_v2_s1226 is in verse_04/; the config's own take in its plate (a take named ..._fp_snap, log 41)
    plate_name = CFG["plate"] if CFG and CFG["take"] == take else re.sub(r"_v\d+$", "", take.rsplit("_s", 1)[0])
    paths({"plate": plate_name, "take": take})
    WORK.mkdir(parents=True, exist_ok=True)
    faces_path = WORK / "faces.npz"
    todo = {key: text for key, text, path in (("people", "person:8", MATTES), ("faces", "face:8", faces_path))
            if not path.exists()}  # an existing person matte (a plate already face-passed) is kept as it is
    if todo:
        plate_im = Image.open(PLATE).convert("RGB")
        pw, ph = plate_im.size
        if LETTERBOX:  # the node squashes its input to 1008x1008: padded to a square first, the people keep their shape
            square = Image.new("RGB", (max(pw, ph),) * 2)
            ox, oy = (square.width - pw) // 2, (square.height - ph) // 2
            square.paste(plate_im, (ox, oy))
            tmp_in = WORK / "measure_input.png"
            square.save(tmp_in)
            image = cc.upload_image(tmp_in)
        else:
            ox, oy = 0, 0
            image = cc.upload_image(PLATE)
        outputs, secs = cc.run(detect_graph(image, todo))
        with tempfile.TemporaryDirectory() as tmp:
            got = {key: np.stack([np.asarray(Image.open(cc.download(im, Path(tmp) / f"{key}{k}.png")).convert("L"))[oy:oy + ph, ox:ox + pw] > 127
                                  for k, im in enumerate(outputs[key]["images"])]) for key in todo}
        raw = {k: len(v) for k, v in got.items()}
        for key in got:  # in score order: a mask that mostly repeats a better one is dropped (at low thresholds SAM 3.1
            kept = []    # gives the same face or person twice)
            for m in got[key]:
                if m.any() and all((m & k).sum() / (m | k).sum() < 0.5 for k in kept):
                    kept.append(m)
            got[key] = np.stack(kept)
        if "people" in got and KEEP:
            got["people"] = got["people"][:KEEP]
        if "faces" in got:  # one face per person: the best-scoring face inside each person
            ppl = got.get("people", np.load(MATTES)["masks"] if MATTES.exists() else None)
            owner, kept = set(), []
            for f in got["faces"]:
                cover = [float(p[f].mean()) for p in ppl]
                k = int(np.argmax(cover))
                if cover[k] > 0.5 and k not in owner:
                    owner.add(k)
                    kept.append(f)
            got["faces"] = np.stack(kept)
        print(f"SAM 3.1 (threshold {THRESHOLD}{', letterboxed' if LETTERBOX else ''}): "
              f"{', '.join(f'{len(v)} {k} (of {raw[k]})' for k, v in got.items())} ({secs:.1f} s)")
        for key, path in (("people", MATTES), ("faces", faces_path)):
            if key in got:
                np.savez_compressed(path, masks=got[key])
    people, faces = np.load(MATTES)["masks"], np.load(faces_path)["masks"]
    H, W = people.shape[1:]
    found = []
    for f in faces:
        fx0, fy0, fx1, fy1 = bbox(f)
        cx, cy = (fx0 + fx1) // 2, (fy0 + fy1) // 2
        cover = [float(p[f].mean()) for p in people]
        k = int(np.argmax(cover))
        w, h = fx1 - fx0, fy1 - fy0
        # SAM 3.1's face mask starts under the hair or the hat and runs a little below the chin: on the first group
        # plate the hand-measured mouths sat at 57-74% of its height (0.62 here) and the hand-set fade rows at about
        # -5% to +25% of it from its bottom edge
        box = [max(0, round(fx0 - 0.85 * w)), max(0, round(fy0 - 0.85 * h)), min(W, round(fx1 + 0.85 * w)),
               min(H, round(fy1 + 0.75 * h))]
        found.append({"face": [fx0, fy0, fx1, fy1], "centre": [cx, cy], "size": [w, h],
                      "mouth": [round(cx / W, 3), round((fy0 + 0.62 * h) / H, 3)],
                      "person": k, "person cover": round(cover[k], 2), "person box": bbox(people[k]),
                      "draft": {"box": box, "point": [cx, cy], "fade": [round(fy1 - 0.05 * h), round(fy1 + 0.25 * h)]}})
    found.sort(key=lambda d: d["centre"][0])
    (WORK / "measure.json").write_text(json.dumps({"take": take, "size": [W, H], "people": len(people),
                                                    "faces": found}, indent=1) + "\n")
    over = np.asarray(Image.open(PLATE).convert("RGB")).astype(np.float32)
    tint = np.array([[255, 80, 80], [80, 255, 80], [80, 160, 255], [255, 220, 60], [255, 80, 255], [80, 255, 255],
                     [255, 160, 60], [200, 200, 200]], np.float32)
    for k, p in enumerate(people):
        over[p] = over[p] * 0.7 + tint[k % len(tint)] * 0.3
    im = Image.fromarray(over.astype(np.uint8))
    d = ImageDraw.Draw(im)
    F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
    for n, f in enumerate(found):
        d.rectangle(f["face"], outline=(255, 255, 0), width=2)
        d.rectangle(f["draft"]["box"], outline=(255, 255, 255), width=1)
        d.text((f["face"][0], max(0, f["face"][1] - 26)), f"face{n} p{f['person']}", fill=(255, 255, 0), font=F)
    dest = Path("review/m3") / f"{take}_measure.jpg"
    im.save(dest, quality=90)
    for n, f in enumerate(found):
        print(f"face{n}: face {f['face']} ({f['size'][0]}x{f['size'][1]}), person {f['person']} "
              f"(cover {f['person cover']}), person box {f['person box']}, draft {f['draft']}")
    print(f"review: {dest}")
    if "--draft" in sys.argv and not CFG_PATH.exists():
        base = json.load(open("config/face_pass.json"))
        cfg = {"_doc": (f"Face pass on the verse plate {take} (scripts/face_pass.py; decisions 10 and 11): boxes, points "
                        "and fade rows drafted from SAM 3.1's faces (measure), checked on the plate, and the people "
                        "renamed from face<n> to the carolers."),
               "plate": plate_name, "take": take, "out": f"{take}_fp", "stage": "face_pass_verse",
               **{k: base[k] for k in ("megapixels", "preface", "passes", "subject", "matte")},
               "people": {f"face{n}": f["draft"] for n, f in enumerate(found)}}
        CFG_PATH.parent.mkdir(parents=True, exist_ok=True)
        CFG_PATH.write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n")
        print(f"draft: {CFG_PATH}")


def lips():
    """Each measured face's lips on a plate take, by SAM 3.1 ("lips:8", letterboxed as measure is), for the clips' mouths
    and the breath puffs: SAM's face masks run from under the hair to below the chin, and a mouth at 62% of one sat up
    to 33 px off on verse 2's plate (the lead's fringe pulls the mask sideways). Adds to each face in measure.json its
    "lips" (plate fractions of the lips' centre) and "lips box", found on the config's face-passed plate (its "out")
    when the take is the config's; review/m3/<take>_lips.jpg."""
    import comfy_client as cc
    take = sys.argv[sys.argv.index("--take") + 1] if "--take" in sys.argv else CFG["take"]
    plate_name = CFG["plate"] if CFG and CFG["take"] == take else re.sub(r"_v\d+$", "", take.rsplit("_s", 1)[0])
    paths({"plate": plate_name, "take": take})
    meas_path = WORK / "measure.json"
    meas = json.load(open(meas_path))
    faces = np.load(WORK / "faces.npz")["masks"]
    src = PLATE  # the face-passed plate when there is one: the clips run on it, and compose moved faces up to 5 px
    if CFG and CFG["take"] == take and (GEN / plate_name / f"{CFG['out']}.png").exists():
        src = GEN / plate_name / f"{CFG['out']}.png"
    print(f"lips on {src}")
    plate_im = Image.open(src).convert("RGB")
    pw, ph = plate_im.size
    square = Image.new("RGB", (max(pw, ph),) * 2)
    ox, oy = (square.width - pw) // 2, (square.height - ph) // 2
    square.paste(plate_im, (ox, oy))
    tmp_in = WORK / "lips_input.png"
    square.save(tmp_in)
    outputs, secs = cc.run(detect_graph(cc.upload_image(tmp_in), {"lips": "lips:8"}))
    with tempfile.TemporaryDirectory() as tmp:
        got = [np.asarray(Image.open(cc.download(im, Path(tmp) / f"lips{k}.png")).convert("L"))[oy:oy + ph, ox:ox + pw] > 127
               for k, im in enumerate(outputs["lips"]["images"])]
    by_face = {}
    for m in got:  # in score order: each face keeps the best lips inside it
        if not m.any():
            continue
        cover = [float(f[m].mean()) for f in faces]
        k = int(np.argmax(cover))
        if cover[k] > 0.5 and k not in by_face:
            by_face[k] = m
    print(f"SAM 3.1 lips (threshold {THRESHOLD}, letterboxed): {len(got)} found, {len(by_face)} inside a face ({secs:.1f} s)")
    im = plate_im.copy()
    d = ImageDraw.Draw(im)
    for f in meas["faces"]:
        k = next(i for i, fm in enumerate(faces) if bbox(fm) == f["face"])
        if k not in by_face:
            print(f"face at {f['centre']}: no lips found, its mouth stays the draft {f['mouth']}")
            continue
        ys, xs = np.nonzero(by_face[k])
        cx, cy = float(xs.mean()), float(ys.mean())
        f["lips"], f["lips box"] = [round(cx / pw, 3), round(cy / ph, 3)], bbox(by_face[k])
        d.rectangle(f["lips box"], outline=(0, 255, 255), width=1)
        d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(0, 255, 255))
        dx, dy = round(cx - f["mouth"][0] * pw), round(cy - f["mouth"][1] * ph)
        print(f"face at {f['centre']}: lips {f['lips box']}, centre {f['lips']} (the draft mouth off by {dx}, {dy} px)")
    meas_path.write_text(json.dumps(meas, indent=1) + "\n")
    dest = Path("review/m3") / f"{take}_lips.jpg"
    im.save(dest, quality=90)
    print(f"review: {dest}")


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
        if p.get("keep"):  # the plate's own face stays: every pass failed (the note says why)
            report.append(f"{name}: kept as on the plate ({p['keep']})")
            continue
        x0, y0, x1, y1 = p["box"]
        bw, bh = x1 - x0, y1 - y0
        its = [item(name, ps) for ps in p.get("passes", list(CFG["passes"]))]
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
        tone = ""
        if "tone" in p:  # the pass's face in the plate's light: its mean Lab moved to the plate's where it is laid back
            import cv2
            core = (a[..., 0] > 0.5) & (placed.max(2) > 0)
            lab_new = cv2.cvtColor(np.clip(placed, 0, 255).astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)
            lab_old = cv2.cvtColor(np.clip(out, 0, 255).astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)
            # weighted by lightness: skin takes the shift, dark hair (which a cooler b* turned navy) next to none
            lw = np.clip((lab_new[..., 0] - 100) / 50, 0, 1)  # cv2 L, 0-255: skin about 125-160, hair sheen below
            wc = lw[core][:, None]
            have, want = (lab_new[core] * wc).sum(0) / wc.sum(), (lab_old[core] * wc).sum(0) / wc.sum()
            fl, fab = p["tone"]
            lab_new += (want - have) * np.array([fl, fab, fab], np.float32) * lw[..., None]
            placed = cv2.cvtColor(np.clip(lab_new + 0.5, 0, 255).astype(np.uint8), cv2.COLOR_LAB2RGB).astype(np.float32)
            tone = (f", tone L a* b* {np.round(have - [0, 128, 128], 1).tolist()} -> "
                    f"{np.round(have + (want - have) * [fl, fab, fab] - [0, 128, 128], 1).tolist()}")
        out = out * (1 - a) + placed * a
        report.append(f"{name}: {stem}, person {k} of {len(m)}, shift dx {dx} dy {dy}, matte {int(me.sum())} px, "
                      f"laid back {int((a[..., 0] > 0.5).sum())} px{tone}")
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
    {"crops": crops, "matte": matte, "measure": measure, "lips": lips, "compose": compose}[sys.argv[1]]()
