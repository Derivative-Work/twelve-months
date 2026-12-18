"""config/rough_cut_v5.json: rough cut 4's cut (config/rough_cut_v4.json) with the fact cards (production log 55;
human interventions 42: "fact cards for each incident (the first time they come up)"; decisions 25).

- The same events, times and sources.
- "fact_cards" names config/fact_cards.json: scripts/rough_cut.py draws each card from its anchor event, for its
  reading time.
- Verse 11's month card (TM62) goes: its fact card (F11a) is the verse's card now, with November's official count
  (the November report, Dec 9: five incidents) and both Nov 25 incidents.
- The CHECK marks production log 54 added (the masks mended, the words on the surfaces) go: the human accepted rough
  cut 4 (human interventions 42). They stay listed in review/m5/rough_cut_v4_marks.md.
- A CHECK mark where a card's placement or wording is a choice: F07 coming in early, F08b (a second card for Aug 17,
  at the storm), F11a (November's card), F12 (GitHub's own words for the deadline, dated).

Usage: .venv/bin/python -I scripts/build_rough_cut_v5.py [out.json]   (from the repo root)
"""
import copy
import json
import sys
from pathlib import Path

v4 = json.loads(Path("config/rough_cut_v4.json").read_text())
cut = copy.deepcopy(v4)
cut["_doc"] = __doc__.split("\n\n")[0].replace("\n", " ") + " Built by scripts/build_rough_cut_v5.py."
cut["fact_cards"] = "config/fact_cards.json"

ADDED = {
    ("TM27", "g7"): "R: Fact card F07 comes in 2.3 s before the gift, on 'gave to me': the gift leaves 4.6 s before the black "
                    "slate (production log 55)",
    ("TM38", "door_burst_env"): "R: Fact card F08b, a second card for Aug 17, at the storm: the brief's retry-storm card "
                                "(production log 55)",
    ("TM62", "verse:v11_open"): "R: Verse 11's card is the Nov 25 fact card, with November's official count (5, the "
                                "report of Dec 9); TM65's freeze is too short to read a card in (production log 55)",
    ("TM67", "g12_van"): "R: Fact card F12 quotes GitHub's July report (Aug 12) on the deadline; the November report "
                         "expects the last database to move in January: the end cards' branch is the human's (production log 55)",
}

dropped, added = 0, set()
for ev in cut["events"]:
    marks = [m for m in ev.get("marks", []) if not (m.startswith("R: ") and m.endswith("production log 54)"))]
    dropped += len(ev.get("marks", [])) - len(marks)
    key = (ev.get("tm"), ev["src"])
    if key in ADDED and key not in added:
        marks.append(ADDED[key])
        added.add(key)
    if key == ("TM62", "verse:v11_open") and "card" in ev:
        del ev["card"]
    if marks:
        ev["marks"] = marks
    else:
        ev.pop("marks", None)
assert added == set(ADDED), f"no such event: {set(ADDED) - added}"
assert dropped == 16, f"production log 54's CHECK marks: {dropped}, not 16"
assert not any(e["tm"] == "TM62" and "card" in e for e in cut["events"])

out = Path(sys.argv[1] if len(sys.argv) > 1 else "config/rough_cut_v5.json")
out.write_text(json.dumps(cut, indent=1, ensure_ascii=False) + "\n")
print(f"{out}: {len(cut['events'])} events; {dropped} CHECK marks of production log 54 dropped; {len(added)} added")
