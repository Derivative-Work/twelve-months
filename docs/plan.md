# Production plan

Milestones from the brief (rev 79), each ending at a human gate. Shot IDs (TM01–TM85) never change. The machine is
shared: GPU and heavy CPU work waits until it is idle (`CLAUDE.md`, memory plan). At the human's request the lip-sync
test (M2) runs first, on the draft take (human interventions 4; decisions 4).

| # | Milestone | Agent does | Human gate | Needs the GPU |
| --- | --- | --- | --- | --- |
| Setup | Done 2026-12-13 (production log 1–3) | Brief mirror, planning chat and Suno captures, the draft take and 12 stems, audio checks, logs, licences | — | No |
| M2 | **Waiting for the gate** (production log 4–8) | LongCat-Video-Avatar 1.6 installed in the existing ComfyUI (decisions 3); verse 10's opening as the test line (decisions 5); C2 test stills; seven LongCat takes. With the lead stem gated outside the line, it passes on the sheets at 480p and 720p (production log 7). If the human's playback doesn't pass it: LTX-2.3 audio-to-video, InfiniteTalk, the cloud fallback (Seedance 2.5 if the look is Claudia's) | Play `assets/gen/lipsync/longcat/*_song.mp4`; pick the tool | ComfyUI (FLUX.2, LongCat) |
| M1 | Waiting for the human's edits | The post-filter, the human's edit and overdubs; the stems split by voice; the timing map; the cut list retimed | Approve the audio and the retimed list | WhisperX |
| M3 | — | The four caroler sheets, the sets, the tree states, the shirt, the nursery tag | Approve the look | FLUX.2 |
| M4 | — | Every generated shot, the three lip-sync close-ups | Approve takes | LTX-2.3, the lip-sync winner |
| M5 | — | Cards, captions, breath clouds, ghost text, the stacked updates; the cut | Review the full cut | No |
| M6 | — | Real footage, credit and disclosure cards, the end-card branch, the fact-card check, the cross-lab audit | Release | No |

## The take against the brief

- **4:43.6, about 103 bpm** (AI changes 1), against the brief's 5:08 at 110 bpm with the edits included.
- **The lyrics Suno was given** are the full script with the human's overdub lines, not the paste-ready block
  (`log/prompts/m0_suno.md`); what it sang of them is to be checked against the transcripts.

## Open questions for the human

1. Licences: the series default (decisions 2)?
2. The singers' look: a Claudia recast as the lead caroler (production log 6)? Viable as the lead of the four, not as a
   one-singer Claudia film. The canon's streak and star clip are in Claude's own clay orange (#D97757), which the
   brief's guardrails ban: lift the ban for him and say so on the disclosure card, or keep the brief's look.
   The lip-sync test runs on a recast face either way (decisions 5).
