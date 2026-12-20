"""METADATA.md: the upload notes for the main video and the five Shorts (title, description, chapters, tags, settings),
after Chapter One's (its scripts/metadata.py), from the files they are made from: the description from
docs/youtube_description.txt (scripts/description.py), the Shorts from config/shorts.json, their spans from
config/release.json, their sung lines from timing/lines.json (scripts/srt.py), the lengths from the files. The human
uploads. Run it again after any change to them (production log 81).

Usage: .venv/bin/python -I scripts/metadata.py [tag]      (tag: the release candidate, default rc7)
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TAG = sys.argv[1] if len(sys.argv) > 1 else "rc7"
REL = json.loads((ROOT / "config/release.json").read_text())
SH = json.loads((ROOT / "config/shorts.json").read_text())
LINES = json.loads((ROOT / "timing/lines.json").read_text())["lines"]
DESC = (ROOT / "docs/youtube_description.txt").read_text()
SRT = ROOT / "subtitles/twelve-months.en.srt"
VIDEO_FILE = f"renders/final/twelve-months_1440p_{TAG}.mp4"
THUMB = "renders/final/thumbnail_door.jpg"
REPO = "https://github.com/Derivative-Work/twelve-months"
VIDEO = "https://www.youtube.com/watch?v=27sTzfIRxZI"  # the main video, public (human interventions 64): it replaces [link] in the Shorts' descriptions
UPLOADED = 1  # the title it went up under, of TITLES below (YouTube's oEmbed gives it; human interventions 64)
TITLE = " ".join(next(e["title"] for e in REL["events"] if "title" in e))
EVS = REL["events"]
ASCII_QUOTES = str.maketrans({"’": "'", "‘": "'", "“": '"', "”": '"'})  # as description.py

# Each Short's hook: consecutive lines as sung in it (timing/lines.json), quoted at the head of its description.
HOOKS = {"storm": ["Developers! (Agents! Agents! Agents!)"],
         "deadline": ["twelve months, deadline coming,"],
         "available": ["ten percent a-failing", "(Now generally available!)"],
         "five_hundreds": ["FIVE HUNDREDS!", "Developers! Developers! Developers! Developers!"],
         "doesnt_count": ["seven hours of nothing,", "six degraded", "(doesn't co-"]}

CHANTS = sum(ln["text"].count("FIVE HUNDREDS!") for ln in LINES)
NUMS = {5: "five", 6: "six", 7: "seven", 8: "eight"}
# No "|" in these: it would end a table cell in METADATA.md.
TITLES = [(TITLE, "The human's title (human interventions 53), on the title card, the credit and the thumbnail."),
          (f"{TITLE}: GitHub's 2026 as a Christmas Carol", "Each verse is a month of GitHub's 2026."),
          (f"{TITLE}: AI-Generated Christmas Carol Satire", "What it is."),
          (f"FIVE HUNDREDS! {TITLE}", f"The chant, shouted in {NUMS[CHANTS]} of the cut's verses.")]

TAGS = ["The Twelve Months of GitHub Outage", "Twelve Days of Christmas", "Christmas carol", "cumulative carol",
        "GitHub outage", "GitHub", "GitHub Copilot", "AI agents", "coding agents", "retry storm", "status page",
        "uptime", "site reliability", "tech satire", "AI music video", "AI generated", "Suno", "Claude", "Claude Code",
        "satire", "music video", "Derivative Work"]


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration,size", "-of", "json",
                          str(ROOT / path)], capture_output=True, text=True, check=True).stdout
    f = json.loads(out)["format"]
    return float(f["duration"]), int(f["size"])


def clock(t):
    return f"{int(t) // 60}:{t % 60:04.1f}"


def mb(n):
    return f"{n / 1e6:,.1f} MB"


def span(sh):
    """The Short's stretch of the release, in seconds: from its first shot's start to the end of its last."""
    ts = [e["t"] for e in EVS] + [REL["end"]]
    i0 = next(i for i, e in enumerate(EVS) if e["tm"] == sh["from"])
    i1 = max(i for i, e in enumerate(EVS) if e["tm"] == sh["to"])
    return ts[i0], ts[i1 + 1]


def hook(sh, a, b):
    sung = [ln["text"] for ln in LINES if a - 0.05 <= ln["start"] < b]
    want = HOOKS[sh["id"]]
    k = next((i for i in range(len(sung)) if sung[i:i + len(want)] == want), None)
    assert k is not None, f"{sh['id']}: the hook {want} is not sung in the Short"
    return " ".join(want).rstrip(",")


# ---------- checks on what the upload takes ----------
dbytes = len(DESC.encode())
assert dbytes <= 5000 and not set("<>") & set(DESC), "the description: over 5,000 bytes, or an angle bracket"
chapters = [ln for ln in DESC.splitlines() if re.match(r"^\d+:\d\d ", ln)]
tags = ", ".join(TAGS)
assert len(tags) <= 500, f"tags: {len(tags)} characters (YouTube: 500 at most)"
assert all(len(t) <= 100 and "|" not in t for t, _ in TITLES)
cues = sum(1 for ln in SRT.read_text().splitlines() if "-->" in ln)
vdur, vsize = probe(VIDEO_FILE)
series = next(e["t"] for e in EVS if e["tm"] == "TM85d")
end_screen = vdur - series
assert 5 <= end_screen <= 20, f"end screen {end_screen:.1f} s (YouTube: 5 to 20 s)"
tsize = (ROOT / THUMB).stat().st_size
assert tsize < 2_000_000, "the thumbnail is over YouTube's 2 MB"
foot_first = SH["layout"]["foot"].split(" · ")[0] + "."
about = DESC.splitlines()[0]
about = about[0].lower() + about[1:]  # "a cumulative carol about GitHub's 2026: ..."
link = VIDEO or "[link]"

out = f"""# Upload metadata

YouTube metadata for the main video and the five vertical Shorts, ready to paste at upload. Written by
`scripts/metadata.py {TAG}` (production log 81), after Chapter One's, from `docs/youtube_description.txt`
(`scripts/description.py`), `config/shorts.json`, `config/release.json`, `timing/lines.json` and the rendered files:
run it again after any change to them. The human uploads.

**The main video is public** (2026-12-19, human interventions 64): {VIDEO}, under title {UPLOADED + 1} below. Its link
is in `README.md` ("Watch it on YouTube") and in each Short's description. The Shorts are next.

**Before uploading** (all done for the main video):
- **The M6 gate is passed** on release candidate 7 (human interventions 61).
- **The sources are read by the human** (2026-12-19, human interventions 63: "read through the sources, the facts
  check out"): `docs/sources.md`, which lists first the pages the agent could not read and the set's lines it never
  fetched. Its boxes stay empty, for any reader to tick (`scripts/description.py` writes the list again).
- **GitHub's blog and status page:** checked by the human on Dec 19, 2026: nothing new (human interventions 64). The
  third end card, dated Dec 19, stands; the "deadline" Short's description says "No newer word on the target as of
  Dec 19" (`config/shorts.json`).
- **The repository is public** (the human, human interventions 64): {REPO}, linked by the description and every Short.
- **The Shorts:** each description below carries the main video's link; choose the main video as each Short's
  related video too.
- **Altered content:** the description's second paragraph and every Short's first line and foot line say
  "AI-generated satire"; set YouTube's altered-content label as below.

---

## Main video (16:9, 2560×1440, 25 fps)

**File:** `{VIDEO_FILE}` ({clock(vdur)}, {mb(vsize)}). Captions: `subtitles/twelve-months.en.srt`.
Thumbnail: `{THUMB}` (1280×720, {tsize / 1e3:,.0f} kB): the carolers at the door with the title (human interventions
54; TM65's frame).

### Title

| # | Title | Characters | Why it's true |
| --- | --- | --- | --- |
""" + "\n".join(f"| {i + 1}{' (recommended)' if i == 0 else ''}{' (as uploaded)' if i == UPLOADED else ''} | `{t}` | {len(t)} | {why} |"
                for i, (t, why) in enumerate(TITLES)) + f"""

**As uploaded** (the human's pick, human interventions 64): `{TITLES[UPLOADED][0]}`.

The title is the human's; the others keep it whole. It does not claim twelve months of outage: the description's note
says "A carol of reported incidents, not twelve months of total outage."

### Description

```
{DESC}```

The description is {len(DESC):,} characters and {dbytes:,} bytes (YouTube's limit is 5,000; the Data API counts
bytes, so its quotes and apostrophes are straight). It has {len(chapters)} chapters, each 10 s or longer
(`scripts/description.py` checks them). If an edit pushes it over, shorten THE SET first: every line of it is in
`docs/sources.md`.

### Tags

```
{tags}
```

{len(tags)} characters (YouTube's limit is 500).

### Settings

| Setting | Value |
|---|---|
| Category | Music |
| Audience | Not made for kids |
| Altered or synthetic content | **Yes.** The music and every voice are AI-generated (Suno v6). The pictures are generated on the creator's own machine: FLUX.2 [dev] stills, LTX-2.3 clips, LongCat-Video-Avatar lip sync, SAM 3.1 mattes, SeedVR2 upscaling. The carolers are invented people, fan personifications of five makers' agents. No real person is depicted or voiced; the shouts echo Steve Ballmer, who never appears. One caroler's snapping hand moves with the creator's own filmed snaps (only the hand's edges; human interventions 33). No real footage is on screen. |
| Language / caption language | English / English |
| Captions | Upload `subtitles/twelve-months.en.srt` as English subtitles ({cues} cues, the lines as sung in the cut; production log 80). |
| License | Standard YouTube License. YouTube's only Creative Commons option is CC BY, which would drop the NC-SA terms; the description states the licence instead. |
| Chapters | From the description ({len(chapters)}, the first at 0:00). |
| End screen | Over the series card (TM85d), the last {end_screen:.1f} s (from {clock(series)}). The card is in the middle of the frame; put the elements beside it or in the corners. |
| Comments | Open. |
| Visibility | Unlisted for a check pass, then public on the evening of December 19, 2026. |

---

## Vertical Shorts (9:16, 1080×1920, 25 fps)

Five, ranked as in `config/shorts.json` (the first is the strongest), each one unbroken stretch of the release with
its own sound. The video's cards and the sung lines are drawn at the Short's size (`scripts/shorts.py`; decisions 40).
Each carries "{SH['layout']['foot']}" in its foot line, and each description links the main video. Upload them
after it.
"""

for i, sh in enumerate(SH["shorts"]):
    a, b = span(sh)
    path = f"renders/shorts/{sh['id']}.mp4"
    d, size = probe(path)
    assert abs(d - (b - a)) < 0.1, f"{sh['id']}: the file is {d:.2f} s, its stretch {b - a:.2f} s"
    title = f"{sh['title']} | {TITLE}"
    assert len(title) <= 100
    text = f"""{foot_first}

"{hook(sh, a, b)}" From {TITLE}, {about}

{sh['description']}

{SH['layout']['description'].replace('[link]', link)}
Code, prompts and logs: {REPO}

#Shorts #AIgenerated #satire
""".translate(ASCII_QUOTES)
    assert len(text.encode()) <= 5000 and not set("<>") & set(text)
    out += f"""
### {i + 1}. "{sh['id']}" ({sh['title']}: {sh['from']} to {sh['to']}, video {clock(a)} to {clock(b)})

**File:** `{path}` ({d:.1f} s, {mb(size)}).

Title: `{title}` ({len(title)} characters)

```
{text}```
"""

(ROOT / "METADATA.md").write_text(out)
print(f"METADATA.md: description {len(DESC)} characters, {dbytes} bytes, {len(chapters)} chapters; tags {len(tags)} "
      f"characters; {cues} cues; end screen {end_screen:.1f} s from {clock(series)}; {len(SH['shorts'])} Shorts")
