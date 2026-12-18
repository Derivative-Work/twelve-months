"""config/rough_cut_v6.json: rough cut 5's cut (config/rough_cut_v5.json) with the interlude's card and the end cards
for a release before January (production log 56; human interventions 43; decisions 26).

- The same events, times and sources; the fact cards from config/fact_cards.json, now with FL, the interlude's
  lessons in GitHub's words (the Aug 17 post; every monthly report since May).
- The end cards (TM81) for a release before January, the brief's branch C ("no word by release"), as GitHub's posts
  stood on 2026-12-18: the target as GitHub gave it (Aug 12), the November report's latest word on the last database
  (Dec 9) in place of "November availability report: due in December", and "Check back: January 2027".
- A CHECK mark on the interlude's card; the end cards' CODE mark names the branch.
- The legend names the cut.

Usage: .venv/bin/python -I scripts/build_rough_cut_v6.py [out.json]   (from the repo root)
"""
import copy
import json
import sys
from pathlib import Path

v5 = json.loads(Path("config/rough_cut_v5.json").read_text())
cut = copy.deepcopy(v5)
cut["_doc"] = __doc__.split("\n\n")[0].replace("\n", " ") + " Built by scripts/build_rough_cut_v6.py."

END = [  # the brief's three cards, the second brought up to date (decisions 26)
    (["Datacenter exit target: end of 2026"], ["Datacenter exit target: end of 2026 (GitHub, Aug 12)"]),
    (["November availability report: due in December"],
     ["Last database, for Git storage:", "expected to move in January (GitHub, Dec 9)"]),
    (["Check back: January 2027"], ["Check back: January 2027"]),
]
END_MARK = ("C: The end cards; the ending branch (brief: A, B or C) is set at release",
            "C: The end cards, in code (rough here): branch C for a release before January, the second card from "
            "GitHub's November report of Dec 9 (decisions 26)")
FL_MARK = ("TM41", "reader_read",
           "R: Fact card FL: the interlude's lessons in GitHub's words, from the Aug 17 post and every monthly report "
           "since May (human interventions 43)")

ends, marked, end_mark = 0, False, False
for ev in cut["events"]:
    if ev["tm"] == "TM81":
        old, new = END[ends]
        assert ev["slate"]["lines"] == old, ev["slate"]["lines"]
        ev["slate"]["lines"] = new
        ends += 1
        if END_MARK[0] in ev.get("marks", []):
            ev["marks"] = [END_MARK[1] if m == END_MARK[0] else m for m in ev["marks"]]
            end_mark = True
    if (ev["tm"], ev["src"]) == FL_MARK[:2] and not marked:
        ev["marks"] = ev.get("marks", []) + [FL_MARK[2]]
        marked = True
    if ev["tm"] == "Legend":
        assert ev["slate"]["lines"][0].startswith("Rough cut 3")
        ev["slate"]["lines"][0] = "Rough cut 6  ·  18 December 2026"
assert ends == 3 and marked and end_mark

out = Path(sys.argv[1] if len(sys.argv) > 1 else "config/rough_cut_v6.json")
out.write_text(json.dumps(cut, indent=1, ensure_ascii=False) + "\n")
print(f"{out}: {len(cut['events'])} events; the end cards set for branch C; FL marked")
