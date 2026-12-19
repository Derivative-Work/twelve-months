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
- Production log 67 (human interventions 53): the title "The Twelve Months of (GitHub) Outage" on the title card; the
  closing cards made again from config/closing_cards.json (the credit's new head and its line to the repo); the third
  end card dated for the release ("Target status: no newer update found (Dec 19, 2026)"), the human checking GitHub's
  blog and status page before it goes up.
- Production log 67 (human interventions 54): the credit's bold "No cloud video models were used." (in
  config/closing_cards.json), and TM84a after it, what it took: Ration Your RAM's power card in cubic feet of natural
  gas, its numbers from every logged run (scripts/power_card.py). It holds for its headline and note at four words a
  second, its table at Ration's pace for a list that is scanned (260 words a minute for its 160 of prose: 6.5 a
  second), and 2 s.
- Production log 69 (human interventions 55): from release candidate 5, the release at 1440p: "picture_size" and
  "out_size" 2560x1440, the picture made from the sources upscaled x2 with SeedVR2 ("upscaled":
  scripts/upscale_sources.py); the credit names SeedVR2, and the power card counts the upscale in a row of its own.
  (Candidates 1 to 4 were 1080p, from the sources at 720p.)
- Production log 77 (human interventions 56): after the last closing card, TM85d, the series card ("Derivative Work"
  and its two addresses, config/closing_cards.json "series"), held 5 s as the series' other videos hold theirs, then
  the second of black.
- Production log 79 (human interventions 58: "Let's also shorten the holds - maybe half or a third what they are now"):
  from release candidate 7 the closing cards and the power card hold half their reading time (HOLD; at least 4 s);
  the end cards (TM81) and the series card keep theirs. The release names its bells (scripts/bells.py), mixed under
  the master with the wind.

Usage: .venv/bin/python -I scripts/build_release.py [rc]   (from the repo root; rc: the candidate's number, default 1)
"""
import copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import power_card  # noqa: E402

RC = int(sys.argv[1]) if len(sys.argv) > 1 else 1
HOLD = 0.5 if RC >= 7 else 1.0  # the closing cards' holds, a share of their reading time (production log 79)
TITLE = ["The Twelve Months", "of (GitHub) Outage"]
CHECKED = "Dec 19, 2026"  # the release day: the human checks GitHub's blog and status page that day
CLOSING = json.loads(Path("config/closing_cards.json").read_text())
CLOSE = {c["tm"]: c for c in CLOSING["cards"]}
POWER = power_card.card(CLOSING["power"])
v10 = json.loads(Path("config/rough_cut_v10.json").read_text())
cut = copy.deepcopy(v10)
cut["_doc"] = __doc__.split("\n\n")[0].replace("\n", " ") + " Built by scripts/build_release.py."
if RC >= 5:  # the 1440p release, from the upscaled sources (production log 69)
    cut["name"] = f"twelve-months_1440p_rc{RC}"
    cut["out_size"] = cut["picture_size"] = [2560, 1440]
    cut["upscaled"] = json.loads(Path("config/upscale.json").read_text())["dir"]
else:
    cut["name"] = f"twelve-months_1080p_rc{RC}"
    cut["out_size"] = [1920, 1080]

evs = cut["events"]
last = max(i for i, e in enumerate(evs) if e.get("slate", {}).get("style") == "closing")
i82 = next(i for i, e in enumerate(evs) if e["tm"] == "TM82")
keep = [e for i, e in enumerate(evs) if i <= last and i != i82]
t = evs[i82]["t"]  # the closing cards start where TM82 did
assert CLOSE["TM84"]["head"] == " ".join(TITLE)
i84 = next(i for i, e in enumerate(keep) if e["tm"] == "TM84")
keep.insert(i84 + 1, {"t": keep[i84]["t"], "tm": CLOSING["power"]["tm"], "src": "slate",
                      "what": "What it took: the power card (production logs 67, 69)",
                      "slate": {"style": "power", "lines": [POWER["head"]],
                                **{k: POWER[k] for k in ("head", "columns", "table", "headline", "note")}}})
for e in keep:
    e.pop("marks", None)
    if "title" in e:
        e["title"] = TITLE
    if e["tm"] == "TM81" and e["slate"]["lines"][0].startswith("Target status"):
        e["slate"]["lines"] = ["Target status: no newer update found", f"({CHECKED})"]
    if e.get("slate", {}).get("style") == "closing":
        c = CLOSE[e["tm"]]
        e["slate"].update(lines=[c["head"]], head=c["head"], paras=[ln["text"] for ln in c["lines"]])
        if c.get("foot"):
            e["slate"]["foot"] = c["foot"]
        sl = e["slate"]
        words = sum(len(p.split()) for p in sl["paras"]) + len(sl.get("foot", "").split())
        hold = max(8.0 * HOLD, round((words / 4 + 2) * HOLD, 1))
        e["t"] = round(t, 3)
        t += hold
        print(f"{e['tm']:6s} {e['t']:8.3f} s, {words} words, held {hold:g} s")
    elif e.get("slate", {}).get("style") == "power":
        sl = e["slate"]
        prose = len(sl["headline"].split()) + len(sl["note"].split())
        table = sum(len(cell.split()) for row in [sl["columns"]] + sl["table"] for cell in row)
        hold = max(8.0 * HOLD, round((prose / 4 + table / 6.5 + 2) * HOLD, 1))
        e["t"] = round(t, 3)
        t += hold
        print(f"{e['tm']:6s} {e['t']:8.3f} s, {prose} words and a table of {table}, held {hold:g} s; "
              f"{POWER['headline']}")
SERIES = CLOSING["series"]  # the series card, last (production log 77)
keep.append({"t": round(t, 3), "tm": SERIES["tm"], "src": "slate",
             "what": "The series card: Derivative Work and its addresses (production log 77)",
             "slate": {"style": "series", "lines": [SERIES["title"]], "title": SERIES["title"],
                       "socials": SERIES["socials"]}})
print(f"{SERIES['tm']:6s} {t:8.3f} s, the series card, held {SERIES['hold_s']:g} s")
t += SERIES["hold_s"]
keep.append({"t": round(t, 3), "tm": "End", "src": "slate", "what": "Black, after the last card blows away",
             "slate": {"style": "black", "lines": []}})  # its own event, or the last card holds to the end (rc 1)
cut["end"] = round(t + 1.0, 3)
if RC >= 7:  # the bells under the end cards, mixed with the wind (scripts/bells.py; production log 79)
    cut["bells"] = "audio/fx/bells/bells_bed.wav"
cut["events"] = keep
assert all(a["t"] < b["t"] for a, b in zip(keep, keep[1:]))
out = Path("config/release.json")
out.write_text(json.dumps(cut, indent=1, ensure_ascii=False) + "\n")
m, s = divmod(cut["end"], 60)
print(f"{out}: {len(keep)} events, {cut['name']}, ends {cut['end']:.3f} s ({int(m)}:{s:05.2f})")
