"""Character sheets for the four carolers, after the Claudia kit's face sheet and reference sheet (claudia.gallery/kit).

expand   writes the sheet items into config/stills.json from config/sheets.json: stage sheet_hero (a studio hero per
         caroler, from the cast pick), stage sheet (the angles, expressions and full-length views, from the picked
         hero; a caroler's "views" add a side note to a panel, as a new version of its prompt, or make
         it an edit of an earlier take that drops what the view must not show) and stage sheet_check (the night portrait and the four from the front again, from the picked heroes).
         stills.py then makes them like any other still: `scripts/stills.py --stage sheet_hero`.
compose  lays out each caroler's sheets from the picks (config/picks.json; an unpicked panel uses its first seed):
         assets/gen/sheets/<caroler>_face_sheet.png (the hero, a row of angles, a row of expressions) and
         <caroler>_reference_sheet.png (the same, over a row of full-length views); a review copy in
         review/m3/sheet_<caroler>.jpg. The sheets carry no words: they are references, never shown in the film.
Usage: .venv/bin/python -I scripts/sheets.py expand | compose [caroler ...]
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw

SHEETS = json.load(open("config/sheets.json"))
STILLS_PATH = Path("config/stills.json")
OUT, GEN, REVIEW = Path("assets/gen/sheets"), Path("assets/gen/stills"), Path("review/m3")
FACE_ON = {"hero", "x_smile", "x_ah", "x_oo", "x_beat", "full_front"}
NIGHT = ("a caroler standing outdoors on a snowy suburban street at night, head and shoulders, facing the camera, "
         "looking just past the lens, lips closed, holding a paper lantern below the frame that lights the face warmly "
         "from below, a few snowflakes caught in the hair and on the shoulders, snowflakes falling, softly blurred warm "
         "windows of a house behind")


def fill(text, c, **extra):
    return text.format(he=c["he"], his=c["his"], him=c["him"], noun=c["noun"], beat=c["beat"], legs=c["legs"], **extra)


def look(c, key):
    """The caroler's identity and costume, with the face-on sides where the panel faces the camera."""
    parts = [c["identity"]] + ([c["face_on"]] if c["face_on"] and key in FACE_ON else []) + [c["costume"]]
    return ", ".join(parts)


def expand():
    cfg = json.load(open(STILLS_PATH))
    cfg["styles"]["sheet"] = ("a studio reference photograph, photographed on 35mm film, natural skin texture, even soft "
                              "studio light, gentle film grain, no text, no lettering, no logos")
    items = cfg["items"]
    h = SHEETS["hero"]
    for name, c in SHEETS["carolers"].items():
        items[f"sheet_{name}_hero"] = {
            "stage": "sheet_hero", "style": SHEETS["style"], "size": h["size"], "takes": h["takes"], "refs": [c["pick"]],
            "_note": "The sheet's hero (config/sheets.json; scripts/sheets.py expand): upright and neutral on purpose.",
            "subject": (fill(SHEETS["hero_preface"], c) + f" A studio reference photograph of the same {c['noun']}: "
                        + fill(h["frame"], c) + "; " + look(c, "hero") + ", " + SHEETS["backdrop"])}
        for key, p in SHEETS["panels"].items():
            view = c.get("views", {}).get(key, {})
            seen = look(c, key)
            for d in view.get("drop", []):  # what the view must not show, taken out of the caroler's text
                seen = seen.replace(d, "")
            items[f"sheet_{name}_{key}"] = {
                "stage": "sheet", "style": SHEETS["style"], "size": p["size"], "takes": 1,
                "refs": [view["edit"]] if "edit" in view else [f"sheet_{name}_hero"],
                "_note": (f"Sheet panel ({p['row']}) from the picked hero (config/sheets.json; scripts/sheets.py expand)."
                          + (f" An edit of {view['edit']}." if "edit" in view else "")),
                "subject": (fill(SHEETS["edit_preface" if "edit" in view else "panel_preface"], c)
                            + (" " + fill(view["edit_note"], c) if "edit_note" in view else "")
                            + f" A studio reference photograph of the same {c['noun']}, " + fill(p["frame"], c) + "; "
                            + seen + (", " + view["note"] if "note" in view else "") + ", " + SHEETS["backdrop"])}
            if view:
                items[f"sheet_{name}_{key}"]["v"] = view["v"]
        items[f"cast_{name}_v2"] = {
            "stage": "sheet_check", "style": "film", "size": [1280, 720], "takes": 2, "refs": [f"sheet_{name}_hero"],
            "_note": "cast_<caroler> again, from the sheet's hero: does the face hold at night?",
            "subject": (f"Image 1 is a studio photograph, only a reference for who this {c['noun']} is: keep "
                        + fill("{his} face, {his} hair and {his} clothes; its grey backdrop and its studio light are not "
                               "used. A portrait of the same {noun}, ", c) + look(c, "hero") + ", " + NIGHT)}
    group = items["cast_front_v2"]["subject"].replace("rimless glasses", "thin silver wire-rimmed glasses")
    items["cast_front_v3"] = {
        "stage": "sheet_check", "style": "film", "size": [1280, 720], "takes": 4,
        "refs": [f"sheet_{n}_hero" for n in ("claude", "copilot", "chatgpt", "gemini")],
        "_note": "cast_front_v2 again, from the four sheets' heroes instead of the night picks: does each face hold?",
        "subject": ("Images 1 to 4 are studio photographs, only references for who the four people are: keep each one's "
                    "face, hair and clothes; their grey backdrops and studio light are not used. " + group)}
    STILLS_PATH.write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n")
    print(f"{STILLS_PATH}: {sum(1 for k in items if k.startswith('sheet_'))} sheet items, 5 check items")


def take(item):
    picks = json.load(open("config/picks.json"))["stills"]
    stem = picks.get(item, f"{item}_s1225")
    return Image.open(GEN / item / f"{stem}.png").convert("RGB")


def cover(im, w, h):
    """Scale to cover w x h and crop: sideways from the centre, downwards from the top (heads stay in)."""
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = (im.width - w) // 2
    return im.crop((x, 0, x + w, h))


BG, ROW_BG, EDGE = (236, 237, 239), (244, 245, 247), (208, 210, 214)
W, M, G, P = 2880, 24, 12, 8  # sheet width, margin, gap between panels, padding inside a row


def row(sheet, d, x, y, w, h, ims):
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=ROW_BG, outline=EDGE)
    n = len(ims)
    pw = (w - 2 * P - (n - 1) * G) // n
    for i, im in enumerate(ims):
        sheet.paste(cover(im, pw, h - 2 * P), (x + P + i * (pw + G), y + P))


def compose(names):
    OUT.mkdir(parents=True, exist_ok=True)
    for name in names:
        hero = take(f"sheet_{name}_hero")
        hw, hh = 880, 1100
        rx, rw = M + hw + M, W - (M + hw + M) - M
        top_h = M + hh + M
        full_h = 1400
        ref = Image.new("RGB", (W, top_h + full_h + M), BG)
        d = ImageDraw.Draw(ref)
        d.rectangle([M - 1, M - 1, M + hw, M + hh], outline=EDGE)
        ref.paste(cover(hero, hw, hh), (M, M))
        ah = 536
        row(ref, d, rx, M, rw, ah, [hero] + [take(f"sheet_{name}_{k}") for k in ("q_left", "q_right", "p_left",
                                                                                  "p_right", "back")])
        row(ref, d, rx, M + ah + M, rw, hh - ah - M, [hero] + [take(f"sheet_{name}_{k}") for k in
                                                             ("x_smile", "x_ah", "x_oo", "x_beat")])
        face = ref.crop((0, 0, W, top_h))
        row(ref, d, M, top_h, W - 2 * M, full_h, [take(f"sheet_{name}_{k}") for k in ("full_front", "full_q",
                                                                                     "full_back")])
        face.save(OUT / f"{name}_face_sheet.png")
        ref.save(OUT / f"{name}_reference_sheet.png")
        small = ref.resize((1800, round(ref.height * 1800 / W)), Image.LANCZOS)
        small.save(REVIEW / f"sheet_{name}.jpg", quality=86)
        print(f"{name}: {OUT / f'{name}_face_sheet.png'} {face.size}, {OUT / f'{name}_reference_sheet.png'} {ref.size}")


if __name__ == "__main__":
    if sys.argv[1:2] == ["expand"]:
        expand()
    elif sys.argv[1:2] == ["compose"]:
        compose(sys.argv[2:] or list(SHEETS["carolers"]))
    else:
        raise SystemExit(__doc__)
