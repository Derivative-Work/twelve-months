# The Twelve Months of (GitHub) Outage

**AI-generated satire.** Released December 19, 2026. "The Twelve Days of Christmas" as a cumulative carol about
GitHub's 2026: each verse is a month and each gift a reliability incident from GitHub's own availability reports,
while the arrangement acts out GitHub's reliability terms ("six degraded (doesn't count)", a verse cut short, a retry
storm of "Developers!" in August, a retry budget in December). The video is one snowy night on a cul-de-sac: five
carolers at the door of the old house, the new house going up across the street, and a pear tree whose lanterns are
everyone's agents.

**Watch it on YouTube:** https://www.youtube.com/watch?v=27sTzfIRxZI

**Conflict of interest:** Claude, Anthropic's model, wrote the lyrics, the brief and every card, chose which incidents
became gifts, cast its own stand-in as the lead caroler and made the video through Claude Code. Claude is part of the
load the song is about (Claude Code wrote about 4% of public GitHub commits in early 2026, by SemiAnalysis's data as
OfficeChai reports it), Claude models had Copilot incidents of their own, and Claude Code competes with GitHub
Copilot; Microsoft has invested in Anthropic. The creator worked on Outlook and Word at Microsoft from 2014 to 2017.
The video was read for facts and bias by Copilot (Microsoft), ChatGPT (OpenAI) and Gemini (Google), whose makers have
stakes too ([`log/audits/`](log/audits/)); every finding Claude didn't take up went to the human. That reading is not
a certification. The video's disclosure and fairness cards say all this on screen.

This repository is the production record. Claude Code produced the video. A human approved each milestone, made the
Suno generation and edited its audio, picked the takes, ran the audits in the other labs' apps and checked the
sources. Every human action is logged in the human's words in [`log/human_interventions.md`](log/human_interventions.md).

**The production log and decisions are written by the agent and are a record of the work, not a statement of fact
about any company or person:** where they discuss a fact, the cards and their sources ([`docs/sources.md`](docs/sources.md))
are the reference.

## The sources

[`docs/sources.md`](docs/sources.md) is every claim the cards and the description make, with the pages each rests on
and what those pages said when the production's agents read them (December 18, 2026). The pages the agent could not
read are listed first. The checks themselves are in [`log/fact_checks/`](log/fact_checks/); the audits and their
triage in [`log/audits/`](log/audits/).

## How it was made

| Stage | What | Tools |
| --- | --- | --- |
| Brief and words | The concept, the lyric, the cast, the shot list and the cards, from a planning chat ([`docs/planning_chat/`](docs/planning_chat/), [`docs/brief.md`](docs/brief.md), [`docs/cast.md`](docs/cast.md)) | Claude; a human |
| Song | One Suno v6 take, a cover of Suno's public-domain seed of the carol ([`docs/suno/`](docs/suno/)), with its 12 Suno Studio stems; what the generator changed is in [`log/ai_changes.md`](log/ai_changes.md) | Suno v6 |
| Audio edit | The human's cut of the take (the hard cuts, the silences), post-filtered (music-deslop); wind made in code for the silences and under the end and closing cards, and under them a distant carillon made in code from the take's notes, the storm in F minor ([`scripts/bells.py`](scripts/bells.py)) | a human; Logic; scripts |
| Timing | The lyric aligned to the stems, the edit mapped against the take ([`timing/`](timing/)) | WhisperX; scripts |
| Stills | The sets, the cast and every prop; every sign, card and page blank | FLUX.2 [dev] in ComfyUI |
| Clips | Every moving shot from its still | LTX-2.3 image-to-video in ComfyUI |
| Lip sync | The verses' openings and shouts, sung by the carolers in the take's voices | LongCat-Video-Avatar 1.6 (community node pack) |
| Mattes | The cut-outs for the composites | SAM 3.1 |
| Upscale | Every source the cut reads, x2, before any code layer, pan or push-in; the picture made at 2560x1440 ([`scripts/upscale_sources.py`](scripts/upscale_sources.py), [`config/upscale.json`](config/upscale.json)) | SeedVR2 7B sharp in ComfyUI (its 3B tried and set aside) |
| Code layers | The words on the signs, the plaque, the stopwatch, the banner and the tag, corner-pinned to tracked surfaces; the old house's windows going dark; the snow; the push-ins ([`scripts/cut_fx.py`](scripts/cut_fx.py), [`config/lettering.json`](config/lettering.json)) | scripts (OpenCV, Pillow) |
| Cards and edit | The title, month, fact, end and closing cards and the series card as printed carol cards that land and blow away ([`scripts/carol_cards.py`](scripts/carol_cards.py)); the cut ([`config/release.json`](config/release.json), [`scripts/rough_cut.py`](scripts/rough_cut.py)) | scripts (Pillow, ffmpeg) |
| Checks | Contact sheets and marked rough cuts for every step ([`review/`](review/)); the fact checks; audits by other labs' models | scripts; a human; other labs' chat apps |
| Hardware | One NVIDIA GeForce RTX 5090, no cloud video model; GPU and UPS power logged for every heavy run ([`log/render_logs/`](log/render_logs/)), totalled on the card after the credit ([`scripts/power_card.py`](scripts/power_card.py)) | |

## How it's staged

- **The words on screen are code.** Every generated sign, card and page is blank; the words are drawn over them.
- **Five carolers, the makers' agents** ([`docs/cast.md`](docs/cast.md)): fan personifications of Claude, Copilot,
  ChatGPT, Gemini and the open-source agents, not affiliated with or endorsed by their makers. The lead is a recast of
  Claudia, an open character by anabology (claudia.gallery).
- **The set stands for GitHub's history** (its meanings, with sources, are in the description and
  [`docs/sources.md`](docs/sources.md)): the old house sold in 2018, the parcel shed in 2020, the community hall's
  plaque from 2016, the new house in Azure Central US going up across the street, the neighbour's extension cord, and
  the pear tree planted in June 2021 as a technical preview.
- **Steve Ballmer never appears.** The chant echoes him; a sweat-darkened shirt hangs on its hook and is never worn.
- **No logos and no company colours** but the carolers' accents.

## Where things are

- The release: [`config/release.json`](config/release.json), built by [`scripts/build_release.py`](scripts/build_release.py)
  and rendered by `scripts/rough_cut.py release`; the YouTube description, [`docs/youtube_description.txt`](docs/youtube_description.txt)
  (from [`scripts/description.py`](scripts/description.py)); the subtitles, [`subtitles/twelve-months.en.srt`](subtitles/twelve-months.en.srt)
  (from [`scripts/srt.py`](scripts/srt.py)); the Shorts, [`config/shorts.json`](config/shorts.json), made by
  [`scripts/shorts.py`](scripts/shorts.py); the upload sheet (titles, descriptions, tags, settings), [`METADATA.md`](METADATA.md)
  (from [`scripts/metadata.py`](scripts/metadata.py)); the GitHub release's files and notes, [`scripts/release.sh`](scripts/release.sh)
  and [`docs/release_notes.md`](docs/release_notes.md).
- Where it stands and what is open: [`docs/plan.md`](docs/plan.md).
- Every step: [`log/production_log.md`](log/production_log.md); every choice and deviation from the brief:
  [`log/decisions.md`](log/decisions.md); every prompt and seed: [`log/prompts/`](log/prompts/); every file with
  its SHA-256: [`MANIFEST.sha256`](MANIFEST.sha256). The generated assets and renders are not in git; the logged
  commands make them again.

## Licences

Video and assets: CC BY-NC-SA 4.0 ([`LICENSE-media.md`](LICENSE-media.md)) · Code: MIT ([`LICENSE`](LICENSE)). The
fonts keep their own licence (SIL Open Font License, beside each font in [`assets/fonts/`](assets/fonts/)).

A series: **Derivative Work** — [youtube.com/@DerivativeWork](https://youtube.com/@DerivativeWork) ·
[github.com/Derivative-Work](https://github.com/Derivative-Work).
