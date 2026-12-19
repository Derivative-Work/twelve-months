"""M6: the subtitles, the lines as sung in the cut (production log 80; human interventions 61), after Chapter One's
scripts/srt.py.

The words are the lyric as the take and the cut sing it (docs/audit_prompt.md section B and its list of differences:
four "Developers!" in verse 5, eight in verse 6, the storm as the lead sings it and as the cut keeps it, six in verse
9, seven in verses 10 and 12, the cuts on "doesn't co-", "a-fail-" and "pear-", the coda as one line). The times are
WhisperX's words on the take's stems (timing/whisper_lead.json, then whisper_song.json, then whisper_backing.json,
for the words the one before missed), moved onto the cut's clock by timing/edit_map.json (a word the cut leaves out
is dropped), and matched to the lines section by section (difflib on the words, spelled alike: "cash" is "cache",
"500" is "five hundreds"). A line starts on its first heard word and ends on its last; a cue runs to the next line's
start where that follows within 1.5 s (Chapter One's passage gap, 36 frames at 24 fps), else to its end plus 0.25 s,
and never shorter than 0.7 s unless the next line cuts it; a line cut by the edit ends at the cut. The video's clock
is the cut's (config/release.json "clock").

Out: subtitles/twelve-months.en.srt (for the upload) and timing/lines.json (the same cues, for the Shorts).
Usage: .venv/bin/python -I scripts/srt.py
"""
import difflib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEG = json.load(open(ROOT / "timing/edit_map.json"))["segments"]
HOLD, GAP, MIN = 0.25, 1.5, 0.7

# the sections' starts in the video (docs/audit_prompt.md section B) and their lines as sung
GIFTS = ["Four April fools,", "three post-mortems,", "two cache stampedes", "and an agent in a pear tree."]
OPEN = lambda n: [f"In the {n} month of outage", "my true love gave to me"]  # noqa: E731
D4 = "Developers! Developers! Developers! Developers!"
SECTIONS = [
    (0.0, ["We all went home for Christmas", "and left the agents on."]),
    (10.2, OPEN("first") + ["an agent in a pear tree."]),
    (19.6, OPEN("second") + GIFTS[2:]),
    (31.3, OPEN("third") + GIFTS[1:]),
    (45.3, OPEN("fourth") + GIFTS),
    (61.6, OPEN("fifth") + ["FIVE HUNDREDS!", D4] + GIFTS),
    (82.4, OPEN("sixth") + ["six degraded", "(doesn't count)", "FIVE HUNDREDS!", D4, D4] + GIFTS),
    (106.7, OPEN("seventh") + ["seven hours of nothing,", "six degraded", "(doesn't co-"]),
    (117.52, OPEN("eighth") + ["eight hours a-waiting", "(seven forty-seven)", "seven hours of nothing,",
                               "six degraded", "(doesn't count)", "FIVE HUNDREDS!",
                               "Developers! Developers! Developers!", "Developers! Developers! Developers!",
                               "Developers! (Agents! Agents! Agents!)", "Developers! (Agents! Agents! Agents!)",
                               "Developers! (Agents! Agents! Agents!)", "(Agents! Agents! Agents! Agents!)",
                               "(Agents! Agents! Agents! Agents!)"]),
    (148.1, ["Lessons.", "Retry limits. Retry budgets. Timeouts.", "Availability, then capacity, then features."]),
    (157.62, OPEN("ninth") + ["nine-tenths of signups,", "seven hours of nothing,", "FIVE HUNDREDS!",
                              "Developers! Developers! Developers!", "Developers! Developers! Developers!",
                              "three post-mortems", "and an agent in a pear tree."]),
    (179.52, OPEN("tenth") + ["ten percent a-failing", "(Now generally available!)", "nine-tenths of signups,",
                              "eight hours a-waiting", "(seven forty-seven)", "seven hours of nothing,",
                              "six degraded", "(doesn't count)", "FIVE HUNDREDS!",
                              "Developers! Developers! Developers! Developers!",
                              "Developers! Developers! Developers!"] + GIFTS),
    (217.1, OPEN("eleventh") + ["eleven still migrating,", "ten percent a-fail-"]),
    (229.8, OPEN("twelfth") + ["twelve months, deadline coming,", "eleven still migrating,", "ten percent a-failing",
                               "(generally available!)", "nine-tenths of signups,", "eight hours a-waiting",
                               "(seven forty-seven)", "seven hours of nothing,", "six degraded", "(doesn't count)",
                               "FIVE HUNDREDS!", "Developers! Developers! Developers!", "Developers!",
                               "Developers! Developers! Developers!"] + GIFTS[:3] + ["and an agent in a pear-"]),
    (268.7, ["(planted twenty twenty-one)"]),
    (275.4, ["We won't go, we won't go,", "we won't go, we won't go", "until we get some (more) uptime"]),
    (283.4, []),
]
# the edit's cuts: a line that stops at one ends there (the cut's segment boundaries, timing/edit_map.json)
CUTS = {"(doesn't co-": 116.25, "ten percent a-fail-": 227.0, "and an agent in a pear-": 268.7}

SAME = {"cash": "cache", "stampies": "stampedes", "postmortems": "postmortems", "free": "three", "for": "four",
        "developer": "developers", "agent": "agents", "dozens": "doesnt", "hundredths": "hundreds", "hundred": "hundreds",
        "page": "pear", "planet": "planted", "awaiting": "awaiting", "away": "awaiting", "12th": "twelfth",
        "psyops": "signups"}
NUM = {"500": ["five", "hundreds"], "747": ["seven", "fortyseven"], "12": ["twelve"], "11": ["eleven"],
       "10": ["ten", "percent"], "9": ["nine"], "8": ["eight"], "7": ["seven"], "6": ["six"], "2021": ["twenty",
                                                                                                    "twentyone"]}


def norm(text):
    out = []
    for w in re.findall(r"[\w'%-]+", text.lower()):
        w = w.replace("'", "").replace("%", "")
        if w in NUM:
            out += NUM[w]
            continue
        w = w.replace("-", "")
        out.append(SAME.get(w, w))
    return out


def to_cut(t):
    for s in SEG:
        if s["take"] and s["take"][0] - 1e-3 <= t <= s["take"][1] + 1e-3:
            return t + s["shift"]
    return None


def words(stem):
    out = []
    for seg in json.load(open(ROOT / f"timing/whisper_{stem}.json"))["segments"]:
        for x in seg["words"]:
            if "start" not in x:
                continue
            a, b = to_cut(x["start"]), to_cut(x["end"])
            if a is None:
                continue
            b = b if b is not None else a + 0.3
            for k, tok in enumerate(norm(x["w"])):
                out.append((tok, a, b))
    return out


SOURCES = [words(s) for s in ("lead", "song", "backing")]
lines = []
for (t0, text), (t1, _) in zip(SECTIONS, SECTIONS[1:]):
    toks = [(i, tok) for i, ln in enumerate(text) for tok in norm(ln)]
    times = [None] * len(toks)
    for src in SOURCES:
        heard = [w for w in src if t0 - 0.3 <= w[1] < t1]
        sm = difflib.SequenceMatcher(None, [t for _, t in toks], [w[0] for w in heard], autojunk=False)
        for blk in sm.get_matching_blocks():
            for k in range(blk.size):
                if times[blk.a + k] is None:
                    times[blk.a + k] = heard[blk.b + k][1:]
    for i, ln in enumerate(text):
        got = [times[k] for k, (j, _) in enumerate(toks) if j == i and times[k]]
        n = sum(1 for j, _ in toks if j == i)
        if not got:
            raise SystemExit(f"no word heard for {ln!r} (section at {t0} s)")
        a, b = got[0][0], max(x[1] for x in got)
        if ln in CUTS:
            b = CUTS[ln]
        lines.append({"start": round(a, 3), "end": round(b, 3), "text": ln, "heard": f"{len(got)}/{n}"})

GAPS = [s["cut"][0] for s in SEG if s["take"] is None]  # where the cut leaves the take: no cue runs past one


def cue_ends(lines):
    for i, ln in enumerate(lines):
        nxt = lines[i + 1] if i + 1 < len(lines) else None
        end = ln["end"] if ln["text"] in CUTS else max(ln["end"] + HOLD, ln["start"] + MIN)
        if nxt and (nxt["start"] - ln["end"] <= GAP or nxt["start"] < end):
            end = nxt["start"]
        end = min([end] + [g for g in GAPS if g > ln["start"] + 0.05])
        ln["cue_end"] = round(end, 3)
        if ln["cue_end"] <= ln["start"]:
            raise SystemExit(f"line out of order: {ln}")


# a line shorter on screen than MIN (an aside, a shout) joins the cue before it as its second line, where that cue
# runs up to it; the cues' ends are then worked out again
cue_ends(lines)
for i in range(len(lines) - 1, 0, -1):
    ln, prev = lines[i], lines[i - 1]
    if ln["cue_end"] - ln["start"] < MIN and prev["cue_end"] == ln["start"] and "\n" not in prev["text"]:
        prev.update(end=ln["end"], text=prev["text"] + "\n" + ln["text"], heard=prev["heard"] + "+" + ln["heard"])
        CUTS.pop(ln["text"], None) and CUTS.setdefault(prev["text"], ln["end"])
        del lines[i]
cue_ends(lines)


def stamp(t):
    ms = round(t * 1000)
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


out = ROOT / "subtitles/twelve-months.en.srt"
out.parent.mkdir(exist_ok=True)
out.write_text("".join(f"{k}\n{stamp(ln['start'])} --> {stamp(ln['cue_end'])}\n{ln['text']}\n\n"
                       for k, ln in enumerate(lines, 1)))
(ROOT / "timing/lines.json").write_text(json.dumps({
    "_doc": "The lines as sung in the cut, on the video's clock (scripts/srt.py): start and end of the heard words, "
            "cue_end the subtitle's end; heard: the line's words WhisperX placed, of all.",
    "lines": lines}, indent=1, ensure_ascii=False) + "\n")
for ln in lines:
    print(f"{ln['start']:7.2f} {ln['end']:7.2f} {ln['cue_end']:7.2f} {ln['heard']:>5}  {ln['text']}")
short = min(ln["cue_end"] - ln["start"] for ln in lines)
print(f"{out.relative_to(ROOT)}: {len(lines)} cues, {stamp(lines[0]['start'])} to {stamp(lines[-1]['cue_end'])}; "
      f"the shortest {short:.2f} s")
