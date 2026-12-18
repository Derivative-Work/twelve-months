"""Writes a scripts/lipsync_faces.py config for each clip or experiment in config/verse_clips.json (human
interventions 13 and 14; decisions 11), into config/lipsync_verse/<id>.json.

The plate is the clip's verse plate after its face pass: front_test names its image; a verse's is the "out" of
config/face_pass/<plate>_<v>.json for the version of its pick in config/picks.json (verse_05_v4_s1225 ->
verse_05_v4.json), or else the pick with "_fp" (the version-2 plates' config/face_pass/<plate>.json). Each face's crop holds that caroler's whole figure down to the frame's bottom edge: the
box of the SAM 3.1 person matte under the caroler's point (from the plate's face-pass config), 24 px wider on each
side and above, grown to whole pixels at the largest scale (2, 1.5, 1.25, 1, 0.75) that keeps the model's frame
within 0.7 MP. Faces are laid back to front (the higher face first). Mouths for the review and the breath puffs come from
assets/gen/face_pass/<take>/measure.json (scripts/face_pass.py measure; each face's "lips" from face_pass.py lips, else
its draft mouth), when it exists, unless the plate's entry has mouths measured by hand. The m_onsets are the clip's
words in the lead's WhisperX transcript that start with m, p or b. Takes go to assets/gen/lipsync/faces/<plate>/<clip id>/
(the config's "out"; the front_test plate's stay in <clip id>/, where production logs 16 and 17 put them). An entry's
"puffs" (caroler:drive[:gap]) is copied for scripts/breath_puffs.py; an entry with neither "faces" nor "puffs" takes
the defaults of both ("default_faces", "default_puffs": round 3's pick, option 3). A face with "parts" ([[start, end],
...] in song seconds) is driven by its drive only in those stretches, silent between them (lipsync_faces.cut): a line
shared out among the singers (verse 6's opening; human interventions 32). The clip's or the config's "track" (true)
makes the composite the tracked one (lipsync_faces.py). An entry's "include", "keep", "reach", "under" (with
"under_ring"), "drop", "still", "follow", "over_ring" and "close" ({face name: ...}) go into that face's matte, as a
face's own "follow", "over_ring", "close" and "follow_band" do, and "keep_props" ([face name, ...]) sets that matte
option.
Usage: .venv/bin/python -I scripts/verse_clips.py [id ...]   (default: every clip and experiment whose plate is ready)
"""
import json
import re
import sys
from pathlib import Path

import numpy as np

V = json.load(open("config/verse_clips.json"))
PICKS = json.load(open("config/picks.json"))["stills"]
LIPSYNC = json.load(open("config/lipsync_faces_v11b.json"))
OUT = Path("config/lipsync_verse")
BUDGET = 0.7e6
NUMBER = {4: "four", 5: "five"}
SCALES = ((2, 8), (1.5, 32), (1.25, 64), (1, 16), (0.75, 64))  # scale, crop multiple that gives whole 16s
LTX_SCALES = ((2, 16), (1.5, 64), (1, 32))  # an "engine": "ltx" face (scripts/ltx_take.py): whole 32s


def words():
    d = json.load(open("timing/whisper_lead.json"))
    segs = d.get("segments", d) if isinstance(d, dict) else d
    return [(w.get("w", w.get("word")), w["start"]) for s in segs for w in s.get("words", []) if "start" in w]


def plate(name):
    p = V["plates"][name]
    if "image" in p:
        return p, Path(p["image"]), p["work"], Path(p["face_pass"])
    if name not in PICKS:
        return None
    stem = PICKS[name]
    m = re.match(rf"{name}_(v\d+)_s\d+$", stem)  # a later version's face pass has a config of its own (production log 32)
    cfg = Path(f"config/face_pass/{name}_{m.group(1)}.json") if m else None
    if cfg and cfg.exists():
        c = json.load(open(cfg))
        return p, Path(f"assets/gen/stills/{name}/{c['out']}.png"), c["take"], cfg
    return p, Path(f"assets/gen/stills/{name}/{stem}_fp.png"), stem, Path(f"config/face_pass/{name}.json")


def bbox(mask):
    ys, xs = np.nonzero(mask)
    return int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1


def crop_for(mask, W, H, scales=SCALES):
    x0, y0, x1, _ = bbox(mask)
    x0, y0, x1 = max(0, x0 - 24), max(0, y0 - 24), min(W, x1 + 24)
    cw, ch = x1 - x0, H - y0
    for s, m in scales:
        w2, h2 = -(-cw // m) * m, -(-ch // m) * m
        if w2 <= W and h2 <= H and w2 * h2 * s * s <= BUDGET:
            break
    left = min(max(0, x0 - (w2 - cw) // 2), W - w2)
    return [left, H - h2, left + w2, H], s


def person_at(m, x, y, r=6):
    cover = [m[k, max(0, y - r):y + r + 1, max(0, x - r):x + r + 1].mean() for k in range(len(m))]
    k = int(np.argmax(cover))
    if cover[k] < 0.5:
        raise SystemExit(f"no person under ({x}, {y})")
    return k


def config(entry, clip):
    plate_name = entry.get("plate", clip["plate"])
    got = plate(plate_name)
    if got is None or not got[1].exists():
        return None
    p, image, work, fp_path = got
    people = json.load(open(fp_path))["people"]
    mattes = np.load(Path("assets/gen/face_pass") / work / "mattes.npz")["masks"]
    H, W = mattes.shape[1:]
    measure = Path("assets/gen/face_pass") / work / "measure.json"
    faces_found = json.load(open(measure))["faces"] if measure.exists() else []
    mouths = dict(p.get("mouths", {}))  # measured by hand on the plate, where they exist
    for name, pp in people.items():
        if name in mouths:
            continue
        if faces_found:
            near = min(faces_found, key=lambda f: (f["centre"][0] - pp["point"][0]) ** 2 + (f["centre"][1] - pp["point"][1]) ** 2)
            mouths[name] = near.get("lips", near["mouth"])  # SAM 3.1's lips (face_pass.py lips), else the draft
    faces = []
    # back to front: by how low each head is, unless the clip gives the order (verse 5 and 10: the lead stands in front of
    # the shorter maintainer, his lantern hand across her coat; production log 41)
    order = entry.get("order")
    for f in sorted(entry.get("faces", V["default_faces"]),
                    key=lambda f: order.index(f["name"]) if order else people[f["caroler"]]["point"][1]):
        c = V["cast"][f["caroler"]]
        his = c["his"]
        crop, s = (f["crop"], f.get("scale", 2)) if "crop" in f else crop_for(  # a crop given by hand, else round the person
            mattes[person_at(mattes, *people[f["caroler"]]["point"])], W, H, LTX_SCALES if f.get("engine") == "ltx" else SCALES)
        drive = [{"path": d, "gate": f["parts"]} for d in V["drives"][f["drive"]]] if "parts" in f else V["drives"][f["drive"]]
        faces.append({"name": f["name"], "caroler": f["caroler"], "drive": drive, "crop": crop, "scale": s,
                      **({"engine": f["engine"]} if "engine" in f else {}),
                      **({"start": f["start"]} if "start" in f else {}),
                      **({"guide": f["guide"]} if "guide" in f else {}),
                      **({"end": f["end"]} if "end" in f else {}),
                      **({"seed": f["seed"]} if "seed" in f else {}),  # its own take's seed (lipsync_faces.py fseed)
                      "prompt": V[f.get("template", "face_prompt" if f.get("lantern", True) else "face_prompt_bare")].format(
                          desc=c["desc"], action=V["actions"][f["action"]].format(his=his.lower()), his=his.lower(),
                                                        His=his, snow=p["snow"].replace("their", his.lower()), shot=p["shot"],
                                                        front=f.get("front", "")),
                      "point": people[f["caroler"]]["point"], "matte": {"dilate": 6, "feather": 1.5, "people": 3, **({"props": V["props"]} if V.get("props") else {}),
                                                             **({"grow": V["grow"], "grow_top": V.get("grow_top", 0)} if V.get("grow") else {}),
                                                             **({"include": entry["include"][f["name"]]} if f["name"] in entry.get("include", {}) else {}),
                                                             **({"keep": entry["keep"][f["name"]]} if f["name"] in entry.get("keep", {}) else {}),
                                                             **({"follow": f.get("follow", entry.get("follow", {}).get(f["name"]))}
                                                                if "follow" in f or f["name"] in entry.get("follow", {}) else {}),
                                                             **({"follow_band": f["follow_band"]} if "follow_band" in f else {}),
                                                             **({"over_ring": f.get("over_ring", entry.get("over_ring", {}).get(f["name"]))}
                                                                if "over_ring" in f or f["name"] in entry.get("over_ring", {}) else {}),
                                                             **({"close": f.get("close", entry.get("close", {}).get(f["name"]))}
                                                                if "close" in f or f["name"] in entry.get("close", {}) else {}),
                                                             **({"reach": entry["reach"][f["name"]]} if f["name"] in entry.get("reach", {}) else {}),
                                                             **({"under": entry["under"][f["name"]]} if f["name"] in entry.get("under", {}) else {}),
                                                             **({"under_ring": entry["under_ring"][f["name"]]} if f["name"] in entry.get("under_ring", {}) else {}),
                                                             **({"keep_props": True} if f["name"] in entry.get("keep_props", []) else {}),
                                                             **({"drop": entry["drop"][f["name"]]} if f["name"] in entry.get("drop", {}) else {}),
                                                             **({"still": entry["still"][f["name"]]} if f["name"] in entry.get("still", {}) else {})}})
    onsets = {f"{w.strip('.,!?')} ({w.strip('.,!?')[0].lower()})": round(t, 2) for w, t in words()
              if clip["start"] <= t < clip["end"] and w.strip('.,!?"')[:1].lower() in "mpb"}
    return {
        "_doc": (f"{entry['id']}: {entry.get('note', clip['line'])} (written by scripts/verse_clips.py from "
                 "config/verse_clips.json; human interventions 13 and 14, decisions 11)."),
        "song": "audio/song/twelve-months-suno.wav",
        "clip": {"id": clip["id"], "shot": clip["shot"], "line": clip["line"], "start": clip["start"], "end": clip["end"],
                 "sings": clip["sings"], "m_onsets": onsets},
        "out": p.get("out", "{plate}/{clip}").format(plate=plate_name, clip=clip["id"]),
        **({"comp": entry["comp"]} if "comp" in entry else {}),
        **({"track": True} if entry.get("track", V.get("track")) else {}),
        **({"paint": entry["paint"]} if "paint" in entry else {}),
        **({"patch": entry["patch"]} if "patch" in entry else {}),
        **({"hold": entry["hold"]} if "hold" in entry else {}),
        **({"puffs": entry["puffs"]} if "puffs" in entry else
           {"puffs": V["default_puffs"]} if "faces" not in entry and "default_puffs" in V else {}),
        "plate": str(image), "people": len(people),
        **({"plate_mattes": str(Path("assets/gen/face_pass") / work / "mattes.npz")} if "image" not in p or p.get("plate_mattes") else {}),
        "base": {"drive": V["drives"]["backing"], "size": [W, H],
                 "prompt": (f"At night, {NUMBER[len(people)]} carolers stand together {p['where']}, and sing a "
                            f"Christmas carol: {V['base_cast'][str(len(people))]}. Paper lanterns light their faces warmly from below, {p['snow']}, and "
                            f"{p['behind']}. {p['shot']}, still camera."),
                 # an experiment takes its clip's base seed (verse 9's snapper was laid over seed 1225's base, whose
                 # twin holds an orange paper bag)
                 **({"seed": entry.get("base_seed", clip.get("base_seed"))}
                    if "base_seed" in entry or "base_seed" in clip else {})},
        "faces": faces, "mouths": mouths, "model": LIPSYNC["model"]}


def main():
    ids = sys.argv[1:]
    clips = {c["id"]: c for c in V["clips"]}
    entries = [(c, c) for c in V["clips"]] + [(x, clips[x["clip"]]) for x in V["experiments"]]
    OUT.mkdir(parents=True, exist_ok=True)
    for entry, clip in entries:
        if ids and entry["id"] not in ids:
            continue
        cfg = config(entry, clip)
        if cfg is None:
            print(f"{entry['id']}: plate {entry.get('plate', clip['plate'])} not ready")
            continue
        dest = OUT / f"{entry['id']}.json"
        dest.write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n")
        segs = 1 + -(-max(0, round((clip["end"] - clip["start"]) * 25) - 93) // 80)
        print(f"{dest}: {clip['end'] - clip['start']:.2f} s ({segs} segments); "
              + "; ".join(f"{f['name']} crop {f['crop']} x{f['scale']} -> "
                          f"{round((f['crop'][2] - f['crop'][0]) * f['scale'])}x{round((f['crop'][3] - f['crop'][1]) * f['scale'])}"
                          for f in cfg["faces"]))


if __name__ == "__main__":
    main()
