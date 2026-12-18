"""config/rough_cut_v4.json: rough cut 3's cut (config/rough_cut_v3.json) as it is, with what production log 54 made
(human interventions 40: rough cut 3 approved but for the masks, TM08's lanterns and the month cards).

- The same events, times and sources: the five lip-synced clips whose masks were mended (TM08, TM30, TM49, TM58,
  TM66) are read from their composites as before, which now hold the mended ones; the month's card sits at the foot
  of the frame (scripts/rough_cut.py CARD_Y).
- The words on the surfaces are drawn in code (scripts/cut_fx.py Lettering, config/lettering.json, the corners
  tracked by scripts/track_surfaces.py): their CODE marks become CHECK marks, to look at, and the reverse-angle banner
  (TM67, no mark before) gets one.
- The mended clips get a CHECK mark each, naming what was mended.
- The calendar (G12, TM67) is indoors: no snow falls in front of it (rough cut 3 had 450 flakes a frame over it).

Usage: .venv/bin/python -I scripts/build_rough_cut_v4.py [out.json]   (from the repo root)
"""
import copy
import json
import sys
from pathlib import Path

v3 = json.loads(Path("config/rough_cut_v3.json").read_text())
cut = copy.deepcopy(v3)
cut["_doc"] = __doc__.split("\n\n")[0].replace("\n", " ") + " Built by scripts/build_rough_cut_v4.py."

# the CODE marks the lettering answers: (shot, source, the old mark's start) -> the CHECK mark
LETTERED = {
    ("TM02", "street_pan", "C: The pan is a moving window"):
        "R: SOLD 2018 on the old house's sign and SOLD 2020 on the shed's, in code, pinned to the signs as the pan moves "
        "(production log 54)",
    ("TM03", "shed", "C: SOLD 2020"): "R: SOLD 2020 on the shed's sign, in code, tracked as the sign turns (production log 54)",
    ("TM04", "hall", "C: Platinum Member"): "R: PLATINUM MEMBER 2016 on the plaque, in code, engraved brown (production log 54)",
    ("TM32", "g8_stopwatch", "C: The stopwatch reads 7:47"): "R: 7:47 on the stopwatch, in code, seven segments (production log 54)",
    ("TM56", "g10_unroll", "C: The banner's words"):
        "R: NOW GENERALLY AVAILABLE on the banner, in code, fading in as it settles (production log 54)",
    ("TM57", "g8_watch_door", "C: The stopwatch reads 7:47"): "R: 7:47 on the stopwatch, in code (production log 54)",
    ("TM67", "g10_sag", "C: The banner's words"): "R: NOW GENERALLY AVAILABLE on the sagging banner, in code (production log 54)",
    ("TM67", "g12_calendar", "C: December 31 and its circle"): None,
    ("TM75", "tilt", "C: Planted June 2021"): "R: Planted June 2021 · technical preview on the tag, in code, from when it hangs still (production log 54)",
    ("TM67", "g8_watch_frost", "C: The stopwatch reads 7:47"): "R: 7:47 on the frosted stopwatch, in code (production log 54)",
}
ADDED = {
    ("TM67", "g12_calendar"): "R: December 2026 on the calendar, the 31st circled, in code over the model's grid, wiped (production log 54)",
    ("TM67", "w_rev_banner"): "R: NOW GENERALLY AVAILABLE on the banner from the reverse angle, in code (production log 54)",
    ("TM08", "verse:v02_open"): "R: Masks mended: the lanterns of the lead, the pilot and ChatGPT (human interventions 40; production log 54)",
    ("TM30", "verse:v08_open"): "R: Masks mended: the band along the lead's shoulder, where the base's card showed (production log 54)",
    ("TM49", "verse:v09_shout"): "R: Masks mended: the smudge above the lead's hair, the seam down his coat (production log 54)",
    ("TM58", "verse:v10_shout"): "R: Masks mended: the maintainer's hand and lantern, the coat's edge at the right (production log 54)",
    ("TM66", "verse:v12_open"): "R: Masks mended: the twin's braid and the pilot's coat's edge (production log 54)",
}

cut["sources"]["g12_calendar"]["indoor"] = True

done, added = set(), set()
for ev in cut["events"]:
    marks = ev.get("marks", [])
    for (tm, src, start), new in LETTERED.items():
        if ev.get("tm") == tm and ev["src"] == src:
            for i, m in enumerate(marks):
                if m.startswith(start):
                    marks[i] = new  # None: the mark goes, its CHECK mark added below
                    done.add((tm, src, start))
            ev["marks"] = marks = [m for m in marks if m is not None]
    key = (ev.get("tm"), ev["src"])
    if key in ADDED and key not in added:
        ev["marks"] = marks + [ADDED[key]]
        added.add(key)
    elif marks:
        ev["marks"] = marks
missing = set(LETTERED) - done
assert not missing, f"no such mark: {missing}"
assert added == set(ADDED), f"no such event: {set(ADDED) - added}"

out = Path(sys.argv[1] if len(sys.argv) > 1 else "config/rough_cut_v4.json")
out.write_text(json.dumps(cut, indent=1, ensure_ascii=False) + "\n")
print(f"{out}: {len(cut['events'])} events; {len(done)} CODE marks now CHECK; {len(added)} CHECK marks added")
