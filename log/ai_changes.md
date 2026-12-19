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

## 2. 2026-12-13 — The take against the brief, section by section (asked by the human)

Suno was given the brief's full script (`docs/suno/lyrics.txt`): the shouts, asides, interlude and coda as well as
the paste block's choir lines. So it sings the human's parts too, and none of the edits are in the take (one silence
of 0.3 s or more in the whole take, at 0.4 s: production log 3). Timings are WhisperX words on the lead and backing
stems (`timing/whisper_*.json`), song time; sung words transcribe loosely, so the lyric slips below need an ear. The
brief's lengths are its cut list's, at 110 bpm; the take runs at about 103.

| Section | Take | Brief | What differs |
| --- | --- | --- | --- |
| Intro | 0–10.3 s | about 20 s | The two lines back to back (0.8–5.2 s), then about 5 s of hum. No hum before line 1, no two bars between the lines. |
| Verses 1–4 | 10.3–61.7 s | about 44 s | As written, about 7% slower (tempo). Gift lines 1.9–2.4 s, "and an agent in a pear tree" about 3.1 s. |
| Verse 5 | 61.7–82.5 s | about 21 s | "FIVE HUNDREDS!" about 1.2 s, not a broad fifth line of about 4 s (pitch track: no held note), and no rest. Four "Developers!" sung by the choir, a beat and a half apart, 4.3 s. |
| Verse 6 | 82.5–106.8 s | about 26 s | "(doesn't count)" sung straight after "six degraded", no half bar. "FIVE HUNDREDS!" 1.3 s, no rest. Eight "Developers!" in 5 s, lead and backing. "Four April fools" may be sung twice (95.8, 97.2 s). |
| Verse 7 | 106.8–116.4 s | about 10 s | No hard cut: "(doesn't co-)" (transcribed "dozens") and verse 8 follows 1 s later, with no silence. |
| Verse 8 to the shouts | 116.4–128.4 s | about 17.5 s | Pushes ahead, as asked; "(seven forty-seven)" sung by Suno (0.9 s); "FIVE HUNDREDS!" 0.6 s, no rest. |
| The storm | 128.4–151.6 s | about 11.5 s, then 3 s of silence | About 23 s and steady, not accelerating: six "Developers!", then "Developers, agents, agents, agents" and "Agents" ×4 lines on the beat, the backing's "Agents!" every two beats, slowing at the end. No cut, no silence: "Lessons." follows 0.7 s later. |
| Interlude | 152.3–161.1 s | about 10 s | Spoken by Suno in the lead's voice (the brief gives it to the human); gaps of 0.5–1 s between lines. |
| Verse 9 | 161.3–183.2 s | about 24 s | "FIVE HUNDREDS!" 1.4 s, no rest. Six "Developers!", evenly on the beat, backing only, no rests and no early fourth. No "Shh!" in either transcript. |
| Verse 10 | 183.2–220.8 s | about 38 s | "(Now generally available!)" 1.3 s, not a bar. "(seven forty-seven)" 0.3 s. "FIVE HUNDREDS!" 0.5 s. Seven "Developers!" evenly, no rests (brief: three, with rests of 1, 2 and 4 beats). "and an agent in a pear tree" drawn out to about 6 s. |
| Verse 11 | 220.8–232.6 s | about 11.5 s | No cut mid-word: "ten percent a-fail" ends about 230.3 s, then about 2.3 s of sound (no silence) into verse 12. |
| Verse 12 | 232.6–271.0 s | about 52 s | Barely slower (about 99 bpm). "(generally available!)" inside the line; "(seven forty-seven)" sung; "FIVE HUNDREDS!" 0.6 s, no rest. Seven "Developers!" in 4.4 s, no rests, no "Developers?". No "(agents)" or held chord in the transcripts. "pear tree" sung through to the end: no cut, no silence. |
| After | 271.0–276.1 s | about 4 s | "(planted twenty twenty-one)" sung by Suno at 273.0 s; about 2 s of sound before it, not silence. |
| Coda | 276.1–283.6 s | about 15.5 s | One 5.6 s line: four "we won't go"s, then "until we get some (more) uptime", all Suno. No thinning, nothing left for the human's last line. |

## 3. 2026-12-19 — The upscaler's changes (SeedVR2 3B; production log 71, decisions 36)

- The pilot's cap badge (TM06): a blur in the clip, drawn by the upscaler as a crest with letters. Kept as the blur.
- The shirt in the porch shots: its damp patches drawn as a line pattern, a print. Kept as at 720p.
- An envelope's J-shaped mark (TM51 and the half-open door's shot): in the clip since it was made; the upscaler made
  it a crisp J. Cleared.
