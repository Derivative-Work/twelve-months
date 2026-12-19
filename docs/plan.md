# Production plan

Milestones from the brief (rev 79), each ending at a human gate. Shot IDs (TM01–TM85) never change. The machine is
shared: GPU and heavy CPU work waits until it is idle (`CLAUDE.md`, memory plan). At the human's request the lip-sync
test (M2) runs first, on the draft take (human interventions 4; decisions 4).

| # | Milestone | Agent does | Human gate | Needs the GPU |
| --- | --- | --- | --- | --- |
| Setup | Done 2026-12-13 (production log 1–3) | Brief mirror, planning chat and Suno captures, the draft take and 12 stems, audio checks, logs, licences | — | No |
| M2 | **Done** 2026-12-13 (production log 4–8; decisions 6) | LongCat-Video-Avatar 1.6 installed in the existing ComfyUI (decisions 3); verse 10's opening as the test line (decisions 5); seven LongCat takes (production log 7). The human picked LongCat, ungated | Picked: LongCat, ungated | ComfyUI (FLUX.2, LongCat) |
| M1 | **For approval** (production log 51: the human's audio cut, no overdubs, post-filtered, `audio/postfilter/twelve-months-cut-deslopped.wav`; its map against the take, `timing/edit_map.json`; log 53: the cut list retimed, rough cut 3) | The post-filter, the human's edit and overdubs; the stems split by voice; the timing map; the cut list retimed | Approve the audio and the retimed list | WhisperX |
| M3 | **For approval** (production logs 9-39; the sheet `review/m3/sets_m3.jpg`) | The cast: four stand-ins for the makers' agents (`docs/cast.md`, decisions 7), then the sets, the tree states, the shirt, the nursery tag | Approve the look | FLUX.2 |
| M4 | **Generated, for review** (production logs 37-43: the 13 verse clips, `review/m4/verse_clips_reel.mp4`; log 44: the other 49 shots' stills and clips, `review/m4/shot_clips_reel.mp4`, picks in `config/picks.json`; logs 46-49: the B-roll's variations, decisions 22) | Every generated shot, the three lip-sync close-ups | Approve takes | LTX-2.3, the lip-sync winner |
| M5 | **Started** (production log 45: rough cut 1 on the take as it is, `review/m5/rough_cut_v1.mp4`, its marks in `review/m5/rough_cut_v1_marks.md`; log 50: rough cut 2 with the B-roll's variations and the first code layers, `review/m5/rough_cut_v2.mp4`, `review/m5/rough_cut_v2_marks.md`; logs 52-53: the notes on rough cut 2 and rough cut 3 on the human's audio cut, `review/m5/rough_cut_v3.mp4`, `review/m5/rough_cut_v3_marks.md`; log 54: the masks mended, the month cards at the foot, the words on the signs, the plaque, the stopwatches, the banners, the calendar and the tag in code on tracked corners (decisions 24), rough cut 4, `review/m5/rough_cut_v4.mp4`, `review/m5/rough_cut_v4_marks.md`; log 55: the fact cards, one per incident where it is first sung, checked against their sources (decisions 25, `config/fact_cards.json`, `log/fact_checks/2026-12-18_cards.md`), rough cut 5, `review/m5/rough_cut_v5.mp4`, `review/m5/rough_cut_v5_marks.md`; log 56: the interlude's card in GitHub's words, the end cards for a release before January (decisions 26), rough cut 6, `review/m5/rough_cut_v6.mp4`, `review/m5/rough_cut_v6_marks.md`; log 57: the cards as carol cards that land and blow away, six faces to choose from (`review/m5/card_faces.jpg`), the lettering held still, TM75 nearer the tree (decisions 27), rough cut 7, `review/m5/rough_cut_v7.mp4`, `review/m5/rough_cut_v7_marks.md`; log 58: wind made in code for the two largest gaps (TM40, TM74) and under the end cards (decisions 28, `audio/fx/wind/`), rough cut 8, `review/m5/rough_cut_v8.mp4`, `review/m5/rough_cut_v8_marks.md`, `review/m5/rough_cut_v8_wind_preview.mp4`; log 59: the wind overlaps the song where it comes back and ducks under it (decisions 29), rough cut 9, `review/m5/rough_cut_v9.mp4`, `review/m5/rough_cut_v9_marks.md`, `review/m5/rough_cut_v9_wind_preview.mp4`; log 65: the cards after the M6 audits, the closing cards in code and the second audio cut (decisions 32), rough cut 10, `review/m5/rough_cut_v10.mp4`, `review/m5/rough_cut_v10_marks.md`) | Cards, captions, breath clouds, ghost text, the stacked updates; the cut | Review the full cut | No |
| M6 | **Started** (production log 60: the closing cards checked and drafted, `config/closing_cards.json`; the audit prompt, `docs/audit_prompt.md`, for the human to run; log 62: six Shorts proposed, `config/shorts.json`, in the prompt; log 63: the audits filed and triaged, `log/audits/2026-12-18_m6_triage.md`; log 64: the human's second audio cut; log 65: the rulings carried out (human interventions 51): the fact cards, the end cards, the credit, disclosure and fairness cards on screen, five Shorts, rough cut 10; log 66: TM82 cut, the marks accepted, the release at 1080p, `renders/final/twelve-months_1080p_rc2.mp4`, its description, `docs/sources.md` and two thumbnails, for a release on Dec 19 (human interventions 52, decisions 33); log 67: the title "The Twelve Months of (GitHub) Outage", the repo linked in the credit, the end card dated Dec 19, the credit's "No cloud video models were used.", the power card (TM84a), `renders/final/twelve-months_1080p_rc4.mp4`; the README and `docs/sources.md` as a list to check by hand; thumbnails with the carolers and the fallen tree; the Shorts' rough cuts, `renders/shorts/`; an AI upscaler tested (human interventions 53 and 54, decisions 34); logs 68 to 76: SeedVR2 x2 on every source, the 7B (human interventions 55, decisions 35 and 37), where it drew letters or patterns kept at Lanczos or cleared (decisions 36), the cut at 2560x1440, `renders/final/twelve-months_1440p_rc5.mp4`, the power card with the upscale, the Shorts and thumbnails from it) | Real footage, credit and disclosure cards, the end-card branch, the fact-card check, the cross-lab audit | Release | No |

## The take against the brief

- **4:43.6, about 103 bpm** (AI changes 1), against the brief's 5:08 at 110 bpm with the edits included.
- **The lyrics Suno was given** are the full script with the human's overdub lines, not the paste-ready block
  (`log/prompts/m0_suno.md`); what it sang of them is to be checked against the transcripts.

## Open questions for the human

1. ~~Licences~~: confirmed, the series default (decisions 2; human interventions 28).
2. ~~The singers' look~~: decided (decisions 7). The four carolers are the makers' agents, Claude's a Claudia recast;
   the cast is drafted in `docs/cast.md` for M3.

- ~~Sleigh bells~~: decided (human interventions 18 and 19). The maintainer holds them, shaking in time with the bells
  in the stems (percussion, likely; to confirm by ear).
- ~~The ending's branch~~ (brief, Ending branches; decisions 25 and 26): the human plans to release on the weekend
  before Christmas (human interventions 43), so branch C, with the second end card from the November report (Dec 9:
  the last database, for Git storage, expected to move in January). To do on release day: read GitHub's blog and
  status page again; anything newer changes the cards.
- **The cards' faces** (decisions 27; human interventions 44): rough cut 7 sets IM Fell English heads over Libre
  Caslon Text; the other candidates (EB Garamond, Sorts Mill Goudy, Alegreya, Fraunces) are side by side in
  `review/m5/card_faces.jpg`. A different pick is one line in `config/cards.json`.
