"""config/rough_cut_v7.json: rough cut 6's cut (config/rough_cut_v6.json) with the carol cards, the lettering held
still, and TM75 nearer the tree (production log 57; human interventions 44; decisions 27).

- "cards" names config/cards.json: scripts/rough_cut.py draws the title, the month and fact cards and the slates'
  cards (TM29, TM74, the end cards) as carol cards (scripts/carol_cards.py) that land and blow away.
- TM75 starts 3.6 s into the tilt (frame 90, near the roots; it started at 1.7 s), so the tag is in view from 0.56 s
  into the shot and its words from 0.68 s; the tilt's last frame (still but for the tag's sway) holds from 1.24 s.
- The words on the surfaces: the cut's code reads the clip frame ffmpeg shows and the pan's crop as ffmpeg makes it
  (scripts/rough_cut.py clip_frame, pan_x): CHECK marks where they jumped (TM02, TM67's sagging banner, TM75).
- The CHECK marks of production logs 55 and 56 (the fact cards' choices) go: the human went on from rough cut 6.
- The legend names the cut and the cards.

Usage: .venv/bin/python -I scripts/build_rough_cut_v7.py [out.json]   (from the repo root)
"""
import copy
import json
import sys
from pathlib import Path

v6 = json.loads(Path("config/rough_cut_v6.json").read_text())
cut = copy.deepcopy(v6)
cut["_doc"] = __doc__.split("\n\n")[0].replace("\n", " ") + " Built by scripts/build_rough_cut_v7.py."
cut["cards"] = "config/cards.json"

TITLE_MARK = ("C: The title over the street pan from the first frame",
              "R: The title as a carol card from the first frame, blown away as the pan ends; the words on the signs "
              "hold still on them now (the pan's crop, one even pixel in both: human interventions 44; production log 57)")
ADDED = {
    ("TM06", "c1_v01"): "R: The cards as carol cards (config/cards.json): IM Fell English heads, Libre Caslon Text, "
                        "landing from the left and blown away to the right; the faces for the human to choose "
                        "(review/m5/card_faces.jpg) (production log 57)",
    ("TM67", "g10_sag"): "R: The banner's words hold still now: its in-point (3.1 s) falls on a half frame, and every "
                         "other frame of the words lagged one behind (production log 57)",
    ("TM75", "tilt"): "R: Starts 3.6 s into the tilt, near the roots (human interventions 44): the tag in view from "
                      "0.56 s, its words from 0.68 s, the last frame held from 1.24 s; the words no longer lag every "
                      "other frame (production log 57)",
}

dropped, added, title = 0, set(), False
for ev in cut["events"]:
    marks = [m for m in ev.get("marks", [])
             if not (m.startswith("R: ") and (m.endswith("(production log 55)") or m.endswith("(human interventions 43)")))]
    dropped += len(ev.get("marks", [])) - len(marks)
    marks = [TITLE_MARK[1] if m.startswith(TITLE_MARK[0]) else m for m in marks]
    title |= any(m == TITLE_MARK[1] for m in marks)
    key = (ev["tm"], ev["src"])
    if key in ADDED and key not in added:
        marks.append(ADDED[key])
        added.add(key)
    if key == ("TM75", "tilt"):
        assert ev["in"] == 1.7
        ev["in"] = 3.6
    if ev["tm"] == "Legend":
        lines = ev["slate"]["lines"]
        assert lines[0].startswith("Rough cut 6") and lines[-1].startswith("Cards and slates are placeholders.")
        lines[0] = "Rough cut 7  ·  18 December 2026"
        lines[-1] = ("The cards are carol cards, drawn in code (config/cards.json); the slates are placeholders. "
                     "Every take is my pick (config/picks.json), for you at M4.")
    if marks:
        ev["marks"] = marks
    else:
        ev.pop("marks", None)
assert added == set(ADDED), f"no such event: {set(ADDED) - added}"
assert dropped == 5, f"the CHECK marks of production logs 55 and 56: {dropped}, not 5"
assert title

out = Path(sys.argv[1] if len(sys.argv) > 1 else "config/rough_cut_v7.json")
out.write_text(json.dumps(cut, indent=1, ensure_ascii=False) + "\n")
print(f"{out}: {len(cut['events'])} events; carol cards; TM75 from 3.6 s; {dropped} CHECK marks dropped, "
      f"{len(added) + 1} added or changed")
