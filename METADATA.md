# Upload metadata

YouTube metadata for the main video and the five vertical Shorts, ready to paste at upload. Written by
`scripts/metadata.py rc7` (production log 81), after Chapter One's, from `docs/youtube_description.txt`
(`scripts/description.py`), `config/shorts.json`, `config/release.json`, `timing/lines.json` and the rendered files:
run it again after any change to them. The human uploads.

**The main video is public** (2026-12-19, human interventions 64): https://www.youtube.com/watch?v=27sTzfIRxZI, under title 2 below. Its link
is in `README.md` ("Watch it on YouTube") and in each Short's description. The Shorts are next.

**Before uploading** (all done for the main video):
- **The M6 gate is passed** on release candidate 7 (human interventions 61).
- **The sources are read by the human** (2026-12-19, human interventions 63: "read through the sources, the facts
  check out"): `docs/sources.md`, which lists first the pages the agent could not read and the set's lines it never
  fetched. Its boxes stay empty, for any reader to tick (`scripts/description.py` writes the list again).
- **GitHub's blog and status page:** checked by the human on Dec 19, 2026: nothing new (human interventions 64). The
  third end card, dated Dec 19, stands; the "deadline" Short's description says "No newer word on the target as of
  Dec 19" (`config/shorts.json`).
- **The repository is public** (the human, human interventions 64): https://github.com/Derivative-Work/twelve-months, linked by the description and every Short.
- **The Shorts:** each description below carries the main video's link; choose the main video as each Short's
  related video too.
- **Altered content:** the description's second paragraph and every Short's first line and foot line say
  "AI-generated satire"; set YouTube's altered-content label as below.

---

## Main video (16:9, 2560×1440, 25 fps)

**File:** `renders/final/twelve-months_1440p_rc7.mp4` (6:22.0, 806.3 MB). Captions: `subtitles/twelve-months.en.srt`.
Thumbnail: `renders/final/thumbnail_door.jpg` (1280×720, 206 kB): the carolers at the door with the title (human interventions
54; TM65's frame).

### Title

| # | Title | Characters | Why it's true |
| --- | --- | --- | --- |
| 1 (recommended) | `The Twelve Months of (GitHub) Outage` | 36 | The human's title (human interventions 53), on the title card, the credit and the thumbnail. |
| 2 (as uploaded) | `The Twelve Months of (GitHub) Outage: GitHub's 2026 as a Christmas Carol` | 72 | Each verse is a month of GitHub's 2026. |
| 3 | `The Twelve Months of (GitHub) Outage: AI-Generated Christmas Carol Satire` | 73 | What it is. |
| 4 | `FIVE HUNDREDS! The Twelve Months of (GitHub) Outage` | 51 | The chant, shouted in six of the cut's verses. |

**As uploaded** (the human's pick, human interventions 64): `The Twelve Months of (GitHub) Outage: GitHub's 2026 as a Christmas Carol`.

The title is the human's; the others keep it whole. It does not claim twelve months of outage: the description's note
says "A carol of reported incidents, not twelve months of total outage."

### Description

```
A cumulative carol about GitHub's 2026: each verse a month, each gift a reliability incident from GitHub's own availability reports, sung to "The Twelve Days of Christmas".

AI-generated satire. Claude (Anthropic) wrote the lyrics and every card and made this video with Claude Code; Suno v6 generated the music and every voice, a cover of its public-domain seed of the carol. The creator edited the audio and approved each step. Claude is part of the load the song is about, and Claude Code competes with GitHub Copilot: the disclosure card at 5:27 says how.

0:00 Intro and January
0:19 February
0:31 March
0:45 April
1:01 May
1:22 June
1:46 July
1:57 August
2:37 September
2:59 October
3:37 November
3:49 December
4:45 End cards
4:55 Credits, power, disclosure and fairness

NOTES
• The month cards count the incidents in GitHub's monthly availability reports, not every status-page event.
• Aug 17's length: 7 hours 47 minutes is GitHub's CTO's figure; the August report gives 7 hours 35 minutes for the incident and about 6 hours 44 minutes of impact.
• "Eleven still migrating" is 151 production services less the 140 in Azure Central US on Nov 9; GitHub has published no newer count. Its MySQL migration is a separate count: 46 of 51 primaries in Azure by Dec 9.
• The storm's "Agents!" is the song's image, not GitHub's finding: GitHub traced the retry storm to a client retry bug, and the outage to capacity.
• The four "mitigated" updates frozen after "a-fail-" are on GitHub's status page for the Nov 25 afternoon incident.
• The cast is selective: Copilot also offers models from xAI, Moonshot AI and Microsoft itself. The carolers' ages, looks and clothes are casting choices, not claims about anyone who makes or uses these tools.
• A carol of reported incidents, not twelve months of total outage.
• The creator accepted a Microsoft offer while Steve Ballmer was CEO and started after he stepped down in February 2014.
• The reviewers' makers: Microsoft owns GitHub, makes Copilot, runs Azure and invests in OpenAI and Anthropic; OpenAI's ChatGPT and Codex compete with Copilot, and Microsoft is a major investor in OpenAI; Google's Gemini competes with Copilot, and Google invests in Anthropic.
• The review: Copilot read the script, the cards and their sources with web access; ChatGPT did too and then watched a rough cut; Gemini read them without web access and then watched it. None of them heard or saw the final cut.

THE SET
• The old house's sign, SOLD 2018: Microsoft bought GitHub; the acquisition closed in October 2018 (a $7.5 billion stock deal).
• The parcel shed's sign, SOLD 2020: GitHub agreed to buy npm, the JavaScript package registry, in March 2020 and closed in April.
• The community hall's plaque, PLATINUM MEMBER 2016: Microsoft joined the Linux Foundation as a Platinum member on Nov 16, 2016. In 2001, Steve Ballmer had called Linux a "cancer."
• The pear tree's nursery tag, Planted June 2021 · technical preview; the aside "(planted twenty twenty-one)": GitHub launched Copilot as a technical preview on June 29, 2021, powered by OpenAI's Codex. The tag marks Copilot's preview, not the birth of AI coding.
• The tree's roots under the old house: OpenAI said Codex was trained on billions of lines of public source code, including code in public GitHub repositories.
• An orange extension cord from the neighbour's house into the old house, from June on: Business Insider reported in June that GitHub, short of Azure capacity, sourced compute elsewhere, reportedly from AWS; Microsoft spoke of a multi-cloud strategy and declined to discuss AWS.
• The shouts "FIVE HUNDREDS!" and "Developers!"; a sweat-darkened dress shirt on a hook inside the door, never worn: HTTP 5xx codes are server errors. The chant echoes Steve Ballmer, Microsoft's CEO from 2000 to 2014, at a Microsoft event (sources date it 2000, 2001 or 2006); he later called it a call to action. He left in February 2014, before the purchases above. He never appears.
• The coda, "We won't go until we get some (more) uptime": From "We Wish You a Merry Christmas" (traditional). After Aug 17, users weighed alternatives and found few.

MADE WITH
Stills: FLUX.2 [dev] (Black Forest Labs). Clips: LTX-2.3 (Lightricks). Lip sync: LongCat-Video-Avatar 1.6 (Meituan). Mattes: SAM 3.1 (Meta). Upscaling: SeedVR2 (ByteDance). Made on the creator's own RTX 5090. No cloud video models were used.
The lead caroler is a recast of Claudia, an open character by anabology (claudia.gallery).

SOURCES
Every card's source, with links: https://github.com/Derivative-Work/twelve-months/blob/main/docs/sources.md
Status-page method (Apr 17): https://github.blog/news-insights/company-news/bringing-more-transparency-to-githubs-status-page/
The Aug 17 outage: https://github.blog/news-insights/company-news/the-august-17-outage-and-the-work-ahead/

Video: CC BY-NC-SA 4.0. Code, prompts and logs: https://github.com/Derivative-Work/twelve-months
```

The description is 4,937 characters and 4,974 bytes (YouTube's limit is 5,000; the Data API counts
bytes, so its quotes and apostrophes are straight). It has 14 chapters, each 10 s or longer
(`scripts/description.py` checks them). If an edit pushes it over, shorten THE SET first: every line of it is in
`docs/sources.md`.

### Tags

```
The Twelve Months of GitHub Outage, Twelve Days of Christmas, Christmas carol, cumulative carol, GitHub outage, GitHub, GitHub Copilot, AI agents, coding agents, retry storm, status page, uptime, site reliability, tech satire, AI music video, AI generated, Suno, Claude, Claude Code, satire, music video, Derivative Work
```

320 characters (YouTube's limit is 500).

### Settings

| Setting | Value |
|---|---|
| Category | Music |
| Audience | Not made for kids |
| Altered or synthetic content | **Yes.** The music and every voice are AI-generated (Suno v6). The pictures are generated on the creator's own machine: FLUX.2 [dev] stills, LTX-2.3 clips, LongCat-Video-Avatar lip sync, SAM 3.1 mattes, SeedVR2 upscaling. The carolers are invented people, fan personifications of five makers' agents. No real person is depicted or voiced; the shouts echo Steve Ballmer, who never appears. One caroler's snapping hand moves with the creator's own filmed snaps (only the hand's edges; human interventions 33). No real footage is on screen. |
| Language / caption language | English / English |
| Captions | Upload `subtitles/twelve-months.en.srt` as English subtitles (111 cues, the lines as sung in the cut; production log 80). |
| License | Standard YouTube License. YouTube's only Creative Commons option is CC BY, which would drop the NC-SA terms; the description states the licence instead. |
| Chapters | From the description (14, the first at 0:00). |
| End screen | Over the series card (TM85d), the last 6.0 s (from 6:16.0). The card is in the middle of the frame; put the elements beside it or in the corners. |
| Comments | Open. |
| Visibility | Unlisted for a check pass, then public on the evening of December 19, 2026. |

---

## Vertical Shorts (9:16, 1080×1920, 25 fps)

Five, ranked as in `config/shorts.json` (the first is the strongest), each one unbroken stretch of the release with
its own sound. The video's cards and the sung lines are drawn at the Short's size (`scripts/shorts.py`; decisions 40).
Each carries "AI-generated satire by Claude (Anthropic) and Suno · sources and conflicts in the description" in its foot line, and each description links the main video. Upload them
after it.

### 1. "storm" (The Retry Storm: TM30 to TM45, video 1:57.5 to 2:37.6)

**File:** `renders/shorts/storm.mp4` (40.1 s, 17.7 MB).

Title: `The Retry Storm | The Twelve Months of (GitHub) Outage` (54 characters)

```
AI-generated satire by Claude (Anthropic) and Suno.

"Developers! (Agents! Agents! Agents!)" From The Twelve Months of (GitHub) Outage, a cumulative carol about GitHub's 2026: each verse a month, each gift a reliability incident from GitHub's own availability reports, sung to "The Twelve Days of Christmas".

GitHub traced the Aug 17 outage to capacity and the retry storm to a client retry bug; the "Agents!" are the song's image, not GitHub's finding. The chant recalls Steve Ballmer's "Developers!"; he stepped down as Microsoft's CEO in 2014, before Microsoft bought GitHub.

From the full video: https://www.youtube.com/watch?v=27sTzfIRxZI, with every source, the disclosure and the fairness card. Claude (Anthropic), which wrote and made this and cast its own stand-in as the lead, is part of the load the song is about, and Claude Code competes with GitHub Copilot; Microsoft invests in Anthropic.
Code, prompts and logs: https://github.com/Derivative-Work/twelve-months

#Shorts #AIgenerated #satire
```

### 2. "deadline" (Deadline Coming: TM66 to TM81, video 3:49.8 to 4:55.8)

**File:** `renders/shorts/deadline.mp4` (66.0 s, 27.1 MB).

Title: `Deadline Coming | The Twelve Months of (GitHub) Outage` (54 characters)

```
AI-generated satire by Claude (Anthropic) and Suno.

"twelve months, deadline coming" From The Twelve Months of (GitHub) Outage, a cumulative carol about GitHub's 2026: each verse a month, each gift a reliability incident from GitHub's own availability reports, sung to "The Twelve Days of Christmas".

GitHub's target (Aug 12) is a "line of sight" to moving github.com's traffic out of its datacenters by the end of 2026; its last database, for Git storage, is expected to move in January. No newer word on the target as of Dec 19.

From the full video: https://www.youtube.com/watch?v=27sTzfIRxZI, with every source, the disclosure and the fairness card. Claude (Anthropic), which wrote and made this and cast its own stand-in as the lead, is part of the load the song is about, and Claude Code competes with GitHub Copilot; Microsoft invests in Anthropic.
Code, prompts and logs: https://github.com/Derivative-Work/twelve-months

#Shorts #AIgenerated #satire
```

### 3. "available" (Generally Available: TM54 to TM65, video 2:59.5 to 3:49.8)

**File:** `renders/shorts/available.mp4` (50.3 s, 21.3 MB).

Title: `Generally Available | The Twelve Months of (GitHub) Outage` (58 characters)

```
AI-generated satire by Claude (Anthropic) and Suno.

"ten percent a-failing (Now generally available!)" From The Twelve Months of (GitHub) Outage, a cumulative carol about GitHub's 2026: each verse a month, each gift a reliability incident from GitHub's own availability reports, sung to "The Twelve Days of Christmas".

The Oct 28 failures hit requests to several GPT-family models in Copilot (GitHub's credential with the provider had become invalid); GitHub Agentic Workflows' launch the same day was a separate event.

From the full video: https://www.youtube.com/watch?v=27sTzfIRxZI, with every source, the disclosure and the fairness card. Claude (Anthropic), which wrote and made this and cast its own stand-in as the lead, is part of the load the song is about, and Claude Code competes with GitHub Copilot; Microsoft invests in Anthropic.
Code, prompts and logs: https://github.com/Derivative-Work/twelve-months

#Shorts #AIgenerated #satire
```

### 4. "five_hundreds" (FIVE HUNDREDS!: TM15 to TM19, video 1:01.6 to 1:22.4)

**File:** `renders/shorts/five_hundreds.mp4` (20.8 s, 8.8 MB).

Title: `FIVE HUNDREDS! | The Twelve Months of (GitHub) Outage` (53 characters)

```
AI-generated satire by Claude (Anthropic) and Suno.

"FIVE HUNDREDS! Developers! Developers! Developers! Developers!" From The Twelve Months of (GitHub) Outage, a cumulative carol about GitHub's 2026: each verse a month, each gift a reliability incident from GitHub's own availability reports, sung to "The Twelve Days of Christmas".

HTTP 5xx codes are server errors. The chant recalls Steve Ballmer's "Developers!"; he stepped down as Microsoft's CEO in 2014, before Microsoft bought GitHub.

From the full video: https://www.youtube.com/watch?v=27sTzfIRxZI, with every source, the disclosure and the fairness card. Claude (Anthropic), which wrote and made this and cast its own stand-in as the lead, is part of the load the song is about, and Claude Code competes with GitHub Copilot; Microsoft invests in Anthropic.
Code, prompts and logs: https://github.com/Derivative-Work/twelve-months

#Shorts #AIgenerated #satire
```

### 5. "doesnt_count" (Doesn't Count: TM26 to TM29, video 1:46.7 to 1:57.5)

**File:** `renders/shorts/doesnt_count.mp4` (10.8 s, 4.6 MB).

Title: `Doesn't Count | The Twelve Months of (GitHub) Outage` (52 characters)

```
AI-generated satire by Claude (Anthropic) and Suno.

"seven hours of nothing, six degraded (doesn't co-" From The Twelve Months of (GitHub) Outage, a cumulative carol about GitHub's 2026: each verse a month, each gift a reliability incident from GitHub's own availability reports, sung to "The Twelve Days of Christmas".

GitHub's status page publishes its method: a Partial Outage counts 30% of its length toward downtime, a Degraded Performance incident 0%.

From the full video: https://www.youtube.com/watch?v=27sTzfIRxZI, with every source, the disclosure and the fairness card. Claude (Anthropic), which wrote and made this and cast its own stand-in as the lead, is part of the load the song is about, and Claude Code competes with GitHub Copilot; Microsoft invests in Anthropic.
Code, prompts and logs: https://github.com/Derivative-Work/twelve-months

#Shorts #AIgenerated #satire
```
