# AI changes

Append-only. Anything the generator changed: words sung differently, sections added or dropped, structure, tempo.
Song time throughout (the take's own timeline).

## 1. 2026-12-13 — Take, length, tempo, style prompt

- Suno's record titles the take "The Twelve Months of (GitHub) Outage"; the brief's title is "The Twelve Months (of
  Outage)" (an open question in the brief).
- The take runs 283.60 s (4:43.6). The brief's cut list is timed to a song of about 5:08 at 110 bpm, with the edits
  and overdubs included.
- **Tempo:** about 103 bpm, not 110. librosa's beat tracker on the drums, percussion and bass stems reads 103.4 overall
  (one value per 8 beats: 103.4 for most of the song, 99.4 from about 143 to 167 s and from about 218 to 258 s, 95.7
  to 107.7 at a few points); the windowed tempogram reads 99 to 103 or their doubles almost everywhere
  (`timing/m0_audio_checks.json`). Whether verse 12 slows down ("broad ritardando") is for the bar lines (M1).
- The style prompt in Suno's record is a rewording of the brief's v1.0 (`log/prompts/m0_suno.md`).
