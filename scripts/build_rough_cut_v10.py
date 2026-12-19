"""config/rough_cut_v10.json: rough cut 9's cut (config/rough_cut_v9.json) on the human's second audio cut, with the
cards the M6 audits asked for and the closing cards made in code (production log 65; human interventions 51; the
triage, log/audits/2026-12-18_m6_triage.md; decisions 32).

- Retimed on the second cut (timing/edit_map.json against archive/timing/edit_map_cut_1.json, production log 64):
  nothing moves to the cut on "a-fail-" (TM65 still freezes at 227.0 s); verse 12 to TM74 by the change in verse 12's
  shift (+0.88 s: TM65's freeze 2.80 s, was 1.92 s), TM75 to TM80 by the coda's (+1.34 s), and the end cards from
  the new master's end. Every event that reads the take keeps its take time; its cut time is checked against the map.
  The snow's steps move with their verses.
- The cards (triage rows 1, 10): TM29 and TM74 say what they count and whose method it is; December's card says
  "target"; the end cards are GitHub's "line of sight" (Aug 12), the last database (Dec 9) and ChatGPT's "Target
  status: no newer update found (Dec 18, 2026)" (human interventions 51 A), held 4, 3.5 and 3 s.
- TM75 (row 17): a pool of light on the nursery tag and a push-in to 1.8x on it (its lettering larger:
  config/lettering.json).
- The closing cards (config/closing_cards.json): TM84 the credit, TM85 and TM85a the disclosure, TM85b and TM85c the
  fairness card (human interventions 51 C), each held by its words (four a second, and 2 s), the credit 12 s.
- The marks say what changed; the legend names the cut.

Usage: .venv/bin/python -I scripts/build_rough_cut_v10.py [out.json]   (from the repo root)
"""
import copy
import json
import sys
from pathlib import Path

v9 = json.loads(Path("config/rough_cut_v9.json").read_text())
old_map = json.loads(Path("archive/timing/edit_map_cut_1.json").read_text())
new_map = json.loads(Path("timing/edit_map.json").read_text())
closing = json.loads(Path("config/closing_cards.json").read_text())
facts = {c["id"]: c for c in json.loads(Path("config/fact_cards.json").read_text())["cards"]}
cut = copy.deepcopy(v9)
cut["_doc"] = __doc__.split("\n\n")[0].replace("\n", " ") + " Built by scripts/build_rough_cut_v10.py."


def shift(m, take):
    seg = next(s for s in m["segments"] if s["take"] and s["take"][0] <= take <= s["take"][1])
    return seg["shift"]


D_V12 = shift(new_map, 232.5) - shift(old_map, 232.5)  # verse 12, "pear-" and TM74
D_CODA = shift(new_map, 276.0) - shift(old_map, 276.0)  # the aside, the coda, the tail
END = round(new_map["master_s"], 3)  # the end cards start where the master ends, as before (283.912 s)


def delta(t):
    if t < 227.5:
        return 0.0
    if t < 268.5:
        return D_V12
    return D_CODA


evs = cut["events"]
i81 = next(i for i, e in enumerate(evs) if e["tm"] == "TM81")
for e in evs[:i81]:
    e["t"] = round(e["t"] + delta(e["t"]), 3)
    if "take" in e and e["t"] >= 227.5 and e["tm"] != "TM65":
        want = e["take"] + shift(new_map, e["take"])
        assert abs(e["t"] - want) < 0.003, (e["tm"], e["t"], want)
cut["snow_layer"]["steps"] = [[round(t + (delta(t) if t > 0 else 0), 3), d] for t, d in cut["snow_layer"]["steps"]]


def ev(tm, what, t):
    return next(e for e in evs if e["tm"] == tm and e["what"].startswith(what) and abs(e["t"] - t) < 0.01)


def mark(e, text):
    e.setdefault("marks", []).append(text)


def remark(e, start, text):
    ms = e["marks"]
    k = next(k for k, m in enumerate(ms) if m.startswith(start))
    ms[k] = text


SRC = "GitHub’s published uptime method (Apr 17)"
tm29 = next(e for e in evs if e["tm"] == "TM29")
tm29["slate"] = {"style": "card", "lines": ["Partial outage: counts 30% toward downtime"], "source": SRC}
mark(tm29, "R: The card says what it counts and whose method it is (the audits: all three; triage row 1; production "
           "log 65)")
tm74 = next(e for e in evs if e["tm"] == "TM74")
tm74["slate"] = {"style": "card", "lines": ["Degraded performance: counts 0% toward downtime"], "source": SRC}
remark(tm74, "R: The hard cut after 'pear tree'", "R: The hard cut after 'pear tree' (the brief: mid-word on "
       "'pear-'), then 3.63 s of the throw and silence (the human's second cut: 3.18 s before)")
mark(tm74, "R: The card says what it counts and whose method it is (triage row 1; production log 65)")
tm65 = next(e for e in evs if e["tm"] == "TM65")
remark(tm65, "R: The hard cut on 'a-fail-'", "R: The hard cut on 'a-fail-' now leaves 2.80 s before verse 12 (the "
       "human's second cut, human interventions 51 E; Gemini's finding): 1.88 s of silence, then the choir's pickup; "
       "the ghost text and the four updates spread over it")
tm66 = next(e for e in evs if e["tm"] == "TM66")
tm66["card"] = ["DECEMBER", "target: end of 2026"]
mark(tm66, "R: 'target', not 'deadline': GitHub's word is 'line of sight' (triage row 10; production log 65)")
tm75 = next(e for e in evs if e["tm"] == "TM75")
tm75["lift"] = [1.35, 592, 424, 230]
tm75["push"] = [1.0, 1.8, 592, 424]
mark(tm75, "R: The tag's 'technical preview' in bold at nearly the head's size, a pool of light on the tag and a "
           "push-in to 1.8x on it (Gemini; triage row 17; production log 65)")
for fid, row in (("F06", "3: one of June's six is Claude Opus 4.8's"), ("F08", "7: the CTO's figure"),
                 ("F08b", "2: GitHub's causes, and that neither report blames AI agents"), ("FL", "11: the head"),
                 ("F09", "8: the cleanup job"), ("F11", "9: no newer count")):
    tm = facts[fid]["tm"]
    mark(next(e for e in evs if e["tm"] == tm), f"R: {fid} after the audits (triage row {row}; production log 65)")

# the end cards, then the closing cards
tail = evs[i81:]
ends = [e for e in tail if e["tm"] == "TM81"]
END_LINES = [
    (["GitHub, Aug 12: “a line of sight” to moving", "github.com’s traffic out of its own datacenters",
      "by the end of 2026"], 4.0),
    (["GitHub, Dec 9: the last database, for Git storage,", "is expected to move in January"], 3.5),
    (["Target status: no newer update found", "(Dec 18, 2026)"], 3.0),
]
t = END
for e, (lines, hold) in zip(ends, END_LINES):
    e["t"] = round(t, 3)
    e["slate"]["lines"] = lines
    t += hold
mark(ends[0], "R: The end cards after the audits: GitHub's 'line of sight' (Aug 12), the last database in January "
              "(Dec 9) and ChatGPT's 'Target status: no newer update found (Dec 18, 2026)' (human interventions 51 A), "
              "dated again on release day; held 4, 3.5 and 3 s (Gemini: card 2 was blown off too soon)")
tm82 = next(e for e in tail if e["tm"] == "TM82")
tm82["t"] = round(t, 3)
t += 8.0
old84 = next(e for e in tail if e["tm"] == "TM84")
old85 = next(e for e in tail if e["tm"] == "TM85")
rest = tail[tail.index(old85) + 1:]  # the legend, the appendix
rest_t0 = old85["t"] + 6.0  # TM85's gap slate was 6 s
made = []
for c in closing["cards"]:
    words = sum(len(ln["text"].split()) for ln in c["lines"]) + len(c.get("foot", "").split())
    hold = 12.0 if c["role"] == "credit" else max(8.0, round(words / 4 + 2, 1))
    e = {"t": round(t, 3), "tm": c["tm"], "src": "slate",
         "what": {"credit": "The credit line", "disclosure": "The disclosure card",
                  "fairness": "The fairness card"}[c["role"]] + ("" if c["tm"] in ("TM84", "TM85", "TM85b")
                                                                 else ", continued"),
         "slate": {"style": "closing", "lines": [c["head"]], "head": c["head"],
                   "paras": [ln["text"] for ln in c["lines"]], **({"foot": c["foot"]} if c.get("foot") else {})},
         "marks": [f"R: {c['role'].capitalize()}, in code from config/closing_cards.json after the audits "
                   f"({words} words, held {hold:g} s; production log 65)"]}
    made.append(e)
    t += hold
made[0]["marks"].append("R: 'the creator' as in Chapter One; the closing cards blow away in silence (the wind ends "
                        "with the end cards): wind under them, or none?")
made[3]["marks"].append("R: The fairness card on screen (human interventions 51 C); the review line its foot")
for e in rest:
    e["t"] = round(e["t"] - rest_t0 + t, 3)
cut["end"] = round(cut["end"] - rest_t0 + t, 3)
cut["events"] = evs[:i81] + ends + [tm82] + made + rest
for e in cut["events"]:
    if e["tm"] == "Legend":
        lines = e["slate"]["lines"]
        assert lines[0].startswith("Rough cut 9")
        lines[0] = "Rough cut 10  ·  18 December 2026"
        e["slate"]["lines"] = [ln.replace("(283.9 s)", f"({new_map['master_s']:.1f} s)") for ln in lines]
cut["wind"] = "audio/fx/wind/wind_bed.wav"

out = Path(sys.argv[1] if len(sys.argv) > 1 else "config/rough_cut_v10.json")
out.write_text(json.dumps(cut, indent=1, ensure_ascii=False) + "\n")
print(f"{out}: {len(cut['events'])} events, end {cut['end']:.3f} s; verse 12 {D_V12:+.4f} s, coda {D_CODA:+.4f} s; "
      f"end cards from {END:.3f} s; closing cards " + ", ".join(f"{e['tm']} {e['t']:.2f}" for e in made)
      + f"; legend at {rest[0]['t']:.2f} s")
