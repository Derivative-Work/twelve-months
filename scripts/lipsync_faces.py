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
     his head, and the growth took him in (production log 39). A matte's "include" (["rect" | "ellipse", x0, y0, x1,
     y1, feather] or ["poly", [[x, y], ...], feather] in plate pixels, the feather a Gaussian sigma in px, 0 if left
     out; every frame) raises the face take's weight to the shape's by hand and
     lifts the fade at an inner crop edge inside it: a hand SAM gave to the person behind it comes from the same take as
     its arm (feathered, so the coat beside it cross-fades instead of breaking), and a held prop's take runs to the
     crop's edge instead of fading into another take's copy of the prop, which swings elsewhere. A clip's "paint" boxes
     ([x0, y0, x1, y1]) are then filled from their sides on every frame (OpenCV's Telea inpainting): the strip past that
     crop's edge where the other takes' copy of the lantern still shows (verse 10's maintainer, production log 39).
     With "plate_mattes" (the plate's people from scripts/face_pass.py measure; production log 19) the tracker starts
     from those people instead of looking for them: on verse 2's plate the text search lost the lead and kept ChatGPT
     only in flashes. The crop
     should hold the whole person, down to the frame's edge, so no seam crosses the body.
   - With "track" (the config's, for every matted face; human interventions 32): the face take's surroundings no
     longer come with its person. The band round each person was the face take's own render: its copies of the
     neighbours' coats and lanterns and of the person in front (verse 8: the lead's ear rim, which SAM gives the pilot
     behind him, came again from the pilot's take beside the lead's own ear), its passers-by (verse 4), so it moved on
     its own and read as ghosting. The faces are in the config's order, back to front, and:
     1. Tracking: per frame, the face take (scaled into its crop) is shifted onto the base by ECC (OpenCV,
        translation) on the background the two share, off both takes' people and props. With the props left out the
        backgrounds already agree (within about 4 levels on verse 8's lead; the 12 px "drift" first measured there was
        the lanterns), so a shift is kept only where it clearly lowers that difference; the shifts are smoothed.
        Each of the take's other people is matched to a base person (most of its matte over them).
     2. Behind the base's person (its matte and the props it holds, widened by "dilate"; into the faces behind it, not
        into the other people or the props they hold, nor within "dilate" px of a base person (no face take) who
        stands in front of this one: whose head starts lower in the frame, by 60 px or more at 720 rows): first the
        faces behind it, nearest first, where their takes as laid draw their own people and what they hold (they are
        laid beside the hole as those takes; verse 4's lead's hole, between his take and the pilot's, had no clear
        frame and was inpainted with the pilot's white collar, a light streak down his coat); then the base itself
        from the
        nearest frame where that pixel was clear of this person (by twice "dilate"), of the faces in front, of
        everyone not behind it and of every prop not its own (by 2 px: a prop moves and hangs in front whoever holds
        it; verse 6's lead's fill borrowed the maintainer's lantern from frames where it hung further left, a white
        wedge down his coat); someone behind is taken only from within 6 frames (a quarter of a second), the
        background alone from any where no one else is near the pixel in that frame (verse 9's shout, whose lead
        stands in front of another's coat, took snow from a frame far off), people counted with 4 px round them
        (verse 4: the maintainer's fill took the
        lead's hand, passing 65 frames later, as a pink sliver at her sleeve; SAM's seam between the pilot and the
        lead, the pilot's white collar, as a light streak down his coat). Where it
        never was: the face take's own view there (its background, itself, the people behind it), except near
        anything the take shows and the base does not just outside the hole (a patch of difference, not a fleck), a
        moment of its own background that differs from its median over the clip (a passer-by SAM did not find), and
        a person behind whom the take draws elsewhere than the base does round the hole (verse 6's lead's take drew
        the maintainer 20 px to the left of her own take); where the take draws, over its own person, a prop its
        owner keeps as the base has it ("keep_props"), the base's own person stays (verse 6: the twin raises her
        lantern, ChatGPT's take draws it hanging low over his coat, and his fill painted snow under it); the rest
        inpainted (OpenCV
        Telea) from what lies round
        it with the faces in front and the take's own person masked, so no one's hair or ear bleeds in (verse 9's
        shout: a grey arc above the lead's hair, from his own). The hole's inner edge is softened.
     3. Then only the face take's own person and the props it holds (SAM 3.1, aligned), off the faces in front and
        the band of "dilate" px round them (theirs to fill), off the base people in front of it (and "over_ring" px,
        default "dilate", round those: the base's edge), the "grow" (now
        measured against the cleared base, off the base's and the face take's other people and props), "edge" px
        more (default 2) and the feather; the band held at full strength round the person is never someone else's
        nor a patch the base does not show (verse 4's passers-by at the pilot's shoulder); "include" as before. A
        matte's "keep" ({"shape": [as "include"], "frames": [a, b]}) leaves the base as it is inside the shape in those
        frames, for what SAM folds into the take's person (verse 4's passer-by at the pilot's hat); its "drop" (the
        same) never uses what the take shows there, behind its person or grown into it, for what the take invents
        beside its person (verse 6's maintainer's take paints a crimson collar under the lead's chin); its "still" ({"shape",
        and "image", a still at the take's size, or "frame", the take's own}) lays that still inside the shape in
        every frame, as "include" does the take (verse 9's snapper's take swells his coat into the background cleared
        below his raised elbow and back); a "poly" still's "lift" moves vertices over the frames (still_weights). A face's "grow" never takes a person a face behind it has laid (verse 9's
        maintainer grew over the snapper's raised elbow and cut it off square). A matte's "under" ([[x, y], ...]: points on
        the base's props, as "hold" gives them) names props that stand in front of its person: neither its take nor
        its hole comes within "under_ring" px (default 4) of them (verse 11: the pilot's take drew his coat over the
        edge of ChatGPT's lantern, the maintainer's her jacket over the pilot's). A matte's "keep_props" keeps the props
        its person holds as the base has them, as "under" would, and never lays its take's drawing of them (verse 6:
        the twin's take draws her lantern lower and further left than the base, cut at her crop's edge while the
        base's runs 20 px past it, two lanterns side by side; the maintainer's take draws hers higher); its take's props
        over none of the base's are still laid (verse 6's maintainer's sleigh bells, which SAM found in no base
        frame). A matte's "reach"
        ([[x, y], ...]) names base people with no face take who stand behind it: its hole reaches into their edge as
        into a face's behind it (verse 9's shout: the fringe of the lead's hair, which SAM leaves out of the base's
        matte, stayed as a dark ring on the white scarf of the pilot behind him). A matte's
        "follow" (px) then moves the take's person, frame by frame, onto the base's (the shift that best overlaps
        them, within that many px across and half as many up and down, smoothed over time), for a base person who
        moves where the take does not (verse 6's lead leans towards the others and back); the fills behind stay as
        they were, and what the shift brings in from outside the take's crop is the base's own person. Its
        "follow_band" ({"left" | "right": px}) fades the take, on that side, into the base's own frame over that many
        px inside the edge of what the moved take still draws (at the crop's edge when it draws to it), its matte
        taking in the base's person there: verse 6's lead's take drew his coat out to its crop's left edge, and moved
        right with him, the coat was cut off straight down there, snow beside it (human interventions 39).
        A matte's "close" (px) closes the band between its person and those in front, which neither the take nor the
        base filled, so the hole's fill showed (verse 8's snapper: the base draws Gemini 4 to 6 px inside his take's
        drawing of her as she leans in, a dark edge along her shoulder; Claude's take sits inside the band kept off
        her base, a grey arc across his coat): within that many px of the take's person, in that band or where the
        take draws those in front (and 4 px round them: SAM leaves a seam between two people and stops 2 to 3 px
        inside their light rim, which stayed as a dotted line), the take is laid (its own person repainted there too
        where it touches the band: the dark outline it draws round them),
        too, never over the people behind it, never over the base's people with no take of their own in
        front (nor their "over_ring") or others' props, never over the props of those in front that stay as the base
        has them ("keep_props") nor where it draws them (verse 6: ChatGPT's take, laid over the edge of the twin's
        lantern, drew it 9 px wider, a white strip); where it draws someone else there, its own surroundings are
        inpainted in (OpenCV Telea, its other people masked). The faces in front are laid over it as before.
        The alphas are saved as before, with the "behind" masks and the shifts.
     A clip's "patch" entries ({"box": [x0, y0, x1, y1], "frames": [[a, b], ...], "person": [x, y]}) mend the base
     take first, in either mode: in each run of frames, the box (clear of the other base people who have no face
     take) comes from the clean frames either side, moved along that person's shift between them and blended by time
     (verse 2's base drew a translucent hand over ChatGPT's coat).
     A prop belongs to the person its top third (a lantern's handle) touches most, in either mode; with "track", a
     face take's prop is its person's where the base prop it lies over is. A clip's "hold" ({face: [[x, y], ...]},
     plate pixels) gives the base props under each point, on the first frame that has one there, to that face and
     to no other (verse 6: the twin's lantern hangs from her glove, its top edge against ChatGPT's coat).
   - Without (faces_v11): a feathered ellipse (plate pixels: centre x, centre y, radius x, radius y). Where the
     ellipse cut the hair and the scarf, the base take's head showed through its soft edge (human interventions 12).

The base take's seed is the config's base "seed" if it has one (a retake of the base alone: verse 9's invented a
prop; production log 37), else --seed; a face's own "seed" picks its take (and its mattes and props: verse 8's snap
plate, whose LTX take at 1225 missed three hits by 5 frames and at 1226 landed eight of nine; production log 41), else
--seed; the composite's name keeps --seed.
Takes go to assets/gen/lipsync/faces/<out>/, the config's "out" (default: the clip id; scripts/verse_clips.py writes
<plate>/<clip id>, so takes of one clip on two plates never meet), with the prompt files and the log rows named by
<out> with "_" for "/" (base_s<seed>.mp4, <face>_s<seed>.mp4, the crops as PNG, and the
composite comp_s<seed>.mp4 with comp_s<seed>_song.mp4, the song muxed in; a config's "comp" renames the composite, so
configs of one clip that differ only in their faces share the base take and every face take they have in common);
faces are laid in the config's order, so a face further back goes first; prompts verbatim in log/prompts/lipsync/,
one row per take in log/prompts/lipsync.md. Existing takes are skipped, so the same command resumes a stopped batch;
the composite is CPU-only and is redone with --composite-only.
Usage: .venv/bin/python -I scripts/lipsync_faces.py --config config/lipsync_faces.json [--seed 1225] [--composite-only | --takes-only]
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
NEAR_FRAMES = 6  # a fill takes someone behind only from a frame this near (a quarter of a second at 25 fps)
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
        for src in stems:  # a path, or {"path", "gate": [[start, end], ...] in song seconds}: only those stretches
            path = src["path"] if isinstance(src, dict) else src
            info = sf.info(path)
            y, sr = sf.read(path, start=round(c["start"] * info.samplerate), stop=round(c["end"] * info.samplerate),
                            dtype="float32", always_2d=True)
            if isinstance(src, dict):
                t = c["start"] + np.arange(len(y)) / sr
                g = np.zeros(len(y), np.float32)
                fade = src.get("fade", 0.02)
                for t0, t1 in src["gate"]:  # raised-cosine ramps of `fade` s, inside the stretch
                    up = np.clip((t - t0) / fade, 0, 1)
                    down = np.clip((t1 - t) / fade, 0, 1)
                    g = np.maximum(g, (0.5 - 0.5 * np.cos(np.pi * np.minimum(up, down))).astype(np.float32))
                y = y * g[:, None]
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


def fseed(face, seed):
    """The face take's seed: its own "seed" if it has one, else the run's."""
    return face.get("seed", seed)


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


def own_ids(props, people, k, frames_=10, near=10, top=1 / 3):
    """The indices of the props held by person k: each prop whose top third (a lantern's handle, where the hand is),
    over the first frames, touches person k's matte (widened by near px) more than any other person's. By the whole
    prop, a lantern went to whoever it stood against: verse 11's twin's to the maintainer, verse 2's maintainer's to
    ChatGPT (human interventions 32). props, people: bool [object, frame, h, w] of one take."""
    if not len(props):
        return []
    f = min(frames_, people.shape[1], props.shape[1])
    wide = [np.stack([ndimage.binary_dilation(people[p, i], structure=disk(near)) for i in range(f)]) for p in range(len(people))]
    keep = []
    for q in range(len(props)):
        head = np.zeros_like(props[q, :f])
        for i in range(f):
            ys = np.nonzero(props[q, i].any(1))[0]
            if len(ys):
                cut = ys[0] + max(1, int(round((ys[-1] - ys[0] + 1) * top)))
                head[i, :cut] = props[q, i, :cut]
        touch = [int((head & w).sum()) for w in wide]
        if touch[k] > 0 and touch[k] == max(touch):
            keep.append(q)
    return keep


def matched_props(pface, pbase, ob, sl, w, h, n, fallback):
    """The indices of a face take's props that are this person's: each is the base prop it lies over most (fitted
    into the crop sl, w x h, on three frames), and is theirs if that base prop is (ob); a take prop over none of the
    base's (under a fifth of it) is theirs if it is in fallback (own_ids on the take)."""
    own = set()
    for q in range(len(pface)):
        ov, tot = np.zeros(len(pbase)), 0
        for i in sorted({0, (n - 1) // 2, n - 1}):
            fq = fit(pface[q, min(i, pface.shape[1] - 1)], w, h)
            tot += int(fq.sum())
            ov += [int((fq & pbase[p, min(i, pbase.shape[1] - 1)][sl]).sum()) for p in range(len(pbase))]
        if tot and len(pbase) and ov.max() >= 0.2 * tot:
            if int(ov.argmax()) in ob:
                own.add(q)
        elif q in fallback:
            own.add(q)
    return own


def own_props(props, people, k, frames_=10, near=10):
    """The props held by person k (own_ids), as bool [object, frame, h, w]."""
    if not len(props):
        return np.zeros((0,) + people.shape[1:], bool)
    return props[own_ids(props, people, k, frames_, near)]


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


def start_seeds(cfg, face, size):
    """seed_masks for a face's take, and for a face with its own start frame (its "start", scripts/ltx_take.py) his
    seed also takes in what that frame adds beside him: where it differs from the plate's crop by more than 40 levels,
    each piece given to the person it touches most. From the plate's outline alone, his hand down, SAM took a second
    to take in the raised hand of a start frame, and the composite showed the plate's lowered arm until then
    (production log 41)."""
    m = seed_masks(cfg, size, face["crop"])
    if not face.get("start"):
        return m
    st = np.asarray(Image.open(face["start"]).convert("RGB").resize(tuple(size), Image.LANCZOS), np.float32)
    pl = np.asarray(Image.open(cfg["plate"]).convert("RGB").crop(tuple(face["crop"])).resize(tuple(size), Image.LANCZOS),
                    np.float32)
    diff = ndimage.binary_closing(ndimage.binary_opening(np.abs(st - pl).max(-1) > 40, iterations=2), iterations=4)
    lab, n = ndimage.label(diff)
    for c in range(1, n + 1):
        piece = lab == c
        near = ndimage.binary_dilation(piece, iterations=6)
        over = [(near & mk).sum() for mk in m]
        if max(over) > 0:
            k = int(np.argmax(over))
            m[:, piece] = False
            m[k] |= piece
    return m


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
        if sh[0] == "poly":  # ["poly", [[x, y], ...], feather], as set_fix.py's and prop_pass.py's
            d.polygon([tuple(q) for q in sh[1]], fill=255)
            sig = sh[2] if len(sh) > 2 else 0
        else:
            (d.rectangle if sh[0] == "rect" else d.ellipse)(sh[1:5], fill=255)
            sig = sh[5] if len(sh) > 5 else 0
        w = np.asarray(im, np.float32) / 255
        out = np.maximum(out, ndimage.gaussian_filter(w, sig) if sig else w)
    return out[y0:y1, x0:x1]


def still_weights(hp, face, n, H, W):
    """A matte "still" entry's weight in each frame (n, crop h, crop w): its shape, and for a "poly" with a "lift"
    ({"points": [vertex index, ...], "keys": [[frame, dy], ...]}) those vertices moved dy px down (up if negative),
    linear between the keys and rounded to the pixel: verse 9's snapper's forearm rises about 10 px while he snaps,
    and the background held under it follows."""
    sh, L = hp["shape"], hp.get("lift")
    if not L:
        return np.repeat(shape_mask([sh], face["crop"], H, W)[None], n, 0)
    assert sh[0] == "poly", "a still's lift moves a poly's vertices"
    fk, dk = zip(*L["keys"])
    dy = np.rint(np.interp(np.arange(n), fk, dk)).astype(int)
    masks = {k: shape_mask([[sh[0], [[x, y + (k if j in L["points"] else 0)] for j, (x, y) in enumerate(sh[1])]]
                            + list(sh[2:])], face["crop"], H, W) for k in set(dy.tolist())}
    return np.stack([masks[k] for k in dy])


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
    mc = load_mattes(out_dir / f"{face['name']}_s{fseed(face, seed)}_mattes.npz")
    kb, kc = person_at(mb, px, py), person_at(mc, round((px - x0) * s), round((py - y0) * s))
    others = np.delete(mb, kb, axis=0).any(axis=0)
    pb = pc = None
    if m.get("props"):
        ob = own_props(load_mattes(out_dir / f"base_s{bs}_props.npz"), mb, kb)
        oc = own_props(load_mattes(out_dir / f"{face['name']}_s{fseed(face, seed)}_props.npz"), mc, kc)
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


def fit(m, w, h):
    """A bool mask scaled to w x h."""
    return np.asarray(Image.fromarray(m.astype(np.uint8) * 255).resize((w, h), Image.BILINEAR)) > 127


def shifted(img, d, nearest=False):
    """img moved by d (crop px): its pixel at x + d lands on x; the edges repeat."""
    flags = (cv2.INTER_NEAREST if nearest else cv2.INTER_LINEAR) | cv2.WARP_INVERSE_MAP
    m = np.float32([[1, 0, d[0]], [0, 1, d[1]]])
    return cv2.warpAffine(img, m, (img.shape[1], img.shape[0]), flags=flags, borderMode=cv2.BORDER_REPLICATE)


def follow_shift(b_own, c_own, lim, q=4):
    """Per frame, the shift d (shifted()'s: crop px) that best lays the take's person c_own on the base's b_own (bool
    [frame, h, w]), by their overlap, searched at 1/q scale within lim px across and lim / 2 up and down; then
    smoothed over time (a median of 9 frames, then a Gaussian of 4)."""
    n = len(b_own)
    rx, ry = max(1, lim // q), max(1, lim // (2 * q))
    d = np.zeros((n, 2), np.float32)
    for i in range(n):
        b, c = b_own[i, ::q, ::q], c_own[i, ::q, ::q]
        if not b.any() or not c.any():
            continue
        best, arg = -1.0, (0, 0)
        for dy in range(-ry, ry + 1):
            for dx in range(-rx, rx + 1):
                cs = shifted(c.astype(np.uint8), (dx, dy), nearest=True).astype(bool)  # the edges repeat, not wrap
                iou = (b & cs).sum() / max(1, (b | cs).sum())
                if iou > best + 1e-6 or (abs(iou - best) <= 1e-6 and abs(dx) + abs(dy) < abs(arg[0]) + abs(arg[1])):
                    best, arg = iou, (dx, dy)
        d[i] = (arg[0] * q, arg[1] * q)
    d = ndimage.median_filter(d, size=(9, 1), mode="nearest")
    return ndimage.gaussian_filter1d(d, 4, axis=0, mode="nearest")


def blobs(d, where, sigma=4.0, level=30.0):
    """Where a difference map d (float [h, w]) is large over a patch, not a fleck: its mean over where, blurred by
    sigma (normalised, so nothing outside where leaks in), above level; within where only."""
    wf = where.astype(np.float32)
    num = ndimage.gaussian_filter(d * wf, sigma)
    den = ndimage.gaussian_filter(wf, sigma)
    return (num > level * np.maximum(den, 1e-3)) & where


def align_take(b, f, busy):
    """Per frame, the shift (crop px) that lays the face take on the base: ECC (OpenCV, translation) on the background
    the two share (busy: either take's people and props, widened), kept where it lowers the mean difference there by
    at least 1 level and 15% and stays under 24 px, the frames between interpolated (fewer than a tenth of the
    frames kept, or 5: no shift); then a
    running median over 5 frames and a Gaussian of 3. b, f: uint8 [frame, h, w, 3], the face take already scaled into
    its crop."""
    n = len(b)
    raw = np.full((n, 2), np.nan, np.float32)
    d = np.zeros(2, np.float32)
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 100, 1e-5)
    for i in range(n):
        bg = ~busy[i]
        if bg.mean() < 0.05:
            continue
        gb = cv2.cvtColor(b[i], cv2.COLOR_RGB2GRAY).astype(np.float32)
        gf = cv2.cvtColor(f[i], cv2.COLOR_RGB2GRAY).astype(np.float32)
        warp = np.float32([[1, 0, d[0]], [0, 1, d[1]]])
        try:
            _, warp = cv2.findTransformECC(gb, gf, warp, cv2.MOTION_TRANSLATION, crit, bg.astype(np.uint8), 5)
        except cv2.error:
            continue
        before, after = np.abs(gb - gf)[bg].mean(), np.abs(gb - shifted(gf, warp[:, 2]))[bg].mean()
        if after < min(before - 1.0, 0.85 * before) and np.abs(warp[:, 2]).max() < 24:
            raw[i] = d = warp[:, 2]
    ok = ~np.isnan(raw[:, 0])
    if ok.sum() < max(5, 0.1 * n):  # a few frames are no trend (verse 8's pilot: 2 of 172)
        return np.zeros((n, 2), np.float32), int(ok.sum())
    t = np.arange(n)
    sm = np.stack([np.interp(t, t[ok], raw[ok, j]) for j in range(2)], 1)
    sm = ndimage.gaussian_filter1d(ndimage.median_filter(sm, size=(5, 1), mode="nearest"), 3, axis=0, mode="nearest")
    return sm.astype(np.float32), int(ok.sum())


def tracked(cfg, out_dir, seed, base):
    """The composite with "track" (human interventions 32): base is uint8 [frame, H, W, 3]; returns it composited and
    the frame count. Faces in the config's order, back to front. See the module's docstring."""
    n, H, W, _ = base.shape
    bs = cfg["base"].get("seed", seed)
    mb = load_mattes(out_dir / f"base_s{bs}_mattes.npz")
    bp_path = out_dir / f"base_s{bs}_props.npz"
    pbase = load_mattes(bp_path) if bp_path.exists() else np.zeros((0, n, H, W), bool)
    faces = [f for f in cfg["faces"] if "matte" in f]
    kbs = {f["name"]: person_at(mb, *f["point"]) for f in faces}
    obs = {f["name"]: (set(own_ids(pbase, mb, kbs[f["name"]])) if f["matte"].get("props") else set()) for f in faces}
    for name, pts in cfg.get("hold", {}).items():  # props given by hand, from no one else
        for x, y in pts:
            on = [i for i in range(pbase.shape[1]) if pbase[:, i, y, x].any()]
            qs = set(np.nonzero(pbase[:, on[0], y, x])[0].tolist()) if on else set()
            for o in obs.values():
                o -= qs
            obs[name] |= qs
            print(f"hold {name} ({x}, {y}): base props {sorted(qs)}")
    orig = base.copy()
    takes = {}
    # how far down each base person's head starts: of two people, the one whose head starts lower stands in front
    tops = [int(np.argmax(mb[k, :10].any(0).any(1))) for k in range(len(mb))]
    over_px = 60 * H / 720
    for ia, face in enumerate(faces):  # stage 1: per face, the take aligned to the base, and its masks in the crop
        x0, y0, x1, y1 = face["crop"]
        w, h = x1 - x0, y1 - y0
        sl = (slice(y0, y1), slice(x0, x1))
        m, s = face["matte"], face.get("scale", 2)
        r = m.get("dilate", 6)
        ft = frames(out_dir / f"{face['name']}_s{fseed(face, seed)}.mp4")
        n = min(n, len(ft))
        kb, ob = kbs[face["name"]], obs[face["name"]]
        px, py = face["point"]
        mc = load_mattes(out_dir / f"{face['name']}_s{fseed(face, seed)}_mattes.npz")
        kc = person_at(mc, round((px - x0) * s), round((py - y0) * s))
        cp_path = out_dir / f"{face['name']}_s{fseed(face, seed)}_props.npz"
        pface = load_mattes(cp_path) if cp_path.exists() and m.get("props") else np.zeros((0, len(ft)) + mc.shape[2:], bool)
        # the take's props are this person's where the base prop each lies over most is: the take's own reading of
        # who holds what gave verse 5's maintainer the lead's lantern handle across her coat
        oc = matched_props(pface, pbase, ob, sl, w, h, n, set(own_ids(pface, mc, kc))) if m.get("props") else set()
        if m.get("keep_props"):  # not those over its base props, which stay the base's: matte "keep_props"
            oc -= matched_props(pface, pbase, ob, sl, w, h, n, set())
        behind = [kbs[g["name"]] for g in faces[:ia]]  # faces laid before this one stand behind it
        front = faces[ia + 1:]
        others = [k for k in range(len(mb)) if k != kb]
        reach = {person_at(mb, x, y) for x, y in m.get("reach", [])} - set(kbs.values())  # base people behind it
        guard = [k for k in others if k not in behind and k not in reach]  # the people this face's hole never reaches into
        # the base's own people (no face take) standing in front of this face: its take is never laid over them
        # (verse 2's pilot over the twin's hair)
        over = [k for k in guard if k not in kbs.values() and tops[k] > tops[kb] + over_px]

        def who(j):  # the base person the take's person j is: most of j's matte over them, on three frames
            ov, tot = np.zeros(len(mb)), 0
            for i in sorted({0, (n - 1) // 2, n - 1}):
                fj = fit(mc[j, min(i, mc.shape[1] - 1)], w, h)
                tot += int(fj.sum())
                ov += [int((fj & mb[k, i][sl]).sum()) for k in range(len(mb))]
            return int(ov.argmax()) if tot and ov.max() >= 0.3 * tot else None

        seen = [j for j in range(len(mc)) if j != kc and who(j) in behind]  # its view of the people behind it
        f_al = np.empty((n, h, w, 3), np.uint8)
        b_own, b_guard, b_front, b_pers, b_self = (np.zeros((n, h, w), bool) for _ in range(5))
        # the props that stand in front of this person (points on the base's props, as "hold" gives them; verse 11:
        # the pilot's take drew his coat over the edge of ChatGPT's lantern, the maintainer's her jacket over the
        # pilot's), with "under_ring" px round them, SAM's props stopping 2 to 3 px inside their rim
        under = set(ob) if m.get("keep_props") else set()  # its own props kept as the base has them: "keep_props"
        for x, y in m.get("under", []):
            on = [i for i in range(pbase.shape[1]) if pbase[:, i, y, x].any()]
            under |= set(np.nonzero(pbase[:, on[0], y, x])[0].tolist()) if on else set()
        b_under = np.zeros((n, h, w), bool)
        close = m.get("close")
        if close:  # what the take may never be laid over, even to close the band: the base's people with no take of
            # their own standing in front (with their "over_ring") and the props that are neither its own nor the
            # faces' in front
            fids = {kbs[g["name"]] for g in front}
            nf = [k for k in guard if k not in fids]
            fp = set().union(*(obs[g["name"]] for g in front)) if front else set()
            fk = set().union(*(obs[g["name"]] for g in front if g["matte"].get("keep_props"))) if front else set()
            b_block = np.zeros((n, h, w), bool)
            jf = [j for j in range(len(mc)) if j != kc and who(j) in fids | set(over)]  # the take's drawing of them
            c_front = np.zeros((n, h, w), bool)
        c_own, c_others, c_bad, c_kept = (np.zeros((n, h, w), bool) for _ in range(4))
        # the take's drawing of props their owners keep as the base has them (matte "keep_props")
        kept_ids = set().union(*(obs[g["name"]] for g in faces if g is not face and g["matte"].get("keep_props")))
        ck = sorted(matched_props(pface, pbase, kept_ids, sl, w, h, n, set())) if len(pface) and kept_ids else []
        c_seen = np.zeros((n, h, w), np.uint8)  # 1 + the index in seen of the person behind the take shows there
        busy = np.zeros((n, h, w), bool)

        def pb(ids, i):
            ids = sorted(ids)
            return pbase[ids, min(i, pbase.shape[1] - 1)].any(0) if ids else np.zeros((H, W), bool)

        for i in range(n):
            f_al[i] = np.asarray(Image.fromarray(ft[i]).resize((w, h), Image.LANCZOS))
            b_own[i] = (mb[kb, i] | pb(ob, i))[sl]
            b_self[i] = mb[kb, i][sl] & ~pb(set(range(len(pbase))), i)[sl]  # its own person, no prop over it
            # with 4 px round them: SAM leaves a seam between two people and stops inside their rim, and a fill took
            # the seam as background from any frame (verse 4: the pilot's white collar as a light streak down the
            # lead's coat)
            b_pers[i] = ndimage.binary_dilation(mb[others, i].any(0), structure=disk(4))[sl] if others else False
            b_guard[i] = (mb[guard, i].any(0) if guard else np.zeros((H, W), bool))[sl] | pb(set(range(len(pbase))) - ob, i)[sl]
            if front:
                fr_ = mb[[kbs[g["name"]] for g in front], i].any(0) | pb(set().union(*(obs[g["name"]] for g in front)), i)
                b_front[i] = ndimage.binary_dilation(fr_[sl], structure=disk(r))
            if over:  # their edge stays the base's: neither the hole nor the take comes within "dilate" px of them
                # (or the matte's "over_ring": verse 8's snapper, whose raised arm the base never drew, showed the base's
                # 6 px of night round Gemini's hair and scarf as a dark outline against his sleeve)
                ov = ndimage.binary_dilation(mb[over, i][(slice(None),) + sl].any(0), structure=disk(m.get("over_ring", r)))
                b_front[i] |= ov
                b_guard[i] |= ov
            if under:
                b_under[i] = ndimage.binary_dilation(pb(under, i)[sl], structure=disk(m.get("under_ring", 4)))
            if close:
                b_block[i] = (mb[nf, i].any(0) if nf else np.zeros((H, W), bool))[sl] | pb(set(range(len(pbase))) - ob - fp, i)[sl]
                # nor the props of those in front that stay as the base has them ("keep_props")
                b_block[i] |= pb(fk, i)[sl]
                if over:
                    b_block[i] |= ov
                if jf:
                    c_front[i] = fit(mc[jf, i].any(0), w, h)
            c_own[i] = fit(mc[kc, i] | (pface[sorted(oc), min(i, pface.shape[1] - 1)].any(0) if oc else False), w, h)
            c_props = (pface[sorted(set(range(len(pface))) - oc), min(i, pface.shape[1] - 1)].any(0)
                       if len(pface) else False)
            c_others[i] = fit(np.delete(mc[:, i], kc, axis=0).any(0) | c_props, w, h)
            bad = [j for j in range(len(mc)) if j != kc and j not in seen]
            c_bad[i] = fit((mc[bad, i].any(0) if bad else False) | c_props, w, h) if bad or len(pface) else False
            if ck:
                c_kept[i] = fit(pface[ck, min(i, pface.shape[1] - 1)].any(0), w, h)
            for q, j in enumerate(seen):
                c_seen[i][fit(mc[j, i], w, h)] = q + 1
            busy[i] = ndimage.binary_dilation(b_own[i] | b_guard[i] | mb[others, i][(slice(None),) + sl].any(0) |
                                              c_own[i] | c_others[i] | pb(range(len(pbase)), i)[sl], structure=disk(7))
        del mc, pface
        d, kept = align_take(base[:n, y0:y1, x0:x1], f_al, busy)
        for i in range(n):
            f_al[i] = shifted(f_al[i], d[i])
            c_own[i] = shifted(c_own[i].astype(np.uint8), d[i], nearest=True).astype(bool)
            c_others[i] = shifted(c_others[i].astype(np.uint8), d[i], nearest=True).astype(bool)
            c_bad[i] = ndimage.binary_dilation(shifted(c_bad[i].astype(np.uint8), d[i], nearest=True).astype(bool),
                                               structure=disk(3))
            c_seen[i] = shifted(c_seen[i], d[i], nearest=True)
            if ck:
                c_kept[i] = ndimage.binary_dilation(shifted(c_kept[i].astype(np.uint8), d[i], nearest=True).astype(bool),
                                                    structure=disk(3))
            if close:
                c_front[i] = shifted(c_front[i].astype(np.uint8), d[i], nearest=True).astype(bool)
        still_w = None  # the take held still inside a shape: a still at the take's size laid there in every frame
        # ("image"), or the take's own frame "frame": verse 9's snapper, whose take swells his coat into the background
        # cleared below his raised elbow and back
        for hp in m.get("still", []):
            wk = still_weights(hp, face, n, H, W)
            still_w = wk if still_w is None else np.maximum(still_w, wk)
            if "image" in hp:
                still = np.asarray(Image.open(hp["image"]).convert("RGB").resize((w, h), Image.LANCZOS), np.float32)
            else:
                still = f_al[hp.get("frame", 0)].astype(np.float32)
            for i in range(n):
                f_al[i] = np.clip(f_al[i] * (1 - wk[i][..., None]) + still * wk[i][..., None] + 0.5, 0, 255).astype(np.uint8)
        hole = np.stack([ndimage.binary_dilation(b_own[i], structure=disk(r)) & ~b_guard[i] for i in range(n)])
        keep = np.zeros((n, h, w), np.float32)  # the base kept as it is: matte "keep" (shape, frames)
        for kp in m.get("keep", []):
            wk = shape_mask([kp["shape"]], face["crop"], H, W)
            a_, b_ = kp.get("frames", [0, n - 1])
            keep[a_:b_ + 1] = np.maximum(keep[a_:b_ + 1], wk)
        hole &= ~(keep > 0.5) & ~b_under
        drop = np.zeros((n, h, w), bool)  # what the take shows there is never used: matte "drop" (shape, frames)
        for kp in m.get("drop", []):
            wk = shape_mask([kp["shape"]], face["crop"], H, W) > 0.5
            a_, b_ = kp.get("frames", [0, n - 1])
            drop[a_:b_ + 1] |= wk
        # what the take shows only for a moment where its person is not (a passer-by SAM did not find behind verse
        # 4's pilot): its view against its own median over the clip (every third frame), off its person
        step = max(1, n // 60)
        med = np.full((len(range(0, n, step)), h, w, 3), np.nan, np.float32)
        for q, i in enumerate(range(0, n, step)):
            keep_ = ~ndimage.binary_dilation(c_own[i], structure=disk(3))
            med[q][keep_] = f_al[i][keep_]
        with np.errstate(all="ignore"):
            import warnings
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", RuntimeWarning)
                med = np.nanmedian(med, axis=0)
        seen_ok = ~np.isnan(med).any(axis=2)
        med = np.nan_to_num(med)
        transient = np.zeros((n, h, w), bool)
        for i in range(n):
            where = seen_ok & ~c_own[i]
            tr = blobs(np.abs(f_al[i].astype(np.float32) - med).mean(axis=2), where)
            transient[i] = cv2.dilate(tr.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))) > 0
        transient |= drop
        del med
        takes[face["name"]] = dict(still_w=still_w, b_block=b_block if close else None, c_front=c_front if close else None, keep=keep, drop=drop, b_under=b_under, transient=transient, c_seen=c_seen, n_seen=len(seen), f=f_al, shift=d, b_own=b_own, b_guard=b_guard, b_front=b_front, pers=b_pers, b_self=b_self, c_kept=c_kept, c_own=c_own,
                                   c_others=c_others, c_bad=c_bad, hole=hole,
                                   # clear: twice as far off this person (SAM's mattes leave out the fringe and the snow on
                                   # the hair, which came back as hatching from other frames: verse 9's shout) and off the
                                   # faces in front
                                   # and off everyone not behind it and every prop not its own, by 2 px: a prop moves and
                                   # hangs in front whoever holds it (verse 6: the lead's fill borrowed the maintainer's
                                   # lantern from frames where it hung further left, a white wedge down his coat)
                                   free=~np.stack([ndimage.binary_dilation(b_own[i], structure=disk(2 * r)) |
                                                   ndimage.binary_dilation(b_guard[i], structure=disk(2)) for i in range(n)]) & ~b_front,
                                   report={"in front (base people)": over, "shift x": [round(float(d[:, 0].min()), 1), round(float(d[:, 0].max()), 1)],
                                           "shift y": [round(float(d[:, 1].min()), 1), round(float(d[:, 1].max()), 1)],
                                           "frames aligned by ECC": kept})
    del mb, pbase
    base = base[:n]
    orig = orig[:n]
    edge = 8
    for face in faces:  # stage 2: behind each base person, the base from the nearest frame the spot was clear, else inpainted
        x0, y0, x1, y1 = face["crop"]
        t = takes[face["name"]]
        hole, free = t["hole"][:n], t["free"][:n]
        h, w = hole.shape[1:]

        def nearest(ok):  # per pixel, the last frame up to each where ok held, and the first from it on (-1: none)
            prev, nxt = np.empty((n, h, w), np.int16), np.empty((n, h, w), np.int16)
            last = np.full((h, w), -1, np.int16)
            for i in range(n):
                last = np.where(ok[i], i, last)
                prev[i] = last
            last = np.full((h, w), -1, np.int16)
            for i in range(n - 1, -1, -1):
                last = np.where(ok[i], i, last)
                nxt[i] = last
            return prev, nxt
        prev, nxt = nearest(free)
        prev0, nxt0 = nearest(free & ~t["pers"][:n])  # the background alone, no one there

        def pick(p, q, i):
            p, q = p.astype(np.int32), q.astype(np.int32)
            dp = np.where(p >= 0, i - p, 10 ** 6)
            dq = np.where(q >= 0, q - i, 10 ** 6)
            return np.where(dp <= dq, p, q), np.minimum(dp, dq)
        ramp = np.ones((h, w), np.float32)
        for side, at_frame in (("top", y0 == 0), ("bottom", y1 == H), ("left", x0 == 0), ("right", x1 == W)):
            if not at_frame:
                v = np.arange(edge, dtype=np.float32) / edge
                if side == "top":
                    ramp[:edge] *= v[:, None]
                elif side == "bottom":
                    ramp[-edge:] *= v[::-1, None]
                elif side == "left":
                    ramp[:, :edge] *= v[None, :]
                else:
                    ramp[:, -edge:] *= v[None, ::-1]
        t["ramp"] = ramp
        behind_takes = [(takes[g["name"]], g["crop"]) for g in reversed(faces[:faces.index(face)])]
        filled = taken = painted = behind_px = 0
        yy_all, xx_all = np.mgrid[0:h, 0:w]
        for i in range(n):
            # someone behind only from a frame near this one, the background from any: verse 4's maintainer's fill
            # took the lead's hand, passing 65 frames later, as a pink sliver at her sleeve
            # (and that only where no one else is near the pixel in this frame: verse 9's shout, whose lead stands
            # in front of another's coat, took snow from a frame far off)
            j1, d1 = pick(prev[i], nxt[i], i)
            j = np.where(d1 <= NEAR_FRAMES, j1, np.where(t["pers"][i], -1, pick(prev0[i], nxt0[i], i)[0]))
            hi = hole[i]
            src = orig[i, y0:y1, x0:x1].copy()
            have = hi & (j >= 0)
            src[have] = orig[j[have], y0 + yy_all[have], x0 + xx_all[have]]
            # first of all, the faces behind as their own takes draw themselves (and what they hold), nearest first:
            # they are laid beside the hole as those takes; verse 4's lead's hole, between his take and the pilot's,
            # had no clear frame and was inpainted with the pilot's white collar, a light streak down his coat
            bt = np.zeros((h, w), bool)
            for tg, (gx0, gy0, gx1, gy1) in behind_takes:
                ax0, ay0, ax1, ay1 = max(x0, gx0), max(y0, gy0), min(x1, gx1), min(y1, gy1)
                if ax0 >= ax1 or ay0 >= ay1:
                    continue
                fs = (slice(ay0 - y0, ay1 - y0), slice(ax0 - x0, ax1 - x0))
                gs = (slice(ay0 - gy0, ay1 - gy0), slice(ax0 - gx0, ax1 - gx0))
                m_ = (hi[fs] & tg["c_own"][i][gs] & ~bt[fs] & ~tg["b_under"][i][gs] & ~(tg["keep"][i][gs] > 0.5)
                      & ~tg["drop"][i][gs])  # where that face's take is laid neither
                src[fs][m_] = tg["f"][i][gs][m_]
                bt[fs] |= m_
            have &= ~bt
            # never clear: the face take's own view there (its background, itself, the people behind it: verse 10's
            # pilot's coat in front of the lead's face), else filled from what lies round it with the faces in front
            # masked, so they never bleed into the fill behind them
            gap = hi & (j < 0) & ~bt
            # ... but not near where the take shows something the base does not, outside the hole (a passer-by
            # behind verse 4's pilot that SAM did not find), nor the take's own person where it may not be laid
            test = ~hi & ~t["b_guard"][i] & ~t["b_front"][i]
            dis0 = blobs(np.abs(t["f"][i].astype(np.float32) - orig[i, y0:y1, x0:x1]).mean(axis=2), test)
            dis = cv2.dilate(dis0.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25))) > 0
            tk = gap & ~t["c_bad"][i] & ~dis & ~t["transient"][i] & ~(t["c_own"][i] & t["b_front"][i])
            # a person behind, as the take draws them, only where the take's drawing of them just outside the hole
            # agrees with the base's: verse 6's lead's take drew the maintainer 20 px to the left of her own take
            if t["n_seen"] and tk.any():
                ring = (cv2.dilate(hi.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41))) > 0) & ~hi & test
                for q in range(1, t["n_seen"] + 1):
                    sm = t["c_seen"][i] == q
                    if not (tk & sm).any():
                        continue
                    cand = sm & ring
                    if cand.sum() < 50 or (dis0 & cand).sum() > 0.05 * cand.sum():
                        tk &= ~sm
            src[tk] = t["f"][i][tk]
            rest = gap & ~tk
            # where the take draws, over its own person, a prop its owner keeps as the base has it, the base's own
            # person stays: verse 6's twin raises her lantern, ChatGPT's take draws it hanging low over his coat, and
            # his fill there painted snow and a tan block under it
            rest &= ~(t["c_kept"][i] & t["b_self"][i])
            person = t["c_own"][i] & ~t["b_front"][i]
            if rest.any():  # nor the take's own person, laid over it next: verse 9's shout drew a grey arc from his hair
                src = cv2.inpaint(np.ascontiguousarray(src), ((rest | t["b_front"][i] | (tk & person)) * 255).astype(np.uint8),
                                  4, cv2.INPAINT_TELEA)
            filled += int(have.sum())
            behind_px += int(bt.sum())
            taken += int((tk & ~person).sum())
            painted += int((rest & ~person).sum())
            a = (ndimage.gaussian_filter(hi.astype(np.float32), 1.0) * hi * ramp)[..., None]  # its inner edge softened
            region = base[i, y0:y1, x0:x1].astype(np.float32) * (1 - a) + src.astype(np.float32) * a
            base[i, y0:y1, x0:x1] = np.clip(region + 0.5, 0, 255).astype(np.uint8)
        t["report"].update({"behind px from the faces behind, as their takes": behind_px, "behind px from other frames": filled, "behind px from the face take, in view": taken,
                            "behind px inpainted, in view": painted})
        del prev, nxt, prev0, nxt0
    laid = np.zeros((n, H, W), bool)  # the people the faces behind have laid so far (their alphas over 0.5)
    for face in faces:  # stage 3: each face take's person and what they hold, back to front
        x0, y0, x1, y1 = face["crop"]
        m = face["matte"]
        t = takes[face["name"]]
        sigma = m.get("feather", 1.5)
        hold = int(np.ceil(2 * sigma))
        inc = shape_mask(m.get("include", []), face["crop"], H, W)
        ramp = np.maximum(t["ramp"], inc if t["still_w"] is None else np.maximum(inc, t["still_w"].max(0)))
        hard, unions, ious, grown, closed = [], [], [], 0, 0
        if m.get("follow"):  # the take's person moved onto the base's, frame by frame (the fills behind keep the
            # take as aligned on the background): verse 6's lead, whose base leans towards the others and back
            e = follow_shift(t["b_own"][:n], t["c_own"][:n], m["follow"])
            band, banded = m.get("follow_band", {}), 0
            t["f"] = np.stack([shifted(t["f"][i], e[i]) for i in range(n)])
            for k in ("c_own", "c_others"):
                t[k] = np.stack([shifted(t[k][i].astype(np.uint8), e[i], nearest=True).astype(bool) for i in range(n)])
            for i in range(n):  # from outside the crop: the base's own person there, as it was (verse 6's lead's coat
                # at the frame's left edge, else his take's edge repeated in a flat band)
                dx, dy, h, w = float(e[i, 0]), float(e[i, 1]), y1 - y0, x1 - x0
                valid = np.zeros((h, w), bool)
                valid[max(0, int(np.ceil(-dy))):min(h, int(np.floor(h - dy))),
                      max(0, int(np.ceil(-dx))):min(w, int(np.floor(w - dx)))] = True
                bo = ~valid & t["b_own"][i]
                t["f"][i][bo] = orig[i, y0:y1, x0:x1][bo]
                no = ~valid & ~bo  # and elsewhere the composite as it stands, so nothing of the edge is grown in
                t["f"][i][no] = base[i, y0:y1, x0:x1][no]
                t["c_own"][i] = (t["c_own"][i] & valid) | bo
                t["c_others"][i] &= valid
                for side, px in band.items():  # the band inside that edge, on the side named, continuous as dx
                    # crosses 0 (else a band that comes and goes flickers)
                    xx = np.arange(w, dtype=np.float32)
                    dist = (xx - max(0, int(np.ceil(-dx))) + 1) if side == "left" else (min(w, int(np.floor(w - dx))) - xx)
                    wb = np.clip((px - dist) / px, 0, 1) * (dist > 0)
                    wb = np.broadcast_to(wb[None, :], (h, w)) * valid
                    sel = wb > 0
                    mix = (t["f"][i].astype(np.float32) * (1 - wb[..., None])
                           + orig[i, y0:y1, x0:x1].astype(np.float32) * wb[..., None])
                    t["f"][i][sel] = np.clip(mix[sel] + 0.5, 0, 255).astype(t["f"].dtype)
                    t["c_own"][i] |= sel & t["b_own"][i]
                    banded += int(sel.sum())
            t["shift"] = t["shift"][:n] + e
            t["report"]["follow x"] = [round(float(e[:, 0].min()), 1), round(float(e[:, 0].max()), 1)]
            t["report"]["follow y"] = [round(float(e[:, 1].min()), 1), round(float(e[:, 1].max()), 1)]
            if band:
                t["report"]["follow band px (all frames)"] = banded
        for i in range(n):
            u = t["c_own"][i] & ~t["b_front"][i] & ~(t["keep"][i] > 0.5) & ~t["b_under"][i]
            ious.append((t["b_own"][i] & t["c_own"][i]).sum() / max(1, (t["b_own"][i] | t["c_own"][i]).sum()))
            off = t["b_guard"][i] | t["b_front"][i] | t["b_under"][i] | ndimage.binary_dilation(t["c_others"][i], structure=disk(3))
            if m.get("grow"):
                diff = ndimage.gaussian_filter(np.abs(base[i, y0:y1, x0:x1].astype(np.float32) - t["f"][i]).mean(axis=2), 1.0)
                # never over a person a face behind has laid: verse 9's maintainer, whose take shows the plate's
                # night where the snapper's raised elbow now is, grew over it and cut it off square
                near = (ndimage.binary_dilation(u | t["b_own"][i], structure=disk(m["grow"])) & ~off & ~t["drop"][i]
                        & ~laid[i, y0:y1, x0:x1])
                near[:max(0, m.get("grow_top", 0) - y0)] = False
                lab, _ = ndimage.label(((diff > m.get("grow_diff", 30)) & near) | u)
                keep = np.unique(lab[u])
                g = np.isin(lab, keep[keep > 0]) & ~u
                grown += int(g.sum())
                u = u | ndimage.binary_closing(g, iterations=2) & near
            if m.get("close"):  # the band between this person and those in front, which neither take nor base fills
                gap = (ndimage.binary_dilation(u, structure=disk(m["close"])) & ~u
                       & (t["b_front"][i] | ndimage.binary_dilation(t["c_front"][i], structure=disk(4)))
                       & ~t["b_block"][i] & ~(t["keep"][i] > 0.5) & ~t["drop"][i] & ~t["b_under"][i]
                       & ~t["c_kept"][i])  # nor where the take draws a prop its owner keeps as the base has it
                oth = ndimage.binary_dilation(t["c_others"][i], structure=disk(4))  # SAM stops 2-3 px inside their rim
                # ... and its own person's rim there, the dark line it draws round them (verse 8's snapper: round Gemini)
                fill = (gap | (u & ndimage.binary_dilation(gap, structure=disk(4)))) & oth
                if fill.any():  # where the take draws someone else there: its own surroundings, those people masked
                    msk = fill | (oth
                                  & ndimage.binary_dilation(fill, structure=disk(10)))
                    inp = cv2.inpaint(np.ascontiguousarray(t["f"][i]), (msk * 255).astype(np.uint8), 5, cv2.INPAINT_TELEA)
                    t["f"][i][fill] = inp[fill]
                closed += int(gap.sum())
                u = u | gap
            # the margin round the person, held at 1, never someone else's, nor a patch the base does not show
            # (verse 4's passers-by at the pilot's shoulder)
            near_u = ndimage.binary_dilation(u, structure=disk(max(hold, m.get("edge", 2)) + 6)) & ~u
            off = off | blobs(np.abs(t["f"][i].astype(np.float32) - base[i, y0:y1, x0:x1]).mean(axis=2), near_u)
            wide = ndimage.binary_dilation(u, structure=disk(m.get("edge", 2)))
            hard.append((u | (wide & ~off)).astype(np.float32))
            unions.append(u | ndimage.binary_dilation(u, structure=disk(hold)) & ~off)
        alphas = []
        for i in range(n):
            tt = 0.5 * hard[i] + 0.25 * hard[max(0, i - 1)] + 0.25 * hard[min(n - 1, i + 1)]
            a = np.maximum(np.maximum(ndimage.gaussian_filter(tt, sigma), unions[i].astype(np.float32)) * ramp, inc)
            if t["still_w"] is not None:
                a = np.maximum(a, t["still_w"][i])
            a = a * (1 - t["keep"][i])
            alphas.append(a.astype(np.float16))
            laid[i, y0:y1, x0:x1] |= a > 0.5
            region = base[i, y0:y1, x0:x1].astype(np.float32) * (1 - a[..., None]) + t["f"][i].astype(np.float32) * a[..., None]
            base[i, y0:y1, x0:x1] = np.clip(region + 0.5, 0, 255).astype(np.uint8)
        np.savez_compressed(out_dir / f"{cfg.get('comp', 'comp')}_s{seed}_{face['name']}_alpha.npz",
                            alpha=np.stack(alphas), crop=np.array(face["crop"]),
                            behind=np.packbits(t["hole"][:n], axis=-1), shift=t["shift"])
        rep = t["report"]
        rep.update({"mean IoU base/face": round(float(np.mean(ious)), 3), "min IoU": round(float(np.min(ious)), 3)})
        if m.get("grow"):
            rep["grown px (all frames)"] = grown
        if m.get("close"):
            rep["closed px (all frames)"] = closed
        print(f"tracked {face['name']}: {json.dumps(rep)}", flush=True)
        del t["f"]
    return base, n


def patch_base(cfg, out_dir, base, seed):
    """A clip's "patch" entries ({"box": [x0, y0, x1, y1], "frames": [[a, b], ...], "person": [x, y]}, plate pixels and
    frames) mend the base take itself before anything is laid on it: in each run of frames a..b, the box, clear of the
    base's other people who have no face take (those who do are replaced by their takes anyway, and the stray hand
    crossed into the maintainer's matte), comes from the clean frames a - 1 and b + 1, each moved
    along the shift between them (ECC, translation, on the box) and blended by time, the edge feathered. For a
    translucent hand LongCat drew over verse 2's ChatGPT (human interventions 32). A run to the clip's last frame
    holds frame a - 1 (verse 9's snap plate: the base lowered his raised arm over its last 47 frames). "through"
    ([[x, y], ...]) names base people without a face take whom the box may cover after all (the twin's edge, where
    SAM gave her the edge of that lowered hand)."""
    n, H, W, _ = base.shape
    mb = None
    for p in cfg.get("patch", []):
        if mb is None:
            bs = cfg["base"].get("seed", seed)
            mb = load_mattes(out_dir / f"base_s{bs}_mattes.npz")
            pp = out_dir / f"base_s{bs}_props.npz"
            pbase = load_mattes(pp) if pp.exists() else np.zeros((0,) + mb.shape[1:], bool)
            faces_ = {person_at(mb, *f["point"]) for f in cfg["faces"] if "matte" in f}
        x0, y0, x1, y1 = p["box"]
        k = person_at(mb, *p["person"])
        thru = {person_at(mb, *q) for q in p.get("through", [])}  # base people it may cover after all
        X0, Y0, X1, Y1 = max(0, x0 - 24), max(0, y0 - 24), min(W, x1 + 24), min(H, y1 + 24)
        for a, b in p["frames"]:
            pa, pb_ = max(0, a - 1), min(n - 1, b + 1)
            if pb_ == b:  # a run to the clip's end has no clean frame after it: held from a - 1 alone (verse 9's
                pb_ = pa  # snap plate, whose base lowered his raised arm over its last frames; production log 41)
            g0 = cv2.cvtColor(base[pa, Y0:Y1, X0:X1], cv2.COLOR_RGB2GRAY).astype(np.float32)
            g1 = cv2.cvtColor(base[pb_, Y0:Y1, X0:X1], cv2.COLOR_RGB2GRAY).astype(np.float32)
            warp = np.eye(2, 3, dtype=np.float32)
            on = (mb[k, pb_, Y0:Y1, X0:X1] & ~ndimage.binary_dilation(
                np.delete(mb[:, pb_, Y0:Y1, X0:X1], k, axis=0).any(0) | pbase[:, pb_, Y0:Y1, X0:X1].any(0),
                structure=disk(4))).astype(np.uint8)
            try:
                _, warp = cv2.findTransformECC(g0, g1, warp, cv2.MOTION_TRANSLATION,
                                               (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 100, 1e-4), on, 5)
            except cv2.error:
                pass
            d = warp[:, 2].copy()  # frame pb_'s pixel at x + d is frame pa's at x
            if np.abs(d).max() > 12:
                d[:] = 0
            ref0, ref1 = base[pa, Y0:Y1, X0:X1].copy(), base[pb_, Y0:Y1, X0:X1].copy()
            for i in range(a, b + 1):
                t = (i - pa) / (pb_ - pa) if pb_ > pa else 0.0
                # at frame i, the content sits t of the way from where it was in pa to where it is in pb_
                w0 = shifted(ref0, -t * d)
                w1 = shifted(ref1, (1 - t) * d)
                src = (1 - t) * w0.astype(np.float32) + t * w1.astype(np.float32)
                others = mb[[q for q in range(len(mb)) if q != k and q not in faces_ and q not in thru],
                            i, Y0:Y1, X0:X1].any(0)
                others = ndimage.binary_dilation(others, structure=disk(4))
                m = np.zeros((Y1 - Y0, X1 - X0), bool)
                m[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0] = True
                m &= ~others
                al = (ndimage.gaussian_filter(m.astype(np.float32), 2.0) * ~others)[..., None]
                region = base[i, Y0:Y1, X0:X1].astype(np.float32) * (1 - al) + src * al
                base[i, Y0:Y1, X0:X1] = np.clip(region + 0.5, 0, 255).astype(np.uint8)
            print(f"patch {p['box']} frames {a}-{b}: shift between the clean frames {d.round(1).tolist()}", flush=True)
    return base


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
    base = patch_base(cfg, out_dir, base, seed)
    if cfg.get("track"):
        base, n = tracked(cfg, out_dir, seed, base)
    for face in ([] if cfg.get("track") else cfg["faces"]):
        ft = frames(out_dir / f"{face['name']}_s{fseed(face, seed)}.mp4")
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
    ap.add_argument("--takes-only", action="store_true", help="the takes and their mattes, no composite")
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
            take(cfg, crop_path, audio, face["prompt"], size, fseed(face, a.seed),
                 out_dir / f"{face['name']}_s{fseed(face, a.seed)}.mp4",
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
                    mattes(out_dir, face["name"], fseed(face, a.seed), face["matte"].get("people", 3),
                           start_seeds(cfg, face, size) if seeded else None)
            words = sorted({w for f in cfg["faces"] for w in f.get("matte", {}).get("props", [])})
            if words:
                prop_mattes(out_dir, "base", bs, words)
                for face in cfg["faces"]:
                    if face.get("matte", {}).get("props"):
                        prop_mattes(out_dir, face["name"], fseed(face, a.seed), face["matte"]["props"])
    if not a.takes_only:
        composite(cfg, out_dir, a.seed)


if __name__ == "__main__":
    main()
