"""config/rough_cut_v9.json: rough cut 8's cut (config/rough_cut_v8.json) with the wind overlapping the song
(production log 59; human interventions 46; decisions 29).

- The wind's bed is made again (scripts/wind.py, config/wind.json): each passage starts under the outgoing music,
  runs on under the returning song and ducks under the master; the path is the same.
- The three wind marks say so (TM40's no longer has the wind gone before the click); the legend names the cut.

Usage: .venv/bin/python -I scripts/build_rough_cut_v9.py [out.json]   (from the repo root)
"""
import copy
import json
import sys
from pathlib import Path

v8 = json.loads(Path("config/rough_cut_v8.json").read_text())
cut = copy.deepcopy(v8)
cut["_doc"] = __doc__.split("\n\n")[0].replace("\n", " ") + " Built by scripts/build_rough_cut_v9.py."

NEW = {
    "TM40": "R: Wind in the black (scripts/wind.py; human interventions 45 and 46): it rises under the storm's last "
            "second, is revealed at the hard cut, gusts left to right, lulls for the flashlight click and runs on "
            "under 'Lessons.' and 'Retry limits. Retry budgets.', ducking under them (decisions 28 and 29) "
            "(production log 59)",
    "TM74": "R: Wind from under 'pear-': a small gust, then the one that takes the card; it runs on under the whisper "
            "and the music's return, ducking, gone as the coda starts (production log 59)",
    "TM81": "R: Wind under the end cards (the brief: in silence; decisions 28), there already under the held "
            "'uptime': a breeze, and a gust for each card as it blows away, done as the last one leaves (production "
            "log 59)",
}
changed = set()
for ev in cut["events"]:
    marks = ev.get("marks", [])
    for k, m in enumerate(marks):
        if m.endswith("(production log 58)") and ev["tm"] in NEW:
            marks[k] = NEW[ev["tm"]]
            changed.add(ev["tm"])
    if ev["tm"] == "Legend":
        lines = ev["slate"]["lines"]
        assert lines[0].startswith("Rough cut 8")
        lines[0] = "Rough cut 9  ·  18 December 2026"
assert changed == set(NEW), f"not changed: {set(NEW) - changed}"

out = Path(sys.argv[1] if len(sys.argv) > 1 else "config/rough_cut_v9.json")
out.write_text(json.dumps(cut, indent=1, ensure_ascii=False) + "\n")
print(f"{out}: {len(cut['events'])} events; the wind's {len(changed)} marks rewritten")
