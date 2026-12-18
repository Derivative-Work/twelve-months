"""config/rough_cut_v3.json: rough cut 2's cut (config/rough_cut_v2.json) on the human's audio cut, post-filtered
(human interventions 39; production log 53).

- The audio is audio/postfilter/twelve-months-cut-deslopped.wav from the first frame (song_at 0): no black before it,
  the title over the street pan (human interventions 39: "The audio needs to start immediately with the video").
- Every event moves to the cut's clock through timing/edit_map.json (take time -> cut time); each keeps its take
  time as "take", which the lip-synced verse clips read their frames by (scripts/rough_cut.py), so the mouths stay on
  the take's voices. Events inside the stretch the cut removed (the storm's last 8 s) are dropped.
- The edits: the hard cut after verse 7 (TM28/TM29), the storm's end and the 3 s of silence before the click (TM39,
  TM40, TM41), the hard cut on "a-fail-" (TM64, TM65), the hard cut after "pear tree" (TM73, TM74), "(planted twenty
  twenty-one)" (TM75), the throw after "uptime" (TM80).
- The intro (the take's 10.2 s, not lengthened): the street pan under the title, then TM05. TM03 (the shed) and TM04
  (the hall) move to the over-the-shoulder C1s of verses 1 and 3 (TM06, TM11); TM71's tilt to the nursery tag, which
  has no held chord in the take, goes under "(planted twenty twenty-one)" in place of TM75's black. TM83 is retired.
- The human's notes' new takes replace the old where config/picks.json has a pick ("alts" in
  config/rough_cut_v3_inputs.json); a fix without a pick leaves rough cut 2's shot.
- The AUDIO marks are closed: the cut makes the rests, holds and hard cuts it makes, and leaves the rest as the take
  has it, the human's call. New marks for what the cut changed.

Usage: .venv/bin/python -I scripts/build_rough_cut_v3.py [out.json]   (from the repo root)
"""
import copy
import json
import sys
from pathlib import Path

v2 = json.loads(Path("config/rough_cut_v2.json").read_text())
EDIT = json.loads(Path("timing/edit_map.json").read_text())
INPUTS = json.loads(Path("config/rough_cut_v3_inputs.json").read_text())
PICKS = json.loads(Path("config/picks.json").read_text())["clips"]
v3 = copy.deepcopy(v2)
V2_MARKS = {m for e in v2["events"] for m in e.get("marks", [])}
S, E = v3["sources"], v3["events"]

SEGS = [s for s in EDIT["segments"] if s["take"]]
# the cut removed the take from the storm's last shout (143.53 s) to the click before "Lessons." (151.58 s): the
# segment after it starts at 152.18 s, where the click's tail ends and the fit holds; the click is the take's own
CLICK_TAKE = 151.58


def to_cut(t):
    """A take time on the cut's clock: by the segment that plays it, else (between segments) by the one before."""
    for s in SEGS:
        if s["take"][0] - 1e-6 <= t < s["take"][1]:
            return round(t + s["shift"], 3)
    before = [s for s in SEGS if s["take"][1] <= t]
    if not before:
        return t
    s = before[-1]
    nxt = [x for x in SEGS if x["take"][0] > t]
    if nxt and s["shift"] != nxt[0]["shift"]:
        if abs(t - CLICK_TAKE) < 1.0 or t >= CLICK_TAKE:  # the click and the take after it ride the next segment
            return round(t + nxt[0]["shift"], 3)
        return None  # removed by the cut
    return round(t + s["shift"], 3)


def removed(t):
    return 143.53 <= t < CLICK_TAKE - 0.05


def at(t_take, src=None):
    hits = [e for e in E if abs(e.get("take", e["t"]) - t_take) < 1e-6 and (src is None or e["src"] == src)]
    assert len(hits) == 1, (t_take, src, hits)
    return hits[0]


SILENT = [s["stems_silent"] for s in EDIT["segments"] if s.get("stems_silent")]
HARD_7, STORM_END, CLICK = SILENT[0][0], SILENT[1][0], SILENT[1][1] + 0.08  # 116.25, 144.75, 148.08 (the onset)
FAIL_CUT, PEAR_CUT, PLANTED = SILENT[2][0], SILENT[3][0], SILENT[3][1]     # 227.0, 267.82, 271.0
END_AUDIO = EDIT["master_s"]

v3["_doc"] = __doc__.split("\n\nUsage")[0].replace("\n", " ")
v3["song"] = "audio/postfilter/twelve-months-cut-deslopped.wav"
v3["song_at"] = 0.0
v3["clock"] = "cut"

# 1. the slates before the music go: the legend moves to the appendix, the title onto the street pan
legend = next(e for e in E if e["tm"] == "Legend")
E.remove(legend)
title = next(e for e in E if e["tm"] == "TM01")
E.remove(title)

# 2. every event onto the cut's clock
kept = []
for e in E:
    t = e["t"]
    if t < 0 or t > 283.6:  # the end cards and the appendix: placed below
        kept.append(e)
        continue
    if removed(t):
        continue
    e["take"] = t
    e["t"] = to_cut(t)
    assert e["t"] is not None, e
    kept.append(e)
E[:] = kept

# 3. marks: the AUDIO ones are closed (human interventions 39)
for e in E:
    e["marks"] = [m for m in e.get("marks", []) if not m.startswith("A: ")]
    if not e["marks"]:
        e.pop("marks")


def mark(e, m):
    e.setdefault("marks", []).append(m)


# 4. the intro: the title over the street pan; the shed and the hall to verses 1 and 3
pan = at(0.0, "street_pan")
pan["title"] = title["slate"]["lines"]
mark(pan, "C: The title over the street pan from the first frame (human interventions 39: the audio starts on the "
          "first frame), its design in code at M5")
shed, hall = at(2.4, "shed"), at(3.4, "hall")
E.remove(shed)
E.remove(hall)
mark(shed, "R: Moved from the intro (the take's 10.2 s, not lengthened: human interventions 39) to verse 1's "
           "over-the-shoulder C1, on 'my true love gave to me', after the month's card")
mark(hall, "R: Moved from the intro to verse 3's over-the-shoulder C1, on 'my true love gave to me'")
for ev, c1, d in ((shed, "c1_v01", INPUTS["cutaway_s"]), (hall, "c1_v03", INPUTS["cutaway_s"])):
    host = next(e for e in E if e["src"] == c1)
    nxt = E[E.index(host) + 1]
    ev["t"] = round(nxt["t"] - d, 3)
    ev.pop("take", None)
    E.insert(E.index(nxt), ev)

# 4b. verse 6's shared opening: the pilot sings the twin's part (her take's voice did not match her)
v06 = next(e for e in E if e["src"] == "verse:v06_open" and e["tm"] == "TM20")
v06["marks"] = [m.replace("the lead, then the twin, then ChatGPT sing the opening",
                          "the lead, then the pilot, then ChatGPT sing the opening; the pilot's part was the twin's "
                          "until human interventions 39 ('don't give the line to Gemini, the voice doesn't match the "
                          "singer. maybe Copilot?')") for m in v06.get("marks", [])]

# 5. the edits
g6 = at(113.9)
t29 = next(e for e in E if e["tm"] == "TM29")
t29["t"] = HARD_7
t29.pop("take", None)
mark(t29, f"R: The human's hard cut after 'doesn't co-', a reverb throw into {SILENT[0][1] - SILENT[0][0]:.2f} s of "
          "silence (the brief's about 1 s): the card fits it")
del g6

storm = [e for e in E if e["tm"] in ("TM37", "TM38", "TM39")]
last = storm[-1]
crack = {"t": last["t"], "take": last["take"], "tm": "TM39", "src": "g1d_crack", "in": INPUTS["crack_in"],
         "what": "G1d: a branch cracks, on the hard cut",
         "marks": ["R: The human shortened the storm: it stops on 'agents' at the take's 143.5 s, before the eighth "
                   "rounds' last 'Developers!' and the sixteenths, so TM39's quick cuts are gone; the branch "
                   "breaks on the hard cut"]}
E[E.index(last)] = crack
t40 = next(e for e in E if e["tm"] == "TM40")
t40["t"] = STORM_END
t40.pop("take", None)
mark(t40, f"R: {CLICK - STORM_END:.2f} s of silence (the brief's exactly 3), the storm's throw dying away, then the "
          "click (the take's own hit), the reader's shot on it")
t41 = next(e for e in E if e["tm"] == "TM41")
t41["t"] = round(CLICK, 3)

t65 = next(e for e in E if e["tm"] == "TM65")
t65["t"] = FAIL_CUT
t65["take"] = INPUTS["freeze_take"]
nxt65 = E[E.index(t65) + 1]
mark(t65, f"R: The hard cut on 'a-fail-' leaves {nxt65['t'] - FAIL_CUT:.2f} s before verse 12 (the brief's 3 s): "
          "about 1 s of silence, then the choir's pickup, a cappella; the ghost text and the four updates squeezed in")

t74 = next(e for e in E if e["tm"] == "TM74")
t74["t"] = PEAR_CUT
t74.pop("take", None)
mark(t74, f"R: The hard cut after 'pear tree' (the brief: mid-word on 'pear-'), then {PLANTED - PEAR_CUT:.2f} s of "
          "the throw and silence")
t75 = next(e for e in E if e["tm"] == "TM75")
tilt = next(e for e in E if e["src"] == "tilt")
tag = next(e for e in E if e["src"] == "tag")
E.remove(tilt)
E.remove(tag)
t75.pop("take", None)
t75.update({"t": PLANTED, "src": "tilt", "in": INPUTS["tilt_in"],
            "what": "(planted twenty twenty-one): the tilt down to the nursery tag (TM71)"})
t75.pop("slate", None)
t75["marks"] = ["R: TM71's tilt to the nursery tag (no held chord for it in the take) under the whispered '(planted "
                "twenty twenty-one)', in place of TM75's black",
                "C: Planted June 2021 · technical preview on the tag, in code"]

t79 = next(e for e in E if e["tm"] == "TM79")
mark(t79, "R: Suno's voice sings 'until we get some uptime' (human interventions 39): from behind, so it never comes "
          "out of a caroler's mouth")

# 6. after the music: the end cards from the end of the throw; TM83 retired; the appendix after the cards
tail = [e for e in E if e["t"] > 283.6 or e["tm"] in ("Appendix",) or e["src"] == "door_handle" or
        e["src"].startswith("door_handle")]
for e in tail:
    E.remove(e)
cards = [e for e in tail if e["tm"] in ("TM81", "TM82", "TM84", "TM85")]
appendix = [e for e in tail if e not in cards and e["tm"] != "TM83"]
t = round(END_AUDIO, 3)
for e in cards:
    d = {"TM81": 2.5, "TM82": 8.0, "TM84": 5.0, "TM85": 6.0}[e["tm"]]
    e["t"] = t
    e.pop("take", None)
    t = round(t + d, 3)
legend["t"] = t
legend["slate"]["lines"][0] = "Rough cut 3  ·  18 December 2026"
legend["slate"]["lines"][1] = ("Every shot made so far, on the human's audio cut, post-filtered (283.9 s); the "
                               "legend is here at the end so the music starts on the first frame")
t = round(t + 6.0, 3)
for e in appendix:
    e["t"] = t
    t = round(t + 2.0, 3)
E.extend(cards + [legend] + appendix)
v3["end"] = t

# 7. the human's notes: new takes where picked (rough cut 2's shot otherwise)
used = []
for src, alt in INPUTS["alts"].items():
    if alt["pick"] not in PICKS:
        continue
    s = S[src]
    for k in ("loop", "clean", "_clean"):
        s.pop(k, None)
    s["pick"] = alt["pick"]
    s["in"] = alt.get("in", 0)
    if "speed" in alt:
        s["speed"] = alt["speed"]
    used.append(src)
    for e in E:
        if e["src"] == src:
            e.pop("in", None)
            if alt.get("no_push"):  # the take's own camera moves now
                e.pop("push", None)
            # rough cut 2's review marks were about the old take (TM19's lantern set on top of the branch)
            e["marks"] = [m for m in e.get("marks", []) if not (m.startswith("R: ") and m in V2_MARKS)]
            mark(e, f"R: {alt['why']} (human interventions 39)")
for src, extra in INPUTS["sources"].items():
    S[src].update(extra)
if "g3" in INPUTS["sources"]:
    mark(next(e for e in E if e["src"] == "g3"), "R: Starts once the envelope moves: the take holds still for "
         f"{INPUTS['sources']['g3']['in']:.2f} s (human interventions 39: 'TM12 is frozen at the beginning')")

# 8. the snow layer's steps onto the cut's clock
v3["snow_layer"]["steps"] = [[s[0] if s[0] < 0 else to_cut(s[0]) or s[0], s[1]] for s in v3["snow_layer"]["steps"]]

E.sort(key=lambda e: e["t"])
ts = [e["t"] for e in E]
assert ts == sorted(ts) and len(set(ts)) == len(ts), [x for x in ts if ts.count(x) > 1]
assert E[0]["t"] == 0.0
out = Path(sys.argv[1] if len(sys.argv) > 1 else "config/rough_cut_v3.json")
out.write_text(json.dumps(v3, indent=1, ensure_ascii=False) + "\n")
print(f"{len(E)} events, end {v3['end']}; new takes used: {', '.join(used) or 'none'}; "
      f"waiting for a pick: {', '.join(k for k in INPUTS['alts'] if k not in used) or 'none'}")
