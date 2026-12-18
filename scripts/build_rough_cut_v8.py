"""config/rough_cut_v8.json: rough cut 7's cut (config/rough_cut_v7.json) with the wind made in code under the master
(production log 58; human interventions 45; decisions 28).

- "wind" names the wind's bed on the cut's clock (audio/fx/wind/wind_bed.wav, by scripts/wind.py from
  config/wind.json): scripts/rough_cut.py mixes it under the master and pads the master to the cut's end.
- CHECK marks where it blows: TM40's black (the storm's hard cut, dying before the click), TM74's card, the end cards.
- TM81's first event no longer says "in silence"; the legend names the cut.

Usage: .venv/bin/python -I scripts/build_rough_cut_v8.py [out.json]   (from the repo root)
"""
import copy
import json
import sys
from pathlib import Path

v7 = json.loads(Path("config/rough_cut_v7.json").read_text())
cut = copy.deepcopy(v7)
cut["_doc"] = __doc__.split("\n\n")[0].replace("\n", " ") + " Built by scripts/build_rough_cut_v8.py."
cut["wind"] = "audio/fx/wind/wind_bed.wav"

ADDED = {
    "TM40": "R: Wind in the black (scripts/wind.py; human interventions 45): it rises under the reverb throw, gusts "
            "left to right and is gone before the flashlight click, which the brief keeps as the only sound effect "
            "(decisions 28) (production log 58)",
    "TM74": "R: Wind under the card: a small gust, then the one that takes the card, thinning under the whisper "
            "(production log 58)",
    "TM81": "R: Wind under the end cards (the brief: in silence; decisions 28): a breeze, and a gust for each card as "
            "it blows away, done as the last one leaves (production log 58)",
}
added = set()
for ev in cut["events"]:
    if ev["tm"] in ADDED and ev["tm"] not in added:
        ev.setdefault("marks", []).append(ADDED[ev["tm"]])
        added.add(ev["tm"])
        if ev["tm"] == "TM81":
            assert ev["what"] == "End cards, in silence"
            ev["what"] = "End cards, in the wind"
    if ev["tm"] == "Legend":
        lines = ev["slate"]["lines"]
        assert lines[0].startswith("Rough cut 7")
        lines[0] = "Rough cut 8  ·  18 December 2026"
assert added == set(ADDED), f"no such event: {set(ADDED) - added}"

out = Path(sys.argv[1] if len(sys.argv) > 1 else "config/rough_cut_v8.json")
out.write_text(json.dumps(cut, indent=1, ensure_ascii=False) + "\n")
print(f"{out}: {len(cut['events'])} events; the wind under the master; {len(added)} CHECK marks added")
