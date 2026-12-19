"""config/release.json: the release's cut, from rough cut 10's (config/rough_cut_v10.json; production log 66; human
interventions 52).

- TM82 retires (the human: "Let's cut TM82"): the closing cards follow the end cards.
- The review's slates go (the legend, the appendix of shots made but not placed) and every mark with them (the human
  called the marks good).
- The credit is held for its reading time, as the other closing cards are (four words a second, and 2 s): rough cut
  10 gave it 12 s for 75 words.
- One second of black after the last card blows away, then the end (an event of its own: release candidate 1 had the
  last card leave in its final 0.8 s).
- "out_size" 1920x1080 and the file's name, for scripts/rough_cut.py release.

Usage: .venv/bin/python -I scripts/build_release.py [rc]   (from the repo root; rc: the candidate's number, default 1)
"""
import copy
import json
import sys
from pathlib import Path

RC = int(sys.argv[1]) if len(sys.argv) > 1 else 1
v10 = json.loads(Path("config/rough_cut_v10.json").read_text())
cut = copy.deepcopy(v10)
cut["_doc"] = __doc__.split("\n\n")[0].replace("\n", " ") + " Built by scripts/build_release.py."
cut["name"] = f"twelve-months_1080p_rc{RC}"
cut["out_size"] = [1920, 1080]

evs = cut["events"]
last = max(i for i, e in enumerate(evs) if e.get("slate", {}).get("style") == "closing")
i82 = next(i for i, e in enumerate(evs) if e["tm"] == "TM82")
keep = [e for i, e in enumerate(evs) if i <= last and i != i82]
t = evs[i82]["t"]  # the closing cards start where TM82 did
for e in keep:
    e.pop("marks", None)
    if e.get("slate", {}).get("style") == "closing":
        sl = e["slate"]
        words = sum(len(p.split()) for p in sl["paras"]) + len(sl.get("foot", "").split())
        hold = max(8.0, round(words / 4 + 2, 1))
        e["t"] = round(t, 3)
        t += hold
        print(f"{e['tm']:6s} {e['t']:8.3f} s, {words} words, held {hold:g} s")
keep.append({"t": round(t, 3), "tm": "End", "src": "slate", "what": "Black, after the last card blows away",
             "slate": {"style": "black", "lines": []}})  # its own event, or the last card holds to the end (rc 1)
cut["end"] = round(t + 1.0, 3)
cut["events"] = keep
assert all(a["t"] < b["t"] for a, b in zip(keep, keep[1:]))
out = Path("config/release.json")
out.write_text(json.dumps(cut, indent=1, ensure_ascii=False) + "\n")
m, s = divmod(cut["end"], 60)
print(f"{out}: {len(keep)} events, {cut['name']}, ends {cut['end']:.3f} s ({int(m)}:{s:05.2f})")
