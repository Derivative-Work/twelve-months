# Production log

Append-only. One entry per generation, render or analysis step, with the command and output paths. Planning-chat
message numbers follow `docs/planning_chat/planning_chat.md` (snapshot index + 1). Song time is the take's timeline.

## 1. 2026-12-13 — Project setup and captures

- **Brief** read with the docs tools (doc `7cb55de7-c3d7-49d1-bda2-fb8d42e4125c`,
  https://claude.ai/artifact/GQB2eTzmScy9mzKQAoyemq): its one tab ("Tab 1", `cefd7c89-1e98`, body `9635cfd5-51d6`) at
  rev 79. Raw read kept as `docs/brief_reads/tab1_rev79.json`; mirrored with
  `python3 -I scripts/mirror_brief.py docs/brief_reads/tab1_rev79.json docs/brief.md "one tab"` (Chapter One's
  converter with this doc's link).
- **Planning chat:** `node scripts/fetch_share.mjs https://claude.ai/share/4ec9f565-183d-4337-b720-4bc9a1b9954c docs/planning_chat/planning_chat`
  → `planning_chat.json` (snapshot "Planned song: The Twelve Months of Outages (GitHub "reliability")", taken
  2026-12-13T14:15:58Z, 28 messages, indices 0–27 with none missing, 2026-11-25T16:03Z to 2026-12-13T03:44Z);
  `python3 -I scripts/chat_snapshot_to_md.py … > planning_chat.md` (737 lines). The snapshot has no email addresses.
  It doesn't carry the chat project's working notes, which Claude mentions saving (messages 4 to 28), or the doc's
  contents.
- **Suno take:** `node scripts/fetch_suno.mjs https://suno.com/s/fPalGrY80AwQdbp7 docs/suno` (resolves to
  `suno.com/song/f6f18945-…?sh=fPalGrY80AwQdbp7`, 32 JSON responses);
  `python3 -I scripts/suno_clip.py docs/suno f6f18945-fb02-407d-be18-349db9aaa961` → `docs/suno/clip.json`,
  `docs/suno/lyrics.txt` (copied to `lyrics/as_pasted.txt`). Settings and prompt in `log/prompts/m0_suno.md`. The page
  counted 16 plays at capture; loading it may have added one (it calls `increment_action_count`). The record's media
  URLs weren't fetched: the take comes from the human's own download (entry 2).
- **Lyrics as pasted** = an earlier wording of the brief's full script, overdub lines included, not the paste-ready
  block (`log/prompts/m0_suno.md`).
- **Environment:** `PUPPETEER_SKIP_DOWNLOAD=1 npm ci` from Chapter One's `package.json` and lock (renamed; puppeteer
  24.43.1, remotion 4.0.534; Chrome 148 in `~/.cache/puppeteer`); `uv lock && uv sync --locked` from its
  `pyproject.toml` (torch 2.8.0+cu128, WhisperX 3.8.6, librosa 1.0.1). NLTK data copied from its `.venv` (`go-w`).
  Scripts copied from Chapter One and adapted (decisions 1).
- **Machine at start:** GPU idle (RTX 5090, 271 MiB in use); load 3.3 from Sugar Push's three Blender jobs (CPU only,
  about 1 GB each, finished by 09:45 local); 32 GB RAM available; 203 GB free on `/` (79% used). ComfyUI v0.42.1 in
  `~/ComfyUI` (FLUX.2 [dev], LTX-2.3), git-clean; Blender 5.2.5 LTS.

## 2. 2026-12-13 — Audio import

The stems were unzipped into an empty scratch folder (flat names checked first), probed, then copied with `cp -p`.
Git-ignored; in the manifest.

| File | Source | Format | Length | Notes |
| --- | --- | --- | --- | --- |
| `audio/song/twelve-months-suno.wav` | `~/Downloads/The Twelve Months of (GitHub) Outage.wav` (file time 2026-12-13 08:16 local) | WAV 48 kHz stereo s16 | 283.600 s | Suno's export: comment "made with suno; created=2026-12-13T13:16:48Z; id=f6f18945-…"; sample peak −2.6 dBFS; sha256 `a97fc346…` |
| `audio/stems/suno/` (12) | `~/Downloads/The Twelve Months of (GitHub) Outage Stems.zip` (08:22; sha256 `ac9ac2fa…`) | WAV 48 kHz stereo s16 | 283.600 s each | Suno Studio's export: comment "made with suno studio; created=2026-12-13T13:20:59Z"; its names kept: 0 Lead Vocals, 1 Backing Vocals, 2 Drums, 3 Bass, 4 Guitar, 5 Keyboard, 6 Percussion, 7 Strings, 8 Synth, 9 Other, 10 Brass, 11 Woodwinds |

## 3. 2026-12-13 — Audio checks (CPU)

`OMP_NUM_THREADS=4 nice .venv/bin/python -I scripts/m0_audio_checks.py` → `timing/m0_audio_checks.json`.

- **The stems are separations, not the song's parts.** Their sample-level sum misses the song by −6.8 dB of residual
  (−7.5 dB at the best single gain, 0.83), −11.6 to −2.0 dB per 5 s window (median −6.8). Timings come from the stems;
  levels from the song.
- **What sounds where** (10 ms RMS above −50 dBFS, of 283.6 s): lead vocal 277.7 s, backing vocals 200.6 s, drums
  189.3 s, percussion 180.4 s, bass 135.2 s, keyboard 94.7 s, synth 68.1 s, other 44.9 s, guitar 35.0 s, brass 8.5 s,
  strings 6.7 s, woodwinds 3.2 s. The take is all voices (style prompt), so the instrument stems hold what the
  separator heard as each instrument: vocal bass, vocal brass, pads.
- **One silence:** below −60 dBFS for 0.3 s or more only at 0.41–0.71 s. Sound from 0.18 s to the last sample.
- **Tempo:** about 103 bpm, not the brief's 110 (AI changes 1).
