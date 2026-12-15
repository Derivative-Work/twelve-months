"""Per-face lip sync for a group shot (human interventions 10): the node pack drives one voice track per take, so a group
plate is made of several LongCat takes composited.

1. The base take: the whole plate, driven by the config's "base" stems (the backing vocals: the carolers who sing the
   backing part sing with it, and rest when it rests).
2. A take per face in "faces": a crop of the plate around that face (in plate pixels, scaled up by "scale" for the
   model), driven by that face's own stems (the lead's face by the lead vocal).
3. The composite: each face take is scaled back to its crop and laid over the base.
   - With "matte" (production log 13): SAM 3.1 tracks every person in the base take and in the face take (ComfyUI's
     SAM3_VideoTrack, text prompt "person"); the face's own person is the one under its "point" (plate pixels). The
     face take is laid inside the union of that person's two mattes, base and face take, frame by frame, widened by
     "dilate" pixels into the background (never into the other people) and feathered outside that: so neither take's
     version of the person shows through the other, and the other carolers are always the base take's.
     With "props" in "matte" (production log 37), SAM 3.1 also tracks each prop word ("paper lantern", "sleigh bells")
     through both takes, and the props the person holds (their matte touches that person's more than the others') join
     the union: SAM's "person" leaves a held prop out, and where the hand sits elsewhere in the face take, the base
     take's copy of the lantern or the bells showed beside the face take's (the maintainer's bells on verse 8).
     SAM's "sleigh bells" mostly finds the lanterns, though, and lost the strand itself, so with "grow" (px) the union
     also takes, frame by frame, what lies within that distance of it, off the other people, where the two takes
     disagree (more than "grow_diff" levels, default 30, smoothed; blobs that touch the union): whatever the hand holds,
     below plate row "grow_top" (default 0), where the hands are; above it, verse 4's pilot take walked a passer-by past
     his head, and the growth took him in (production log 39). A matte's "include" (["rect" | "ellipse", x0, y0, x1, y1, feather] in plate pixels, the
     feather a Gaussian sigma in px, 0 if left out; every frame) raises the face take's weight to the shape's by hand and
     lifts the fade at an inner crop edge inside it: a hand SAM gave to the person behind it comes from the same take as
     its arm (feathered, so the coat beside it cross-fades instead of breaking), and a held prop's take runs to the
     crop's edge instead of fading into another take's copy of the prop, which swings elsewhere. A clip's "paint" boxes
     ([x0, y0, x1, y1]) are then filled from their sides on every frame (OpenCV's Telea inpainting): the strip past that
     crop's edge where the other takes' copy of the lantern still shows (verse 10's maintainer, production log 39).
     With "plate_mattes" (the plate's people from scripts/face_pass.py measure; production log 19) the tracker starts
     from those people instead of looking for them: on verse 2's plate the text search lost the lead and kept ChatGPT
     only in flashes. The crop
     should hold the whole person, down to the frame's edge, so no seam crosses the body.
   - Without (faces_v11): a feathered ellipse (plate pixels: centre x, centre y, radius x, radius y). Where the
     ellipse cut the hair and the scarf, the base take's head showed through its soft edge (human interventions 12).

The base take's seed is the config's base "seed" if it has one (a retake of the base alone: verse 9's invented a
prop; production log 37), else --seed; the face takes and the composite's name keep --seed.
Takes go to assets/gen/lipsync/faces/<out>/, the config's "out" (default: the clip id; scripts/verse_clips.py writes
<plate>/<clip id>, so takes of one clip on two plates never meet), with the prompt files and the log rows named by
<out> with "_" for "/" (base_s<seed>.mp4, <face>_s<seed>.mp4, the crops as PNG, and the
composite comp_s<seed>.mp4 with comp_s<seed>_song.mp4, the song muxed in; a config's "comp" renames the composite, so
configs of one clip that differ only in their faces share the base take and every face take they have in common);
faces are laid in the config's order, so a face further back goes first; prompts verbatim in log/prompts/lipsync/,
one row per take in log/prompts/lipsync.md. Existing takes are skipped, so the same command resumes a stopped batch;
the composite is CPU-only and is redone with --composite-only.
Usage: .venv/bin/python -I scripts/lipsync_faces.py --config config/lipsync_faces.json [--seed 1225] [--composite-only]
       (the takes inside scripts/comfy_batch.sh: one process, one job at a time)
"""
import argparse
import datetime
import json
import subprocess
import sys
from pathlib import Path

import tempfile

import cv2
import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

sys.path.insert(0, str(Path(__file__).parent))
import comfy_client as cc  # noqa: E402
import lipsync_test as lt  # noqa: E402

CLIPS = Path("audio/test")
FACES = Path("assets/gen/lipsync/faces")
FPS = 25
SAM3 = "sam3.1_multiplex_fp16.safetensors"  # Comfy-Org/sam3.1 @7bb8374 (SAM License), in ComfyUI's checkpoints


def cut(stems, c, dest):
    """The clip of the sum of the given stems, 24-bit WAV. A file already there must be the clip's length: the lip-sync
    test's clips share these names, and verse 10's opening once took the test's 5.7 s song (production log 39)."""
    if dest.exists():
        info = sf.info(dest)
        if info.frames != round(c["end"] * info.samplerate) - round(c["start"] * info.samplerate):
            raise SystemExit(f"{dest} is {info.duration:.3f} s, not this clip's {c['end'] - c['start']:.3f} s: move it to archive/")
    else:
        x = None
        for src in stems:
            info = sf.info(src)
            y, sr = sf.read(src, start=round(c["start"] * info.samplerate), stop=round(c["end"] * info.samplerate),
                            dtype="float32", always_2d=True)
            x = y if x is None else x + y
        sf.write(dest, np.clip(x, -1, 1), sr, subtype="PCM_24")
    return dest


def frames(video):
    probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                            "-of", "csv=p=0", str(video)], capture_output=True, text=True, check=True).stdout
    w, h = (int(x) for x in probe.strip().split(",")[:2])
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)


def out_tag(out_dir):
    """The takes' folder under FACES, "/" read as "_": names the prompt files, the log rows and the staged inputs."""
    return "_".join(out_dir.relative_to(FACES).parts)


def take(cfg, image_path, audio_path, prompt, size, seed, dest, label):
    if dest.exists():
        return
    c = cfg["clip"]
    tag = out_tag(dest.parent)
    image = lt.stage_input(image_path, Path(image_path).name)
    audio = lt.stage_input(audio_path, Path(audio_path).name)
    w, h = size
    stem = dest.stem
    outputs, secs = cc.run(lt.graph(prompt, image, audio, seed, w, h, f"tm/lipsync/{tag}_{stem}"), timeout=7200)
    vid = next(v for vs in outputs["save"].values() if isinstance(vs, list) for v in vs if isinstance(v, dict))
    cc.download(vid, dest)
    (lt.PROMPTS / f"{tag}_{label}.txt").write_text(prompt + "\n")
    when = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
    with open(lt.LOG, "a") as f:
        f.write(f"| {tag}_{stem} ({label}) | {c['start']:.2f}–{c['end']:.2f} | {seed} | {w}×{h} | `{image_path}` | "
                f"`{dest}` | {secs:.1f} | {when} |\n")
    print(f"{tag} {stem}: {dest} ({secs:.1f} s)", flush=True)


def prop_graph(video, prefix, prompts, n_obj):
    """SAM 3.1 tracks up to n_obj objects per prompt word through the take, found by text; masks saved as PNG."""
    g = {
        "ckpt": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": SAM3}},
        "load": {"class_type": "LoadVideo", "inputs": {"file": video}},
        "parts": {"class_type": "GetVideoComponents", "inputs": {"video": ["load", 0]}},
    }
    for j, word in enumerate(prompts):
        g[f"text{j}"] = {"class_type": "CLIPTextEncode", "inputs": {"text": word, "clip": ["ckpt", 1]}}
        g[f"track{j}"] = {"class_type": "SAM3_VideoTrack",
                          "inputs": {"images": ["parts", 0], "model": ["ckpt", 0], "conditioning": [f"text{j}", 0],
                                     "detection_threshold": 0.5, "max_objects": n_obj, "detect_interval": 1}}
        for k in range(n_obj):
            g[f"m{j}_{k}"] = {"class_type": "SAM3_TrackToMask", "inputs": {"track_data": [f"track{j}", 0], "object_indices": str(k)}}
            g[f"i{j}_{k}"] = {"class_type": "MaskToImage", "inputs": {"mask": [f"m{j}_{k}", 0]}}
            g[f"s{j}_{k}"] = {"class_type": "SaveImage", "inputs": {"images": [f"i{j}_{k}", 0],
                                                                    "filename_prefix": f"{prefix}_p{j}_obj{k}"}}
    return g


def prop_mattes(out_dir, name, seed, prompts, n_obj=6):
    """<name>_s<seed>_props.npz: bool [object, frame, height, width] for every object any prompt word found (bit-packed
    along the width), with "word": the prompt's index per object. Empty objects are dropped."""
    dest = out_dir / f"{name}_s{seed}_props.npz"
    if dest.exists():
        return dest
    video = lt.stage_input(out_dir / f"{name}_s{seed}.mp4", f"{out_tag(out_dir)}_{name}_s{seed}.mp4")
    outputs, secs = cc.run(prop_graph(video, f"tm/props/{out_tag(out_dir)}_{name}_s{seed}", prompts, n_obj), timeout=3600)
    objs, words = [], []
    with tempfile.TemporaryDirectory() as tmp:
        for j in range(len(prompts)):
            for k in range(n_obj):
                ims = outputs.get(f"s{j}_{k}", {}).get("images", [])
                if not ims:
                    continue
                m = np.stack([np.asarray(Image.open(cc.download(im, Path(tmp) / f"{j}_{k}_{i}.png")).convert("L")) > 127
                              for i, im in enumerate(ims)])
                if m.any():
                    objs.append(m)
                    words.append(j)
    m = np.stack(objs) if objs else np.zeros((0, 1, 1, 1), bool)
    np.savez_compressed(dest, masks=np.packbits(m, axis=-1), shape=np.array(m.shape), word=np.array(words, int))
    print(f"props {name}: {dest} {m.shape}, found: {[prompts[w] for w in words]} ({secs:.1f} s)", flush=True)
    return dest


def own_props(props, people, k, frames_=10, near=10):
    """The props held by person k: each prop whose matte, over the first frames, touches person k's (widened by near
    px) more than any other person's. props, people: bool [object, frame, h, w] of one take."""
    if not len(props):
        return np.zeros((0,) + people.shape[1:], bool)
    f = min(frames_, people.shape[1], props.shape[1])
    wide = [np.stack([ndimage.binary_dilation(people[p, i], structure=disk(near)) for i in range(f)]) for p in range(len(people))]
    keep = []
    for q in range(len(props)):
        touch = [int((props[q, :f] & w).sum()) for w in wide]
        if touch[k] > 0 and touch[k] == max(touch):
            keep.append(q)
    return props[keep]


def matte_graph(video, prefix, n_obj, init=None):
    """SAM 3.1 tracks up to n_obj people through the take; each object's mask is saved, frame by frame, as PNG. With
    init (the first frame's people, the take's size) it tracks exactly those people from the first
    frame and looks for no others; without, it finds them by the text "person". init: the staged PNGs, one per person
    (LoadImage reads only the first page of a multi-page TIFF), joined by ImageBatch."""
    g = {
        "ckpt": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": SAM3}},
        "load": {"class_type": "LoadVideo", "inputs": {"file": video}},
        "parts": {"class_type": "GetVideoComponents", "inputs": {"video": ["load", 0]}},
        "track": {"class_type": "SAM3_VideoTrack",
                  "inputs": {"images": ["parts", 0], "model": ["ckpt", 0],
                             "detection_threshold": 0.5, "max_objects": n_obj, "detect_interval": 1}},
    }
    if init:
        prev = None
        for k, name in enumerate(init):
            g[f"init_load{k}"] = {"class_type": "LoadImage", "inputs": {"image": name}}
            if prev is None:
                prev = [f"init_load{k}", 0]
            else:
                g[f"init_batch{k}"] = {"class_type": "ImageBatch", "inputs": {"image1": prev, "image2": [f"init_load{k}", 0]}}
                prev = [f"init_batch{k}", 0]
        g["init_mask"] = {"class_type": "ImageToMask", "inputs": {"image": prev, "channel": "red"}}
        g["track"]["inputs"]["initial_mask"] = ["init_mask", 0]
    else:
        g["text"] = {"class_type": "CLIPTextEncode", "inputs": {"text": "person", "clip": ["ckpt", 1]}}
        g["track"]["inputs"]["conditioning"] = ["text", 0]
    for k in range(n_obj):
        g[f"m{k}"] = {"class_type": "SAM3_TrackToMask", "inputs": {"track_data": ["track", 0], "object_indices": str(k)}}
        g[f"i{k}"] = {"class_type": "MaskToImage", "inputs": {"mask": [f"m{k}", 0]}}
        g[f"s{k}"] = {"class_type": "SaveImage", "inputs": {"images": [f"i{k}", 0], "filename_prefix": f"{prefix}_obj{k}"}}
    return g


def seed_masks(cfg, size, crop=None):
    """The plate's people (the config's "plate_mattes", from scripts/face_pass.py measure), for the first frame of a
    take of the given size: the whole plate for the base take, or the face's crop, scaled. A person with under 1% of
    the frame is left out."""
    pm = np.load(cfg["plate_mattes"])["masks"]
    if crop:
        x0, y0, x1, y1 = crop
        pm = pm[:, y0:y1, x0:x1]
    w, h = size
    out = [np.asarray(Image.fromarray(m.astype(np.uint8) * 255).resize((w, h), Image.BILINEAR)) > 127 for m in pm]
    return np.stack([m for m in out if m.mean() >= 0.01])


def mattes(out_dir, name, seed, n_obj, init=None):
    """<name>_s<seed>_mattes.npz: bool [object, frame, height, width], bit-packed along the width. init: the first
    frame's people (bool [person, height, width]), or None to find them by text."""
    dest = out_dir / f"{name}_s{seed}_mattes.npz"
    if dest.exists():
        return dest
    video = lt.stage_input(out_dir / f"{name}_s{seed}.mp4", f"{out_tag(out_dir)}_{name}_s{seed}.mp4")
    staged = None
    if init is not None:
        n_obj = len(init)
        staged = []
        for k, m in enumerate(init):
            png = out_dir / f"{name}_s{seed}_seed{k}.png"
            Image.fromarray(m.astype(np.uint8) * 255).save(png)
            staged.append(lt.stage_input(png, f"{out_tag(out_dir)}_{name}_s{seed}_seed{k}.png"))
    outputs, secs = cc.run(matte_graph(video, f"tm/mattes/{out_tag(out_dir)}_{name}_s{seed}", n_obj, staged),
                           timeout=3600)
    objs = []
    with tempfile.TemporaryDirectory() as tmp:
        for k in range(n_obj):
            objs.append(np.stack([np.asarray(Image.open(cc.download(im, Path(tmp) / f"{k}_{j}.png")).convert("L")) > 127
                                  for j, im in enumerate(outputs[f"s{k}"]["images"])]))
    m = np.stack(objs)
    np.savez_compressed(dest, masks=np.packbits(m, axis=-1), shape=np.array(m.shape))
    print(f"mattes {name}: {dest} {m.shape}, people found: {int((m.reshape(n_obj, -1).any(1)).sum())} ({secs:.1f} s)",
          flush=True)
    return dest


def load_mattes(path):
    z = np.load(path)
    shape = tuple(int(v) for v in z["shape"])
    return np.unpackbits(z["masks"], axis=-1, count=shape[-1]).astype(bool).reshape(shape)


def person_at(m, x, y, r=6):
    """The tracked object under the point (x, y) in its first frames."""
    cover = [m[k, :5, max(0, y - r):y + r + 1, max(0, x - r):x + r + 1].mean() for k in range(len(m))]
    k = int(np.argmax(cover))
    if cover[k] < 0.5:
        raise SystemExit(f"no person under ({x}, {y}): cover {cover}")
    return k


def shape_mask(shapes, crop, H, W):
    """Shapes in plate pixels, each feathered by its own sigma, as a weight (0 to 1) on the crop."""
    x0, y0, x1, y1 = crop
    out = np.zeros((H, W), np.float32)
    for sh in shapes:
        im = Image.new("L", (W, H), 0)
        d = ImageDraw.Draw(im)
        (d.rectangle if sh[0] == "rect" else d.ellipse)(sh[1:5], fill=255)
        w = np.asarray(im, np.float32) / 255
        out = np.maximum(out, ndimage.gaussian_filter(w, sh[5]) if len(sh) > 5 and sh[5] else w)
    return out[y0:y1, x0:x1]


def disk(r):
    y, x = np.ogrid[-r:r + 1, -r:r + 1]
    return x * x + y * y <= r * r


def matte_alphas(cfg, out_dir, seed, face, n, base=None, ft=None):
    """Per frame, the face take's weight inside its crop (float32, plate pixels), and a report."""
    x0, y0, x1, y1 = face["crop"]
    s, (px, py) = face.get("scale", 2), face["point"]
    m = face["matte"]
    r, sigma = m.get("dilate", 6), m.get("feather", 1.5)
    hold = int(np.ceil(2 * sigma))
    bs = cfg["base"].get("seed", seed)
    mb = load_mattes(out_dir / f"base_s{bs}_mattes.npz")
    mc = load_mattes(out_dir / f"{face['name']}_s{seed}_mattes.npz")
    kb, kc = person_at(mb, px, py), person_at(mc, round((px - x0) * s), round((py - y0) * s))
    others = np.delete(mb, kb, axis=0).any(axis=0)
    pb = pc = None
    if m.get("props"):
        ob = own_props(load_mattes(out_dir / f"base_s{bs}_props.npz"), mb, kb)
        oc = own_props(load_mattes(out_dir / f"{face['name']}_s{seed}_props.npz"), mc, kc)
        held = (len(ob), len(oc))
        pb, pc = ob.any(axis=0), oc.any(axis=0)  # [frame, h, w]; all False when the person holds none
    H, W = mb.shape[2:]
    ramp = np.ones((y1 - y0, x1 - x0), np.float32)  # fade to nothing at a crop edge that is not the frame's edge
    edge = 8
    for side, at_frame in (("top", y0 == 0), ("bottom", y1 == H), ("left", x0 == 0), ("right", x1 == W)):
        if not at_frame:
            v = np.clip(np.arange(edge, dtype=np.float32) / edge, 0, 1)
            if side == "top":
                ramp[:edge] *= v[:, None]
            elif side == "bottom":
                ramp[-edge:] *= v[::-1, None]
            elif side == "left":
                ramp[:, :edge] *= v[None, :]
            else:
                ramp[:, -edge:] *= v[None, ::-1]
    hard, unions, ious, cut, grown = [], [], [], 0, 0
    inc = shape_mask(m.get("include", []), face["crop"], H, W)
    ramp = np.maximum(ramp, inc)
    for i in range(n):
        c = np.asarray(Image.fromarray(mc[kc, i].astype(np.uint8) * 255).resize((x1 - x0, y1 - y0), Image.BILINEAR)) > 127
        b = mb[kb, i, y0:y1, x0:x1]
        u = b | c
        ious.append((b & c).sum() / max(1, u.sum()))  # the person's own two mattes, before props and growth
        if pb is not None:
            u = u | pb[min(i, len(pb) - 1), y0:y1, x0:x1]
        if pc is not None:
            u = u | (np.asarray(Image.fromarray(pc[min(i, len(pc) - 1)].astype(np.uint8) * 255).resize((x1 - x0, y1 - y0), Image.BILINEAR)) > 127)
        cut += int(mb[kb, i].sum() - b.sum())
        if m.get("grow") and base is not None:
            f = np.asarray(Image.fromarray(ft[i]).resize((x1 - x0, y1 - y0), Image.LANCZOS), np.float32)
            d = ndimage.gaussian_filter(np.abs(base[i, y0:y1, x0:x1].astype(np.float32) - f).mean(axis=2), 1.0)
            near = ndimage.binary_dilation(u, structure=disk(m["grow"])) & ~others[i, y0:y1, x0:x1]
            near[:max(0, m.get("grow_top", 0) - y0)] = False
            lab, k = ndimage.label(((d > m.get("grow_diff", 30)) & near) | u)
            keep = np.unique(lab[u])
            g = np.isin(lab, keep[keep > 0]) & ~u
            grown += int(g.sum())
            u = u | ndimage.binary_closing(g, iterations=2) & near
        wide = ndimage.binary_dilation(u, structure=disk(r))
        hard.append((u | (wide & ~others[i, y0:y1, x0:x1])).astype(np.float32))
        unions.append(ndimage.binary_dilation(u, structure=disk(hold)))
    alphas = []
    for i in range(n):  # a light temporal smoothing, then a spatial feather; the person's own pixels stay at 1
        t = 0.5 * hard[i] + 0.25 * hard[max(0, i - 1)] + 0.25 * hard[min(n - 1, i + 1)]
        a = np.maximum(ndimage.gaussian_filter(t, sigma), unions[i].astype(np.float32)) * ramp
        alphas.append(np.maximum(a, inc))
    near_edge = sum(int((u_[:edge].sum() if y0 else 0) + (u_[-edge:].sum() if y1 < H else 0) +
                        (u_[:, :edge].sum() if x0 else 0) + (u_[:, -edge:].sum() if x1 < W else 0)) for u_ in unions)
    report = {"object base": kb, "object face": kc, "people in base": int(mb.reshape(len(mb), -1).any(1).sum()),
              "mean IoU base/face": round(float(np.mean(ious)), 3), "min IoU": round(float(np.min(ious)), 3),
              "person pixels outside the crop (all frames)": cut, "person pixels at an inner crop edge": near_edge}
    if pb is not None:
        report["props held (base, face take)"] = held
    if m.get("grow"):
        report["grown px (all frames)"] = grown
    return alphas, report


def mask(shape, ellipse, feather):
    h, w = shape
    cx, cy, rx, ry = ellipse
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=255)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(feather)), np.float32)[..., None] / 255.0


def composite(cfg, out_dir, seed):
    c = cfg["clip"]
    base = frames(out_dir / f"base_s{cfg['base'].get('seed', seed)}.mp4").copy()
    n, H, W, _ = base.shape
    for face in cfg["faces"]:
        ft = frames(out_dir / f"{face['name']}_s{seed}.mp4")
        x0, y0, x1, y1 = face["crop"]
        n = min(n, len(ft))
        if "matte" in face:
            alphas, report = matte_alphas(cfg, out_dir, seed, face, n, base, ft)
            print(f"matte {face['name']}: {json.dumps(report)}", flush=True)
            np.savez_compressed(out_dir / f"{cfg.get('comp', 'comp')}_s{seed}_{face['name']}_alpha.npz",
                                alpha=np.stack(alphas).astype(np.float16), crop=np.array(face["crop"]))
        else:
            a = mask((H, W), face["ellipse"], face.get("feather", 10))[y0:y1, x0:x1]
            alphas = [a[..., 0]] * n
        for i in range(n):
            a = alphas[i][..., None]
            f = np.asarray(Image.fromarray(ft[i]).resize((x1 - x0, y1 - y0), Image.LANCZOS), np.float32)
            region = base[i, y0:y1, x0:x1].astype(np.float32) * (1 - a) + f * a
            base[i, y0:y1, x0:x1] = np.clip(region + 0.5, 0, 255).astype(np.uint8)
    for x0, y0, x1, y1 in cfg.get("paint", []):  # filled from the box's sides, in a window round it
        X0, Y0, X1, Y1 = max(0, x0 - 16), max(0, y0 - 16), min(W, x1 + 16), min(H, y1 + 16)
        hole = np.zeros((Y1 - Y0, X1 - X0), np.uint8)
        hole[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0] = 255
        for i in range(n):
            base[i, Y0:Y1, X0:X1] = cv2.inpaint(np.ascontiguousarray(base[i, Y0:Y1, X0:X1]), hole, 3, cv2.INPAINT_TELEA)
    dest = out_dir / f"{cfg.get('comp', 'comp')}_s{seed}.mp4"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "14", "-preset", "slow",
                          "-pix_fmt", "yuv420p", str(dest)], stdin=subprocess.PIPE)
    p.stdin.write(base[:n].tobytes())
    p.stdin.close()
    p.wait()
    song = cut([cfg["song"]], c, CLIPS / f"lipsync_{c['id']}_song.wav")
    lt.with_song(dest, song, out_dir / f"{cfg.get('comp', 'comp')}_s{seed}_song.mp4")
    print(f"composite: {dest} ({n} frames)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--seed", type=int, default=json.load(open("config/seeds.json"))["main"])
    ap.add_argument("--composite-only", action="store_true")
    a = ap.parse_args()
    cfg = json.load(open(a.config))
    lt.CFG = cfg  # lt.graph reads the model files from it
    c = cfg["clip"]
    out_dir = FACES / cfg.get("out", c["id"])
    out_dir.mkdir(parents=True, exist_ok=True)
    CLIPS.mkdir(parents=True, exist_ok=True)
    lt.PROMPTS.mkdir(parents=True, exist_ok=True)
    bs = cfg["base"].get("seed", a.seed)
    if not a.composite_only:
        base_audio = cut(cfg["base"]["drive"], c, CLIPS / f"lipsync_{c['id']}_base.wav")
        take(cfg, cfg["plate"], base_audio, cfg["base"]["prompt"], cfg["base"]["size"], bs,
             out_dir / f"base_s{bs}.mp4", "base")
        plate = Image.open(cfg["plate"]).convert("RGB")
        for face in cfg["faces"]:
            x0, y0, x1, y1 = face["crop"]
            s = face.get("scale", 2)
            size = [int(round((x1 - x0) * s)), int(round((y1 - y0) * s))]  # a fractional scale gives whole pixels
            crop_path = out_dir / f"{face['name']}_crop.png"
            plate.crop((x0, y0, x1, y1)).resize(tuple(size), Image.LANCZOS).save(crop_path)
            audio = cut(face["drive"], c, CLIPS / f"lipsync_{c['id']}_{face['name']}.wav")
            take(cfg, crop_path, audio, face["prompt"], size, a.seed, out_dir / f"{face['name']}_s{a.seed}.mp4",
                 face["name"])
        if any("matte" in f for f in cfg["faces"]):
            cc.free()
            seeded = "plate_mattes" in cfg
            mattes(out_dir, "base", bs, cfg.get("people", 4),
                   seed_masks(cfg, cfg["base"]["size"]) if seeded else None)
            for face in cfg["faces"]:
                if "matte" in face:
                    x0, y0, x1, y1 = face["crop"]
                    s = face.get("scale", 2)
                    size = [int(round((x1 - x0) * s)), int(round((y1 - y0) * s))]
                    mattes(out_dir, face["name"], a.seed, face["matte"].get("people", 3),
                           seed_masks(cfg, size, face["crop"]) if seeded else None)
            words = sorted({w for f in cfg["faces"] for w in f.get("matte", {}).get("props", [])})
            if words:
                prop_mattes(out_dir, "base", bs, words)
                for face in cfg["faces"]:
                    if face.get("matte", {}).get("props"):
                        prop_mattes(out_dir, face["name"], a.seed, face["matte"]["props"])
    composite(cfg, out_dir, a.seed)


if __name__ == "__main__":
    main()
