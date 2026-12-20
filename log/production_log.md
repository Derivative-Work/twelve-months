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
  about 1 GB each, finished by 09:32 local); 32 GB RAM available; 203 GB free on `/` (79% used). ComfyUI v0.42.1 in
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

## 4. 2026-12-13 — LongCat-Video-Avatar 1.6 installed in the existing ComfyUI (decisions 3)

- **Node pack:** `git clone https://github.com/PedroMarinhoDev/ComfyUI-LongCat-Avatar.git` into
  `~/ComfyUI/custom_nodes/`, checked out at `31fbd2209aeaa4c81534a23266f635832336d211` (2026-11-19), identical to the
  copy read in scratch first (`diff -r`). No pip installs; ComfyUI stays at v0.42.1. `git fetch --tags` in
  `~/ComfyUI` (remote refs only; the working tree is untouched) to compare releases.
- **Weights:** `~/ComfyUI/.venv/bin/hf download PedroMarinhoDev/LongCat-Video-Avatar-1.6-ComfyUI --revision 229fc63c857ab7c2a0cac1e20e25b5b3b356d57b`
  (the int8 ConvRot transformer, both LoRAs, the Whisper encoder, README, LICENSE) and
  `… Comfy-Org/LongCat-Video-Avatar --revision 440839e15db90ec3ccd2dab1a5ac5e5252adec6e` (`umt5_xxl_fp16`,
  `wan_2.1_vae`, README) into `~/ComfyUI/models/_hf/<repo>/`, 09:16 to 09:36 local, 31.4 GB. Every file's sha256
  matches its LFS oid on Hugging Face:

| File | sha256 | Bytes | Linked as |
| --- | --- | --- | --- |
| `longcat_video_avatar_1.6_int8_convrot.safetensors` | `f952750e…c70044` | 15,973,910,144 | `diffusion_models/longcat-video-avatar/` |
| `longcat_video_avatar_1.6_dmd_lora_bf16.safetensors` | `295c99b4…29433` | 1,664,211,200 | `loras/longcat-video-avatar/` |
| `longcat_video_avatar_1.6_opsd_lora_bf16.safetensors` | `3841da4f…1c607` | 1,664,211,200 | `loras/longcat-video-avatar/` |
| `whisper_large_v3_encoder_fp16.safetensors` | `819f90cb…6fbdd` | 1,273,994,472 | `audio_encoders/` |
| `umt5_xxl_fp16.safetensors` | `7b8850f1…9db2af` | 11,366,399,385 | `text_encoders/` |
| `wan_2.1_vae.safetensors` | `2fc39d31…48976b` | 253,815,318 | `vae/` |

- 172 GB free on `/` afterwards.

## 5. 2026-12-13 — Transcripts, the test line and the test stills (GPU: WhisperX, FLUX.2)

- **Idle check:** `scripts/wait_idle.sh` ran from 09:32 and would not finish: it counts a `tail -f | ugrep` log monitor
  left in Sugar Push's `scratch/m3_dance/r42` since Dec 10 (command name "2.1.340", 0.2% CPU), which isn't a job.
  Judged by hand at 09:46: no Blender, ComfyUI or Remotion process since Sugar Push's three renders ended (09:30, its
  last write), GPU at 271 MiB, 35 GB RAM available. The watcher was stopped by its task id.
- **Transcripts:** `scripts/m0_transcribe.sh` (WhisperX large-v3, word timestamps) on the lead and backing stems and
  the song → `timing/whisper_{lead,backing,song}.json` and logs (13, 7 and 7 s). Peak 5.7 GB VRAM; lowest 32.1 GB RAM
  available (2 s samples, `log/render_logs/m0_transcribe_mem.log`).
- **The test line:** `OMP_NUM_THREADS=4 nice .venv/bin/python -I scripts/lipsync_pick.py` → `timing/lipsync_candidates.json`:
  every verse opening found in the lead stem's words, with the lead and backing stems' levels over it and the lead's
  level just before it (inline follow-ups: the lead in 100 ms steps around each line). Verse 5's opening, the brief's
  test line, has the backing choir 4.6 dB over the lead (backing above −40 dBFS in 99% of the line). The lead sings
  alone in verses 6, 7, 10 and 11 (backing 15 to 29 dB down). **Verse 10's opening** (song 183.18–187.60 s; backing
  above −40 dBFS in 0% of it) has the quietest lead-in of any verse (−40 to −48 dBFS for 0.8 s) and a pause after
  "me": the clip is 182.50–188.20 s (`config/lipsync.json`; decisions 5).
- **Test stills** (FLUX.2 [dev], `scripts/stills.py`, inside `scripts/comfy_batch.sh m2_stills` and `m2_stills_b`;
  prompts in `log/prompts/stills/`, takes in `log/prompts/stills.md`; peak 31.3 GB VRAM, lowest 32.1 GB RAM
  available):
  - `c2_lead_test` (4 takes): a generic lead caroler. Every take has the mouth open, as if singing.
  - `c2_recast_test` (4 takes): a male recast of Claudia with the canon's bob as written (human interventions 5). The
    bob reads as a wig on a man; the streak and the star clip land on the same side (the canon has them on opposite
    sides); every mouth is open; two takes are letterboxed.
  - `c2_recast_v2` (4 takes): the bob as a man's cut with a heavy fringe, the streak and the clip placed in picture
    terms ("on the left side of the picture"), "lips closed" without "singing". All four have closed lips and the
    canon's sides; the cut still reads as a bowl cut. Seed 1227 is the test's still (the lantern lights the face from
    below).

## 6. 2026-12-13 — Analysis: a Claudia video with a male recast (human interventions 5)

Read: claudia.gallery's `use.md`, `claudia/` (the canon) and `wiki/recipe/` (curl, to scratch; not kept: the site is
public and changes), and the Serfs video, for reference only (frames every 6 s and two close crops, in scratch). The
test stills of production log 5 put the canon on a man.

- **Why a man:** the take's lead is a tenor (the style prompt's "bright tenor lead"), and the C2 close-ups lip-sync it.
- **The canon allows it, quietly.** Claudia is an open character: any use, commercial or not, credit appreciated
  ("Claudia is an open character by anabology (claudia.gallery)"). Its one norm on her look is "Keep her herself": the
  black bob, one clay streak, the star clip, the mic, an adult face. It says nothing on recasts. Serfs (another
  creator) keeps black hair, one orange streak in the fringe and an orange star (worn as an earring), and drops the bob
  for a wavy men's cut. FLUX.2 holds the streak and the clip on a man (v2, all four takes); the bob itself reads as a
  wig (v1). Serfs's cut and earring are that creator's choices, so a recast here would start from the canon.
- **The canon's accent is Claude's colour.** The streak is "#D97757" (claudia.md) and the clip a clay eight-pointed
  star. The brief bans Anthropic's colours and marks (Guardrails), because Anthropic competes with Copilot and Claude
  made the video (Disclosure). On the lead caroler, they would put a Claude-coded face at the front of a carol about
  GitHub's outages, Copilot's included. Claudia's page says she is fan work about Claude, not affiliated with
  Anthropic, and that Anthropic's names and marks are theirs. This is the human's call, with the M6 audit (Microsoft
  Copilot among the auditors) told of it either way.
- **The recipe's tone rule:** "Wry, not cruel. No roasts or digs at real people, groups or anyone's ideals, in the
  lyric or the picture" (wiki, recipe). The song is built from GitHub's own reports and the Ballmer chant, with Ballmer
  never shown; a norm, not a licence term, but one a film billed as Claudia's would be read against.
- **Scale.** The brief's video is four carolers seen mostly from behind, singing through breath clouds, with 16 s of
  lip sync (C2). A Claudia film is one singer performing to camera, lip-synced through the song, which here would fight
  the ensemble, the choir's lines and the chant. A recast fits as the lead caroler: C2, and one of the four in C1 and
  the G shots, the other three still visibly different people.
- **Cloud models.** Claudia's takes are Seedance 2.5 hearing the lead stem (about $0.46 a second at 720p with her face
  sheet, on Higgsfield; the wiki's list prices from October 2026, to be checked on the day). C2 alone, 16 s with as
  many again for re-rolls: about $15. The whole song as sung takes: about $260. Seedance would join M2 as a cloud
  candidate, named on the disclosure card if it wins; it needs an account and the human's spend approval first.

## 7. 2026-12-13 — The lip-sync test, candidate 1: LongCat-Video-Avatar 1.6 (GPU: ComfyUI)

The test clip is verse 10's opening, song 182.50–188.20 s (decisions 5); the still is `c2_recast_v2` seed 1227; the
prompt describes the look and the place, with "sings a Christmas carol", and asks for a still camera
(`log/prompts/lipsync/v10_open.txt`). The node pack's distilled path: 8 steps per segment, two 93-frame segments for
5.7 s (142 frames at 25 fps). Every take is in `log/prompts/lipsync.md`, each with a `_song.mp4` copy (the song muxed
in) for listening.

- **Runs:**
  - `scripts/comfy_batch.sh m2_longcat '.venv/bin/python -I scripts/lipsync_test.py 480p' '.venv/bin/python -I scripts/lipsync_test.py 720p --seeds 1225'`
    → `assets/gen/lipsync/longcat/v10_open_480p_s{1225,1226,1227}.mp4` (131.0, 127.3, 127.5 s: about 8 s a step)
    and `v10_open_720p_s1225.mp4` (512.0 s: 31.8 s a step). Lowest 29.2 GB RAM available, peak 31.1 GB VRAM.
  - `scripts/comfy_batch.sh m2_longcat_gated '.venv/bin/python -I scripts/lipsync_test.py 480p_gated'`
    → `v10_open_480p_gated_s{1225,1226,1227}.mp4` (130.6, 127.5, 127.4 s). Lowest 31.7 GB available.
- **The gate.** In the first four takes the mouth hangs open in both rests: wide at 0.35 s, before the line, and open
  after "me", in every take, often with the eyes shut, as if still singing. The lead clip isn't silent there: breaths
  and tails at −39 to −50 dBFS. So `lipsync_test.py` got runs with `"gate": true`, which drive the mouth from the clip
  silenced outside the line's sung span: 183.06–187.78 s, read off the stem's level in 20 ms windows, with 20 ms fades
  (`audio/test/lipsync_v10_open_lead_gated.wav`: digital silence outside, identical inside). The Claudia recipe cuts
  its sung takes' vocal the same way.
- **Review** (`scripts/lipsync_sheet.py`: frames at the three m onsets ±2 frames, the start and the rests;
  `scripts/lipsync_mouth.py`, new: the mouth every frame from 8 before each onset to 3 after, and 4 either side of each
  rest; `review/m2/<take>.jpg` and `<take>_mouth.jpg`). Against the brief's pass test:
  - **The lips close on all three m sounds** in all seven takes: shut for 2 to 6 frames, opening 1 or 2 frames before
    the WhisperX onset ("In" itself starts 0.08 s before its WhisperX time on the stem's level).
  - **The same person for 5.7 s:** the face, the streak, the clip and the scarf hold on the sheets, across the segment
    seam at frame 93. Motion and the seam are the human's to judge by playing the takes.
  - **The mouth still in the rests:** fails without the gate (all four takes). With it, all three takes keep the lips
    shut after "me", and shut before the line until 3 to 5 frames before the first word, a breath in.
  - **720p or better:** the ungated 720p take behaves like the 480p ones. `scripts/comfy_batch.sh m2_longcat_gated720
    '.venv/bin/python -I scripts/lipsync_test.py 720p_gated --seeds 1225'` → `v10_open_720p_gated_s1225.mp4` (511.6 s;
    lowest 30.7 GB available; GPU 79.4 Wh, UPS 104.1 Wh, peak 756 W) passes on the sheets: the three closures, the lips
    shut after "me", and parted about 5 frames before the first word.
- **Where M2 stands:** on the sheets, LongCat with the gated lead passes the brief's test at 480p and 720p, on the
  first candidate. The human plays the takes (motion, the seam, the timing against the song) and picks the tool;
  the other candidates (LTX-2.3, InfiniteTalk, a cloud model) wait on that.
- **The script edit during a batch.** Adding the power logging (production log 8), `scripts/comfy_batch.sh` was
  rewritten in place while the first batch was running it; bash reads a script as it goes, so the batch could have
  read shifted bytes when its stage loop ended. The original was written back into the same file within about a
  minute, before the loop ended, and the new version moved in as a new file (a rename), which the running batch never
  saw. Its stages and clean-up ran as written. A running script is never edited in place again: write a new file and
  rename it over.

## 8. 2026-12-13 — GPU and UPS power logging for heavy runs (human interventions 6)

- **From Ration Your RAM** (same author, MIT; read only): `scripts/ups_log.py`, copied unchanged (apcupsd's network
  protocol to the VM host, 192.168.122.1:3551, stdlib only; a reading every 1 s with a 5 s timeout), and the energy
  sums of its `gen.py`, as `scripts/power_summary.py`. `python3 -I scripts/ups_log.py --once` read the UPS at 10:00:05:
  ONLINE, 765 W of its 900 W rating (85% load), 3.9 min of battery runtime, during the 480p LongCat takes.
- **New:** `scripts/power_lib.sh` starts nvidia-smi (timestamp, utilization, memory, power, every 1 s) and the UPS
  logger 3 s before the work and stops them 3 s after, into `log/render_logs/<name>_gpu.csv` and `<name>_ups.csv`, with
  each stage's start and end in `<name>_stages.tsv`; `power_summary.py` writes `<name>_power.json` (energy, mean and
  peak power for the GPU and the UPS, peak memory and utilization, UPS statuses and failed readings, for the run and
  each stage) and prints it. `scripts/comfy_batch.sh` does this for every batch; `scripts/power_run.sh` wraps other
  heavy runs (WhisperX, renders) with the same logging and the RAM, swap and VRAM sampler. The memory plan in
  CLAUDE.md says so.
- **The first batch was logged by hand** from 10:00:22 (nvidia-smi and `ups_log.py` started by PID, stopped at the
  batch's end): its last 52 s at 480p and the whole 720p take (`m2_longcat_stages.tsv` written afterwards from the run
  log's times). The 720p take: 512 s, GPU 79.5 Wh (mean 559 W, peak 582 W), UPS 104.5 Wh (mean 741 W, peak 801 W:
  89% of the rating, 3.8 min of battery runtime estimated at the lowest). 9 of 571 UPS readings timed out.
- **The gated batch, the first through the new wrapper:** 386 s of work, GPU 56.5 Wh (mean 527 W, peak 583 W), UPS
  76.1 Wh (mean 723 W, peak 765 W); 5 readings timed out. Idle before it: GPU 19.5 W, UPS 135–153 W.

## 9. 2026-12-13 — Cast draft 1: the four stand-ins and the four from the front (GPU: FLUX.2)

- **The cast** is drafted in `docs/cast.md` (decisions 7): identity text per caroler, written into each prompt word for
  word. Items `cast_claude`, `cast_copilot`, `cast_chatgpt`, `cast_gemini` (portraits at night with a lantern) and
  `cast_c1` (the four from behind at the old house's door) in `config/stills.json`.
- **Run:** `scripts/comfy_batch.sh m3_cast1 '.venv/bin/python -I scripts/stills.py cast_claude cast_copilot
  cast_chatgpt cast_gemini cast_c1'` → 20 takes, about 27 s each; lowest 32.0 GB RAM available, peak 31.3 GB VRAM;
  GPU 69.0 Wh, UPS 96.4 Wh (`m3_cast1_power.json`). Sheet: `review/m3/cast1.jpg` (`scripts/contact_sheet.py`).
- **What came back:**
  - Every accent reads, from the front and from behind (`cast_c1`): the aviator cap and goggles, the streak and the
    star clip, the braid and the ombre scarf, the teal beanie. The speech-bubble pin is clear in three ChatGPT takes.
  - The lead's cut still reads as a bowl cut in all four. All four Gemini takes smile with the mouth open ("lively,
    open face and laugh lines" outweighs "lips closed"). ChatGPT's "rimless glasses" came back wire-rimmed.
  - Provisional picks for the group test, the agent's (`config/picks.json`): Claude s1225, Copilot s1227, ChatGPT s1226,
    Gemini s1226.
- **The four from the front** (human interventions 9): `cast_front`, conditioned on the four picks in order (FLUX.2
  reference latents), `scripts/comfy_batch.sh m3_cast_front '.venv/bin/python -I scripts/stills.py cast_front'` → 4
  takes, about 162 s each with four references; peak 29.4 GB VRAM; GPU 95.1 Wh, UPS 127.3 Wh, 18 UPS readings timed
  out. s1226 lost the ChatGPT stand-in; s1227 has him small at the back; s1225 has all four; **s1228** has all four
  large, with the half-built house in its frame behind them, and is the group test's still. In it Gemini's head hides
  the ChatGPT stand-in's mouth: the next group still asks for every face clear.

## 10. 2026-12-13 — The four from the front, lip-synced in one LongCat take (GPU: ComfyUI)

- **How:** the node pack drives one voice track per take, and the release's two-speaker mode isn't ported (its
  README), so the test gives the group still one track: the lead and backing stems summed. `lipsync_test.py`,
  `lipsync_sheet.py` and `lipsync_mouth.py` take `--config`; a config's `"drive"` lists stems to sum.
  `config/lipsync_front.json`: verse 10's "Four April Fools, three postmortems" (song 206.30–211.50 s), which lead and
  backing sing in unison (each word's WhisperX start within 0.02 s), ungated; the still is `cast_front` s1228.
- **Run:** `scripts/comfy_batch.sh m3_front_lipsync '.venv/bin/python -I scripts/lipsync_test.py 720p --seeds 1225
  --config config/lipsync_front.json'` → `assets/gen/lipsync/longcat/front_apr_720p_s1225.mp4` (+ `_song.mp4`), 520.1 s
  at 1280x720; lowest 30.5 GB RAM available, peak swap 4.2 GB (2.1 before), peak 31.1 GB VRAM; GPU 79.5 Wh, UPS 104.1 Wh
  (peak 765 W); 25 of about 540 UPS readings timed out.
- **Review:** `review/m2/front_apr_720p_s1225.jpg` and mouth strips per face (`_mouth_claude`, `_mouth_copilot`,
  `_mouth_gemini`; crops measured on the still).
  - **Every visible face sings the track, together:** the lead, the pilot and the twin open and close in step. Their
    lips shut 2 to 6 frames before the p of "post", and for the p of "April" and the m of "mortems", whose times the
    config estimates inside the words, a few frames before the estimate.
  - Faces, accents and the half-built house behind them hold for 5.2 s. In the rests the mouths stay open (ungated, as
    the human chose: decisions 6).
  - The ChatGPT stand-in's mouth is behind the twin's head for the whole take, so he can't be judged here.
- **What it means for the cut:** one take moves every face to the same track, which is right where the four sing in
  unison (lead and backing on the same words, as in the cumulative lists) and wrong where the lead sings alone (verse
  10's opening, for one). For those lines a group shot needs the lead's face driven alone: a take per face on a crop of
  the plate, composited back, not tried yet.

## 11. 2026-12-13 — Per-face lip sync: a base take and the lead's own take, composited (GPU: FLUX.2, ComfyUI)

- **A plate with every face clear:** `cast_front_v2`, `cast_front`'s prompt asking the four to stand a little apart
  with no head in front of a face. `scripts/comfy_batch.sh m3_cast_front2 '.venv/bin/python -I scripts/stills.py
  cast_front_v2'` → 4 takes, about 162 s each; peak 30.8 GB VRAM; GPU 94.4 Wh, UPS 126.0 Wh, UPS peak 837 W (93% of
  its rating). s1225 lost the lead's streak and the twin's face; s1226 lost the streak too; s1227 has all four,
  the ChatGPT stand-in small at the back; **s1228** has all four faces clear and large, the half-built house's frame
  behind, and is the plate.
- **The method** (`scripts/lipsync_faces.py`, new; config `config/lipsync_faces_v11.json`): the base take is the whole
  plate driven by the backing stem, so the three who sing backing sing when it does and rest when it rests; the lead's
  face is a take of its own on a 320x352 crop of the plate, scaled 2x to 640x704 for the model, driven by the lead stem,
  then scaled back and laid over the base inside a feathered ellipse (centre 272,265, radii 118x165, blur 10 px) that
  covers his head and stops short of the pilot's ear flap. The compositing was checked first on an existing take laid
  over itself (mean difference 1.8 levels, from the re-encode).
- **The clip:** 217.40–223.60 s, from the end of verse 10, which all four sing ("…a pear tree"; backing until about
  220.5 s), into verse 11's opening, which the lead sings alone (backing below −50 dBFS from 221.25 s): the p of "pear"
  for all four, the m of "month" for the lead alone.
- **Run:** `scripts/comfy_batch.sh m3_faces_v11 '.venv/bin/python -I scripts/lipsync_faces.py --config
  config/lipsync_faces_v11.json --seed 1225'` → in `assets/gen/lipsync/faces/faces_v11/`: `base_s1225.mp4` (514.6 s at
  1280x720), `claude_s1225.mp4` (155.4 s at 640x704), and `comp_s1225.mp4` (+ `_song.mp4`), 155 frames; lowest 30.7 GB
  RAM available, peak 31.3 GB VRAM; GPU 102.6 Wh, UPS 136.1 Wh (peak 765 W).
- **Review:** `review/m2/comp_s1225.jpg`, mouth strips per face (`comp_s1225_mouth_<face>.jpg`, with the crops in the
  config's `"mouths"`), and `comp_s1225_seam.jpg` (the lead's region every 30 frames, the composite over the base take).
  - On "pear" all four close their lips (shut from 8 to 3 frames before the WhisperX onset) and open together.
  - From the backing's end, the pilot, the prim one and the twin keep their lips shut and still through the lead's
    "In the eleventh month of outage"; the lead alone sings it, shut before the m of "month", as at M2.
  - The seam: the lead's head in his own take stays where the base take has it, within a few pixels at every sampled
    frame, and the scarf runs on across the ellipse's edge. No step shows on the sheets; the human judges it moving.

## 12. 2026-12-13 — Character sheets for the four carolers (GPU: FLUX.2)

- **Why:** human interventions 11. The faces drifted between takes. Claude's face was softer and freckle-free in the
  group plate, his M2 face had a different dome cut, and his star clip changed size. Copilot was heavier in the plate.
  ChatGPT's face width and glasses varied. Gemini was younger in the plate, her earrings varied, and she smiled with an
  open mouth. The method follows the Claudia kit (decisions 8).
- **Config and script:** `config/sheets.json` holds identity text draft 2 (`docs/cast.md`): sides in the caroler's own
  terms, a face-on note for front views, costume, legs and each caroler's beat, the hero frame and 12 panels.
  `scripts/sheets.py`, new:
  - `expand` writes 52 sheet items (stages `sheet_hero` and `sheet`) and 5 check items (`sheet_check`) into
    `config/stills.json`; the existing items, styles and model are unchanged.
  - `compose` lays out the sheets.
- **Heroes:** `scripts/comfy_batch.sh m3_sheet_heroes '.venv/bin/python -I scripts/stills.py --stage sheet_hero'`
  made 4 takes per caroler from the night pick, on a grey studio backdrop, upright and neutral with lips closed.
  - Each take took 54–60 s; the run took 911 s, GPU 123.7 Wh, UPS 176.1 Wh (peak 765 W); peak VRAM 31.3 GB.
  - All 16 hold the accessories with lips closed; Gemini's are closed at last. The picks are the closest of four to
    the night picks: Claude s1225 (freckles, the angular face), Copilot s1227, ChatGPT s1225, Gemini s1227.
    Review: `review/m3/sheet_heroes.jpg`.
- **Panels and checks:** `scripts/comfy_batch.sh m3_sheet_panels '.venv/bin/python -I scripts/stills.py --stage
  sheet' '.venv/bin/python -I scripts/stills.py --stage sheet_check'`.
  - It made 48 panels, one take each at s1225 (57–59 s), from the picked hero: 4 angles and a back, 4 expressions, and
    3 full-length views.
  - It also made the checks: `cast_<caroler>_v2`, the night portrait again from the hero (2 takes each), and
    `cast_front_v3`, the four from the front again from the four heroes (4 takes, about 160 s each).
  - The run took 3891 s, GPU 533.1 Wh, UPS 754.2 Wh (peak 774 W); lowest 31.2 GB RAM available.
- **Panel review:** 43 of 48 were right first time. The failures:
  - Claude's back and Gemini's full-length back came out face-on.
  - ChatGPT's right three-quarter faced left.
  - Claude's right three-quarter and right profile showed the star clip over the right ear as well as the streak: the
    model copies the clip from the hero onto whichever ear shows.
- **Retakes:** `scripts/comfy_batch.sh m3_sheet_retakes` gave new seeds (1226, 1227) to the two backs and to ChatGPT's
  view, and Claude's right views a side note (version 2, seeds 1225 and 1226); 596 s, GPU 78.4 Wh, UPS 113.2 Wh.
  - Both backs came right: Claude s1226 (the clip on his left, seen from behind) and Gemini s1227.
  - ChatGPT still faced left on both seeds: three of three, against the hero's slight turn.
  - Claude's clip still sat over the right ear on all four takes.
- **Edits:** `sheets.py` gained `"views"`, per caroler and panel: a side note, or an edit of an earlier take that drops
  what the view must not show from the identity text. It also gained `"edit_preface"`.
  - Claude's right views (version 3) are edits of the version 2 takes s1226: "nothing is in his hair above the ear that
    shows", with the clip phrase dropped. This ran as stage 1 of `m3_face_pass`: 4 takes, 230 s, GPU 30.9 Wh, UPS
    43.7 Wh. Picks: `sheet_claude_q_right_v3_s1226` and `sheet_claude_p_right_v3_s1226`, both with the streak and
    without the clip. The other seed of the profile lost the streak and the scarf with the clip.
  - ChatGPT's right three-quarter (version 2) states the direction ("so the camera sees his right cheek and his right
    ear"). This ran as stage 1 of `m3_face_pass2`: 2 takes, 116 s, GPU 15.1 Wh, UPS 20.9 Wh. Both now face right but
    nearer profile than three-quarter. Pick: s1226, the more turned of the two.
- **The sheets:** `.venv/bin/python -I scripts/sheets.py compose` writes `assets/gen/sheets/<caroler>_face_sheet.png`
  (2880x1148: the hero, then a row of angles and the back, then a row of expressions) and
  `<caroler>_reference_sheet.png` (2880x2572: adds the three full-length views). Review copies:
  `review/m3/sheet_<caroler>.jpg`. Picks are in `config/picks.json`; an unpicked panel is its only take, s1225.
- **The checks** (`review/m3/sheet_check_faces.jpg`: hero, draft 1 night pick, the two `_v2` portraits and two group
  faces per caroler; `review/m3/cast_v2.jpg`, `review/m3/cast_front_v3.jpg`):
  - The night portraits made from the heroes hold the faces: Claude's freckles and angular face, Copilot's beard and
    cap, ChatGPT's wire-rimmed glasses and pin on the right of the picture, and Gemini's laugh lines and closed-lip
    smile (v2 s1226 is the closest to her hero).
  - The group still holds them less well. Each face gets about 170 px at 1280x720 from four references at once:
    Claude loses the freckles and Gemini comes out younger in all four takes.
  - Every `cast_front_v3` take is framed through the open front door, with the timber frame across the street. s1226
    has all four apart and every face clear, so it becomes the group plate, with a face pass (production log 13).
- **GPU for the sheets in all:** GPU 781.2 Wh, UPS 1108.1 Wh over five runs, power logs in
  `log/render_logs/m3_sheet_*` (with stage 1 of `m3_face_pass` and `m3_face_pass2`).

## 13. 2026-12-13 — A face pass on the group plate (GPU: FLUX.2, SAM 3.1)

- **Why:** in production log 12 the group still drifted from the sheets (Gemini younger, Claude without freckles).
  This is decisions 10.
- **Script:** `scripts/face_pass.py`, new: `crops`, `matte` and `compose`; config `config/face_pass.json`.
  `scripts/stills.py` gains img2img: an item's `"init"` image is VAE-encoded and only the last `"denoise"` share of
  the 28 steps is sampled (`SplitSigmasDenoise`). Every other item's graph is unchanged.
- **The plate:** `cast_front_v3_s1226` (picked: all four apart, every face clear). Boxes and face points were measured
  on it.
- **Mattes:** `scripts/comfy_batch.sh m3_face_pass_matte '.venv/bin/python -I scripts/face_pass.py matte'` runs SAM
  3.1's `SAM3_Detect` with the text prompt "person:8", in 2.0 s (run 20 s, GPU 0.4 Wh, UPS 0.8 Wh). It found the four,
  cleanly apart: `review/m3/cast_front_v3_s1226_mattes.jpg`.
  - The first run (stage 2 of `m3_face_pass`) found one person. SAM 3.1's text encoder keeps one detection per prompt
    unless the prompt says `:N` (`comfy/text_encoders/sam3_clip.py`). That matte is in `archive/face_pass/`.
  - `scripts/lipsync_faces.py` tracks video with `SAM3_VideoTrack`, which takes `max_objects` and ignores `:N`.
- **First try** (stage `face_pass`, items `fp_cast_front_v3_<caroler>`; stage 3 of `m3_face_pass`): the crop and the
  hero both as references, 2 seeds per caroler, 85–95 s each; 712 s, GPU 103.0 Wh, UPS 139.5 Wh. The faces held
  their heroes, but every portrait was re-framed (zoomed out and re-centred), so none could be laid back. Kept, not
  used.
- **img2img** (stage `face_pass2`, items `fp_cast_front_v3_<caroler>_d60` and `_d75`: the crop as init, the hero as
  the reference, denoise 0.6 and 0.75, seed 1225; stage 2 of `m3_face_pass2`): 8 takes, 37–43 s each; 323 s, GPU
  43.4 Wh, UPS 61.8 Wh.
  - The layout, light and pose held. At 0.75 Copilot and Gemini moved clearly toward their heroes.
  - Both of Gemini's passes opened her mouth: her identity text's "lively, open face".
- **Version 2** adds "{his} lips closed" to the subject: `scripts/comfy_batch.sh m3_face_pass3
  '.venv/bin/python -I scripts/stills.py --stage face_pass2'` made 8 takes, 36–43 s each; 341 s, GPU 43.8 Wh, UPS
  63.1 Wh (peak 792 W). All lips are closed. Picks, against the heroes (`review/m3/face_pass_takes.jpg`):
  - Claude d60: already close, so the lighter pass.
  - Copilot d75: the hero's rounder face and fuller beard.
  - ChatGPT d60: already close.
  - Gemini d75: the hero's age, laugh lines and closed-lip smile.
- **Compose:** `.venv/bin/python -I scripts/face_pass.py compose`. The phase-correlation shifts were 0/0, −1/−1, 0/0
  and +3/−3 px. Two fixes came before the result:
  - The first compose let the 0.75 passes paint a lantern at the bottom of Copilot's and Gemini's crops (the prompt's
    "lit… by a paper lantern"), and left a step across Copilot's coat at his box's lower edge. Now each person's pass
    fades out over about 45 px just below the chin (`"fade"`), so the plate keeps the scarves and coats.
  - A matte widened 6 px into the background showed the pass's own background as a halo round the pilot's cap and
    the twin's hair. The matte is now shrunk by 2 px instead (feather 1.5), so each outline is the plate's own edge
    against its own background.
- **Result:** `assets/gen/stills/cast_front_v3/cast_front_v3_s1226_fp.png`, the group plate for lip sync.
  - Review: `review/m3/cast_front_v3_s1226_fp.jpg` (before and after, then each caroler's hero, before and after) and
    `review/m3/cast_front_v3_s1226_fp_zoom.jpg` (2×).
  - Gemini now has her hero's age and laugh lines, Copilot his face. Claude and ChatGPT change little (Claude's
    freckles only faint at this size and light).
  - At 2× no seam, halo or extra lantern shows.

## 14. 2026-12-13 — The group shot again, matted with SAM 3.1 (GPU: ComfyUI)

- **Why:** human interventions 12. On a bigger screen, faces_v11's composite showed the base take's lead under his
  own take, through the ellipse's soft edge. This is decisions 9, on the sheets' group plate (production log 13).
- **Config:** `config/lipsync_faces_v11b.json`, faces_v11's clip, drives, onsets and rests, with these changes:
  - The plate is `cast_front_v3_s1226_fp`.
  - The lead's crop is 96,144–544,720, his whole figure down to the frame's bottom edge, scaled 1.5× to 672x864. The
    script now rounds a fractional scale to whole pixels.
  - `"point"` 295,300 (his face's centre) and `"matte"` (dilate 6, feather 1.5) replace the ellipse.
  - The prompts gain the doorway, the wire-rimmed glasses and "Medium shot".
  - The mouths are measured on the new plate.
- **Run:** `scripts/comfy_batch.sh m3_faces_v11b '.venv/bin/python -I scripts/lipsync_faces.py --config
  config/lipsync_faces_v11b.json --seed 1225'` wrote these to `assets/gen/lipsync/faces/faces_v11b/`:
  - `base_s1225.mp4` (518.4 s at 1280x720) and `claude_s1225.mp4` (232.4 s at 672x864).
  - SAM 3.1 mattes of both (`SAM3_VideoTrack`, "person"): 18.3 s for the base, which found all four, and 13.0 s for
    the lead's take, which found him and the edge of the pilot's coat.
  - `comp_s1225.mp4`, `comp_s1225_song.mp4` and `comp_s1225_claude_alpha.npz`, 155 frames.
  - The run took 815 s, GPU 117.8 Wh, UPS 156.7 Wh (peak 819 W); lowest 28.3 GB RAM available, peak swap 5.7 GB,
    peak VRAM 31.2 GB.
- **Matte report:** the lead's two mattes agree closely: IoU mean 0.967, lowest 0.948. None of him falls outside the
  crop or at an inner crop edge.
- **Seam check:** `scripts/lipsync_seam.py`, new. It measures how much the base and the lead's take disagree where the
  weight is between 0 and 1, the only place both show, and writes `review/m3/faces_v11b_s1225_seam_claude.jpg`
  (every 30 frames and the three worst, at 2×, with the soft band's edges drawn).
  - The matte's soft band averages 8,953 px a frame, with a disagreement of 7.4 levels (worst 9.8, frames 115–117).
  - The same measure on faces_v11's ellipse gives a band of 34,186 px at 18.2 levels (worst 25.1).
  - The band runs a few pixels outside his hair and down his coat's edge to the frame's bottom; no edge crosses his
    face, hair, scarf or coat.
  - At frames 115–117 his own take has his eyes shut and the base has them open; the composite shows only the shut
    eyes.
- **Lip sync** (`review/m2/faces_v11b_comp_s1225.jpg` and `faces_v11b_comp_s1225_mouth_<face>.jpg`, made from a copy
  named for the clip, so faces_v11's reviews stay):
  - On "pear" all four close and open together; the lead shuts before the m of "month", as before.
  - The pilot and the prim one keep their lips shut and still through the lead's solo line.
  - The twin keeps hers shut until frame 136, then breaks into a broad, still smile with teeth from frame 137 to the
    end. The backing stem is digital silence from frame 135, so this is the model's choice, not the song's: in
    character for her (her beat is laughing), and the human's call.

## 15. 2026-12-13 — Verse plates, started and paused; the fifth caroler's night portraits (GPU: FLUX.2)

- **Verse plates** (decisions 11): `scripts/comfy_batch.sh m3_verse_plates '.venv/bin/python -I scripts/stills.py
  --stage verse_plate'`, items `verse_04` to `verse_12` in `config/stills.json` (stage `verse_plate`, the four
  sheets' heroes as references, 4 takes each): the four from the door, each plate a different angle, the snow
  building through the year and the new house across the street in its state for the month (N). Verse 2 keeps
  `cast_front_v3_s1226_fp`.
  - Stopped by the agent after 7 takes (`verse_04` s1225–s1228, `verse_05` s1225–s1227, 160 s each), when a fifth
    member joined (human interventions 15): 1155 s, GPU 167.0 Wh, UPS 224.8 Wh (peak 756 W); lowest 30.9 GB RAM
    available. The takes are kept; the plates are made again with five people once the fifth caroler's sheet exists.
  - `verse_04`'s takes held the high angle, the plywood walls across the street and every face clear; s1225 swapped
    the paper lanterns for glass ones.
- **The fifth caroler, the maintainer** (open-source agents; `docs/cast.md` draft 3): identity text in
  `config/sheets.json` (caroler `oss`) and item `cast_oss`, the night portrait as the four's draft 1.
  - `scripts/comfy_batch.sh m3_cast_oss '.venv/bin/python -I scripts/stills.py cast_oss'` → 4 takes, 27–35 s each;
    134 s, GPU 14.1 Wh, UPS 20.1 Wh. The face, the silver crop, the patchwork scarf and the darned jacket held in all
    four; the padlock's shackle was closed in all four, and three lock bodies carried an embossed emblem or letters.
  - `scripts/comfy_batch.sh m3_cast_oss2 '.venv/bin/python -I scripts/stills.py cast_oss_lock cast_oss_pin'` → 8
    takes: `cast_oss_lock` (v2: unlocked, the shackle swung open with one end free, the body plain and unmarked) and
    `cast_oss_pin` (v3: a lapel pin shaped like an open padlock); 245 s, GPU 28.1 Wh, UPS 39.6 Wh. Every lock body is
    now plain. Open: lock v2 s1227 and s1228, pin v3 s1227 and (just) s1228; the pins read as flat icons with a
    keyhole.
  - Review: `review/m3/cast_oss.jpg`, `review/m3/cast_oss2.jpg`, and `review/m3/cast_oss_all.jpg` (all 12 with
    close-ups of the lock), sent to the human. The agent's pick for the hero's reference: `cast_oss_lock_v2_s1227`,
    for the human to confirm.

## 16. 2026-12-13 — Experiments, round 1: the pilot on the bass, the twin on the percussion (GPU: ComfyUI, SAM 3.1)

- **Why:** human interventions 14. The window is verse 2's opening (`v02_open`, song 19.30–26.18 s, two LongCat
  segments), on the four-person test plate `cast_front_v3_s1226_fp`: there the bass is active about half the time, the
  drums 61%, the percussion 40%.
- **New:**
  - `config/verse_clips.json` (the verse clips, the drives, the cast's LongCat prompts, the experiments) and
    `scripts/verse_clips.py`, which writes a `scripts/lipsync_faces.py` config per clip or experiment into
    `config/lipsync_verse/`: each face's crop from its SAM 3.1 person matte, down to the frame's edge, at the largest
    scale within 0.7 MP; faces laid back to front.
  - `scripts/lipsync_faces.py`: a config's `"comp"` names its composite, so the experiments share the base and lead
    takes.
  - `scripts/sibilance.py` → `audio/stems/derived/sibilance_lead_backing.wav`: the lead and backing summed,
    high-passed at 4 kHz, gated where that band is within 10 to 4 dB of the whole (the consonants; vowels sit near
    −19 dB); open in 17% of 10 ms frames. The bass stem's own content above 5 kHz is 57 dB under its level.
  - `scripts/face_pass.py measure`: SAM 3.1's people ("person:8") and faces ("face:8") on a plate, each face's box,
    centre and mouth, and a draft of its face-pass entry; `--config` for a plate's own config. On the test plate it
    found the four faces in 2.0 s. Its first mouth estimate (78% down the face mask) fell on the chins; the
    hand-measured mouths sat at 57–74%, so it now uses 62%, and the drafted fade rows now match the hand-set ones
    within about 10 px.
  - `scripts/mouth_drive.py`: per face, the mouth's openness per frame (the darkness of the darkest tenth of its
    centre), correlated with each stem's loudness at the best lag; a sheet of every second frame's mouth with both
    curves. On faces_v11b each face matched its own drive best: the three on the backing +0.63 to +0.69.
- **Run:** `scripts/comfy_batch.sh m4_x_v02` with six stages: `face_pass.py measure`, `verse_clips.py`, and
  `lipsync_faces.py` for `x_v02_bass`, `x_v02_bsib`, `x_v02_perc` and `x_v02_beatbox`, writing to
  `assets/gen/lipsync/faces/v02_open/`. 1720 s; GPU 236.5 Wh, UPS 318.5 Wh (peak 783 W); lowest 26.4 GB RAM available,
  peak swap 5.1 GB.
  - Takes: the base (514.6 s, on the backing) and the lead (259.8 s, 720x864), both also verse 2's own clip.
    `copilot_bass` (199.0 s) and `copilot_bsib` (207.1 s), both 576x912. `gemini_perc` (158.7 s, the singing prompt)
    and `gemini_perc_bb` (151.3 s, the beatboxing prompt), both 624x720.
  - Mattes: IoU base/face 0.946 to 0.964, none of anyone outside a crop or at an inner edge. Composites
    `comp_bass`, `comp_bsib`, `comp_perc`, `comp_beatbox` (172 frames each).
- **What came back** (`review/m4/v02_open_comp_*_s1225_mouths.jpg`, and `review/m4/x_v02_experiments.mp4`, the four
  composites in a grid with the song, sent to the human):
  - **The pilot:** on the backing (the base take) his mouth opens wide on the vowels. On the bass stem, with or
    without the sibilance, his lips stay shut for all 6.9 s: the darkness of his mouth varies by 0.7 to 0.8 levels,
    against 2.1 in the base take and 17 to 24 for the singers. The bass in this window is long low notes, F2 to C3,
    about a second each. LongCat reads them, and the added consonants, as no voice at all.
  - **The twin:** on the drums and percussion her lips stay closed through nearly every hit, under either prompt, with
    small twitches and one opening at the start. Her openness follows the percussion's loudness weakly (+0.35) and
    the singers' against it (−0.6).
  - Both point the same way: LongCat moves a mouth for a voice. Round 2 gives each part a drive that sounds like one
    and keeps the part's timing (`scripts/proxy_drives.py`).

## 17. 2026-12-13 — The maintainer's sheet; experiments, round 2 (GPU: FLUX.2, ComfyUI)

- **Her hero** (`sheet_oss_hero`, from `cast_oss_pin_v3_s1227`): `scripts/comfy_batch.sh m3_sheet_oss_hero
  '.venv/bin/python -I scripts/stills.py sheet_oss_hero'` → 4 takes, 54–64 s; 247 s, GPU 31.4 Wh, UPS 42.2 Wh. All four
  hold the face, the silver crop, the scarf and the jacket, and every pin shows the open shackle. Pick: s1227, the
  closest to the human's pick (the same warm closed-lip smile). Review: `review/m3/sheet_oss_heroes.jpg`.
- **Her panels** (12, s1225) and `cast_oss_v2` (2 takes), stage 1 of `scripts/comfy_batch.sh m3_sheet_oss`: 827 s,
  GPU 110.0 Wh, UPS 158.1 Wh. Sheets: `.venv/bin/python -I scripts/sheets.py compose oss` →
  `assets/gen/sheets/oss_face_sheet.png`, `oss_reference_sheet.png`, `review/m3/sheet_oss.jpg`.
  - Nine of twelve right first time: the angles hold her, and the expressions too (the open "ah" among them).
  - To retake: the right profile puts the pin on her right lapel (the model copies an accessory onto the side that
    shows, as with the lead's clip); the back puts it on her jacket's back; the full-length back came out face-on.
- **Experiments, round 2** (stages 2 and 3; `scripts/proxy_drives.py`, new): each part a drive that sounds like a voice
  and keeps the part's timing.
  - `audio/stems/derived/bass_8va.wav`: the bass stem an octave up (librosa's pitch shift); in the window its notes
    run C4, F3, A3 at the bass's own times.
  - `audio/stems/derived/perc_voice.wav`: the drums and percussion summed, split into kick, snare and hat bands, each
    band's envelope shaping a 140 Hz buzz through the formants of "oo" or "ah", or noise above 5 kHz; its loudness
    follows the drums' at 0.90 (20 ms).
  - Takes `copilot_b8va` (198.9 s) and `gemini_pvoice` (155.1 s); composites `comp_b8va`, `comp_pvoice` in
    `assets/gen/lipsync/faces/v02_open/`; 195 + 233 s, GPU 56.8 Wh, UPS 75.4 Wh.
  - **Neither opens a mouth.** The pilot's mouth darkness varies by 1.7 to 1.8 levels (his lips part slightly once,
    mid-clip), the twin's by 2.5, against 17 to 24 for the singers on the vocal stems. LongCat moves a mouth for speech:
    pitch, timing and formants are not enough. Review: `review/m4/v02_open_comp_{b8va,pvoice}_s1225_mouths.jpg`,
    `review/m4/x_v02_experiments2.mp4` (sent to the human).
- The whole batch: 1280 s, GPU 167.1 Wh, UPS 235.4 Wh (peak 765 W); lowest 27.4 GB RAM available.

## 18. 2026-12-13 — Five-person verse plates; their faces measured (GPU: FLUX.2, SAM 3.1)

- **Plates:** `scripts/comfy_batch.sh m3_verse_plates2 '.venv/bin/python -I scripts/stills.py --stage verse_plate'`:
  verse_02 (v1) and verse_04 to verse_12 (v2, the five carolers, refs the five sheet heroes), 4 takes each, about
  210 s a take; 7595 s, GPU 1137.8 Wh, UPS 1521.0 Wh (peak 873 W); lowest 25.4 GB RAM available.
- **Picks** (`config/picks.json`; `review/m3/verse_plates_picks.jpg`): verse_02_s1227, verse_04_v2_s1226,
  verse_05_v2_s1226, verse_06_v2_s1225, verse_08_v2_s1226, verse_09_v2_s1226, verse_10_v2_s1227, verse_11_v2_s1226,
  verse_12_v2_s1225. Each holds all five, faces to the camera (6 and 10: in profile, as asked), the pin an open padlock.
  - Rejected for the cast: verse_02 s1225 and verse_10 s1225 lost a caroler (the lead, the maintainer); verse_02 s1226
    blended the lead with the twin; verse_06 s1227 has a sixth person (a second pilot); verse_10 s1228 merged the
    maintainer into the pilot (he wears her pin).
  - Rejected for the clip: verse_06 s1226 shows the lead's star clip on the side that faces the camera (it is above
    his left ear; facing right, the camera sees his right side).
  - Others passed over for smaller or shadowed faces, a lead looking down, or the lead hiding the pilot.
- **The maintainer's sheet, retakes** (`config/sheets.json` "views" for her; `scripts/comfy_batch.sh
  m3_sheet_oss_retakes '.venv/bin/python -I scripts/stills.py sheet_oss_p_right sheet_oss_back sheet_oss_full_back
  --seeds 1226,1227'`; 365 s, GPU 47.6 Wh, UPS 68.6 Wh; `review/m3/sheet_oss_retakes.jpg`):
  - right profile (v2, an edit of the s1225 take, the pin taken out of her text): both seeds lost the pin; pick s1226;
  - full-length back (v2, a fresh take, the pin out of her text, "her back to the camera, her face not visible"): both
    seeds from behind, no pin; pick s1226;
  - head-and-shoulders back (v2, an edit like the profile): both seeds turned her to face the camera (the edit's
    preface keeps "her face"). Version 3 is a fresh take like the full-length back; it runs with verse 2's face pass.
- **Measure** (`scripts/face_pass.py measure --take <pick> --draft --config config/face_pass/<plate>.json`, all nine
  in `m3_measure_verse`, 37 s, GPU 1.8 Wh): `face_pass.py` now reads a versioned take (`verse_04_v2_s1226`) from its
  plate's folder (`verse_04/`).
  - Four plates (02, 04, 08, 11) gave four people and four faces: the leftmost caroler missing from both. At threshold
    0.3 (`m3_measure_verse2`, a new `--threshold`) still four people on two and four faces on all four.
  - Diagnosis (`scripts/sam_diag.py`, new; `m3_sam_diag`, 38 s): the node keeps detections over the threshold after
    squashing the plate to 1008x1008. At 0.1 the missing person is found, with duplicate masks; letterboxed to a square,
    verse_04's missing face is found too (`log/render_logs/m3_sam_diag.out`).
  - `measure` gained `--letterbox` (the plate padded to a square), drops a mask that repeats a better one (IoU over
    0.5), `--people N` (the N best), and one face per person (the best inside it). The four plates again with
    `--threshold 0.1 --letterbox --people 5` (`m3_measure_verse3`, 27 s, GPU 1.0 Wh): five people and five faces on
    each. The earlier results are in `archive/face_pass/<take>_t050/` and `_t030/`. All nine checked:
    `review/m3/<take>_measure.jpg`, a face for every person, no person twice.
- **Face-pass configs:** the drafts' face0 to face4 renamed to the carolers, left to right as checked on the plates;
  passes as on the first group plate (the lead and ChatGPT at 0.60, the pilot and the twin at 0.75), the maintainer at
  both. `face_pass.py crops` wrote 54 stills items, `fp_<plate>_<caroler>_<pass>`, stage `face_pass_verse`.

## 19. 2026-12-13 — Verse 2's face pass; experiments, round 3: all four pairings (GPU: FLUX.2, LongCat, SAM 3.1)

- **Verse 2's face pass** (`scripts/comfy_batch.sh m3_fp_verse02`: its six `fp_verse_02_*` items, 36-46 s each, then
  the maintainer's back panel; 382 s, GPU 48.6 Wh, UPS 69.0 Wh). `face_pass.py compose --config
  config/face_pass/verse_02.json` → `assets/gen/stills/verse_02/verse_02_s1227_fp.png`, `review/m3/verse_02_s1227_fp.jpg`.
  - The maintainer at 0.60 (pick); at 0.75 her pass was reframed, the lead's head gone from its corner.
  - The pilot's pass at 0.75 painted a lantern into his scarf, just below the chin (as on the first group plate): his
    fade rows now end at his beard, 246-262 (drafted 268-304); his face sits on the pass's alignment (shift 0).
  - Her back panel (v3, a fresh take): both seeds from behind, no pin; pick s1226. Her sheet, recomposed
    (`sheets.py compose oss`), is complete: `review/m3/sheet_oss.jpg`.
- **Round 3** (human interventions 17), on verse 2's opening (TM08, 19.30-26.18 s), the five-person plate: four
  composites, `config/lipsync_verse/x3_v02_{ac,ad,bc,bd}.json` (`scripts/verse_clips.py`), the pilot's part by (a) or
  (b), the maintainer's by (c) or (d):
  - (a) `copilot_backing`: the backing stem, "sings a Christmas carol";
  - (b) `copilot_hum`: the bass stem, "hums the low bass part of a Christmas carol with his lips closed";
  - (c) `oss_psyll`: `audio/stems/derived/perc_syll.wav` (`scripts/proxy_drives.py perc_syll`, new): the lead's own
    sung onsets, "p" words on the kicks, "k" and "t" words on the snares, "s" words on the hats; in the window active
    46% of the time, following the drums' envelope at 0.73;
  - (d) `oss_keep`: the drums and percussion stems, "keeps the beat for a Christmas carol with her lips closed,
    nodding in time".
  - Takes go to `assets/gen/lipsync/faces/verse_02/v02_open/`: `lipsync_faces.py` takes a config's `"out"`, and
    `verse_clips.py` writes `<plate>/<clip>` (the four-person test plate's takes stay in `v02_open/`; without it the
    new takes would have been skipped as made and the prompt files overwritten). Takes: base 517.1 s, the lead 279.5,
    copilot_backing 245.9, copilot_hum 246.5, oss_psyll 139.1, oss_keep 134.2.
- **Mattes, three tries.**
  - Try 1 (`m4_x3_v02_try1`, 1285 s, GPU 186.3 Wh, UPS 248.4 Wh: the base and the four face takes above): SAM 3.1's
    text tracking lost the lead from the base take and held ChatGPT only in frames 1-5 and 33-56; the composite
    stopped ("no person under" the lead's point).
  - `lipsync_faces.py` now seeds the tracker with the plate's people (`"plate_mattes"`, from `face_pass.py measure`),
    the whole plate for the base take and the face's crop, scaled, for a face take, and looks for no others.
  - Try 2 (`m4_x3_v02_try2`, 78 s, GPU 5.2 Wh): the seeds as a multi-page TIFF; one person tracked. A check
    (`m4_seed_diag`, 34 s, GPU 1.5 Wh): ComfyUI's LoadImage reads only a TIFF's first page. The seeds are now one PNG
    per person, joined by ImageBatch.
  - Try 3 (`m4_x3_v02`, stages 1-4): five people in the base take and in every face take; mean base/face IoU 0.88 to
    0.96. The first two tries' mattes are in `archive/lipsync/verse_02/` (`v02_open_texttrack/`, `v02_open_seed1page/`).
- **Breath puffs** (`scripts/breath_puffs.py`, new, a prototype for the comparison: the film's are the code layer at
  M5): per onset of the part (librosa; the bass at least 0.35 s apart, its notes are long), a puff of warm-white vapour
  leaves the mouth, swells, drifts 70-110 px to the darker side of the face and then up, broken into wisps by a rising
  noise field, and fades in 1.2 s. Tuned on round 1's composite: warm white vanished on lit skin, straight up it
  smudged the face, strongest at birth it smeared the lips, white on snow did not show. On (b) 11 puffs, on (d) 18.
- **Mouths** (`scripts/mouth_drive.py`, which now reads `"out"` and the new drive): verse 2's mouths measured by hand on
  the plate (`config/verse_clips.json`; measure's drafts sat up to 33 px off). Cavity s.d. (the darkest tenth of the
  mouth window; the singers on the four-person plate gave 17 to 24):
  - the maintainer on (c) 8.5, following the drums at +0.47 with no lag: the first drive that moves her mouth (rounds 1
    and 2 gave 1.7 to 2.5): small shapes, "oo", parted lips, a flash of teeth; on (d) 1.7, closed as asked;
  - the pilot on (b) 1.0, closed as asked; on (a) 4.2, though he plainly sings (the measure reads his teeth as closed);
  - the lead 33.0, the twin 21.8, ChatGPT 14.4.
- **Review:** `review/m4/x3_v02_grid.mp4` (the four, 2x2, with the song) and `x3_v02_grid_close.mp4` (the pilot and the
  maintainer), sent to the human; `review/m4/verse_02_v02_open_comp_*_mouths.jpg`.
- **To fix before a final clip:** a thin dark line round the lead's hair where his take meets the maintainer's (her
  crop take's version of his outline shows at the edge of his matte).

## 20. 2026-12-13 — Face passes on the other eight plates (GPU: FLUX.2)

- Stage 5 of `m4_x3_v02`: `.venv/bin/python -I scripts/stills.py --stage face_pass_verse`, 48 takes, 36-47 s each;
  2048 s, GPU 264.3 Wh, UPS 435.5 Wh. The whole batch: 2632 s, GPU 330.9 Wh, UPS 532.6 Wh; lowest 23.5 GB RAM
  available, peak swap 5.6 GB.
- **The UPS went over its rating** three times in stage 5: 954 W (106% of 900 W) at 20:41, then 684 and 927 W, each
  with "LOWBATT" (its runtime estimate at that load, 2 minutes; the battery at 100%). Another project's CPU work ran at
  the same time (load average 21.7 after the batch; a Remotion render with headless Chrome at about 13 cores just
  after). Not stopped (not ours); the next GPU batch waits for it.
- `face_pass.py compose --config config/face_pass/verse_<n>.json` for each: `assets/gen/stills/verse_<n>/<pick>_fp.png`,
  `review/m3/<pick>_fp.jpg`; all nine: `review/m3/verse_plates_fp.jpg`. Faces checked before and after, each person.
  - Verse 10's maintainer keeps the plate's face (compose's new `"keep"`): at 0.60 her pass tinted her crop purple and
    her hair lavender; at 0.75 it reframed her as a portrait.
  - Shifts of 10 to 15 px (verse 5's twin and pilot, verse 6's twin): the passes reframed slightly; aligned, the faces
    hold. Verse 8's pilot: the bright shape at his scarf is his own lantern, in the plate.
  - The twin smiles, lips closed, in most passes (her hero's smile); every face's lips closed or nearly.

## 21. 2026-12-14 — The props: one lantern, the sleigh bells (GPU: FLUX.2)

- **The wait** (human interventions 20; the human asked to wait for Chapter One to go idle, Blender and generation
  included): `scripts/wait_idle.sh` from 23:13 never ended, though Chapter One went quiet in the night. It counted a
  sleeping `ugrep` that another project's Claude Code session had left in sugar-push 3.6 days before (0.2% CPU;
  Claude Code's own tool, run as the claude binary): not ours, left alone. The script now skips processes running the
  Claude Code binary and prints what it waits on whenever that changes (`log/render_logs/m3_props_wait.out`; the
  stuck run's empty log is `m3_props_wait_stuck.out`). Chapter One's Blender runs start in its own folder, so the
  check sees them.
- `scripts/comfy_batch.sh m3_props '.venv/bin/python -I scripts/stills.py prop_lantern prop_bells'`: four takes each,
  29-38 s; 265 s, GPU 30.4 Wh, UPS 44.0 Wh, peak 747 W; lowest 32.4 GB RAM available. `assets/gen/stills/prop_*/`;
  review `review/m3/props.jpg`.
- **Picks** (`config/picks.json`):
  - `prop_lantern_s1225`: a plain square lantern of white paper on a thin black wire frame, an arched wire handle, an
    even warm glow. The others: s1226 a crease across its panels and a dark border round the picture; s1227 its flat lid
    floats askew; s1228 taller and narrower. None has the flat wire top the prompt asked for: the picked one is open at
    the top.
  - `prop_bells_s1227`: seven round brass bells riveted in a row on a dark leather strap with a loop handle, no marks.
    The others: s1225 and s1228 six smaller bells; s1226 a brass ring on the strap and scuffs on the leather.
- The nine verse plates, version 3 with both props as references (seven references each), started at 08:02 on these
  picks (`m3_verse_plates3`); the human can still swap a pick.

## 22. 2026-12-14 — The verse plates again, with the lantern and the bells (GPU: FLUX.2)

- `scripts/comfy_batch.sh m3_verse_plates3 '.venv/bin/python -I scripts/stills.py verse_02 verse_04 verse_05 verse_06
  verse_08 verse_09 verse_10 verse_11 verse_12'`: verse 02's version 2 and the others' version 3 (human interventions
  20), seven references each (the five heroes, `prop_lantern`, `prop_bells`), four takes each, 330-340 s a take;
  12065 s, GPU 1823.2 Wh, UPS 2454.6 Wh, peak 855 W (ONLINE throughout); lowest 31.8 GB RAM available. Reviews
  `review/m3/<plate>_<v>_takes.jpg`.
- **The props held:** every take's lanterns are the prop's square white paper lantern on its wire frame, and the
  maintainer holds the bells in most. Faults, take by take, besides the picks':
  - verse 02 (v2): the lead missing from all four; the maintainer, asked for at the far left a half step behind, stood
    in his place in front on the left.
  - verse 04: s1225 bells hang under the lead's lantern; s1227 a lantern floats with no hand and the lead holds two;
    s1228 fine but the pilot's face hidden behind a lantern.
  - verse 05: s1226 a bell inside the lead's lantern and bells by the twin's hand; s1227 crowded with lanterns and two
    bunches of bells; s1228 bells by the twin.
  - verse 06: s1225 ChatGPT and the pilot swap coats; s1227 six people; s1228 the maintainer and the twin merged.
  - verse 08: s1225 the maintainer's hair long and curly; s1226 the bells hang from a black glove beside the lead's
    coat (whose hand is unclear); s1228 lanterns afloat.
  - verse 09: s1226 and s1227 the lead missing; s1228 the twin with the lead's streak.
  - verse 10: s1225 the maintainer missing, the pilot holding the bells; s1226 the pilot missing; s1227 the twin in
    ChatGPT's beanie, the pilot in a flat cap; s1228 the pilot's cap on the maintainer.
  - verse 11: s1226 the pilot in a flat cap and ChatGPT in his white scarf; s1227 the bells as a long string round
    her neck; s1228 the lead holds bells too.
  - verse 12: s1225 the lead missing, his star on the pilot's coat and in the twin's hair; s1226 two pilots, the
    padlock pin on the lead, the twin holding bells; s1227 the lead missing.
- **Picks** (`config/picks.json`; `review/m3/verse_plates3_picks.jpg`): verse_04_v3_s1226, verse_05_v3_s1225,
  verse_06_v3_s1226, verse_08_v3_s1227, verse_09_v3_s1225, verse_11_v3_s1225, verse_12_v3_s1228. Small faults kept:
  verse 04's bells are three hand bells on a strap, not the prop's row; verse 06's maintainer wears the twin's
  blue-violet bead earrings (to remove if the face pass keeps them); verse 08's lead holds two lanterns (chosen over
  s1226 so that the bells are plainly hers); verse 12's pilot's lantern floats behind the lead.
- **Retakes:** verse 02 version 3, the maintainer at the far right; verse 10 version 4; both prompts now end "Five
  different people in all, no one twice; only the silver-haired woman from image 5 holds the sleigh bells, and everyone
  else holds only a lantern". Four takes each, then `face_pass.py measure --draft --threshold 0.1 --letterbox --people
  5` on the seven picks (`m3_verse_plates3b`).

## 23. 2026-12-14 — Retakes of verse 02 and 10; the human's look at the props; the prop pass (GPU: FLUX.2, SAM 3.1)

- `scripts/comfy_batch.sh m3_verse_plates3b` (2811 s, GPU 408.0 Wh, UPS 603.8 Wh):
  - verse 02 version 3 (the maintainer at the far right): all four takes have the five; pick `verse_02_v3_s1225` (its
    bells already a row of round bells on a strap; the twin's lantern floats).
  - verse 10 version 4 (the extra sentence on five people and the bells): the same failures as version 3 (s1225 the
    maintainer missing, the pilot with the bells; s1226 the pilot missing; s1227 and s1228 merged). Twelve takes of the
    diagonal, one good (version 2's s1227, its lanterns paper bags).
  - `face_pass.py measure` on the seven picks: five people and five faces on each (to measure again once the prop
    pass changes the plates).
  - **The UPS reported OVERLOAD** at 11:40 and 11:48: 945-972 W, 105-108% of its 900 W, with LOWBATT; another
    project's CPU work started during the batch (15-minute load 6.5 after it; ours, FLUX on the GPU, about 1). Swap
    peaked at 11.5 GB. Reported to the human, with capping the GPU's power (`nvidia-smi -pl`, root, every project) as
    their choice.
- **The human, looking at the picks:** "the lanterns are floating in some, and the bells are not consistent between
  takes"; then, on verse 02 after its first prop pass, "now Copilot has two right arms". Looked at again at full size,
  hand by hand: floating lanterns in six of the seven picks; four kinds of bells (hand bells, a horn, jingle clusters, a
  garland round her lantern), none the prop's row; and hands: verse 02's lead's hand coming out where the pilot's right
  arm is; verse 05's maintainer with two lanterns; verse 06's twin's lantern with a bell on it and the maintainer in
  the twin's earrings; verse 08's lead with two lanterns; verse 09's twin and lead with both hands at their sides
  already; verse 11's twin's lantern afloat behind the maintainer's head and ChatGPT's hanging from a wire; verse 12's
  pilot's lantern afloat. Seven references at about 1 MP give the props' idea but not their design, and skip hands.
- **The prop pass** (`scripts/prop_pass.py`, new; `config/prop_pass/<plate>.json`; production log 13's method for
  props): regions of a plate boxed by hand, each edited again at about 1 MP with FLUX.2, then laid back. Four tests
  (two seeds or two strengths each, on verse 02, 04, 09 and 10):
  1. From noise, the crop as image 1 ("keep it exactly... except") and the props as images 2 and 3
     (`m3_prop_pass_test`, 1470 s, GPU 213.8 Wh): hands right and, in three of five, the bells the prop's row; but each
     crop redrawn, its background turned to blue snowy woods, its light cooler, two people changed.
  2. img2img from the crop at 0.70 and 0.85 (`m3_prop_pass_test2`, 1170 s, GPU 168.6 Wh): 0.70 changed nothing; 0.85
     added hands but shifted colours; the bells never changed.
  3. Inpainting inside hand-drawn masks at 0.90 and 1.00 (`scripts/stills.py` now takes a "mask": SetLatentNoiseMask
     with DifferentialDiffusion; `m3_prop_pass_test3`, 1410 s, GPU 203.0 Wh): at 1.00 hands on every floating lantern,
     and verse 04's bells the prop's row; but where the edit replaced something (verse 09's lantern too many, verse
     10's paper bags) the mask came back as it was: image 1 shows it, and "keep it exactly" wins.
  4. The same without the crop as image 1 (passes `n`; `m3_prop_pass_test4`, 485 s, GPU 66.9 Wh; a first start that
     would have given every earlier item a second seed was stopped before it made anything, its logs
     `m3_prop_pass_test4_stopped*`): the model painted a new scene in the hole, faces and carolers inside the
     maintainer's jacket.
  - So: what must go is **cleared** first (OpenCV's inpainting fills it from around it, `<region>_clear.png`), the
    cleared crop is image 1 and the init, and the pass only adds (hands, the prop's bells), which has worked every time;
    compose lays an inpainted pass back through its own mask, in place, so the rest stays the plate's own pixels and
    regions that overlap do not undo each other. A region with "skip" (a note) is left out.
  - Kept from the tests (`config/picks.json`): verse 02 the twin's hand (m100); verse 04 both hands on the left (m100)
    and the bells (m100); verse 09 the lead's hand (m100). Superseded: verse 09's twin's hand (three hands) and the
    maintainer's first passes.
- **Verse 02's composite** (`verse_02_v3_s1225_pp`) with the twin's hand: the pilot's two right arms are the plate's
  own (the lead's hand under the pilot's); a region clears it and gives the lead a hand at the end of his own sleeve.
- Running (`m3_prop_pass5`): sixteen regions on eight plates at two seeds (clears: verse 02's lead's hand, 05's bells
  and second lantern, 06's bells and the twin's lantern bell and the maintainer's earring, 08's lead's second lantern
  and the bells, 09's door-edge hand and chest lantern and bells and the twin's lantern, 11's floating lantern and the
  bells, 12's floating lantern and the bells; hands: verse 04's maintainer's lantern, 08's twin's, 11's ChatGPT's), then
  verse 10 version 5: the five in two loose rows, three in front, two behind.

## 24. 2026-12-14 — The fix regions; verse 10 in two rows; the texture pass (GPU: FLUX.2)

- `scripts/comfy_batch.sh m3_prop_pass5` (3853 s; GPU 559.2 Wh, mean 522 W; UPS 766.3 Wh, peak 828 W, no overload;
  lowest available RAM 30.9 GB, swap 5.7 GB): stage 1, the sixteen regions of production log 23 at seeds 1225 and 1226
  (32 takes, 2469 s); stage 2, verse 10 version 5 (four takes, 1364 s).
- **What is added comes out right; what is cleared comes back as the blur it was given.** Every region that only
  removes (verse 06's earring, 08's second lantern, 09's door-edge hand and the twin's lantern, 11's and 12's floating
  lanterns) came back a smudge at both seeds: with the cleared crop as image 1 and "keep it exactly", the blur is
  kept. Adds: the prop's strap of bells in verse 05, 06, 08, 09, 11 and 12 (a row of round bells on a leather strap
  at last), hands on verse 04's maintainer's and verse 11's ChatGPT's lanterns, and the lead's hand in verse 02 (its
  cuff now comes from his own side). Verse 08's twin's hand: none at either seed. Verse 05's s1226 gave her a second
  lantern again; s1225 hangs the strap beside her hand, not from it; verse 12's hangs her lantern from the strap's
  last bell (s1225) or the strap into the lantern (s1226).
- Picks (`config/picks.json`): verse 02 the lead's hand s1225; 04 the maintainer's hand s1225; 06 bells s1225; 08 bells
  s1226; 09 the maintainer's bells s1225; 11 ChatGPT's hand s1225, bells s1226; and, for now, 05 bells s1225 and 12
  bells s1225. Each plate composed with them (`scripts/prop_pass.py compose`) and looked at hand by hand: verse 04 and
  06 read right (one lantern each, held, or none to be seen; the bells only the maintainer's).
- **Verse 02 again:** with the lead's new hand the pilot's hand and lantern still sit just above it, the two arms out
  of the same black coats. The pilot's hand and lantern go (the region `copilot_lantern`, from the lead's-hand take);
  the lead keeps his.
- **Verse 10 version 5** (`verse_10_v5_takes.jpg`): all five in s1225 and s1227 for the first time in sixteen takes
  (s1226 without the pilot; s1228 the lead in the maintainer's jacket and scarf). s1225 is the two rows asked for,
  every face clear; in it a second hand on the middle lantern, a fourth lantern, and hand bells. Its prop pass:
  `config/prop_pass/verse_10_v5.json`.
- **The texture pass** (`scripts/prop_pass.py`, passes named `t`): no references, the cleared crop (or an earlier
  pass's pick, "init_from") as the init at 0.55 and 0.70 inside the mask, the region's "tex" saying what is there
  (a black wool coat, a grey coat and a braid, the side of a neck). Where OpenCV's fill pulled in a lantern's light or a
  face's skin, a clear shape now names a patch of the plate whose median colour, with a matched grain, fills it instead
  (mirroring the patch made kaleidoscope patterns, which the pass would keep).
- Running (`m3_prop_pass6`): the texture pass on eleven regions (verse 02, 05, 06, 08, 09 ×3, 11, 12, 10 ×2) at
  seed 1225; verse 08's twin's hand at seeds 1227 and 1228; verse 12's bells reworded (her hand holds both the strap's
  loop and the lantern's handle; `c100b`). Verse 05's bells go texture first (`bells_base`), then the strap.

## 25. 2026-12-14 — The texture pass mostly fails; FLUX.2's own editing for removals (GPU: FLUX.2)

- `scripts/comfy_batch.sh m3_prop_pass6` (835 s; GPU 104.8 Wh; UPS 147.8 Wh, peak 828 W, no overload): stage 1, the
  texture pass on eleven regions at 0.55 and 0.70, seed 1225 (22 takes, 442 s: about 20 s a take at part strength
  with no references); stage 2, verse 08's twin's hand at seeds 1227 and 1228; stage 3, verse 12's bells `c100b`.
- **The texture pass mostly keeps what it is given.** At 0.55 the blur stays, read as out of focus; at 0.70 some of it
  turns to cloth, but the model also starts inventing (a hand holding a biscuit on verse 09's maintainer, blocks of
  scarf on verse 05). A flat fill stays a flat patch with hard edges (verse 11). Usable: verse 02's gap after the
  pilot's lantern (t55: dark coat), verse 12's (t55), and verse 10's base (t70: the maintainer's jacket front with its
  buttons, and the fourth lantern's paper side where the hand bells were).
- Verse 08's twin's hand: s1228 holds her own lantern's handle at last, her arm down her own side. Verse 12's
  `c100b`: s1226 hangs her lantern from her hand by its handle, the bells' strap beside it.
- **For removals, FLUX.2's editing** (`scripts/prop_pass.py`, passes named `e`): from noise, the region's original
  crop as image 1 ("keep it exactly... except") and an "edit_e" saying what is gone and what shows where it was. It
  redraws the whole crop a little differently (the first test: light, background), so compose takes only the mask,
  aligned by phase correlation and shifted to the plate's mean colour in a 12 px ring around it. Verse 05's bells go
  in one edit (her second lantern and the hand bells gone, the strap in her left hand); verse 09's chest lantern and
  its old bells in one.
- Picks: verse 02's pilot's lantern t55, 08's twin's hand s1228, 10's base t70, 12's bells c100b s1226 and its
  floating lantern t55 (to compare with the edit).
- Running (`m3_prop_pass7`): ten edits (verse 05, 06, 08, 09 ×3, 10, 11, 12) and verse 10's strap of bells on its
  base, at seeds 1225 and 1226.

## 26. 2026-12-14 — Edits keep the framing only with a face in the crop; colours fitted, not shifted (GPU: FLUX.2)

- `scripts/comfy_batch.sh m3_prop_pass7` (1287 s; GPU 178.6 Wh; UPS 252.0 Wh, peak 783 W): ten edits and verse 10's
  strap of bells, at seeds 1225 and 1226 (22 takes).
- **The edits** (`e100`): where the crop shows a face or a whole figure they keep the framing and do as told: verse
  06's earring gone (both seeds), verse 09's twin's lantern gone (both), verse 09's chest lantern gone (s1226; s1225
  put a hand on her chest), verse 10's second hand on the middle lantern gone (s1225). Where the crop is mostly plain
  coat they draw a new scene: verse 05 (a full-length woman in the snow, both seeds), verse 08 (the young man full
  length in a snowy wood), verse 09's door edge (s1226 two new people; s1225 kept the hand). Told "the woman behind
  shows where it was", verse 11 and 12 painted a new face where the lantern had been (both seeds each): rejected.
- Verse 10's strap (`c100` on the texture pass's base): s1226 hangs from her hand; s1225 lies on her jacket.
- **Colour:** the edits come back cooler and bluer than the plate (ring mean RGB 37, 48, 88 against 78, 50, 47 on verse
  10). Shifting the mean turned the violet scarf orange; compose now fits an RGB transform (3×3 and an offset, least
  squares with a small pull to no change) on a 30 px ring around the mask, where take and plate show the same thing
  (`colour_match`). With it the earring, the twin's coat and verse 10's scarf join the plate with no seam to be seen.
- Composed and looked at hand by hand: verse 06 and 12 read right; verse 09's twin and the maintainer's chest right,
  but the maintainer's hands ghosted where the chest's mask edge crosses the earlier pass's hands; verse 02's gap a
  hard black block; verse 10's fourth lantern a flat white sheet with no handle, the ringed hand holding nothing; verse
  08's lead still with two lanterns; verse 05 untouched.
- **Next** (`m3_prop_pass8`, running): every failed edit again with a bigger box that takes in the faces above (verse
  02's gap, 05's bells, 08's second lantern, 09's door edge and hands, 10's fourth lantern); where an edit should keep
  the fixes already made, image 1 is the plate as composed so far ("ref_out"). Verse 11's floating lantern gets a hand
  instead (`twin_hold`, an add).

## 27. 2026-12-14 — The big-box edits; verse 05, 08, 09, 10, 11 fixed (GPU: FLUX.2)

- `scripts/comfy_batch.sh m3_prop_pass8` (1076 s; GPU 151.9 Wh; UPS 210.0 Wh, peak 765 W): six edits with boxes that
  take in the faces above, and verse 11's hand, at seeds 1225 and 1226 (14 takes).
- With a face in the box the edits kept the framing every time:
  - verse 05 (`bells_big`): s1226 has her hold up the prop's strap of bells in one raised hand and her one lantern in
    the other, the hand bells and her second lantern gone (s1225 had the twin holding the strap's other end). Its
    rectangle showed as a block of another tone, and a ghost of the old lantern at its left edge: the mask is now
    narrower, feathered 14 px (a region's own "mask_feather"), with a second rectangle over the old lantern.
  - verse 08 (`lead_big`, from the plate as composed): s1225, the young man holds one lantern, his coat where the
    second was.
  - verse 09: the door-edge hand gone (`edge_e`; s1226 leaves a faint dark fleck, s1225 a pale one); the maintainer's
    ghosted hands redrawn whole, both on the strap's loop at her waist, her one lantern below (`hands_e` s1225).
  - verse 10 (`lantern_e`, from the plate as composed): s1226, the fourth lantern whole again, its handle up into the
    ringed hand, the strap of bells beside it. The earlier edit of the middle lantern had drawn its one hand higher than
    the plate's lower hand, which still showed: its mask now covers both.
  - verse 11 (`twin_hold`, an add): s1226, the twin behind holds her lantern up by its handle (s1225 drew a small face
    in the hand: rejected).
  - verse 02 (`copilot_e`): s1225 removed nothing; s1226 took away the young man's lantern and kept the pilot's. A
    wider feather on the texture pass's dark gap only let a ghost of the old lantern through (reverted). Running
    (`m3_prop_pass9`): the edit again, the box to the frame's foot and the wording naming which lantern goes, at four
    seeds.

## 28. 2026-12-14 — Verse 02's pilot's lantern gone; the nine plates, every hand its owner's (GPU: FLUX.2)

- `scripts/comfy_batch.sh m3_prop_pass9` (252 s; GPU 32.6 Wh; UPS 46.9 Wh, peak 774 W): verse 02's edit
  (`copilot_e2`) again, its box to the frame's foot and the wording naming which lantern goes and which stays, at seeds
  1225-1228: all four took away the pilot's hand and his lantern and left the young man his own, in his own pale hand.
  Pick s1227; its mask widened over the young man's hand, so it replaces the earlier add (`lead_hand`, a darker hand
  with a knit cuff) and the dark fill (`copilot_lantern`). The pilot now has no hand in sight; the young man one.
- The nine plates composed (`scripts/prop_pass.py compose` with each `config/prop_pass/<plate>.json`; verse 10 from
  `verse_10_v5.json`) and looked at person by person, at full size: every hand belongs to someone at the end of their
  own sleeve; each caroler holds one lantern or none to be seen; the bells are the prop's strap of round bells, only
  the maintainer's. Sheet: `review/m3/verse_plates_pp.jpg`; each plate `assets/gen/stills/<plate>/<take>_pp.png`.
- Left as small: verse 09, a faint dark fleck at the door edge where the hand was; verse 10, a warm haze by the
  maintainer's hand on the middle lantern; verse 11, the twin's raised fist reads red in the lantern light; verse 05, a
  dim hand at the frame's foot by the twin (the plate's own). The faces are still the plates' own: the face pass, on
  these, comes next.

## 29. 2026-12-14 — Every added hand gets its arm (GPU: FLUX.2)

- Human interventions 23: seven hands added with the arm left hanging, two with no arm of their own. Each gets an
  edit region (`e100`, image 1 the plate as the regions before it compose it) whose mask, a polygon ("poly", new in
  `scripts/prop_pass.py`), runs from the shoulder down the side to the elbow and on to the hand, and whose edit says
  which sleeve runs to the hand.
- `scripts/comfy_batch.sh m3_prop_pass10` (2324 s; GPU 325.8 Wh; UPS 488.0 Wh, peak 864 W): the nine regions at seeds
  1225-1228 (36 takes), each laid into its plate and looked at seed by seed. Picks:
  - verse 02 twin s1226: her right arm bent, a buttoned grey cuff, the braid kept.
  - verse 04 twin s1227: the only seed that kept the framing (the others moved her outdoors), and it drew her left
    arm across her front to the handle: the mask was redrawn to follow that arm. Its colours came back teal and the
    ring fit (mostly the OSB wall) turned the lantern orange; a region's "match_boxes" now limit the fit to her own
    coat beside the mask, and its "keep_highlights" keep the take's own colours where it is brightest (lantern light).
  - verse 04 lead s1226: a sleeve with its button and cuff under the fist (s1227, s1228 blur the fist).
  - verse 05 lantern hand s1227: the olive sleeve from the hand down past the lantern (s1226 a checked sleeve).
  - verse 08 twin s1225: every seed drew her right arm across her front, not the left the mask was for (ghosted hands
    in the compose); the mask redrawn to follow s1225's arm, her body below the scarf.
  - verse 09 lead s1228: the sleeve's lit edge from the wrist down past the lantern.
  - verse 10 bells hand s1225: its wrist now runs back under the young man's ringed hand to her own left side, the
    strap's loop round it (s1226 put a ring on it; s1227 kept the old hand; s1228 a sleeve with no hand).
  - verse 11 twin s1225: a grey knit sleeve up from behind the young man's shoulder, the skin no longer red.
  - verse 11 ChatGPT s1228: his camel sleeve from the hand down past the lantern to the elbow. The mask now runs to the
    frame's foot: raised to 590 to hide a tonal seam, it left the plate's own sleeve hanging below the new elbow.
- Looking again, verse 10 had a second lantern just behind the middle one, whose hand the earlier fix of that spot had
  taken. `m3_prop_pass11` (244 s; GPU 31.1 Wh; UPS 44.5 Wh, peak 756 W): `back_lantern`, an edit that removes it, at
  four seeds; all four did; s1228 (the others lit the cuff's rim).
- A ref fix: an edit's image 1 ("ref_out") was cut from the latest composite at every crops run, so two of them
  (verse 09 `hands_e`, verse 10 `lantern_e`) had been rewritten with their own fix in them. Moved to
  `archive/prop_pass/<take>/<region>_out_rewritten.png`; image 1 is now built from the regions before it alone and
  written once (rebuilt for those two with today's picks, so not quite what their takes were made from).
- All nine plates looked at again at full size, every arm traced from the shoulder: each hand at the end of its
  owner's own sleeve, each arm bending to it, none hanging at the side as well. Sheet: `review/m3/verse_plates_pp.jpg`.
  Left as small: a faint pale trace where verse 10's back lantern was; verse 04's knit sleeve a little greener than
  her coat; verse 05's sleeve lit brighter than her jacket.

## 30. 2026-12-14 — Each hand where a person would hold it; the seams between takes (GPU: FLUX.2)

- Human interventions 24: hands in implausible places, and poor blending between takes. All nine plates looked at
  in full-size gridded tiles with each mask's outline, person by person, asking whether each hold is one a person
  would make. Found: verse 02, a pale hand on the maintainer's lantern and her bells hanging upward on her chest;
  verse 05, both her hands raised by her shoulders; verse 06, the maintainer holding two lanterns; verse 08, her
  lantern with no hand on its handle; verse 10, a bare forearm on the strap hand and a fuzzy blue cuff; verse 11, the
  young man and the pilot each with a palm on a lantern's side, its handle empty, and a string from the pilot's chin;
  verse 12, the twin's hand under her lantern. Seams: verse 02's lantern halo, a black flap at its corner and a soft
  column in the pilot's coat; verse 09, a glowing band down the maintainer's chest; verse 12, a dark smooth patch on
  the pilot's coat.
- One edit per person, below the chin (`e100`, image 1 the plate as the regions before it compose it), naming what
  each hand holds and where. `scripts/comfy_batch.sh m3_prop_pass12 '.venv/bin/python -I scripts/stills.py <13 items>
  --seeds 1225,1226,1227,1228'` (4909 s; GPU 719.6 Wh; UPS 993.8 Wh, peak 792 W, 72 failed UPS readings): 52 takes,
  each seed laid into its plate. Picks:
  - verse 02 `maint_body` s1225: the lantern in her right hand at her waist and the strap of bells in her left at her
    hip, each hand at the end of her own olive sleeve (s1226 and s1227 a haze column; s1228 a swirl on her chest).
  - verse 02 `lead_lantern` s1225: the only seed without the flap; no halo. The ring fit turned its light grey, so
    its "keep_highlights" keep the take's own.
  - verse 04 `twin_body` s1227: her left hand closed on the handle at the end of the grey knit cuff. s1225 has the
    same hold, but its wall's stud stood 18 px from the plate's at the mask's top edge, a step. s1226 put the hand
    at her collar and lost the scarf's tail.
  - verse 09 `chest` s1228: the band gone. Every seed dropped the open-padlock pin, so the mask stops short of it
    (x 684).
  - verse 10 `maint_sleeves` s1228: both hands out of olive sleeves, the strap hand on the strap's loop. s1225 and
    s1226 kept the bare forearm; s1227 lost the strap.
  - verse 11 `lead_hold` s1228 and `pilot_hold` s1226: each hand closed on the top of the handle, the lantern hanging
    below it; the pilot's string gone. The masks now run to the frame's foot; at 600–625 they cut the lanterns off.
  - verse 12 `twin_hold` s1227: a fist on the handle's top at the end of a ribbed cuff, her braid behind the hand.
  - verse 12 `pilot_coat` s1225, through a soft ellipse (feather 14): the coat between the young man and the twin
    gets back the falling snow that the removed lantern (`copilot_lantern`) had left smooth. Through the rectangle,
    every seed showed a darker block with hard edges.
  - Left out: verse 12 `maint_hold`, because the plate's hold already reads (the strap in her hand, the lantern's
    handle over her wrist) and the takes changed little.
  - Failed:
    - verse 05 `maint_body`: all four seeds kept her hands raised, where image 1 had them.
    - verse 06 `lantern_b`: every seed left a soft smear where the lantern had been.
    - verse 08 `maint_body`: no seed put a hand on the lantern. In image 1 its handle ran up to her chest, and the
      takes kept it.
- `scripts/prop_pass.py`:
  - "edit_from_clear": an edit's image 1 is its own crop (or its "ref_out" image) with the "clear" shapes filled,
    since an edit copies back a hand or prop that image 1 still shows.
  - "unmask": shapes cut from a region's mask after its takes are made.
  - The older regions with a clear and an edit are unchanged; their image 1 was the uncleared crop.
- `m3_prop_pass13` (1344 s; GPU 197.5 Wh; UPS 268.7 Wh, peak 810 W): the three again with image 1 cleared, at four
  seeds (12 takes).
  - verse 06 `lantern_b2`: the lantern filled with the twin's grey coat's colour and grain. All four seeds are clean;
    picked s1226, the prop's single row of bells on its looped strap (s1227 too many small bells, s1228 two rows).
  - verse 05 and 08 `maint_low`: the hands, strap, bells and lantern cleared, and verse 08's box widened to her right
    side. Cleared that much, image 1 no longer held the edit, and every take was a new scene, outdoors on snow.
- `m3_prop_pass14` (1361 s; GPU 200.1 Wh; UPS 268.8 Wh, peak 765 W): 12 takes.
  - verse 05 `body_low`, from the plate's own crop, where her hands are at her waist: all four seeds zoomed out to a
    full-length woman on snow, as `bells_e` did (log 26).
  - verse 08 `maint_low2`, in `maint_body`'s box: only s1226 kept the door, and it lost her pin.
  - verse 08 `lantern_hold`, an inpaint (the crop as image 1) of her right arm from the shoulder down to a hand on the
    handle of the lantern she already holds, with the wire above the hand cleared. Picked s1225: the olive sleeve down
    her side to a hand on the handle (s1226 and s1228 a hand with no arm; s1227 no hand). The cleared wire came back
    as a pale streak, so the plate's own wire is back there ("unmask"). It reads as the handle arching on past her
    grip.
- Verse 05 keeps its raised hands (`bells_big` s1226, `lantern_arm` s1227): the lantern and the strap held up by her
  shoulders, each hand at the end of its own sleeve. Three approaches and twelve seeds could not lower them without
  a new scene. Left for the human.
- Verse 08's twin (`twin_arm` s1225, its mask widened earlier this round): her coat's tone stepped at the box's edge
  (x 140), where the feather was cut off. The mask's edge is now inside the box (165), with its colours fitted on her
  own coat beside it ("match_boxes").
- All nine plates looked at again at full size, hand by hand and along every mask's edge. Each plate is regenerated by
  `scripts/prop_pass.py compose --config config/prop_pass/<plate>.json`. Sheet: `review/m3/verse_plates_pp.jpg`.
  Left as small:
  - verse 06's maintainer wears a dark leather glove on one hand and a knit one on the other;
  - verse 10 a faint pale edge where the back lantern was;
  - verse 12 the dark gap between the young man's coat and the twin's, below the coat fix, plain shadow.

## 31. 2026-12-14 — Verse 04, 05 and 08 made again; each arm with an elbow it could bend (GPU: FLUX.2, SAM 3.1)

- Human interventions 25: a new take of verse 05 (its hands raised), and verse 04 and 08's lead with "an impossibly
  bent right arm": the prop pass had put his hand at his chest beside his shoulder, no room for an elbow (verse 04),
  and his wrist folded back into his coat (verse 08). Both came from the plates' own holds: the v3 prompt said each
  lantern was "held by its wire handle in front of the chest" and the bells "held up by its leather loop".
- **Version 4** of `verse_04`, `verse_05` and `verse_08` (`config/stills.json`): each lantern "hanging from the top of
  its wire handle in one hand at waist height, the arm relaxed at the side"; the bells "in her other hand low at her
  side ... hanging straight down"; verse 05 framed from the waist up; the v3 ending ("five different people in all
  ...") on all three. `scripts/comfy_batch.sh m3_verse_plates4 '.venv/bin/python -I scripts/stills.py verse_04 verse_05
  verse_08'`: 12 takes, about 343 s each; 4154 s, GPU 613.8 Wh, UPS 822.3 Wh, peak 756 W (20 failed UPS readings);
  lowest 32.1 GB RAM available. Reviewed at full size, person by person, shoulder, elbow and wrist:
  - verse 04: **s1226** picked: the twin, the lead and the maintainer each hold a lantern by the top of the handle at
    the waist, forearms coming forward from sleeves at their sides; her bells hang from a looped strap low in her
    other hand; her padlock pin on her lapel. The back two's lanterns are out of sight. s1225 the twin with two
    lanterns; s1227 the lead with two; s1228 the bells in the lead's hand.
  - verse 05: s1225 the closest (below); s1226 hands raised to the shoulders again; s1227 the bells in the twin's hand
    and her hand at her shoulder; s1228 the bells in the twin's hand, the maintainer with two lanterns.
  - verse 08: s1225 the lead holds the strap of bells in both hands; s1226 the maintainer's lantern hand raised beside
    her shoulder; s1227 the lead's right hand comes straight out of his coat's front, no cuff or forearm (the fault
    the human named), and his left hand and hers on one handle; s1228 the bells in the twin's hand.
- **Version 5** of `verse_05` and `verse_08`: which hand holds what, person by person ("his lantern hanging from his
  right hand by his right hip, his arm straight down ..., his left hand empty"), the bells described as the prop's
  strap, the back row's lanterns out of sight, "one lantern to a hand and no one holding two".
  `scripts/comfy_batch.sh m3_verse_plates5 '... stills.py verse_05 verse_08'`: 8 takes; 2788 s, GPU 411.7 Wh, UPS
  552.6 Wh, peak 774 W (17 failed); lowest 32.0 GB. None clean: verse 05 s1225 the bells and the padlock pinned to
  the lead's coat; s1226 hands raised; s1227 the bells in the lead's hand; s1228 the bells in the twin's and two
  lanterns in the maintainer's. Verse 08 s1225 the bells in the lead's left hand; s1226 gloved hands at the
  shoulders; s1227 the lead with two lanterns. **s1228** right except the bells, in the lead's left hand.
- **Prop passes** on the two nearest takes (`config/prop_pass/verse_05_v4.json`, `config/prop_pass/verse_08_v5.json`;
  region names carry the version, so that their items stay apart from the v3 plates'). `scripts/prop_pass.py crops`,
  then `scripts/comfy_batch.sh m3_prop_pass15 '... stills.py <5 items> --seeds 1225,1226,1227,1228'` (1400 s; GPU
  198.0 Wh; UPS 273.8 Wh, peak 774 W, 21 failed; lowest 32.2 GB):
  - verse 05 (v4 s1225) `v4_pin` s1225: the open-padlock pin, the maintainer's (she wears her own), off the lapel of
    the man in the teal beanie: cleared with the lapel's colour and grain, then inpainted (m100). Some seeds left an
    embossed outline; s1225's does not show at 1:1.
  - verse 05 `v4_twin_tab` s1226: a leather tab hanging from the twin's fist, gone; the handle's wire kept.
  - verse 05 `v4_bells` **s1228**: her three round bells on a short loop replaced by the prop's strap, an edit in
    `bells_big`'s box (her face in it), only the mask laid back: a dark leather strap, seven slotted brass bells in one
    row, its top closed in her fist with the lantern's wire. s1227 as close, but its lantern panel came back whiter.
    She holds the lantern and the bells in one hand (her other hand is behind the lead).
  - verse 08 (v5 s1228) `v5_lead_hand`: the lead's fist and the bells cleared (a flat fill of his coat's colour) and
    inpainted as his left arm hanging, the hand empty: all four seeds drew the arm, but the clear came back a smooth
    dark block, its straight top and left edges plain against the coat's snow flecks.
  - verse 08 `v5_maint_bells`: her left forearm bent at the elbow to a hand on the bells' loop: s1226 a second, tan
    strap beside the bells; s1225 and s1228 the hand orange.
- `scripts/prop_pass.py`: a clear shape's sample box with a seventh item "clone" fills it with the patch itself,
  tiled mirrored (rows from their own rows, or, with the patch right above the shape, mirrored about its top edge);
  an eighth, a box beside the shape, gives each row the colour of that box's columns at the same height. A region's
  "recolour" moves a shape's mean hue (Lab) to a box's, its chroma to the box's scaled by their lightness.
- Again for verse 08: `m3_prop_pass16` (596 s; GPU 82.2 Wh; UPS 113.1 Wh, peak 783 W, 12 failed),
  `m3_prop_pass17` (244 s; GPU 31.4 Wh; UPS 46.2 Wh, peak 765 W, 9 failed), `m3_prop_pass18` (465 s; GPU 62.5 Wh;
  UPS 89.3 Wh, peak 765 W, 11 failed); 4 takes a region:
  - `v5_lead_hand2`, the clear cloned from the coat low down: a brown block (that coat is lit warm by his lantern).
    `v5_lead_hand3`, each row coloured as the coat beside it: the colours met, but the clone had fewer snow flecks
    than the coat above it, and every take kept that edge. An inpaint draws image 1's clear edge back exactly, inside
    its own mask. `v5_lead_hand4` (the coat right above, mirrored) not made: tiled across the shape it made a diamond
    pattern.
  - `v5_lead_e` **s1226**: an edit of a crop with his face in it, "the strap of brass sleigh bells in the young man's
    left hand is gone; his left arm hangs straight down ... his empty left hand hangs relaxed by his hip", only the
    mask laid back, colour-matched (phase shift dx -5, dy 13): the coat's flecks run on across where the bells were,
    no edge at 1:1 or 2.5x; the sleeve hangs to a hand at the frame's foot. The small brass pin on his lapel, in the
    mask, went too. s1225 a blur; s1227 a ring on his finger; `v5_lead_ec` (the same from a cleared image 1) as
    clean, no better.
  - `v5_maint_bells2` **s1225** (the edit said again: "the same deep brown as her face ... nothing else hangs from her
    hand"): her left sleeve bends at the elbow to a fist at her hip on the loop of a dark strap, one row of bells.
    The hand came out maroon beside her lantern hand's brown; `recolour` moves it to that hand's hue at its own
    lightness (a*, b* 17.0, 10.2 to 6.4, 6.7): dark brown skin in shadow. s1226 a loop hanging beside the bells; s1227
    no hand; s1228 orange.
- Composed: `scripts/prop_pass.py compose --config config/prop_pass/verse_05_v4.json` →
  `assets/gen/stills/verse_05/verse_05_v4_s1225_pp.png`; `... verse_08_v5.json` →
  `assets/gen/stills/verse_08/verse_08_v5_s1228_pp.png`; reviews `review/m3/<out>.jpg`.
- `scripts/comfy_batch.sh m3_verse_plates45_measure 'for t in verse_04_v4_s1226 verse_05_v4_s1225_pp
  verse_08_v5_s1228_pp; do ... face_pass.py measure --take $t --draft --threshold 0.1 --letterbox --people 5 ...'`
  (27 s; GPU 0.9 Wh): five people and five faces on each, each face inside its own person;
  `review/m3/<take>_measure.jpg`.
- **Picks** (`config/picks.json`): verse_04_v4_s1226, verse_05_v4_s1225 (prop-passed), verse_08_v5_s1228
  (prop-passed). The v3 prop-pass configs of the three are marked retired; their takes stay. Sheet of the nine:
  `review/m3/verse_plates_pp2.jpg`.

## 32. 2026-12-15 — The face pass on the nine plates (GPU: SAM 3.1, FLUX.2)

- Human interventions 26: the nine plates approved ("much better, keep going"). Each caroler's head made again from
  their sheet hero and laid back inside their matte, production log 20's method, on the plates as picked.
- `scripts/comfy_batch.sh m3_fp_measure 'for t in verse_02_v3_s1225_pp verse_04_v4_s1226 verse_05_v4_s1225_pp
  verse_06_v3_s1226_pp verse_08_v5_s1228_pp verse_09_v3_s1225_pp verse_10_v5_s1225_pp verse_11_v3_s1225_pp
  verse_12_v3_s1228_pp; do p=${t%_s1*}; .venv/bin/python -I scripts/face_pass.py measure --take $t --draft
  --threshold 0.1 --letterbox --people 5 --config config/face_pass/$p.json || exit 1; done'` (36 s; GPU 1.5 Wh; UPS
  3.5 Wh): SAM 3.1 on the six plates not measured since their prop pass (verse 04, 05 and 08's from production log 31
  kept); five people and five faces on each, each face inside its own person; `review/m3/<take>_measure.jpg`.
- **Configs** `config/face_pass/<plate>_<v>.json` (new; the version-2 plates' `config/face_pass/<plate>.json` stay as
  they are): the drafts' faces renamed to the carolers left to right, checked on the measure images (verse 06's second
  figure, pale and silver-haired, is the maintainer: her olive jacket and patchwork scarf). Passes as before (the lead
  and ChatGPT at 0.60, the pilot and the twin at 0.75, the maintainer at both), named after the plate's version
  (`v3d60` ...) so that the items, `fp_<plate>_<caroler>_<v>d<n>`, do not replace the version-2 plates'.
  `face_pass.py crops` for each: 54 items in `config/stills.json`, no existing item changed.
- `scripts/comfy_batch.sh m3_fp_verse3 '.venv/bin/python -I scripts/stills.py <the 54 items>'`: 36-49 s each; 2171 s,
  GPU 295.5 Wh, UPS 419.4 Wh, peak 774 W (ONLINE; 17 failed UPS readings); lowest 32.1 GB RAM available, peak swap
  2.1 GB. `face_pass.py compose --config config/face_pass/<plate>_<v>.json` for each:
  `assets/gen/stills/<plate>/<take>_fp.png`, `review/m3/<take>_fp.jpg`. Shifts 0-5 px. Each person looked at before
  and after at about 2x, beside the maintainer's other pass:
  - Every face moved toward its hero; verse 06's maintainer, pale in the plate, now has her hero's dark brown skin.
    Lips closed or nearly, as the passes ask: the twin takes her hero's closed smile; verse 06 and 10's carolers, who
    sang in profile, now have closed mouths.
  - The maintainer's 0.75 pass reframed her on all nine plates (a round orange paper lantern beside her on most, an
    alley, a second face): her 0.60 pass is used everywhere.
  - Verse 04: the twin (s1225) lit orange, her mouth open on her teeth; ChatGPT (s1225) a glowing lantern spot painted
    under his chin, inside the fade rows. Again at seeds 1226 and 1227 (`m3_fp_verse3b`, 180 s; GPU 22.1 Wh; UPS
    31.9 Wh): **picks** twin s1227 (closed smile), ChatGPT s1227 (no glow, the plate's own light).
  - The twin's passes come out warmer and brighter than their plates (mean b* +9 to +12 over the face in verse 04, 08
    and 11): the passes' subject says "lit warmly from below by a paper lantern". `face_pass.py compose` now takes a
    person's `"tone"` [fl, fab]: the pass's mean Lab where it is laid back moves towards the plate's there, L by fl and
    a*, b* by fab, weighted by lightness (cv2 L 100 to 150). Unweighted, it turned her black hair navy; an affine RGB
    fit on the box around the face (prop_pass's colour_match) lifted the blacks and greyed the hair. The twin in verse
    04, 08 and 11 at [0.5, 1.0]: e.g. verse 04 L 169.6 -> 139.3, b* 22.3 -> 9.6.
  - Verse 08 and 11: a blue band across the crown of the twin's hair at 1:1, like a headband. Not the tone: the pass
    drew her head a little smaller than the plate's, and inside the plate's hair outline the pass's night background
    showed. Again at seeds 1226 and 1227 (`m3_fp_verse3c`, 194 s; GPU 24.1 Wh; UPS 34.9 Wh), each composed: **picks**
    s1226 for both, the hair filling the outline, black with snow in it.
  - Left: the pilot in verse 02, 04 and 08 warmer than his plate (b* +9 to +12), toward his hero's warm dark brown;
    verse 11's hazy band under the twin's scarf is the prop pass's (production log 28), there before the face pass.
    Verse 12's background van is plain white, no marks.
- **Picks** (`config/picks.json`): the four retakes above. `verse_10` corrected to `verse_10_v5_s1225`, the plate in use
  since production log 24 (the pick had stayed at version 2).
- `scripts/verse_clips.py` finds a verse's face-passed plate through `config/face_pass/<plate>_<v>.json` for its pick's
  version (all nine checked to exist). `config/verse_clips.json`: verse 02's hand-measured mouths, measured on the old
  plate (verse_02_s1227_fp), kept as `mouths_s1227` for round 3's composites; the new plate's come from its measure
  until measured by hand before its clips.
- Sheet of the nine: `review/m3/verse_plates_fp2.jpg`.

## 33. 2026-12-15 — The sets, the shirt and the nursery tag; the carolers' lips (GPU: FLUX.2, SAM 3.1)

- Human interventions 27: go on with the rest of M3. Nine set items (`docs/sets.md`, new; decisions 13) in
  `config/stills.json`, stage `sets`, a new style `set` (night, 35 mm, warm windows against blue snow light, nobody in
  the picture, no text, no logos): the street (2560x896, for the pan), the old house, the new house's frame, the side
  yard with the extension cord, the parcel shed, the hall, the pear tree with one lantern (`prop_lantern` as reference),
  the shirt on its hook, the nursery tag. Every sign, plaque and tag prompted blank; the hall without steeple or cross;
  the shirt empty, nobody in the hall. No existing item changed.
- `scripts/comfy_batch.sh m3_sets '.venv/bin/python -I scripts/stills.py --stage sets'`: 36 takes, 66-68 s each;
  1693 s; GPU 231.8 Wh, mean 492.6 W, peak 583.9 W; UPS 326.8 Wh, mean 689.1 W, peak 792 W (ONLINE; 7 failed
  readings); lowest 32.3 GB available, peak swap 2.1 GB. Sheets `review/m3/<item>_takes.jpg`; each pick looked at whole
  and at 1:1 wherever a sign, plaque, label, hook or lantern could be wrong. No people in any take; nobody wears the
  shirt.
- **Picks** (`config/picks.json`):
  - `set_street` s1225: the pan's order left to right, the old house with its porch columns and the tree, a blank
    sign, the shed piled with plain parcels and its own blank sign, the neighbour's cream house, the brick hall, the new
    house's frame. The hall's plaque there nearly blank at 1:1 (faint marks, a few pixels).
  - `set_old_house` s1228: thirteen lit windows, seven up and six down (the brief counts none: each a service, one in
    ten flickering in October), the plates' white-column porch, a clean roof (s1226's has a broken notch), the tree's
    roots heaving toward the path.
  - `set_new_house` s1228: a bare two-storey frame with its rafters, a work light, tarped lumber behind a chain-link
    fence. s1226 already has a sheathed roof (July's state). A small road sign with marks on the lamppost (cleared,
    below); s1227 has two and a notice in a window.
  - `set_neighbor` s1227: one orange cord from the neighbour's outlet across the snow and in at the propped window;
    s1226's and s1228's doubled and tangled.
  - `set_shed` s1228: the hanging sign blank, the parcels plain (the others' carry small white labels).
  - `set_hall` s1226: the only plaque blank at 1:1 (s1228's has an emblem and lines like text; s1225's and s1227's faint
    marks); the doors' glass clear.
  - `tree_g1a` s1226: its lantern hangs by its handle from a ring under the branch, a thin wire between; s1225's and
    s1227's float with nothing to a branch.
  - `shirt` s1225: empty on a hanger on the hook of the open door, the hall behind; s1226's collar label carries text.
    All four drew the sweat stains dark brown to black, which read as blood or soot (fixed below).
  - `nursery_tag` s1226: the largest blank tag, wired round the trunk with a twist, the lantern cut by the frame. All
    four have green leaves and pears along the top edge, and the tree is bare in December (G1a); s1226 the fewest
    (fixed below).
- **Fixes in code** (`scripts/set_fix.py`, new; `config/set_fix.json`), so each pick stays the picture it is:
  - Clears: a shape filled from around it (OpenCV TELEA), then with a sample box beside it, its own pixels mirrored
    about the edge they share, so the pole runs on and the night keeps its snowfall and grain (production log 31: a
    TELEA fill alone reads as a smooth blob). The new house's road sign, from the pole and snowfall above it; the tag's
    leaves in three hand-drawn shapes, two from the dark beneath them and the leaf over the trunk's edge from the bark
    below it, short of the lantern. Colour masks could not separate the leaves from the bark, nor the stains from the
    door's shadow and the floor.
  - The shirt's stains: inside a SAM 3.1 matte of the shirt, each pixel browner than a box of clean cloth (b* above by 3
    to 13) takes the cloth's hue, chroma scaled by the square root of L / L_like, its lightness mapped from [0, L_like]
    to [0.45 L_like, L_like]: a deeper shade of the shirt's own blue, the weave and grain kept. A floor on lightness
    first flattened the cores into painted blotches; 0.6 was faint. The collar label's marks, like a line of text about
    15 px wide, cleared.
  - Outputs `assets/gen/stills/<item>/<take>_fix.png`, the picks; `review/m3/<take>_fix.jpg`. Seen at 1:1: no seams.
- **The carolers' lips** (`scripts/face_pass.py lips`, new): SAM 3.1 "lips:8" on each verse plate's face-passed
  image (letterboxed, threshold 0.2), each measured face keeping the best detection inside it; "lips" and "lips box" in
  `assets/gen/face_pass/<take>/measure.json`, `review/m3/<take>_lips.jpg`. Eight found on each plate, five inside a
  face. All 45 checked on one sheet: each on the lips, the profiles in verses 06 and 10 included, where the drafts sat
  on the cheek (up to 38 px off). `scripts/verse_clips.py` takes a face's lips for its mouth (the breath puffs start
  there).
- `scripts/comfy_batch.sh m3_matte_lips '.venv/bin/python -I scripts/set_fix.py matte' '<face_pass.py lips --config
  config/face_pass/<plate>_<v>.json --threshold 0.2, for the nine>'` (38 s; GPU 1.5 Wh; UPS 3.2 Wh, ONLINE; lowest
  33.0 GB available): the shirt's matte, one mask; the lips.
- `scripts/verse_clips.py` for option 3 (decisions 14): an entry with neither "faces" nor "puffs" takes the
  defaults of both (`default_faces`, `default_puffs` in `config/verse_clips.json`, written with the clips' entry); a
  plate entry with "plate_mattes" keeps the plate's own mattes though it names its image.
- Nine state items added (stage `set_states`), made next (production log 34).

## 34. 2026-12-15 — The shirt: no spatter (CPU)

- Human interventions 29: the takes' stains read as blood. The pick's (s1225, recoloured in code to the shirt's own
  blue, production log 33) still had small scattered dark drops below the chest patches, and spatter is a blood cue.
- `scripts/set_fix.py` stain `"drops"` (new): inside a region but outside a box round the damp patches, small compact
  drops darker than the cloth round them (6 to 600 px, no longer than 4 to 1, filling a quarter of their box, more
  than 10 px inside the matte's edge) healed from round them (TELEA), before the recolour's result is written. A first
  try without the size and shape tests and the edge margin caught the shirt's outline, seams and collar and softened
  them. `config/set_fix.json`: region [800, 200, 1070, 745], keep [860, 210, 1025, 470]; 29 drops healed (3963 px).
- `.venv/bin/python -I scripts/set_fix.py fix shirt_s1225`: `assets/gen/stills/shirt/shirt_s1225_fix.png` (the pick),
  `review/m3/shirt_s1225_fix.jpg`, and the take beside the pick, `review/m3/shirt_s1225_fix_close.jpg`.

## 35. 2026-12-15 — The shirt: pit stains (CPU)

- Human interventions 30: the shirt needs pit stains to read as sweat. `scripts/set_fix.py` stain `"pits"` (new): at
  each armpit an oval of wet cloth (smooth noise on its radius, from `config/seeds.json` main: a ragged wet-to-dry
  edge), a full core fading to the edge with a faint dried line, inside the shirt's matte; lightness down by up to
  `pit_dark`, the hue moved part way to the cloth's (`pit_chroma`).
- Tries, each at 1:1 and at the frame's size: an even shape with a rim looked pasted on; darkest at the seam and fading
  out, natural but too faint at the frame's size; a fuller core and a ragged edge read, but a short upward radius gave
  both a flat top, a dark band across the upper chest, and at chroma x1.15 the pits looked dyed. Kept: ovals centred
  under the arms, `[[850, 318, 36, 66, 72, -6], [1033, 308, 28, 62, 70, 6]]` ([x, y, rx, ry up, ry down, angle]),
  `pit_dark` 0.5, `pit_chroma` 1.0; the right one on the body just inside the sleeve that hangs in front of it.
- `.venv/bin/python -I scripts/set_fix.py fix shirt_s1225`: the pick, `assets/gen/stills/shirt/shirt_s1225_fix.png`;
  production log 34's (chest only) kept as `archive/set_fix/shirt_s1225_fix_prodlog34.png`.
  `review/m3/shirt_s1225_fix_close.jpg`: the take, production log 34's pick and this one.

## 36. 2026-12-15 — The tree's states and the new house's (GPU: FLUX.2)

- Nine items (stage `set_states`; `docs/sets.md`): the tree's G1b-G1f and the new house in April, July, October and
  December, each an edit of its pick from noise: the pick as image 1 ("keep it exactly ... except for what follows"),
  for the tree the lantern (`prop_lantern`) as image 2, so it stays one tree and one house.
- `scripts/comfy_batch.sh m3_set_states '.venv/bin/python -I scripts/stills.py --stage set_states'`: 36 takes, 68-101
  s each; 3065 s; GPU 447.0 Wh, mean 524.8 W, peak 581.2 W; UPS 612.1 Wh, mean 722.3 W, peak 792 W (ONLINE; 31 failed
  readings); lowest 32.0 GB available, peak swap 2.1 GB. Sheets `review/m3/<item>_takes.jpg`.
- Every edit kept the camera, the framing, the house, the fence and the light. Seed 1226 returned the tree's G1a
  unchanged in all five states, and seed 1228 the house's frame in all four (half-finished in two): rejected.
- **The tree:** lanterns hang by their handles from the branches (checked at 1:1, a thin wire above most), each state's
  layout its own (each an edit of G1a). **Picks** G1b s1227 (seven at different heights), G1c s1227 (about thirty
  spread through the tree; s1225's crowd one side, s1228's sixty fill the frame), G1e s1228 (the biggest branch split
  from the trunk, its end in the snow, half the lanterns dark grey paper). G1d and G1f: no take bows its branches; the
  prompt kept "the same pear tree with its trunk, roots and branches". Version 2 of both: the trunk and roots kept,
  "its branches may move", every branch sagging in a deep curve (G1d), the branches over the house lying on the porch
  roof (G1f).
- **The new house:** seed 1225 is one house throughout: the April sheathing and the July roof share their openings,
  October and December are one finished house. **Picks** April s1225, July s1225. But the finished house has more
  windows than July's openings, and October's seven lit windows of thirteen are more than "some rooms". Version 2 of
  October and December: edits of the July pick, the windows fitted in its openings, two lit in October, all but one
  in December.
- The street (`set_street`, production log 33) was made before the buildings' picks, and on the sheet of the picks
  (`review/m3/sets_m3.jpg`) its old house, shed, hall and new house are other buildings than theirs: version 2 with
  the four picks as images 1 to 4, the new house a two-storey frame.
- Made after the verse clips (the GPU is theirs now): `scripts/comfy_batch.sh m3_set_states2 '.venv/bin/python -I
  scripts/stills.py tree_g1d tree_g1f set_new_house_10 set_new_house_12 set_street'`.

## 37. 2026-12-15 — The 13 verse clips (GPU: LongCat-Video-Avatar, SAM 3.1)

- Configs: `.venv/bin/python -I scripts/verse_clips.py v02_open v04_open v05_open v06_open v08_open v09_open v10_open
  v11_open v12_open v08_shout v09_shout v10_shout v12_shout` -> `config/lipsync_verse/<id>.json`. Option 3 on every
  opening (decisions 14): the lead sings on the lead stem, the pilot hums the bass (lips closed), the maintainer mouths
  the drum hits (`perc_syll`); the twin and ChatGPT are the base take's, on the backing stem. On the four shouts only the
  lead has a take of his own (decisions 15, an open choice for the human). Mouths from SAM 3.1's lips (production log
  33). Verse 2 is redone on round 3's plate (`verse_02_s1227`, out `verse_02/v02_open_v3`); round 1's `v02_open.json` is
  in git at 50c0c44.
- `scripts/comfy_batch.sh m4_verse_clips` (13 stages of `.venv/bin/python -I scripts/lipsync_faces.py --config
  config/lipsync_verse/<id>.json`): 14300 s (openings 1075-1968 s each, shouts 405-451 s); GPU 2133.9 Wh, mean 537.2
  W, peak 585.9 W; UPS 2814.8 Wh, mean 727.3 W, peak 792 W (ONLINE; 212 failed readings); lowest 22.1 GB available,
  peak swap 3.4 GB, peak VRAM 31.3 GB. No errors. Composites `assets/gen/lipsync/faces/verse_NN/<clip>/comp_s1225.mp4`
  (`_song.mp4` with the song).
- Breath puffs on the nine openings (`.venv/bin/python -I scripts/breath_puffs.py --config ... --video
  .../comp_s1225.mp4`, the configs' `copilot:bass:0.35`; 84 s, `log/render_logs/m4_verse_puffs.out`): 2 to 14 a clip
  (verse 2: 11, verse 4: 14, verses 9 and 11: 2), as the bass plays. -> `comp_s1225_puffs.mp4`, `_puffs_song.mp4`.
- **Review** (`review/m4/verse_clips_frames_{a,b,c}.jpg`, five frames a clip; `review/m4/<out>_comp_s1225_mouths.jpg`
  and `<out>_s1225_seam_<face>.jpg`):
  - Mouths (`scripts/mouth_drive.py`): the pilot's cavity s.d. 0.7-3.2 on every opening, closed as he hums; the lead
    17-50 where he faces the camera. The lead's 0.8 on verse 10 and the maintainer's on verse 6 are profiles, half the
    mouth window on the night sky: the sheet shows the lead opening on the line. Verse 12's opening is a drum break (the
    drums stem at 0.0008 RMS; `perc_syll` silent), so the maintainer rests there, as she should.
  - Seams (`scripts/lipsync_seam.py`, which now reads the config's `"out"` and writes to `review/m4/`): ghost means 8-33
    levels; the worst frames (the lead on verse 8's shout, 84; the maintainer on verse 5, 66; the lead on verse 6, 51)
    are clean at 2x: the base take's head sits a little aside, and the union matte covers it.
  - **Doubled props:** on verse 8's opening at 3.4 and 5.0 s, two strands of sleigh bells by the maintainer's right
    hand, the face take's in her hand and the base take's beside it. SAM's "person" matte leaves a held prop out, so
    where the hand sits elsewhere in the face take, the base take's copy shows. A new measure in `lipsync_seam.py`
    ("stray": outside the matte and off the other people, the two takes more than 40 levels apart in blobs of 60 px or
    more) flags it in every take: the bells, the lanterns' rims (a few px apart between takes), and big snowflakes. On
    verse 8's shout at 2.6-3.4 s the base take's copy of the lead's lantern shows under his coat, cut by a hard edge.
  - **Verse 9's opening:** from 1.8 s the base take puts an orange paper bag with a doodled face in front of the twin,
    who holds nothing on the plate (she is the base take's): the base take is rejected.
- **The fix** (`scripts/lipsync_faces.py`): with `"props"` in a face's `"matte"`, SAM 3.1 also tracks each prop word
  ("paper lantern", "sleigh bells"; `config/verse_clips.json` `"props"`, written into every matted face by
  `verse_clips.py`) through the base take and the face take (`<take>_s1225_props.npz`), and the props the person holds
  (over the first ten frames, touching that person's matte, widened by 10 px, more than any other's) join the union.
  The 13 configs, regenerated, differ from the batch's only by the prop words. The composites made without it are in
  `archive/lipsync/verse_NN/<clip>/comp_noprops/` (392 MB).
- **Verse 9's base again:** a config's base `"seed"` now retakes the base take alone (`lipsync_faces.py`,
  `lipsync_seam.py`; `verse_clips.py` writes it from a clip's `"base_seed"`): verse 9's opening on 1226, the next
  LongCat seed in `config/seeds.json`; its face takes stay seed 1225's.
- To run after the set remakes (`m3_set_states2`), as `m4_verse_props`: the same 13 commands; the takes and person
  mattes exist and are skipped, but for verse 9's base.

## 38. 2026-12-15 — The set remakes (GPU: FLUX.2)

- `scripts/comfy_batch.sh m3_set_states2 '.venv/bin/python -I scripts/stills.py tree_g1d tree_g1f set_new_house_10
  set_new_house_12 set_street'` (version 2 of each, production log 36): 20 takes, 68-233 s each; 2282 s; GPU 334.4
  Wh, mean 527.4 W, peak 581.1 W; UPS 451.9 Wh, mean 715.9 W, peak 846 W (ONLINE; 16 failed readings); lowest 28.8 GB
  available, peak swap 2.2 GB. Sheets `review/m3/<item>_v2_takes.jpg`, image 1 first.
- Seed 1226 handed back G1a unchanged again, in both tree states.
- **G1d** (August, overloaded, branches bowing): s1225 and s1228 turned the branches into a weeping willow's thin whips
  down to the snow ("drooping like a weeping willow" in the prompt); s1227 crowds some seventy lanterns in, the main
  branches bowed on the left, its twigs drooping too. **Pick** `tree_g1d_v2_s1227`: at 1:1 the lanterns hang among
  the twigs, few with their wire handle in sight, which reads at the frame's size in the storm's cuts (TM38-39); the
  twigs are more willow than pear.
- **G1f** (December, full again, bowing onto the roof): none. s1225 lines small lanterns along the porch, s1227 is a
  crowd on level branches, s1228 bends one branch to the snow (G1e's break, again). Version 3: the long branches over
  the porch bowed onto the porch roof's front edge, which the G1a framing shows at the top right, "thick and bowed,
  not drooping twigs".
- **The new house**, October and December: every take lit all six windows, however many the prompt asked for; the
  two items' takes are near-identical seed by seed. In s1227 the windows sit in July's openings (the gable end one up,
  one down; the long side two up, two down and the door): **picks** `set_new_house_10_v2_s1227` and
  `set_new_house_12_v2_s1227`, the lit house. October is "some rooms lit" (brief, N), so a darkening of four of the six
  windows in code was tried (`scripts/set_fix.py` "unlight": the glass, warm and bright, turned to dark glass): the
  sash bars went dark with it, the grain stippled the edges, and the window behind the work light's glare barely
  changed. Withdrawn; its outputs in `archive/set_fix/unlight_threshold/`. Instead `set_new_house_dark`, an edit of
  the October pick with no light on, from which October and December will take chosen windows, aligned and colour
  matched; the old house's window states (W) at M5 need the same.
- **The street:** s1225 matches the picks (the old house's centre gable and attic window, its porch and rows of lit
  windows, the shed and parcels, the low brick hall with a blank plaque, the two-storey frame); s1226's and s1227's
  old houses are other houses; s1228 hides the new house behind the hall. **Pick** `set_street_v2_s1225` (was
  `set_street_s1225`). It drew one blank sign, by the shed (npm's, SOLD 2020); the old house's (SOLD 2018) is added by
  a prop pass (`config/prop_pass/set_street.json`, a mask in its front yard in front of the porch steps;
  `scripts/prop_pass.py` now takes a config's own "preface" and "style": the pass's preface named people). The
  parcels it piled by the porch read as the shed's overflowing.
- Next on the GPU, after `m4_verse_props`: `scripts/comfy_batch.sh m3_set_fixes '.venv/bin/python -I scripts/stills.py
  set_new_house_dark tree_g1f pp_set_street_sign_c100'`.

## 39. 2026-12-15 — Held props and hands in the mattes, verse 8's shout again; the set fixes and the M3 sheet (GPU: SAM 3.1, LongCat-Video-Avatar, FLUX.2)

**The verse clips**

- `scripts/comfy_batch.sh m4_verse_props` (the 13 commands of production log 37; the takes and person mattes exist and
  were skipped): 2863 s (openings 197-305 s, shouts 59-65 s, verse 9's opening 747 s with its new base take); GPU
  233.6 Wh, mean 293.7 W, peak 583.3 W; UPS 366.1 Wh, mean 474.5 W, peak 801 W (ONLINE; 97 failed readings); lowest
  14.4 GB available, peak swap 3.6 GB, peak VRAM 31.2 GB. No errors.
  - Verse 9's base on 1226 (`base_s1226.mp4`) is clean: nothing in the twin's hands
    (`review/m4/verse_09_v09_open_base_s1226_frames.jpg`).
  - Props held, (base take, face take), per face: on verse 8's opening the pilot (0, 0), the lead (2, 2), the
    maintainer (3, 3); mostly (2, 2) elsewhere, with the lead on verse 6 at (0, 4) and on verse 10 at (0, 0).
  - SAM's "sleigh bells" mostly finds the lanterns, though, and lost the strand itself by frame 125 of verse 8's
    opening, where the base take's bells still showed beside the face take's. The composites with props alone are in
    `archive/lipsync/verse_NN/<clip>/comp_props/` (263 MB).
- **The growth** (`scripts/lipsync_faces.py`, `"grow"` in a face's matte, 40 px, written by `verse_clips.py` from
  `config/verse_clips.json`): frame by frame the union also takes what lies within 40 px of it, off the other people,
  where the base take and the face take disagree by more than 30 levels (smoothed), in blobs that touch the union:
  whatever the hand holds. The mean IoU in the report is now the person's own two mattes, before the props and the
  growth join. On verse 8's opening (in the foreground, 4 min): grown 325,302 px over all frames for the pilot,
  108,932 for the lead, 139,368 for the maintainer (IoU 0.885, 0.956, 0.948); one strand of bells at 3.4 s and at
  5.0 s, the lead's lantern whole.
- The other twelve recomposited with it on the CPU (`for id in ...; do .venv/bin/python -I scripts/lipsync_faces.py
  --config config/lipsync_verse/$id.json --composite-only; done`, `log/render_logs/m4_verse_grow.out`): 14:15 to
  14:48, no errors; grown 47,820 to 720,632 px a face. **It ran beside the GPU's `m3_set_fixes` and `m3_set_sign2`,
  two heavy jobs at once, against the memory plan**: lowest available 28.2 and 27.1 GB, the UPS at 909 W at peak.
- Breath puffs again on the nine openings (`.venv/bin/python -I scripts/breath_puffs.py --config ... --video
  .../comp_s1225.mp4`, `log/render_logs/m4_verse_puffs2.out`).
- **Review** (frame sheets, the seam and stray measures, an off-people check: where the composite differs from the
  base take by more than 40 levels off every base person and prop, widened 10 px):
  - **Verse 10's opening, the maintainer's ringed hand:** SAM gave it to the lead, who stands behind it, so the hand
    came from the lead's take and her sleeve from hers, with a dark notch at the wrist in every version. A matte's
    `"include"` (shapes in plate pixels, each with its own feather) now raises the face take's weight by hand and lifts
    the fade at an inner crop edge inside it; a clip's `"paint"` boxes are filled from their sides on every frame
    (OpenCV's Telea inpainting). Hard boxes first broke the lead's lapel at the box's edge (in
    `archive/lipsync/verse_10/v10_open/comp_include_hard/`; the composite before, `comp_grow/`); then the hand's box
    feathered 4 px, the fade lifted beside her lantern at her crop's right edge (x 789, where the other takes swing
    their copy of the lantern out to x 792), and the strip past it (x 789-798, y 600-720) painted: the hand whole, the
    lapel cross-fading, no second edge by the lantern.
  - **Verse 10's opening, the song:** its review copies (`_song.mp4`, `_puffs_song.mp4`) carried the lip-sync test's
    cut of the song (182.5-188.2 s, `config/lipsync.json`: same clip id, same file name) instead of this clip's
    (182.8-189.68 s): 0.3 s early and 1.2 s short. The picture and the takes were right (each face's drive is its own
    cut). `lipsync_faces.cut` now refuses a file of the wrong length; the test's cut is in
    `archive/audio_test/lipsync_v10_open_song_182.5-188.2.wav`; every verse clip's song cut checked.
  - **Verse 4's opening:** from 3.0 to 5.0 s the pilot's take walks two passers-by behind his head (a red hat, then a
    blue coat) that are in neither the plate nor the base take, and the growth took them in. It now stops above plate
    row 360 (`"grow_top"`), the frame's middle: on every plate the hands and what they hold are below it. Elsewhere
    the off-people check found the face takes' own people and, on verse 2, the new house's frame a few px aside behind
    the pilot (no new object).
  - **Verse 8's shout:** from frame 62 to the end (the last 1.2 s) the base take raises a lantern's rim at the bottom
    edge under the maintainer's bells, a third lantern in her hands; its composite is in `comp_grow/`. The base
    retaken on 1226 (`"base_seed"`).
- `scripts/comfy_batch.sh m4_verse_v08s_base '.venv/bin/python -I scripts/lipsync_faces.py --config
  config/lipsync_verse/v08_shout.json'` (the face take exists and was skipped): 368 s (the base take 264.3 s, its
  mattes 11.6 s, its props 23.0 s: three lanterns and four strands of bells); GPU 44.1 Wh, mean 429.6 W, peak 579.9 W;
  UPS 60.7 Wh, mean 649.2 W, peak 792 W (ONLINE; 3 failed readings); lowest 25.2 GB available, peak swap 2.2 GB, peak
  VRAM 31.1 GB. No errors. The lead's matte: IoU 0.973, props held (2, 2), grown 26,669 px. The new base is clean: one
  lantern in each pair of hands, the maintainer's bells in her other, nothing at the bottom edge, all five shouting
  together from frame 56.
- The other twelve recomposited with `"grow_top"` (the same loop, `log/render_logs/m4_verse_growtop.out`; the
  composites before in `archive/lipsync/<out>/comp_grow_full/`): 15:18 to 15:51, no errors; grown 1,243 to 576,192 px
  a face. The off-people check again: verse 4's upper half from 3,786 px at most to 13, verse 2's from 2,868 to 620;
  the rest as before. Verse 8's bells one strand, verse 10's hand whole. The check is a one-off measure, not in a
  script.
- Breath puffs on the nine openings once more (`log/render_logs/m4_verse_puffs3.out`): 2 to 14 a clip, as before.
- Seams again on all 13 (`log/render_logs/m4_verse_seam2.out`, the sheets in `review/m4/`): ghost means 3.8 to 27.6
  levels. The worst, the maintainer on verse 5 (80.5 at frame 139), is the base take's head open-mouthed beside the
  face take's, eyes closed; the composite shows the face take's head alone, clean at 2x. Verse 8's shout: ghost mean
  10, strays 20 px a frame (85 on the old base). Its mouths (`scripts/mouth_drive.py`): the lead +0.35 on the lead
  stem; the base take's four +0.27 to +0.48 on the backing, more on the drums, all shouting.
- **Review copies** (`.venv/bin/python -I scripts/verse_review.py frames reel`, new): five frames a clip in
  `review/m4/verse_clips_frames_{a,b,c}.jpg`, and `review/m4/verse_clips_reel.mp4`, the 13 clips in song order with
  the song (an opening's breath-puff copy), labelled for review only.

**The sets**

- `scripts/comfy_batch.sh m3_set_fixes '.venv/bin/python -I scripts/stills.py set_new_house_dark tree_g1f
  pp_set_street_sign_c100'`: 12 takes, 58-106 s each; 938 s; GPU 130.8 Wh, mean 501.6 W, peak 584.2 W; UPS 184.7 Wh,
  mean 724.2 W, peak 909 W (ONLINE; 7 failed readings; the CPU recomposite above ran beside it); lowest 28.2 GB
  available, peak swap 3.3 GB.
  - **Pick** `set_new_house_dark_s1227`: aligned with the October pick, every window dark, the sash bars white.
  - **Pick** `tree_g1f_v3_s1225`: G1a's framing kept, the lanterns resting on the porch roof's gutter (1:1). s1227
    and s1228 redrew the house; s1226 handed back G1a unchanged.
  - The sign (v1): s1228 is the best board, but the mask's feather cut its right edge. Version 2 widens the mask
    (`config/prop_pass/set_street.json`, `[620, 560, 940, 860]`).
- **Windows from the dark take** (`scripts/set_fix.py` `"relight"`, `config/set_fix.json`): one phase correlation over
  the whole image aligns the dark take with the lit pick (shift +0.18, -0.02 px, response 0.76; window by window it
  failed, responses near 0 and shifts up to 52 px, the glass lit in one and dark in the other); then, window by window,
  an affine colour fit on a ring round the box (residuals 2.5-4.2 levels) and a feathered paste. October
  (`set_new_house_10_v2_s1227_fix`, "some rooms lit"): four windows dark, the gable end's lower and the long side's
  upper right still lit. December (`set_new_house_12_v2_s1227_fix`, "mostly lit"): the gable end's upper window dark,
  five lit. Sheets `review/m3/set_new_house_1{0,2}_v2_s1227_fix.jpg`.
- `scripts/comfy_batch.sh m3_set_sign2 '.venv/bin/python -I scripts/stills.py pp_set_street_sign_c100'` (version 2):
  4 takes; 257 s; GPU 32.9 Wh, mean 461.2 W, peak 582.0 W; UPS 48.2 Wh, mean 700.2 W, peak 792 W (ONLINE; 1 failed
  reading); lowest 27.1 GB available, peak swap 2.2 GB. **Pick** `pp_set_street_sign_c100_v2_s1228`: a blank board
  hung from a post and arm, whole, in the old house's front yard toward the street; then `.venv/bin/python -I
  scripts/prop_pass.py compose --config config/prop_pass/set_street.json` -> `set_street_v2_s1225_pp` (shift 0, 0).
- **Picks** (`config/picks.json`): `set_street` -> `set_street_v2_s1225_pp`; `set_new_house_10` and `_12` -> their
  `_fix`; `set_new_house_dark` -> `set_new_house_dark_s1227`; `tree_g1f` -> `tree_g1f_v3_s1225`;
  `pp_set_street_sign_c100` -> `pp_set_street_sign_c100_v2_s1228`.
- **The M3 sheet** (`review/m3/sets_m3.jpg`) rebuilt from the picks: the street; the old house; the new house in five
  states (January's frame, April's walls, July's roof, October, December); the side yard and the cord; the parcel
  shed; the hall; the nursery tag; the shirt; the tree's six states, G1a to G1f. Every sign, plaque and tag blank.


## 40. 2026-12-15 — G1f falls onto the roof; the snaps in the drum stems (GPU: FLUX.2; the AudioSet tagger)

Human interventions 32.

**G1f**

- `config/stills.json`: `tree_g1f` version 4 (the camera tilts up a little; the whole tree has fallen over onto the
  house, its roots torn half out of the snow, its crown lying across the porch roof, lanterns on the roof and over its
  edge, the gutter bent) and a new item, `tree_g1f_wide`: the same, the camera pulled back across the yard so the whole
  porch roof is in the picture (TM73: "G1f wide"). Both are edits of the G1a pick, from noise, with the lantern.
- `scripts/comfy_batch.sh m3_g1f4 '.venv/bin/python -I scripts/stills.py tree_g1f tree_g1f_wide'`: 8 takes, 96-103 s
  each; 801 s; GPU 115.7 Wh, mean 519.0 W, peak 581.1 W; UPS 156.0 Wh, mean 697.3 W, peak 783 W (ONLINE; 8 failed
  readings); lowest 31.8 GB available, peak swap 2.2 GB, peak VRAM 30.6 GB. Sheet `review/m3/tree_g1f_v4_wide_takes.jpg`
  (G1a first, the pick framed).
  - v4: s1225 lays the tree across the porch roof but redraws the porch; s1226 hands back G1a unchanged (as in every
    tree state); s1227 draws a larger two-storey house; s1228's trunk leans into the porch and its crown goes in under
    the roof's edge.
  - wide: **pick** `tree_g1f_wide_s1225`. The root ball is torn out of the snow at the left and the trunk lies across
    the porch roof, the crown on the roof with lanterns heaped in the snow there. The gutter is bent down and its
    downspout pulled away. G1a's house is kept: grey-blue clapboard, white trim, porch posts, stone foundation. Nothing
    is written anywhere, and the lanterns are the prop's (1:1). s1226 is G1a unchanged; s1227 falls onto the roof too,
    but the house gains a chimney and a gable; s1228's trunk goes in behind the gutter with the crown above the roof,
    growing through it again.
- Picks (`config/picks.json`): `tree_g1f` (v3, which the human read as growing through the roof) removed;
  `tree_g1f_wide` -> `tree_g1f_wide_s1225`, G1f for TM71 and TM73 (decisions 16). `docs/sets.md` updated.

**The snaps**

- `scripts/snaps.py` (new; decisions 17): the AudioSet tagger scores 2-second windows of the drum and percussion stems
  every 0.5 s; the stems' onsets that sound like a snap (a click with almost nothing under 400 Hz, gone within 12 ms)
  are kept inside the snapping stretches. `.venv/bin/python -I scripts/snaps.py` (12 s on the GPU) -> `timing/snaps.json`.
  - The first rule ("Finger snapping" at least 0.2 and above every drum class) found only a few windows. Over time,
    "Finger snapping" is the top class in every window of verse 8 at only 0.08-0.17 (a 2 s window holds three or four
    snaps), and 0.76 at 125-127 s where they play alone. Rule now: at least 0.08 and the top class.
  - Stretches: 117.5-128 s (verse 8; by the onsets one snap on every beat, 0.59 s apart, from 116.6 s to 126.4 s),
    147-152 and 158-169.5 s (verse 9, in eighths), 214.5-218 s (verse 11), 238-242.5 and 251-254 s (verse 12); two lone
    windows (16.5-18.5, 40-43 s) with no click among their onsets.
  - In the verse clips: `v08_open` (TM30) 9 snaps, `v09_open` (TM46) 15, `v12_open` (TM66) and `v12_shout` (TM68) one
    each, at their edges. Verse 8's and 9's openings get a caroler who snaps; the wide shots in the other stretches
    will need one at M4.
- `.venv/bin/python -I scripts/snaps.py --stem` -> `audio/stems/derived/snaps.wav`: the drum and percussion stems,
  heard only round each of the 71 hits, as a drive for a caroler who snaps (drives "snaps" and "bsnaps" in
  `config/verse_clips.json`, production log 41).

## 41. 2026-12-15 to 16 — The masks, tracked; verse 6's lead line shared out; ChatGPT snaps, his arm drawn into the plate (CPU; GPU: LongCat-Video-Avatar, LTX-2.3, FLUX.2, SAM 3.1)

Human interventions 32, 33 and 34; decisions 18 and 19.

**Where the flagged ghosts came from** (strips of frames at 1-2x: base take, the old composite, the new; probes of
which matte and which alpha a pixel came from)

- TM30 (`v08_open`): behind the lead's ear, a second ear rim and a dark line down his neck. SAM gives the rim of the
  lead's ear to the pilot behind him (in the base's mattes and in both takes), so the pilot's take laid its own copy of
  the rim a few px right of the lead's take's ear.
- TM13 (`v04_open`): the pilot's take walks passers-by behind his head (a red coat at frames 76-88, a blue hat at
  114-122) that SAM did not find; the band round his head brought their edges in, and the pale door post behind him
  came and went with them.
- TM20 (`v06_open`): from about frame 150 the base's maintainer turns to the camera while her take stays in profile;
  the base's silver hair showed behind the take's head.
- TM49 (`v09_shout`), TM54 (`v10_open`), TM68 (`v12_shout`): where the lead's take holds his head differently from
  the base (higher on verse 9, further back on verse 10), the base's head showed round the take's: on verse 9 the white
  scarf of the man behind cut a notch into the hair, on verse 10 a pale second profile stood in front of his face, on
  verse 12 a piece of the pilot's white scarf flickered by the hair.
- TM62 (`v11_open`): each lantern went to whoever it stood against, not to the hand that holds it. The twin's lantern
  stands behind the maintainer's shoulder and was hers, so her take's copy of it was laid over the base's (smeared at
  frame 144); the pilot's and ChatGPT's had notched and doubled edges where a take's copy met the base's.
- TM08 (`v02_open`): two things. The translucent hand over ChatGPT's coat is in the base take itself (frames 10-44 and
  70-112, a hand gesturing beside the maintainer's lantern hand), and ChatGPT has no face take, so every composite
  kept it. Behind the twin, the pilot's take was laid over the edge of her hair, which his take draws elsewhere: a
  doubled hair edge (frames 100-132).
- Two first readings corrected: ECC on verse 8's lead found shifts of up to 12 px between the take's background and
  the base's, but with the props out of its mask the two agree within about 4 levels with no shift (it had locked on
  the lanterns, which the takes hold in different places); I said in human interventions 32 and to the human that the
  backgrounds slide up to 12 px: they do not. And tracking each take's person onto the base's (the shift that best
  lays the take's matte on the base's, searched per frame) would only have narrowed the strips nothing covers by
  10-25%: the takes differ from the base in pose, not position.

**The tracked composite** (`scripts/lipsync_faces.py`, a config's `"track"`; its docstring has the whole method)

- Each take aligned to the base by ECC on the background they share, a shift kept only where it clearly helps (by 1
  level and 15%, on at least a tenth of the frames).
- Behind each base person, the base itself from the nearest frame where the spot was clear (by twice the matte's
  widening: SAM leaves the fringe and the snow on the hair out of the base's matte, and they came back as hatching from
  other frames on verse 9). Where it never was: the take's own view, unless the take shows something there the base
  does not (round the hole), something that comes and goes against the take's own median (a passer-by), or a person
  behind whom the take draws elsewhere than the base does (verse 6's lead's take draws the maintainer 20 px left of her
  own take, a second silver head in the first try); else inpainted (OpenCV Telea) with the faces in front masked (the
  first try bled verse 10's lead's skin into the fill in front of his face).
- Then only the take's person and what it holds; the faces in front, and the base's own people standing in front
  (whose head starts 60 px or more lower in the frame: the twin, in front of verse 2's pilot), own the band round them;
  the band held at full strength round the take's person is never someone else's, nor a patch the base does not show.
- A prop is now the person's whose matte touches its top third most (a lantern's handle, where the hand is): of the 13
  clips this changes verse 11's maintainer (the twin's lantern no longer hers) and verse 2's (her own lantern now
  hers); `own_ids`, both composites.
- A clip's `"patch"` mends the base take first: verse 2's box round the stray hand, frames 9-46 and 68-115, comes from
  the clean frames either side, moved along ChatGPT's shift between them and blended by time.
- A matte's `"keep"` leaves the base as it is in a shape for some frames: verse 4's pilot, at his hat's left edge,
  frames 112-124, where SAM folded a strip of the blue-hatted passer-by into his matte.
- `--takes-only` (new) makes the takes and their mattes without the composite.
- Tests: copies of the eight flagged clips' configs with `"track"` and the composite named `tcomp`, `--composite-only`,
  one after another on the CPU (3.5-5 min and up to 5 GB each), each flagged spot checked in strips after each round.
- Against the memory plan: while the first round of eight ran I saved a docstring-only edit to `lipsync_faces.py`,
  which each run loads at its start. No change of behaviour; every later edit waited for the runs to end.

**The GPU batch `m4_parts_snap`** (22:07-22:36, 29 min): `scripts/comfy_batch.sh m4_parts_snap '<lipsync_faces.py
--config config/lipsync_verse/v06_open.json --takes-only>' '<... x_v08_snap_b.json --takes-only>' '<...
x_v08_snap_bs.json
--takes-only>'`; GPU 246 Wh (mean 504 W, peak 586 W, 32.1 GB VRAM), UPS 329 Wh; lowest available RAM 20.0 GB, swap
2.7 GB at peak; 36.6 GB available after the stop (`log/render_logs/m4_parts_snap*`). Verse 6's three part takes
(chatgpt_part 277 s, gemini_part 222 s, claude_part 293 s) and verse 8's two snapping takes (about 300 s each), each
with
its mattes and props.

- Verse 6's ChatGPT and twin sing only in their parts (contact sheet of frames 20-220 with song times).
- Verse 8's snaps: neither LongCat take snaps. With the prompt alone (`chatgpt_snap_b`) and with the snaps added to
  the drive (`chatgpt_snap_bs`, which differs from the other by 2 levels on average), ChatGPT's free hand stays at his
  chest in a loose pointing shape and drifts; no thumb-and-finger flick on any of the nine hits (frames 51-169, every
  frame checked from 44 to 99), and from frame 126 it is out of the crop. Not composited: judged on the takes
  (`review/m4/snap_test_v08.jpg`).

**Found in the final recomposite, and fixed**

- Verse 5 (`v05_open`, TM10-11): a pink stroke over the maintainer's coat beside the lead's lantern hand, frames
  96-132, which the old composite did not have. Not a prop: the maintainer's fill behind her (stage 2) took the lead's
  moving hand from other frames. The faces are laid back to front by how low each head is, so the shorter maintainer
  was laid in front of the lead; he stands in front of her, his lantern hand across her coat. Checked on every opening
  by which faces' mattes touch and by eye: verse 10 has the same order wrong (his ringed hand and lantern across her
  coat); verse 4's two only touch at their coats' edges, side by side; verse 6's and 11's orders hold. A clip's
  `"order"` in `config/verse_clips.json` (`verse_clips.py`) now lays the lead last on verses 5 and 10. A convex-hull
  test of who covers whom was tried first and rejected: heads and shoulders fill each other's hulls, and it put the
  pilot in front on verse 5.
- My first reading of that stroke was wrong: I took it for the take's props (the maintainer's take's own reading of who
  holds what gave her the lead's lantern), stopped the run (after v02, v04, v05 and v06) and made the face take's props
  follow the base's (`matched_props`: a take prop is its person's where the base prop it lies over most is; else as
  before). That rule stays, as it is right on its own: on verse 5 the maintainer's take no longer claims the lead's
  lantern (prop 0), on verse 6 the lead's take no longer claims the maintainer's (props 0 and 6); every other clip's
  sets are unchanged, so v02's and v04's new composites stand. The stroke stayed, which is how the order was found.
- Verse 6 (`v06_open`, TM20): the twin's lantern hangs from her glove, but its top edge lies against ChatGPT's coat,
  and the top-third rule gave it to him; with the parts, his take would have drawn it. A clip's `"hold"`
  (`{face: [[x, y]]}`) gives the base props under a point to that face and no other: base props 2 and 5 are the twin's.
  A rule by the hand over the handle's top centre was tried on all 13 bases first: it fixes verse 6 but moves props on
  four clips already checked (v02, v10's two, v12), so the one clip says so instead.
- Verse 6's lead: his part take (`claude_part`) leans some 60 px left of the base between his parts (frames 100-180),
  more than the ECC shift follows (-24 to +12 px); the fill where the base's head was, which the base never shows
  clear, smeared, with red flecks (frames 150-172), and the take drew a bare hand holding a lantern he does not hold
  at its crop's edge, over the maintainer's gloves (frames 100-180). Every face prompt says the caroler holds a lantern;
  verse 6's lead holds none. Two new takes with a prompt without it (`face_prompt_bare`, his hands at his sides), one
  also standing still with his head steady (`x_v06_lead_b`, `x_v06_lead_bs`).
- The run log: I stopped the recomposite twice, each time by its process ids, to change something it had not reached
  (the props rule; the order). The second stop left one `v08_open` run orphaned, started as its loop died; I stopped it
  too and restarted the loop from verse 5 (`log/render_logs/m4_verse_track.out` has the three starts). Configs were
  regenerated only while no run was reading them.

**Someone who snaps, again: LTX-2.3 image and audio to video** (`scripts/ltx_take.py`, new)

- `scripts/ltx_take.py --config config/lipsync_verse/<id>.json`: for each face marked `"engine": "ltx"`, an LTX-2.3
  take of its crop of the plate with the face's drive as its frozen audio (the graph after `../chapter-one`'s
  `clips.py`, with the audio encoded and held by a zero noise mask; the distilled fp8 checkpoint, 8 steps, CFG 1,
  euler_ancestral, linear_quadratic; the next 8k+1 frames after the clip; sides in multiples of 32, so
  `verse_clips.py` picks the crop's scale from 2x, 1.5x, 1x for it). Its mattes and props come after, from
  `lipsync_faces.py --takes-only`, which keeps a take that exists. Every prompt in `log/prompts/lipsync/`, a row each in
  `log/prompts/lipsync.md`.
- The GPU batch `m4_lead_snap` (23:54-00:09, 856 s; GPU 112.6 Wh, mean 473 W, peak 584 W, 31.9 GB VRAM; UPS 153 Wh;
  lowest available RAM 21.8 GB, swap 2.3 GB; 36.6 GB available after): verse 6's two new lead takes (`claude_part_b`
  296 s, `claude_part_bs` 297 s) and the first LTX take, `chatgpt_snap_l` (28 s: the usual face prompt on a crop
  round his whole figure, driven by the backing and the snaps), each with mattes and props.
  - `chatgpt_snap_l`: rejected. It dropped the two carolers in front of him by frame 36, floated a lantern up to his
    face and never snapped (frames 0-176 every 12th, 116-170 every 2nd).
- Then a crop given by hand (`"crop"`, `"scale"` in a face of `config/verse_clips.json`: his head, shoulders and the
  space beside his face, `[305, 40, 561, 424]` at 2x), a prompt for LTX (`face_prompt_ltx`: a medium close-up, the
  carolers in front named so the take keeps them) and the snap spelled out (`snap_close`, `sing_snap_close`). The
  batch `m4_snap_ltx` (00:09-00:12, 167 s; GPU 13.4 Wh; UPS 21.9 Wh; lowest available RAM 26.2 GB; 36.5 GB after):
  - `chatgpt_snap_l2` (sings and snaps, driven by the backing and the snaps; 23 s): his hand comes up open beside his
    face and its fingers bend a little on the hits (frames 49-52, 63-67, 123-127, 137-141): too slight to read.
  - `chatgpt_snap_l3` (snaps only, driven by the snaps alone; 21 s): on each of the nine hits his middle and ring
    fingers fold down onto his palm and back, in time (frames 64-68, 78-83, 93-97, 107-111 for the hits at 66, 81,
    95, 110; every frame from 60 to 115 checked); between hits the hand opens flat. Composited (`comp_snap_l3`): the
    raised hand lies over the house front beside his head, over no one. **Verse 8's opening (TM30) takes it**, as
    `chatgpt_snap_l3` in `v08_open`'s faces. He no longer sings the line: his drive is the snaps.
- Verse 9's opening (TM46), the same way: `chatgpt_snap` on `[752, 80, 1008, 464]` at 2x, the twin named in front
  (`"front"` in the face, now a field of `face_prompt_ltx`). The batch `m4_snap_v09` (00:39-00:41, 92 s; GPU 6.8 Wh;
  UPS 8.9 Wh; lowest available RAM 27.2 GB; 36.6 GB after). Verse 9's snaps are eighths, 15 of them; his fingers
  fold on six (frames 39, 54, 69, 114, 129, 159, about every other one, on the beat) and the hand stays open and still
  from 70 to 108 and from 135 to 155; folding, it passes through a thumb-and-little-finger shape for a frame or two
  (110-112, 157-161). The twin in front of him turns down and changes in the take, outside his matte. Kept, and
  flagged for the human: it can read as a raised hand more than a snap.
- A third prompt, the hand held in a pinch, thumb to middle finger (`snap_pinch`; `x_v08_snap_p`, `x_v09_snap_p`;
  the batch `m4_snap_p`, 00:41-00:45, 223 s; GPU 17.3 Wh; UPS 26.8 Wh; lowest available RAM 21.4 GB; 36.4 GB after):
  rejected. Verse 8's holds a thumb-and-finger ring in front of his face the whole clip; verse 9's opens the palm
  again, folding only at 128-140 and 156-164.

**Verse 6's lead, laid where the base's stands** (`"follow"`, a face matte's, in px)

- The two new lead takes against the base, by the head's x and the person's overlap every 8th frame
  (`claude_part` / `_b` / `_bs`): mean offset 35.5 / 25.5 / 23.2 px, up to 69 / 64 / 70 px; overlap 0.79 / 0.83 /
  0.85. All three stand still where the base's lead leans towards the others (frames 8-100 and 230-250) and back: the
  first take's lean was not the whole story. On verse 6 the lead's person moves where his takes do not, so here the
  tracking is of the person, not only the background (the reading above still holds for the eight
  flagged clips, whose takes differ in pose).
- `"follow"`: per frame, the shift that best lays the take's person on the base's (overlap, at quarter scale, within
  that many px across and half as many up and down; median of 9 frames, then a Gaussian of 4), applied to the take's
  person only when it is laid: the fills behind stay aligned on the background. On `claude_part_bs`: -64 to +3 px
  across, -12 to +4 up and down; overlap 0.85 -> 0.94 (lowest 0.83). Verse 6's lead takes `"follow": 64`.
- What the shift brings in from outside the take's crop: the take's edge, repeated, laid as a flat dark band at the
  frame's left edge (frames 150-250, up to 64 px wide); now the base's own person there, and elsewhere the composite
  as it stands, so nothing of it is grown in.
- The pick: `claude_part_bs` (no lantern, hands at his sides, head steady), which drifts least and leaves the lean to
  "follow"; the smear behind his head and the bare hand over the maintainer's gloves are gone (frames 100-200 at 0.6-1x,
  against the first take's composite). Both B takes composited with "follow" first (`comp_lead_b`, `comp_lead_bs`); the
  lips and head the same at 0.65x.
- A crimson collar under the lead's chin, frames 158-178: in the maintainer's take, not the lead's (red pixels per
  frame in each take's crop; hers from 160, in none of her take's mattes), taken into her layer by her matte's 40 px
  grow band. A `"keep"` box first (the base as it is) left the base's own coat collar there in fragments. Now a matte's
  `"drop"` (the same shape and frames as `"keep"`) never uses what the take shows there, behind her or grown into her:
  rect 340-402 x 326-414, frames 154-182.

**Verse 9's shout (TM49): the arc above the lead's hair**

- The first recomposite drew a grey arc above the lead's hair, frames 30-60. The fill behind him was inpainted from
  round it, the take's own dark hair included (the inpaint's mask kept off only the faces in front); now the take's
  own person is masked too, as it is laid over the fill next (all clips). That lightened the arc but left it (a test,
  `tcomp6`): SAM leaves the fringe of the base's hair out of the base's matte, and the hole behind the lead never
  reaches into the pilot behind him, a base person with no face take, so the fringe stayed as a ring on the pilot's
  white scarf.
- A matte's `"reach"` (`[[x, y], ...]`) names base people behind it, without a face take, whose edge its hole may
  reach into, as into a face's behind it: `v09_shout`'s lead, the pilot at (392, 240). The arc is gone (frames 30-58,
  2.2x).

**The recomposite** (CPU, `log/render_logs/m4_verse_track2.out`)

- All 13 clips again with every change above, one after another (00:45-02:17), each clip's old composite first moved
  to `archive/lipsync/<out>/comp_track_try3/`. Stopped once (by its process ids) while the GPU ran and restarted with
  `"drop"` and the follow edge fill; the restart notes are in the run log. Verse 6's keep-box composite went to
  `archive/lipsync/verse_06/v06_open/comp_keep_try/`. Checked by strips: behind TM30's lead clean; TM49's arc gone;
  verse 6 as above. Not yet re-checked in their final versions: TM08, TM13, TM54, TM62, TM68, verse 5 and 10.

**Start stills for the snapper, and the snapper rejected**

- `scripts/snap_start.py` (new) cuts his crop and an inpaint mask beside his face (`assets/gen/snap_start/`), for a
  FLUX.2 start still with his hand raised, side-on, thumb to middle finger: `config/stills.json` items
  `snap_start_v08_open`, `snap_start_v09_open` (512x768, denoise 1.0, 4 takes). `scripts/comfy_batch.sh m4_snap_start
  '.venv/bin/python -I scripts/stills.py snap_start_v08_open snap_start_v09_open'` (333 s; GPU 41.6 Wh; UPS 57.8 Wh;
  lowest available RAM 32.4 GB). s1227 best on both (a raised pinched hand); the others crossed fingers or glowed
  orange. The first launch refused to start: my own command line held the text the batch script's guard looks for
  (`m4_snap_start_refused.out`).
- `ltx_take.py`: a face's `"start"` replaces the plate crop as the first frame. `m4_snap_k` (118 s; GPU 9.3 Wh; UPS 15.0
  Wh): `x_v08_snap_k`, `x_v08_snap_kb`, `x_v09_snap_k`, `x_v09_snap_kb` from those stills. Verse 8's k holds a still
  pinch; the others open into a palm.
- The human, on the snapping takes so far (l2, l3, verse 9's, p, k, kb): "uh none of these are reading as snaps"
  (human interventions 33). The snapper came out of `v08_open` and `v09_open` (back to the default faces) and the
  recomposite above has none.

**The human's own snaps as the hand's motion** (`scripts/snap_guide.py`, new; human interventions 33)

- The human filmed their own snaps (a handheld selfie, 4K HEVC, 19.1 s): copied to `assets/human/snap_ref/`, git-ignored
  with everything under `assets/human/` (`.gitignore`). Only the hand's edges and matte reach a take; the face never
  reaches the video. Snaps found by optical flow every 0.57-0.6 s from 6.35 s, about 22.
- The guide: Sugar Push's LTX-2.3 IC-LoRA graph (`~/Projects/sugar-push/scripts/m4_look.py`, read for method) with the
  union-control IC-LoRA (`ltx-2.3-22b-ic-lora-union-control-ref0.5.safetensors`) and `LTXVAddGuide` on a video of
  edges, with an attention mask where the guide holds. `ltx_take.py` takes a face's `"guide"`; `verse_clips.py` passes
  it. Canny in OpenCV (the controlnet aux pack is not installed).
- `snap_guide.py prep` (frames at 540x960, YuNet faces) -> `hand` (SAM 3.1 "hand", on the GPU) -> `build`: the clip
  steadied on the chalkboard behind the human (ORB, the face and hand masked), the snaps found (flow), each retimed
  onto a hit of the clip (`timing/snaps.json`), the hand's edges inside its matte moved onto his hand (a similarity
  transform: the face's `"hand"` centre and size, `"angle"`), faded in over `"ramp"`; writes `<face>_guide.mp4`,
  `_guide_mask.mp4`, `_guide.json`, `review/m4/snap_guide_<id>.jpg`.
- First clip (`snap_ref`): the face greyed before SAM (a box, then an oval, then a second pass sparing the first's
  hand: `m4_snap_hand`, `m4_snap_hand2`, 44 s each, GPU about 3.1 Wh each); the oval still clipped the fingers under the
  chin (the human: "that's mask is still covering my hand a bit"). Take `x_v08_snap_g` (`m4_snap_g`, 45 s; GPU 3.3 Wh):
  the back of the hand at the chest, turned 90 degrees to stand beside his face, read as a bunched fist; the human:
  "the angles are far too different for them to match correctly".
- The refilm (`snap_ref2`, 17.0 s, the hand raised toward the camera; the human: their face need not be hidden): whole
  frames to SAM (`m4_snap_hand3`, 47 s; GPU 3.3 Wh); SAM split the hand into two objects for the first second, so the
  matte is their union, largest piece per frame. 22 snaps: 2.64 3.14 3.78 4.38 4.98 5.62 6.22 6.82 7.39 8.13 8.60 9.43
  9.84 10.37 11.07 11.84 12.45 12.88 13.49 14.69 15.29 15.83 s (even every 0.6 s from 3.14 to 7.39); verse 8 uses 1-9.
  Steadying: at least 518 inliers, median 733; the camera moved about 2 px. Fixes on the way: the flow inside the
  matte missed the blurred flick frames (5 snaps found; now whole rows, 21-22); empty mattes on flick frames gave a NaN
  centre (now medians over frames whose matte is over 2000 px).
- Take `x_v08_snap_h` (`m4_snap_h`, 46 s; `m4_snap_h_mattes`, 66 s; composite on the CPU): motion peaks within a frame
  of all nine hits, but the start still's side-on pinch against the guide's front-on hand gave him a second thumb from
  frame 63 (the human: "he has two thumbs in this take").

**snap_i: the start frame from the guide's own hand**

- `snap_start.py paste`: the guide's first hand (`<face>_guide_first.png`) laid over his, his old hand cleared (from the
  plate crop, not Telea, which smeared his cheek), its colour matched in Lab (lightness mean and spread and colour
  mean only: the full transfer overshot to yellow and pink), his face protected; then FLUX.2 redraws it as his own at
  0.6 / 0.75 (`snap_paste_chatgpt_snap_i_d60`, `_d75`; `m4_snap_paste`, 229 s; GPU 28.0 Wh; UPS 39.1 Wh). Picked d75
  s1225 (one hand's digits, the pose kept); 1226 and 1228 flat and orange, d60 s1227 dark, d75 s1226/s1227 a changed
  pose.
- `lipsync_faces.py start_seeds`: SAM's take mattes start from the start frame where it differs from the plate, so his
  raised hand is his from frame 0 (the first composite showed the plate's lowered arm to frame 24; archived
  `archive/lipsync/verse_08/v08_open/snap_i_plate_seed/`). `m4_snap_i` (102 s; GPU 8.1 Wh), `m4_snap_i_mattes2`.
- snap_i: the thumb under the middle finger, the flick at 109, closed at 110, the thumb back by 114; no second thumb;
  peaks on eight hits (the first 4 frames early). The human: "Yes, but the hand is positioned weirdly relative to the
  jacket - it looks like his arm is absurdly short".

**snap_j to snap_j5: a forearm**

- `paste` gained a sleeve painted from his coat's colour (`"sleeve"`, `"upper"`: polys, shading, grain, a shadow),
  `"clear_poly"` (his hanging arm cleared to the background row above, carried down), `"hand_from"` (the hand from an
  earlier still), and everything kept off the people in front (`front_of`, the plate's mattes); a new step `arm`
  writes a mask for FLUX.2 to redraw the painted arm at 0.85-0.95 with the hand held (`"arm"`). Every refactor was
  checked by rebuilding the earlier pastes (0 px changed).
- j (a forearm straight up his side; `m4_snap_paste2`, 275 s; GPU 33.3 Wh): the human, "From the stills, the angle still
  seems a little harsh". j2, j3 (the elbow out behind the woman's hair, slants of about 54 and 60 degrees;
  `m4_snap_paste3`, 252 s; GPU 31.2 Wh): "None of them drew right unfortunately but the geometry would otherwise make
  sense". The arm redrawn (`m4_snap_arm`, 435 s; GPU 56.4 Wh: j2 d85/d95, j3 d90; good: j2 d85 s1226, j2 d95
  s1226/s1228, j3 d90 s1226; a ghosted patch and a black band rejected): "Much better, but it still needs to re-angle
  the upper arm too, which would expose the background behind him a little". Takes j2 and j4 (`m4_snap_j2`,
  `m4_snap_j4`, 100 s each; GPU 7.8 and 8.0 Wh) not sent: LTX zoomed in on him, j4 from 1.033 to 1.214.
- The zoom: snap_i's and the pick-3 take crept in by 31% and 21%, which the composite (shifts only) cannot take out.
  `ltx_take.py` `"end"`: the last frame guided back to the first (`LTXVAddGuide` at frame -1); `snap_guide.py`
  `"hold"`: the hand's slow drift (it sank about 25 px) taken out of the guide, the snapping kept; and
  `scripts/steady_take.py` (new): each frame held to frame 0 on the background outside the guide's mask (AKAZE,
  RANSAC similarity, median of 3), the mattes and props warped with it, the raw take kept as `_raw`.
- j5 (the upper arm swung out, a strip of pillar and night at his side): the first eight arm redraws painted coat back
  into the gap (`m4_snap_arm2`, 306 s); with the gap kept out of the mask (`"keep_clear"`, `"edge"`) all eight kept it
  (`m4_snap_arm3`, 308 s; GPU 38.8 Wh): picked d90 s1228 (a buttoned black shirt cuff). Take `m4_snap_j5` (100 s; GPU
  8.2 Wh): steadied to scale 1.000 and under 1 px; composite IoU 0.889 (snap_i 0.731); peaks within a frame of seven of
  nine hits (the first 4 early, the last 3). The human: "Much better placement and hand wise, but the arm is too
  narrow" (55-68 px against a sleeve about as wide as his hand, about 90 px).

**snap_j6 to snap_j8: the wider arm, and verse 8's opening takes it for now**

- j6 (`x_v08_snap_j6`): the sleeve widened to about 90 px, the upper arm leaving his shoulder (`m4_snap_arm4`, 302 s;
  GPU 38.3 Wh; picked d90 s1226); take `m4_snap_j6` (100 s; GPU 8.2 Wh): steadied, scale 0.932-1.000, up to 26.1 px of y
  taken out; composite IoU mean 0.886, min 0.856; peaks within a frame of six of nine hits (the first 4 early, the
  last 3). The human: "Much better, just clean up the masks around him and Gemini".
- j7 (`x_v08_snap_j7`, the same take): `lipsync_faces.py` matte `"over_ring"` (2 px: the band a face's matte grows
  into round the people in front, which drew Gemini 4-6 px inside the take's drawing of her) and `"close"` (10 px: the
  gap between his take and the faces in front closed from those faces' own mattes, dilated 4, his rim repainted by
  Telea where it meets them). Tried and archived: the ring alone (`comp_snap_j7_ring_only/`), a close limited to the
  base's people in front (a 1 px seam, `comp_snap_j7_close_seam/`). `m4_snap_j7_comp`, `_comp2`, `_comp3` (CPU). The
  human: "There's a little of his sleeve left over next to his torso".
- j8 (`x_v08_snap_j8`): the forearm re-angled out to an elbow behind Gemini's head (`m4_snap_arm5`, 305 s; take
  `m4_snap_j8`, 99 s): IoU mean 0.852; the human: "Now it's reading as disconnected; just go back to the previous one
  and keep going for now". Archived `comp_snap_j8_close2/`.
- `v08_open` took j7 (snap_j6's take, over_ring 2, close 10, the default puffs; `m4_v08_snapper`, 384 s, CPU); the
  composite without a snapper archived to `archive/lipsync/verse_08/v08_open/comp_no_snapper/`.

**Verse 9's composited arm (snap_q to snap_r)**

- q (`x_v09_snap_q`): his crop `[700,70,1020,470]` at 2.4 (his eyes 64 px apart, as verse 8's); verse 8's geometry
  moved by [122, 53]; `snap_start.py` step `crop`, paste `"hand_from_at"` (j2's hand, moved) and `"fill_col"` (his
  hanging arm cleared to the background just left of it, row by row). Guide: 22 snaps found, 15 used from snap 1 onto
  hits 1.56-6.66 s, 0.3 s apart, so the human's 0.6 s snaps run about twice as fast; hold drift at most [9.1, 22.6] px.
  The q stills (`m4_snap_q_stills`, 393 s; GPU 52.4 Wh) cut the forearm off flat at the elbow, with no upper arm (archived to `archive/stills/`).
- q2 (an elbow rounded in, the upper arm back to the shoulder; `m4_snap_q2_stills`, 394 s; picked d90 s1228; take and
  composite `m4_snap_q2`, 502 s; GPU 13.9 Wh): 13 of 15 hits within 1.5 frames. Composite rejected: experiments did not
  inherit the clip's base seed, so it was laid over the 1225 base with the twin's orange paper bag (`verse_clips.py`
  fixed: the earlier verse 9 experiments k, kb, p were on 1225 too), and the crop ended at y 470 so the base's hanging
  hand showed below his raised arm (`archive/lipsync/verse_09/v09_open/snap_q2_base1225_crop470/`).
- q3 (the crop to y 630, the paste from q2's still; `m4_snap_q3`, 560 s; GPU 18.5 Wh): 11 of 15 within 1.5 frames. The
  human: "No, the size is way off compared to his other arm and it's also reading disconnected" (his hanging arm is
  about 290 px shoulder to wrist and 47 px wide; q3's raised arm 70% as long, 80% as wide). Archived
  `snap_q3_small_arm/`.
- r (`x_v09_snap_r`): the upper arm from the shoulder seam (131 px, 46 wide), the elbow beside his waist, the forearm
  forward to the hand at his chest. Stills `m4_snap_r_stills` (440 s; GPU 58.2 Wh): a dark rim round every hand
  (verse 8's hand brought its night background; `hand_from_erode` 2 and the arm's `hand_ring` 4; archived
  `archive/stills/snap_r_dark_rim/`), again (`m4_snap_r_stills2`, 440 s; GPU 58.9 Wh): picked d90 s1225. Take
  `m4_snap_r` (569 s; GPU 19.0 Wh): 12 of 15 within 1.5 frames. The maintainer's matte grow took his new elbow and cut
  it square; a face's grow now never takes a person a face behind has laid (alpha over 0.5)
  (`comp_snap_r_grow_over_elbow/`; `m4_snap_r_comp`). The human: "much better, but check the masks especially to the
  right of him and the background layer below him".
- The masks (`m4_snap_r_comp2_fail` to `m4_snap_r_comp6`, CPU): matte `"keep"` on his right sleeve; a new matte
  `"still"` (a still laid inside a shape in every frame; first named `"hold"`, which clashed with the clip's `"hold"`
  and stopped the run with an IndexError), as a rect, then a poly following his forearm's underside (`shape_mask`
  gained `["poly", ...]`), then lifted per frame as the forearm rises (`still_weights`, `"lift"`); `snap_start.py`
  paste `--variant`, `"bg_only"` and `heal()` (below the porch, the plate's own background where it shows one, and a
  normalized convolution of the plate's background with the grain from 105 rows down where a person was). Each step's
  composite archived (`comp_snap_r_masks1/` to `comp_snap_r_masks4_lift/`; the heal tries in `archive/snap_start/`;
  one rejected heal image was removed rather than archived, a slip). Flicker over the base's own, first to last: his
  right strip 2790 -> 401 px, below the elbow 5176 -> 1312, under the forearm 1330 -> 491; the step across his crop's
  bottom row 36.2 -> 16.1 levels. Sent `review/m4/snap_r_masks.jpg`, `snap_r_masks_v09.mp4`.
- The human: "I don't think this approach of re compositing the arm is working at all, they've all looked unnatural to
  some extent. It's probably worth just remaking the plates with the arm in the right place to begin with and try
  again." (human interventions 33). Composited arms are a rejected approach (decisions 19): their code stays in the
  scripts, their outputs went to `archive/`.

**The snap plates: his arm drawn into the final plates** (human interventions 33, 34; decisions 19)

- Two cuts need it: TM30 (`v08_open`, 9 hits from 118.1 s; the last two in "eight hours a-waiting", G8's words, so TM30
  runs to its clip's end) and TM46 (`v09_open`, 15). The other 47 of the 71 hits fall on shots with no carolers. The
  shouts (TM35, TM49) keep their plates.
- The hand reference: frame 86 of the refilm (the guide's held pose before its first snap), cut from the 4K original by
  its SAM matte (the union, its largest piece, grown 15 px at 4K, feathered 3), the rest grey:
  `assets/gen/snap_plate/snap_hand_ref2_f86.png`, the hand only (checked by eye).
- `scripts/prop_pass.py`: a region's `"ref_images"` (its own reference images after its props, named in its edit as
  `{name}`, each with a `"desc"`). `scripts/face_pass.py measure`: the plate from the config when the config's take is
  the one measured (`_fp_snap` broke the name rule).
- `config/prop_pass/verse_09_snap.json`, `verse_08_snap.json`: one region `snap_arm`, FLUX.2 edit from noise (e100),
  image 1 the crop, 4 takes. Verse 9 clears his hanging forearm and hand first (`edit_from_clear`).
  `scripts/comfy_batch.sh
  m4_snap_plates '.venv/bin/python -I scripts/stills.py pp_verse_09_snap_arm_e100 pp_verse_08_snap_arm_e100'` (736 s;
  GPU 103.0 Wh; UPS 141.9 Wh; lowest available RAM 31.7 GB). Reviewed full size, hand by hand: verse 9 s1225 two fingers
  up, palm out (reads as a blessing), s1226 and s1228 a finger pointing up, **s1227** the hand at his chest, palm out,
  index hooked, middle finger on the thumb, his black shirt cuff, the elbow at his waist; verse 8 s1225 no raised hand,
  s1226 pointing up, s1227 a hand on his cheek, **s1228** the back of the hand beside his face, fingers curled.
  `m4_snap_plates2` ("takes" 8) ran nothing: `config/seeds.json` holds four stills seeds; back to 4.
- Each pick's own compose mask (scratch `pick_mask.py`): where the take differs from the plate round his arm, less
  everyone else's SAM mattes and an ellipse round his face. The first masks cut verse 9's raised hand at row 286 and,
  on verse 8, held his coat front, where FLUX's redrawn Claude hand showed through as a ghost (archived
  `archive/stills/verse_08/verse_08_v5_s1228_pp_fp_snap_ghost.png`; one intermediate overwritten, a slip: it remakes
  from the logged mask). Masks, with the first kept as `"mask_first"`, in the configs.
- `config/face_pass/verse_09_snap.json`, `verse_08_snap.json`: `m4_snap_plate_measure` (36 s; 5 people, 5 faces, 5 lips
  on each; his matte holds the raised arm). `config/verse_clips.json` plates `verse_09_snap`, `verse_08_snap`;
  experiments `x_v09_snapplate`, `x_v08_snapplate`: the default faces and `chatgpt_snap` (LTX, the plate crop as its
  first frame, guided by the refilm at the plate's hand). Takes whose crops hold none of the changed pixels copied
  (verse 9's Claude and pilot, verse 8's pilot and maintainer); `snap_guide.py build` makes its out dir.
- `m4_snapplate_clips` (3115 s; GPU 311.9 Wh, mean 360 W, peak 585 W, 32.1 GB VRAM; UPS 452.2 Wh, 52 failed
  readings; lowest available RAM 19.8 GB, swap 7.0 GB): LTX 88.1 / 30.4 s, bases 507.6 / 507.4 s, verse 9's maintainer.
  Verse 9's first composite: a pink fleck at the twin's coat edge (the tip of his old hanging hand, in the plate,
  inside her matte) and thin brown arcs along the maintainer's right edge (her fill took his sleeve from the base's
  last frames, where the base lowers his raised arm, from frame 125). Fixes: `config/set_fix.json`
  `verse_09_v3_s1225_pp_fp_snap` (the fleck cleared, 458 px); `lipsync_faces.py patch_base` holds frame a - 1 for a
  run to the clip's last frame, and a patch's `"through"` names base people without a face take it may cover (the
  twin's edge, where SAM gave her the lowered hand's edge); `x_v09_snapplate` patches frames 123-171 and lays his take
  over a speck under his elbow (`"include"`). `m4_snapplate_v09b` (1197 s; GPU 103.7 Wh; UPS 154.7 Wh),
  `m4_snapplate_v09c` (composite only). Archived `archive/lipsync/verse_09_snap/v09_open/try1_fleck_armdrop/`,
  `try2_patch_end/`. Left: a 2-4 px step at the bottom of his coat, faint dark lines from the maintainer's own take.
  Verse 9's LTX take turns the plate's palm-out hand to the refilm's back-of-hand curl over frames 39-45 and back by
  the end.
- The human on verse 8's: "The arm is merging into the torso in the verse 8 take..." (human interventions 34): the
  sleeve rose out of his coat front in the coat's own camel, no edge or shadow. Archived: the plate
  (`archive/stills/verse_08/verse_08_v5_s1228_pp_fp_snap_s1228_merged.png`), its face pass
  (`archive/face_pass/verse_08_v5_s1228_pp_fp_snap_arm_merged/`), the clip's base, snap and Claude takes and composite
  (`archive/lipsync/verse_08_snap/v08_open/try1_arm_merged/`).
- A second arm, region `snap_arm2` (`snap_arm` marked `"skip"`): the box `[220,40,600,400]`, the elbow low at his side
  behind Gemini's shoulder, the forearm across his coat at a slant, a shadow under the sleeve, the hand in front of his
  chest. `m4_snap_plate_v08b` (4 takes, 89-103 s; lowest available RAM 32.5 GB): s1225 two hands, one pointing up;
  s1227 a finger to his lips; s1228 an arm in from the right over Claude; **s1226** the forearm across his coat with its
  own outline, cuff buttons and black shirt cuff, the hand at his chin, index raised, the middle finger on the thumb.
  FLUX reframed s1226 (his face 40 px higher, 1.07x larger), so `prop_pass.py` gained `"fit"` (`fit_take`: SIFT
  matches on his face and coat, a RANSAC similarity; 50 matches, 34 inliers, scale 0.3458 against the box's 0.3711,
  turn 1.03 degrees) and `"match_lab"` (`lab_match`: each Lab channel by a gain and an offset fitted on his face and
  lit lapel: L 0.703x + 21.6, a 0.815x + 22.0, b 0.557x + 56.2), `"match": false`, `"match_ring"`. Tried before
  `match_lab`: colour_match's ring (mostly night: greyed the arm), boxes on his shirt (warmer still), a 90 px ring (the
  take's darks lifted to orange), none (the sleeve's chroma 43 against his coat's 19-21). The mask: his matte and the
  hand only (FLUX moved the porch pillars behind it), out to the plate's Gemini, nothing below row 393 (a seam at the
  box's edge). Checked at 4x round the hand, his cheek, the shoulder and under the sleeve.
  `review/m4/snap_plate_v08_arm2.jpg`.
- Verse 8's clip again: guide hand `[212,376,128]` (the new hand's skin: centre (411.1, 228.2), size 63.8);
  `m4_snapplate_v08b` (1420 s; GPU 138.3 Wh; UPS 200.1 Wh; lowest available RAM 18.0 GB): face pass, guide, LTX, base
  (its hand stays raised), Claude's take, steadied, composite. The forearm crosses his coat in every frame. But the
  snaps landed within a frame of four of nine hits (hit 95 6.4 frames early, three about 5 late) and the take swayed
  (inliers median 110). `m4_snapplate_v08_seeds`: LTX at 1226 and 1227 (`config/seeds.json` lipsync_test): 1226 eight
  of nine within a frame, facing front and steady; 1227 nine of nine but turned his head away, eyes shut, the framing
  drifting (archived `snap_s1227_head_turn/`; the 1225 composite `try2_snap_s1225_timing/`). `lipsync_faces.py`
  `fseed` (a face's own `"seed"` picks its take, mattes and props), `steady_take.py` and `verse_clips.py` with it;
  `chatgpt_snap` seed 1226. `m4_snapplate_v08c` (454 s; GPU 6.5 Wh): steadied under 0.4 px (median 298 inliers);
  flicker over the base's, 1225 -> 1226: by Gemini 320 -> 46 px, his face 2975 -> 289. Sent
  `review/m4/snapplate_v08.mp4`, `snapplate_v08_frames.jpg`.

**Verse 8's and 9's openings switched to the snap plates** (human interventions 34: "Yes, and keep going")

- `config/verse_clips.json`: `v08_open` and `v09_open` take the plates `verse_08_snap`, `verse_09_snap` and the
  experiments' faces, patches and notes, with the default breath puffs (the prim one snaps and does not sing);
  `.venv/bin/python -I scripts/verse_clips.py v08_open v09_open`. Their configs match `x_v08_snapplate` and
  `x_v09_snapplate` but for the note and the puffs, and write to the same folders, so the approved composites stand
  (no re-render).
- Archived: verse 8's composited-arm takes and comps (`archive/lipsync/verse_08/v08_open/composited_arm/`, 189 files)
  and its j7 main composite (`comp_main_snap_j7/`); verse 9's (`archive/lipsync/verse_09/v09_open/composited_arm/`, 37),
  its composite without a snapper (`comp_main_no_snapper/`) and the 1225 base with the orange bag
  (`base_s1225_orange_bag/`); verse 6's rejected lead takes (`archive/lipsync/verse_06/v06_open/lead_takes_rejected/`)
  and test comps (`comp_lead_b_bs/`); `tcomp6` to `archive/lipsync/verse_09/v09_shout/tcomp_tests/`. The old plates'
  own takes stay in `verse_08/v08_open`, `verse_09/v09_open`.

## 42. 2026-12-16 — The flagged spots re-checked: TM54's lead, TM62's lanterns; the puffs, the frames and the reel (CPU)

Human interventions 34 ("Yes, and keep going").

**The flagged mask spots, on the final composites**

- `scripts/mask_review.py`: a clip that has moved to another plate since takes its "before" from the out dir it had
  (`BEFORE_OUT`: TM30's `v08_open`, now on verse 8's snap plate, from `verse_08/v08_open`); its base and "now" are the
  new plate's. `.venv/bin/python -I scripts/mask_review.py` -> `review/m4/masks_before_after.jpg` (12 spots; made again
  after the fixes below).
- Clean: TM08 (the hand over ChatGPT's coat; behind the twin), TM13 (the pilot's shoulder and hat), TM20, TM30 (on the
  snap plate) and TM68. TM49: the grey arc stays gone; a faint grey smudge on the pilot's white scarf just above the
  lead's hair (frames 46 to 70, the fill where the base's hair sat higher than the take's), left as it is. TM58
  (`v10_shout`, whose lead shifts up to 20 px) checked at frames 10-85: clean. Not clean: TM54 and two of TM62's
  three lanterns.
- **TM54** (`v10_open`): the lead's take draws his head tilted back as he sings, his jaw and chin up to 15 px right
  of the base's, and in the strip between (frames about 40 to 150) the pilot's take, laid first, showed its own
  drawing of the lead's profile as a dark ghost (its person reaches its own lead's face, at full weight), and the
  lead's hole his take's own sky as blue streaks.
  - `"follow"` 32 first (`scripts/verse_clips.py`: a clip's `"follow"` by face name, as its `"include"`): his matte's
    overlap with the base's from 0.937 to 0.964, but it moved his head further right, up to 12 px, as his body is what
    matches the base's. Archived `archive/lipsync/verse_10/v10_open/comp_track_follow/` (the first composite in
    `comp_track_take_offset/`).
  - Then his own take laid over the strip (matte `"include"`), with its drawing of the pilot's coat against his face:
    a box `[745, 150, 815, 330]` (feather 6) blended the pilot's white collar, which his take draws a few px off, into a
    soft smear (archived `comp_track_include_box/`); the shape now keeps its upper left edge about 8 px inside the coat,
    off the collar (`["poly", [[788,150],[815,150],[815,330],[745,330],[745,262],[790,205]], 4]`; the collar's edge
    measured from (790, 195) to (727, 270) on the base). At 2x, frames 20, 60, 96, 130 and 165: the coat meets his face
    with no ghost or sky; a 1 px grey line at x 727, outside the shape, comes from the pilot's take and was there
    before.
- **TM62** (`v11_open`): `scripts/lipsync_faces.py` matte `"under"` (new; `verse_clips.py` passes a clip's `"under"`
  by face name): points on the base's props, as `"hold"` gives them, that stand in front of the face's person: neither
  its take nor its hole comes within `"under_ring"` px (default 4) of them, SAM's props stopping 2 to 3 px inside
  their rim.
  - ChatGPT's lantern: the pilot's take draws his coat further right than the base and lay over the lantern's lower
    left corner (frames 80 to 128, a dark wedge with a stepped edge); ChatGPT counts as behind the pilot by where
    their heads start, so nothing kept the pilot's person off it. `"under"` `[[1115, 445]]` on the pilot (base props 1
    and 8, all 252 frames): whole again.
  - The pilot's lantern: the maintainer's take, laid last, reached 3 to 5 px over its rim (a dark notch).
    `"under"` `[[880, 524]]` on her (base props 0 and 7) took that away (archived
    `archive/lipsync/verse_11/v11_open/comp_track_lanterns_covered/`), but a smaller stepped bite stayed, from frame
    80 on: the pilot's take draws his lantern about 4 px right of the base's, and the sliver between, his own hole
    with no clear frame, came from his take's view there, dark (archived `comp_track_under/`). Matte `"keep"` on the
    pilot, the box `[801, 495, 814, 600]` (the rim's place over the clip, x 804 to 809): the base's rim stays.
    Archived `comp_track_under/`. At 1:1, frames 50 to 240, the lantern reads whole; left: a 2 px light edge where
    the base's rim is a darker line, and a small grey step at its bottom left corner, just below the box. Also left,
    for the human: a thin light outline along the maintainer's shoulder and arm against the pilot's dark coat, in
    every version since the tracked composite (`comp_track_try3/`).
  - The twin's lantern, behind the maintainer's face and scarf, reads right at 2x (a hard V where her scarf crosses
    it, as in the base).
- Runs (`scripts/power_run.sh`, composite only):
  `m4_comp_follow_under` (`v10_open` with "follow", `v11_open` with "under"; 736 s; GPU 3.42 Wh; UPS 29.5 Wh; lowest
  available RAM 30.2 GB), `m4_comp_v10_include` (the box; 292 s; GPU 1.33 Wh; UPS 11.8 Wh; 29.8 GB),
  `m4_comp_v10_include2` (the shape; 293 s; GPU 1.34 Wh; UPS 11.6 Wh; 26.7 GB), `m4_comp_v11_keep` (the keep; 440 s; GPU
  2.03 Wh; UPS 17.7 Wh; 26.6 GB).

**Breath puffs, frames and the reel**

- The nine openings' breath-puff copies (`.venv/bin/python -I scripts/breath_puffs.py --config
  config/lipsync_verse/<id>.json --video <out>/comp_s1225.mp4`, each config's "puffs", the pilot on the bass):
  `m4_verse_puffs4` (76 s; 11, 14, 3, 4, 5, 2, 3, 2, 3 puffs; lowest available RAM 27.1 GB) and verse 11's again
  after its keep (`m4_verse_puffs5`; 14 s). The run first wrote over `log/render_logs/m4_verse_puffs3.out` from
  production
  log 39 (the names are not checked): restored from git, this run's logs renamed to `m4_verse_puffs4` (and the name
  inside its power JSON).
- `.venv/bin/python -I scripts/verse_review.py frames reel`: `review/m4/verse_clips_frames_{a,b,c}.jpg` and
  `review/m4/verse_clips_reel.mp4`, after every fix above (83.18 s, 13 clips, 59.1 MB); a copy to send at CRF 24
  (`ffmpeg -i
  review/m4/verse_clips_reel.mp4 -c:v libx264 -crf 24 -preset slow -pix_fmt yuv420p -c:a copy
  review/m4/verse_clips_reel_send.mp4`, 18.4 MB, git-ignored like the reel).
- `scripts/lipsync_seam.py` on all 13 clips (`log/render_logs/m4_verse_seam3.out`; the review sheets
  `review/m4/*_seam_*.jpg` made again): its "ghost" and "stray" compare the base take with the face take, as the
  composite before tracking laid them; the tracked composite lays the face take over the base cleared behind each
  person, so the numbers now say how far the two takes differ, not where the composite fails (stray up to 3427 px a
  frame on the pilot of verse 4, where the composite is clean). The mask sheet and the strips above are the check.

## 43. 2026-12-17 — The masks checked throughout: a scan of every frame; the fills mended; all 13 clips composited again (CPU)

Human interventions 35 ("Check the masks throughout").

**The scan**

- `scripts/mask_scan.py` (new): for each clip, every frame, the edges (Sobel) the composite has that neither the base
  nor any face take as laid there (scaled into its crop, shifted by its saved alignment) has, by more than 60 levels;
  pixels so flagged on at least 4 frames are joined into spots, scored (excess summed over the frames) and drawn: a
  heat map (`review/m4/mask_scan/<id>_map.jpg`) and the top spots at their worst frame, five panels each (base,
  composite, excess, the layers that laid each pixel, the face take as laid; `<id>_spots_<n>.jpg`), with the list in
  `<id>.json`. `--from <dir>` scans an archived composite. About 5 s a clip.
- It finds what the eye found: on verse 10's opening the old composite's ghost profile (score 559) and not the
  mended one's; on verse 11's the lantern notch (3860) and not the mended one's.
- The 13 composites before this step (archived `comp_scan_before/`, scanned again with `--from`:
  `review/m4/mask_scan/<id>_comp_scan_before.*`) and after it, the total the sum of every spot's score:

| Clip | Shot | Spots before → now | Total score before → now | Top spot before → now |
|---|---|---|---|---|
| v02_open | TM08 | 6 → 7 | 11973 → 1294 | 8499 [361, 322, 426, 718] → 474 [844, 600, 852, 697] |
| v04_open | TM13 | 15 → 7 | 1958 → 277 | 858 [432, 323, 447, 367] → 130 [820, 664, 832, 718] |
| v05_open | TM15, TM16 | 24 → 24 | 3579 → 1786 | 1521 [668, 533, 692, 607] → 411 [1136, 716, 1178, 718] |
| v06_open | TM20, TM22 | 38 → 35 | 31100 → 9183 | 9602 [676, 448, 720, 593] → 4411 [30, 462, 85, 718] |
| v08_open | TM30 | 12 → 11 | 2330 → 1666 | 1501 [674, 301, 769, 367] → 787 [691, 323, 747, 357] |
| v08_shout | TM35 | 1 → 1 | 52 → 53 | 52 [412, 437, 424, 452] → 53 [412, 437, 424, 452] |
| v09_open | TM46 | 13 → 6 | 1450 → 652 | 488 [369, 254, 384, 270] → 264 [791, 622, 798, 640] |
| v09_shout | TM49 | 7 → 5 | 1815 → 1993 | 949 [360, 252, 399, 292] → 950 [360, 252, 399, 292] |
| v10_open | TM54 | 9 → 9 | 6816 → 816 | 5718 [470, 531, 518, 666] → 388 [784, 331, 806, 398] |
| v10_shout | TM58 | 13 → 12 | 3136 → 1575 | 2018 [711, 592, 823, 718] → 521 [675, 520, 746, 543] |
| v11_open | TM62, TM64 | 8 → 8 | 1246 → 1176 | 412 [812, 592, 821, 606] → 410 [812, 592, 821, 606] |
| v12_open | TM66 | 10 → 3 | 2971 → 2184 | 1842 [513, 389, 525, 421] → 1840 [513, 389, 525, 421] |
| v12_shout | TM68 | 1 → 1 | 37 → 37 | 37 [259, 329, 262, 336] → 37 [259, 329, 262, 336] |

  68465 in all before, 22691 after.

**What it found, and why** (the fills behind the faces, `scripts/lipsync_faces.py`)

- **The band between a face and the one in front** (verses 2, 4, 8, 9, 10, 11, 12): the front face's hole, where its
  take does not reach, is filled behind it, and the fill took the face behind from other frames, where it stood
  elsewhere (verse 4: the lead's hand, passing 65 frames later, as a pink sliver at the maintainer's sleeve, frames 0
  to 147), took SAM's seam between two people for background, or was inpainted from what lay round it (verse 4: no
  frame was clear between the lead's take and the pilot's, and Telea drew in the pilot's white collar, a light streak
  down the lead's coat in 137 of 172 frames).
- **A prop filled from frames where it hung elsewhere** (verse 6: the maintainer's lantern, borrowed into the lead's
  fill, a white wedge down his coat; frames 200 to 230 a white blob and the lead's base hand, a silhouette, below it).
- **Takes that draw a prop elsewhere than the base** (verse 6): the twin's take draws her lantern lower and further
  left, cut at her crop's edge (x 684) while the base's runs 20 px past it, so two lanterns stood side by side, with
  snow under the join (all 252 frames); the maintainer's take draws hers higher than the base, and the lead's fill
  round it stepped.
- **A take laid over a lantern held in front of its coat** (verse 2: the pilot, over a lantern no face holds, base
  prop 3, a bright sliver left beside his sleeve and a dark bar across its foot; verse 10's opening: the maintainer,
  over base props 2 and 5, whose take draws it 12 px narrower, the lantern cut off square in every frame), as on
  verse 11 before.
- **Gaps in the base between two people that both takes close** (verse 2: snow between the lead and the pilot, a pale
  blue stripe down the lead's side; it lay in no hole, so the base showed).

**The rules changed** (`scripts/lipsync_faces.py`; every clip composited again)

- A fill borrows a frame only where that pixel was clear of everyone not behind the face and of every prop not its
  own, by 2 px (a prop hangs in front whoever holds it).
- Someone behind is borrowed only from within 6 frames (a quarter of a second, `NEAR_FRAMES`), the background alone
  from any, and that only where no one else is within 4 px of the pixel in the frame being filled (verse 9's shout,
  whose lead stands in front of another's coat, first took snow from a frame far off); people are counted with 4 px
  round them (SAM's seam).
- First of all, behind a face, the faces behind it as their own takes draw themselves and what they hold, nearest
  first, where those takes are laid neither (their "under", "keep", "drop"): they are laid beside the hole as those
  takes. Verse 4's collar streak and pink sliver went with this; the report has "behind px from the faces behind,
  as their takes".
- Matte `"keep_props"` (new; `verse_clips.py` passes a clip's `"keep_props": [face, ...]`): the props its person holds
  stay as the base has them, as `"under"` would, and its take's drawing of them is never laid; its take's props over
  none of the base's still are (verse 6's maintainer's sleigh bells, which SAM found in no base frame). Where another
  face's take draws such a kept prop over its own person, that face's own base person stays rather than being
  inpainted (verse 6: the twin raises her lantern, frames 205 to 220, ChatGPT's take draws it hanging low over his
  coat, and his fill painted snow and a tan block under it); and a `"close"` band stays off the kept props of those
  in front and off the take's drawing of them (ChatGPT's take, laid over the edge of the twin's lantern, drew it 9 px
  wider, a white strip).
- `scripts/verse_clips.py`: a clip's `"over_ring"` and `"close"` by face name, as its `"follow"`; `"keep_props"`.
- `config/verse_clips.json`, each with its note: verse 6's opening, `"under"` `[[480, 640]]` on the lead (the
  maintainer's lantern, base props 3 and 7, in front of his coat), `"keep_props"` on the twin and the maintainer,
  `"close"` 10 on ChatGPT (the band round the twin's lantern in front of him); verse 2's, `"under"` `[[482, 478]]` and
  `"close"` 8 on the pilot; verse 10's, `"under"` `[[500, 600]]` on the maintainer.

**Tried and dropped** (each on verses 4 and 6, archived under `archive/lipsync/verse_0{4,6}/v0{4,6}_open/`)

- `comp_scan_rules1/`: a hole reaching into the props of the faces behind it, with `"under"` on verse 6's lead. No change
  on verse 4 (858, 787) or on the twin's third lantern (9602 to 9600); the maintainer's lantern worse (9242 to 12346:
  the lead's fill now borrowed it from frames where it hung further left).
- `comp_scan_rules2/` (with that script, `lipsync_faces_rules2.py`): the props of the faces in front that lie outside
  their crops taken into the hole behind, and Telea kept off everyone and everything not behind. The twin's lantern
  was cut off square at her crop's edge (23160); no change on verse 4.
- `comp_scan_keep/`: `"close"` 8 on verse 4's pilot and lead. Its inpainting, where the pilot's take draws the lead,
  drew the pilot's white collar into the band (858 to 1108). On verse 6, `"keep_props"` dropping every take prop: the
  maintainer's bells broke (1702).
- `comp_scan_near/`: the 6-frame rule. Verse 4's pink sliver gone, the streak not (859); on verse 6 the bells whole,
  and snow and a tan block under the twin's lantern while she raises it.
- `comp_scan_near2/`: the base's own person kept wherever its take showed someone else or a prop over it. On verse 4
  this brought back the lead's base hand, which his take does not have, in the band at the maintainer's sleeve (779,
  56 frames); kept only for props kept from the base.
- `comp_scan_near3/` (verse 6): ChatGPT's `"close"` over the edge of the twin's kept lantern (13620).

**Runs** (`scripts/power_run.sh`; each clip `.venv/bin/python -I scripts/lipsync_faces.py --config
config/lipsync_verse/<id>.json --composite-only`, CPU, the old composite archived first)

- Tests on verses 4 and 6, in this order: `m4_comp_rules_test` (849 s; GPU 3.88 Wh; UPS 34.2 Wh; lowest available
  RAM 27.1 GB), `m4_comp_rules_test2` (851 s; 3.89 Wh; 34.2 Wh; 27.0 GB), `m4_comp_keep_close` (869 s; 3.98 Wh;
  35.1 Wh; 25.4 GB), `m4_comp_near_test` (857 s; 3.88 Wh; 34.5 Wh; 26.9 GB), `m4_comp_near_test2` (880 s; 3.99 Wh;
  35.5 Wh; 26.5 GB), `m4_comp_behind_test` (888 s; 4.06 Wh; 35.3 Wh; 26.5 GB).
- `m4_comp_scan_all` (verse 6 and the 11 clips not yet done; 3076 s; GPU 14.15 Wh; UPS 123.4 Wh; 26.0 GB), its
  composites archived as `comp_scan_round1/` once the last rule and the configs below came in.
- `m4_comp_round2_test` (verse 9's shout, verse 2 and verse 10's opening, with the last rule, `"under"` and
  `"close"`; 612 s; 2.80 Wh; 24.5 Wh; 29.3 GB): these three are final.
- `m4_comp_scan_all2` (the other ten, final; 2833 s; GPU 13.01 Wh; UPS 114.0 Wh; 26.0 GB).
- `m4_comp_v10s_keep`: `"keep_props"` on verse 10's shout's lead, for the side of his lantern, which his take draws
  wider (72 s): no change, the lantern is not his; the config put back, the test composite archived
  (`archive/lipsync/verse_10/v10_shout/comp_v10s_keep_props/`) and the one before it restored.

**What is left** (checked at 1:1 and 2x)

- Verse 6: the lead's coat at the frame's left edge, cut straight against the snow where "follow" brings in the base's
  own coat from outside his crop (4411, as before); a short dark line or step where his hair meets the maintainer's
  (1235; at 2x the grey fringes of before are gone); a step at the top corner where the twin's lantern meets
  ChatGPT's (846); the twin's cheek against ChatGPT (639).
- Verse 8's opening: a thin light line along the lead's shoulder where it meets the pilot (787, 60 frames, from 167).
- Verse 9's shout: the grey arc above the lead's hair (950; log 42's faint smudge, left as it was), and his coat's
  right edge straighter than the base's against the snow (906; the dark blotches in the snow there are gone).
- Verse 10's shout: his ringed hand smudged brown over the knuckles, frames 27 to 91 (521), where his take's hand
  sits lower than the base's and the fill paints the gap; the lantern's side face drawn wider than the base, a
  second edge down its right (402). Both were there before.
- Verse 12's opening: the twin's braid against the sky a few px off the base's (1840), drawn so by the pilot's take;
  at 3x it reads as hair.
- Verse 5: a 2 px blue line along the bottom edge of the frame (411) and a faint outline round the lead's knuckles
  (259); verse 11: the corner stub of log 42 (410).

**Breath puffs, frames, the reel, the sheets**

- `m4_verse_puffs6` (the nine openings, as in log 42; 66 s; lowest available RAM 25.1 GB): 11, 14, 3, 4, 5, 2, 3, 2
  and 3 puffs.
- `.venv/bin/python -I scripts/verse_review.py frames reel`: `review/m4/verse_clips_frames_{a,b,c}.jpg`,
  `review/m4/verse_clips_reel.mp4` (83.18 s, 13 clips, 59.0 MB) and the copy to send at CRF 24
  (`verse_clips_reel_send.mp4`, 18.3 MB).
- `.venv/bin/python -I scripts/mask_review.py` -> `review/m4/masks_before_after.jpg` (log 42's 12 spots: as clean as
  they were, TM20's hair cleaner).
- `.venv/bin/python -I scripts/mask_scan_fixes.py` (new) -> `review/m4/mask_scan_fixes.jpg`: the main fixes, before
  and now.
- `.venv/bin/python -I scripts/mask_scan.py <id>` on all 13 -> `review/m4/mask_scan/`.

## 44. 2026-12-17 — M4's other shots: 125 FLUX.2 stills and 217 LTX-2.3 clips; a still camera held; two shirts' stains mended (GPU: FLUX.2, LTX-2.3; CPU)

Human interventions 36 ("generate the rest of what else can be generated at this point"); decisions 20; the plan,
shot by shot, in `docs/shots.md`.

**New**

- `scripts/cast_refs.py`: the five carolers' full-length backs from the sheets, the centre 560 px of each side by
  side, as one reference image: `assets/gen/refs/cast_backs5.png` (2800x1248) and `cast_backs4.png` (2240x1248, the
  maintainer left out, for G4). Order: the lead, the pilot, the prim one, the twin, the maintainer (the picks
  `sheet_claude_full_back_s1225`, `sheet_copilot_full_back_s1225`, `sheet_chatgpt_full_back_s1225`,
  `sheet_gemini_full_back_s1227`, `sheet_oss_full_back_v2_s1226`).
- `scripts/shot_clips.py` and `config/shot_clips.json`: an LTX-2.3 image-to-video clip per shot, from a pick or a
  repo path, fitted (scaled to cover and centre-cropped) to the clip's size; the graph is `scripts/ltx_take.py`'s
  (the distilled fp8 checkpoint, 8 steps, CFG 1, `euler_ancestral`, `linear_quadratic`, an empty audio latent), the
  first frame in place, a last frame (an edit of the still) as a guide at frame -1 where the shot changes state.
  25 fps, 8k+1 frames. Seeds from `config/seeds.json` `"clips"` (new: 1225, 1226, 1227); takes resumable
  (`assets/gen/clips/<id>/<id>_s<seed>.mp4`); each prompt verbatim in `log/prompts/clips/<id>.txt`, a row a take
  in `log/prompts/clips.md`. `"loop"`: the last frame guided back to the first (below).
- `scripts/clip_check.py`: per take, a sheet of five frames (`review/m4/clips/<id>_takes.jpg`) and two measures
  (`review/m4/clips/clip_check.json`): `sharp`, the Laplacian's variance as a share of the first frame's (its
  lowest), and the camera's move, the largest offset (px) and scale of a frame from the first by ORB features and a
  RANSAC similarity (phase correlation found no peak through the falling snow).
- `config/stills.json`: stage `m4_stills` (26 items, 88 takes) and `m4_edits` (10 items, 37 takes). People are seen
  from behind (decisions 20); every sign, card, page and screen asked blank.

**Run 1: `m4_shots`** (`scripts/comfy_batch.sh m4_shots '.venv/bin/python -I scripts/stills.py --stage m4_stills'
'.venv/bin/python -I scripts/shot_clips.py --group sets'`; 03:43 to 06:21)

- Stills: 88 takes in 7930 s (90 s a take: 135 to 142 s with three references, 40 s with none). Clips: the 19 set
  clips, 56 takes in 1504 s (27 s a take; the street's 241 frames at 1920x672, 97 s).
- 9462 s; GPU 1354.9 Wh (mean 515 W, peak 583 W, peak 32.0 GB); UPS 1834.8 Wh (mean 703 W, peak 864 W); stage 1
  7931 s, GPU 1142.7 Wh, UPS 1552.0 Wh; stage 2 1510 s, GPU 211.4 Wh, UPS 280.5 Wh. Lowest available RAM 23.5 GB,
  peak swap 4.0 GB, peak VRAM 31.3 GB; 36.1 GB available after.

**The stills, picked** (each at 1:1, hands, sleeves and held props by hand; `review/m4/stills/*_takes.jpg`;
`config/picks.json`)

- `c1_v01` s1227: five at different depths before the doors. s1226 drew a sixth person; s1225 and s1228 stand in a
  line. The maintainer's bells are hand bells on a ring, not the prop.
- `c1_v03` s1226, for now: the maintainer's bells on a raised crook, the lead's hand on the pilot's back, a lone
  lantern on the path; s1225 lost the prim one, s1227 is a line, s1228 has nobody. A second version (below).
- `c1_v07` s1227: close and low, five, the lanterns' handles behind their shoulders.
- `tm05_arrive`: none usable alone. s1228 keeps the house as it was but has four people, the lead missing; s1225
  moved the camera and lit the tree's lantern; s1226 is a line, the lantern lit; s1227 one lantern lit, one dark.
  s1228 is the base of `tm05_arrive_lead` (below).
- `g4_peer` s1227: four at a dark window (s1226 has five, s1228 three).
- `g8_wait` s1226: depth; the others are lines.
- `d5_backs` s1226: the gust, the door wide open, the shirt on the door leaf; its stain drawn navy, like ink, with
  dark spots below (mended in code, below). The maintainer's profile shows in part.
- `coda_dark`: every take lit the house and every lantern; s1225 has nobody. s1227 is the base of `coda_night`.
- `g3_slot` s1226 (the hand ready, palm up); `g8_stopwatch` s1226 (its blank display to the camera).
- `reader`: none. s1225 drew the stain brown to red and a ghost figure; s1226 and s1227 lit his face; s1228's face
  shows in half, with a moustache, faint lines on the pages, and a short-sleeved shirt. A second version (below).
- `g11_mover` s1225: ten boxes on the porch, the mover carrying two; s1228's count is about twelve. The base of
  `g11_eleven`.
- `g12_van` s1225 (no lettering, checked at the rear); `g12_calendar` s1227 (seven columns). Every calendar take drew
  small marks like text and numbers in its grid: the grid and its dates in code at M5 must cover it.
- `g2_window` s1226 (one lit window); `g6_gauge` s1226 (ticks, no numbers, checked at 1:1); `g7_wing` s1226 (seven
  lit windows); `g9_guestbook` s1226 (blank ruled pages).
- `g10_banner` s1227. The `g10_rolled` takes hang the roll lower than any banner's top edge, so G10 unrolls from
  `set_old_house` instead (decisions 20); `g10_rolled` is unused.
- `door_closed` s1225 (the pair of white doors, the letter slot; s1226 and s1227 alike); `door_handle` s1226 (the
  knob and its plate, the keyhole lit from inside); `tree_g1a_off` s1225 (the lantern hanging dark; s1226 lit the
  snow under the tree); `set_old_house_dark` s1225 (every window dark; s1227 lit the door's lamp).
- `shirt_dark` s1226: blue damp patches over the chest and under the arms. s1225 drew them brown, with spatter;
  s1227 a brown spot low on the front.
- `nursery_tag_fallen` s1227: the blank tag wired round the trunk above the torn roots (s1226 alike; s1225 drew the
  tree on the roof, no tag).

**D5's shirt** (`scripts/set_fix.py`; `config/set_fix.json` `d5_backs_s1226`)

- The stain recolouring took only cloth browner than the shirt; this take drew it navy. New: `"dark"`, also each
  pixel darker than the clean cloth by more than a set step, whatever its hue; `"key"`, the matte from colour rather
  than SAM 3.1 (the pale blue shirt against the warm door: Lab b* below 2 in a box, closed, filled, its largest part).
  The review sheet goes where `"review"` says.
- `.venv/bin/python -I scripts/set_fix.py fix d5_backs_s1226` -> `assets/gen/stills/d5_backs/d5_backs_s1226_fix.png`
  (the pick), `review/m4/stills/d5_backs_s1226_fix.jpg`. Three tries: the clean cloth sampled at its brightest
  (L 193) whitened the whole shirt; sampled at mid-tone (`like` [900, 470, 940, 510], L 158, b* -20) with `dark` 15
  and `lift` 0.55, the navy became a deeper shade of the shirt's blue (11273 px); round pits at the shoulders read
  as blots, so the pits run narrow down each side from the sleeve seams ([864, 350, 7, 10, 38, -3], [950, 350, 7, 10,
  38, 3], `pit_dark` 0.3). Its matte's box stops short of the door frame, whose shadow it took at first.

**The second round of stills** (stage `m4_edits`: the edits of the picks that a guided clip ends on, and second
versions; each edit takes its pick as image 1 and keeps it except for what it names)

- Edits that keep the framing, measured by ORB and a RANSAC similarity against the pick (the thumbnails misled: the
  people and the cards change, the house does not): `g2_cards` s1227 (the window packed with cards; 2 px), `g6_dim`
  s1227 (six windows dark, the needle where it was; 5 px), `g7_dark` s1226 (the wing dark, snow on the sills; 0.1
  px), `g8_wait_snow` s1227 (snow piled on all five, the steps buried; 6 px), `door_open` s1227 (3.5 px), all picked.
- `g6_dim` s1226 changed nothing (the windows' mean light 222 before, 219 after); the brief's "dim to half their
  light" is done in code at M5 from the gauge's pick, as the other window states are, and the dark take is the
  clip's guide.
- `door_open`: s1225 left the doors shut. s1226 and s1227 drew the shirt's stain brown to black, with drips; s1228's
  is blue, but it drew a doubled left door leaf. s1227's shirt mended in code (below) and picked
  (`door_open_s1227_fix`).
- `c1_v03` v2 (the bells as image 4, one lantern each): no better than v1. s1225 has four, the twin in the prim one's
  beanie; s1226 six, two maintainers; s1227 five in a line; s1228 nobody. v1 s1226 stays the pick.
- `reader` v2: s1226 picked (in profile, his face dim and turned down, the flashlight's pool on the blank pages, the
  shirt faint and blue in the dark doorway). s1225 put him inside by the shirt, its stains brown; s1227 and s1228 lit
  his face.
- `tm05_arrive_lead` s1226: the lead walks up the path last, close to the camera, his back as on his sheet, his
  lantern in his left hand; the house and the four ahead as they were. s1225 drew him too large for where he stands;
  s1227 lost the pilot; s1228 added nobody.
- `coda_night` s1228: the house dark, about ten of the tree's lanterns still lit, the rest dark; the others left most
  lit. Down to four in code at M5, where they go out one a phrase.
- `g11_eleven` s1227: the mover carrying one box, one box set down by the steps; the porch shows ten, not eleven
  (s1226 and s1228 alike; s1225 unchanged). The eleventh goes in at M5 in code, a copy of one of the pile's boxes, as
  the camera is still.
- 37 takes; per take 184 to 210 s with four references, 97 to 138 s with two or three, 68 s with one.

**The door's shirt** (`config/set_fix.json` `door_open_s1227`; `scripts/set_fix.py`)

- In the doorway's warm light the clean cloth reads near neutral (b* +6), and the stain no browner than it, so
  neither test took it. New: `"hue"`, a box whose a* b* the stain takes (the shirt's own blue damp patch under its
  left arm, b* -3); `"dark_box"`, `"dark"` only inside a box, negative there to take the cloth round the stain too
  (its flecks and drips) to the blue. Keyed matte b* below 25 in [763, 362, 896, 598]; `like` [815, 500, 840, 530];
  `dark` -8 in [760, 415, 885, 565]; `lift` 0.45; one drip healed.
- `.venv/bin/python -I scripts/set_fix.py fix door_open_s1227` -> `assets/gen/stills/door_open/door_open_s1227_fix.png`,
  `review/m4/stills/door_open_s1227_fix.jpg`: the chest a deeper blue, the drips faint blue runs, no brown at 1:1.

**The set clips, first round** (`--group sets`, 19 clips, 3 takes each, 2 for the street; `.venv/bin/python -I
scripts/clip_check.py <id>` -> `review/m4/clips/<id>_takes.jpg`, `clip_check.json`)

- Asked for a locked-off camera, LTX-2.3 moved it on most takes: the old house lit (`w_lit`) pushed in 10% and slid
  73 px on s1226, 8% and 58 px on s1227, and s1225 held still but softened to 16% of the still's detail at its
  worst; the new house (`n_01`) the same; the street slid 110 px; the hall pushed in 18% (asked for a slow dolly, it
  is one); the tree (`g1a`) pushed in 24 to 43%; `g1c` and `g1d` grew lanterns out of nothing and floated them off
  the branches. Phase correlation found no peak (the snow), so the move is measured by matched features.
- **The guide back to the first frame** (`"loop"`, decisions 20): run `m4_loop_test`
  (`scripts/comfy_batch.sh m4_loop_test '.venv/bin/python -I scripts/shot_clips.py --group loop_test'`: `w_lit_l`,
  `n_01_l`, `e_cord_l`, `street_l`, `g1a_l`, the prompts without "a few flakes drift close past the lens"; 529 s;
  GPU 74.6 Wh; UPS 97.8 Wh; lowest available RAM 23.4 GB). s1225 and s1227 held within a pixel at the still's
  sharpness (0.91 to 1.00) on four of five; s1226 pulled the focus on all five (0.31 to 0.37). The snow still falls
  (frame-to-frame change 0.2 to 0.4 levels on the house, 1.5 on the side yard), so the takes are not frozen.
- Picks: `w_lit_l` s1225; `n_01_l` s1225; `e_cord_l` s1227 (s1225's window sash closes a little); `street_l` s1225
  (s1226 brings a car in from the right); `g1a_l` s1225; `shed` s1226 (s1225 shut the shed's doors on its parcels);
  `hall` s1226 (the dolly); `g1d_crack` s1227 (one big branch breaks and falls with its lanterns, the rest stay lit,
  as G1e follows; s1225 brought the whole crown down, s1226 dropped every lantern like snow); `tm52_shush` s1226
  (all five shush, a finger to the lips, at 1:1; the frowns the prompt asked for read best on s1226, the twin
  smiles in all three).

**Run 2: `m4_round2`** (`scripts/comfy_batch.sh m4_round2 '.venv/bin/python -I scripts/stills.py --stage m4_edits'
'.venv/bin/python -I scripts/shot_clips.py --group loop_sets' '.venv/bin/python -I scripts/shot_clips.py c1_v01
c1_v07 g1a_on g4_peer g3_slot g8_stopwatch d5_gust door_handle shirt_dark w_dark g9 g12_van g12_calendar g10_unroll
tm71_tilt tag_fallen'`; 06:34 to 08:04): 5363 s; GPU 766.6 Wh (mean 515 W, peak 582 W); UPS 1037.7 Wh; stage 1 (37
stills) 3550 s, 511.7 Wh, 696.8 Wh; stage 2 (the other ten set clips guided back to their first frame, `_l`) 786 s,
112.3 Wh, 149.1 Wh; stage 3 (16 shot clips) 1004 s, 141.8 Wh, 189.8 Wh. Lowest available RAM 28.9 GB, peak swap
6.9 GB, peak VRAM 31.3 GB.

**Run 3: `m4_round3`** (the groups `retry`, `edits`, `shots2`, `holds`; 08:04 to 08:27): 1396 s; GPU 193.8 Wh; UPS
259.6 Wh; lowest available RAM 27.0 GB, peak VRAM 31.3 GB. **Run 4: `m4_round4`** (`retry2`; 08:28 to 08:32): 252 s;
GPU 33.2 Wh; UPS 45.2 Wh; 28.1 GB.

**The clips, picked** (`config/picks.json` `"clips"`, in cut order; each at its five frames and, where anything
moved, at 1:1)

- The guided set clips: s1225 held on all ten (sharpness 0.95 to 1.00 of the still, under 0.2 px), the others pulled
  the focus or drifted on most. Picked: `g1b_l` to `g1f_wide_l`, `n_04_l` to `n_12_l`, `shirt_lit_l`, all s1225.
  The tree's lanterns sway (a gust on `g1d_l`: a tenth of the frame changes); the new house barely moves (0.02 to 0.08
  levels a frame): a plate.
- `c1_v01` s1227, `c1_v07` s1227 (s1225 of both drew a pale blue van behind them, s1226 lost the focus or sent a
  white shape across); `g1a_on` s1227 (the lantern switches on); `g8_stopwatch` s1225 (all three held still, the
  blank display steady for the time in code); `shirt_dark` s1225 (s1227 walked a figure through); `g9` s1226 (the
  wind turns the blank ruled pages; s1225 and s1227 brought a hand in); `g12_van` s1225; `g12_calendar` s1225 (s1226
  snowed inside the room); `g10_unroll` s1225 (no take unrolls the banner down from the porch roof: each throws it
  in from above like a sheet; s1225 comes closest, a roll at the top that drops and hangs); `tm71_tilt` s1225 (from
  the wide down the trunk to the roots; the tag is clearer on `tag_fallen`); `tag_fallen` s1225.
- Second tries (`retry`, `retry2`; each prompt verbatim in `log/prompts/clips/`): `g4_peer` turned the carolers round
  to the camera on every first take, faces and all, so `g4_peer_l`, guided back to its first frame: s1226 (backs
  only; s1225 froze, s1227 lost the focus). `d5_gust` drew the gust as white cartoon clouds on all three, so
  `d5_gust_2`, "the air is clear: no smoke, no steam, no cloud": s1225 (a burst of blown snow, the scarves and coat
  tails streaming; s1226 a grey swirl, s1227 clouds again). `door_handle`: no take turns the knob without a hand
  coming in or the door opening, and the second try froze, so `door_handle_2` s1225 is a still close-up with the
  keyhole lit (the turn, if wanted, in code). `g3_slot`: the first takes drew labels like writing on the envelopes
  (s1227), a face (s1225) or envelopes stuck in the slot (s1226), so `g3_slot_2` s1227: three envelopes through the
  slot into the hand; a small mark at one corner of each, to paint out at M5 if it shows. `c1_v03`: s1225 drove a
  white van behind them, s1226 and s1227 lost the focus, so `c1_v03_2` s1227 (s1225 and s1226 drove the van through
  again, though the prompt said no van).
- `w_dark`: no clean take. s1225 drove a car across, s1227 walked a man with a camera tripod through, s1226 lost the
  focus; `w_dark_2` ("nobody comes, no person, no car") did the same three things. The dark house is made in code at
  M5 from `w_lit_l` s1225 and the dark still's windows, as the window states are.
- The guided edits: `g2_flood` s1227 (the cards fill the window from inside; s1225 threw them outside, s1226 put a
  figure in the window); `g6_dim` s1227; `g7_dark` s1225 (s1227 a tripod-like stand appears); `g8_timelapse` s1226
  (s1225 and s1227 a puff of snow mid-clip); `door_burst` s1227 (s1226 burst into pure white light); `door_slam`
  s1225; `door_bang` s1227 (s1225 and s1226 an explosion of snow with a spar flying); `door_slow` s1225 (the
  windows' light stutters as it opens, as asked; s1226 a flash like fire).
- The second round's shots: `tm05_arrive` s1227 (the lead walks up the path and grows smaller toward the others, the
  camera pushing in 7%; s1225 keeps him the same size as he goes, s1226 sends the others walking back down the
  path); `coda` s1226 (still, about ten lanterns lit; s1225 a breath cloud, in code at M5); `g11` s1226 (the mover
  walks away across the street, the porch's boxes still); `reader_read` s1227 (he reads and turns a page; the camera
  pushes in 19%); `reader_close` s1226 (he closes the folder; the others follow the flashlight down to the snow).
  His face shows in profile in both, lit by the pages more than the brief's "in shadow": darker at M5's grade, or
  another try, for the human.
- The holds (`g2_hold`, `g6_hold`, `g7_hold`, guided back to their first frame, "nothing else moves"): LTX-2.3
  walked a passer-by through eight of nine (a man with a camera tripod, a cartoon figure in a hat). `g6_hold` s1225
  is clean and picked; G2's and G7's later returns use the last frames of `g2_flood` and `g7_dark` at M5.

**Review** (`scripts/shot_review.py`, new)

- `.venv/bin/python -I scripts/shot_review.py frames reel`: `review/m4/shot_clips_frames_{a..e}.jpg` (four frames a
  pick) and `review/m4/shot_clips_reel.mp4` (the 49 picks in cut order at 1280x720, labelled, silent; 215.4 s, 75.7
  MB) with the copy to send at CRF 26 (`shot_clips_reel_send.mp4`, 15.1 MB).
- In all: 125 stills (88 + 37) and 217 clips (56 set takes, 14 loop tests, 147 others) in about 4.7 hours of GPU
  time; GPU 2.42 kWh, UPS 3.28 kWh across the five runs.

**For M5 and the human**

- In code: the eleventh box on G11's porch; the coda's lanterns down to four; G6's half-light; the dark house; the
  calendar's grid over the marks FLUX.2 drew; the stopwatch's 7:47; the envelopes' corner marks if they show.
- For the human at M4: the reader's face (more lit than asked); G10's banner, thrown rather than unrolled; the door
  handle, which does not turn; the picks above.

## 45. 2026-12-17 — Rough cut 1: every shot on the Suno take as it is, marked; G1d's passer-by found (CPU)

Human interventions 37 ("make me a rough cut with what you have, marking what needs to change"); decisions 21.

**New**

- `config/rough_cut.json`: the cut list as 160 events, each from its start (seconds of the take; negative before it)
  to the next: a source (a clip pick by its `config/picks.json` key, a verse clip, a still, or a slate), an optional
  in-point, a label, a placeholder card and its marks (`A:` audio, `C:` code, `R:` check, `G:` gap). The cut times
  are WhisperX's words on the take (`timing/whisper_song.json`, `_lead`, `_backing`) a frame or two early; a verse
  clip's in-point is the event's time less its clip's start, so it stays lip-synced. In-points for the actions from
  each clip's frames: G1a's lantern lights at frame 21, the doors burst open at 14 and slam at 12, the bang at 15,
  D5's gust peaks at 32-40, the branch cracks at 58; G9 starts after its pages blow over (frame 65); G7's first use
  plays at twice the speed so the wing goes dark within the line.
- `scripts/rough_cut.py`: (1) each event's frames, raw yuv420p, piped into one x264 encoder (CRF 14) ->
  `renders/rough/v1/picture.mp4`; a `pan` source crops a moving 16:9 window from the 1920x672 street, a `clean`
  source joins a pick's clean frame ranges and plays them forward and back (G1d), `loop` sources loop their guided
  clips; (2) a layer drawn with Pillow: the event's label and source, the placeholder cards (the verse cards for one
  bar, 2.4 s, in a serif on a cream panel, from the cut list's text), the slates, verse 11's ghost text and four
  stacked updates, and the marks, each held at least 4 s and stacked, nine lines at most -> 213 spans, 199 distinct
  PNGs -> `overlay.ffconcat` -> `overlay.mov` (qtrle, argb); (3) the two with the take delayed 9.000 s and padded
  with silence, a running timecode (cut and take) -> `review/m5/rough_cut_v1.mp4` (CRF 18, AAC 192k) and
  `review/m5/rough_cut_v1_send.mp4` (CRF 29, `slow`, AAC 128k: CRF 27 made 31.1 MiB, over the 30 MiB the
  session's file sending takes); the marks listed in `review/m5/rough_cut_v1_marks.md`.
- `scripts/intruder_scan.py`: per clip pick, the largest blob that differs from the clip's median frame, frame by
  frame -> `review/m4/clips/intruders.json`.

**The cut** (5:40.80, 8520 frames): a 6 s legend, TM01's title (3 s), the take from 0:09.00 (TM02-TM80), a 2 s hold
on the dark house past its end, the end cards (7.5 s), slates for TM82-TM85 (27 s), and an appendix of what is made but
has no room in the take (11.7 s: the door handle for the six rests, TM71's tilt and the tag). 62 marks: 25 AUDIO,
20 CODE, 11 CHECK, 6 GAP.

**Found on the way**

- **G1d's pick has a passer-by.** `g1d_l_s1225`, picked at M4, has a figure in a white jacket crossing in front of the
  tree in frames 15-79; `g1d_l_s1226` has one in a dark coat, and `g1d_l_s1227` pulls the focus (sharp 0.08). The
  four-frame sheet showed it (`review/m4/shot_clips_frames_a.jpg`) and the agent missed it. The cut uses frames 80-120
  and 0-14 (continuous across the guided loop), forward and back; a retake, or G1d's still with the flashes in code,
  for the human. The scan over all 49 picks (`scripts/intruder_scan.py`) found no other: the runs in the street
  (frames 100-140) and C1 verses 1 and 7 are snowflakes near the lens, G9's (11-63) its pages blowing over, and the
  rest the action each was asked for.

**The first render** (`archive/m5/rough_cut_v1_try1/`) joined per-event x264 segments by stream copy: the joins
decoded wrong frames (the arrival from 15 s at frames 221-226, where the title is), and the PNG layer overlaid
straight from the concat demuxer was missing from 8.92 to 12.40 s. Now one encode and the layer as a video of its own;
the first try's intermediates were removed (regenerable).

**Checked:** the label on 8520 of 8520 frames; six verse clips (`v02_open`, `v05_open`, `v06_open`, `v08_shout`,
`v11_open`, `v12_shout`) match their own frames best at an offset of 0 (mean difference 1.1-1.3 of 255, against
1.5-3.3 a frame or two off); the take's 60 s found at 69.000 s of the cut (correlation 0.999); silence before 0:09.00
and after 4:52.60; frames across the cut on a sheet, every join in place.

**Run:** `.venv/bin/python -I scripts/rough_cut.py v1 > log/render_logs/rough_cut_v1.out` (CPU only, 56 s, peak RSS
735 MB); `.venv/bin/python -I scripts/intruder_scan.py`. `review/m5/rough_cut_v1.mp4` 106.0 MB,
`rough_cut_v1_send.mp4` 25.5 MB (24.3 MiB); intermediates in `renders/rough/v1/` (298 MB).

**For the human:** the AUDIO marks are the edit list the brief asks of the take (the intro's hum, the six rests, the
whisper, the hard cuts in verses 7, 8, 11 and 12, the storm's build, the three seconds and the click, D9's spacing and
"Shh!", D10's and D12's spacing and "Developers?", "(agents)" and the held chord, the slowdown, the coda's phrases and
the last line); the CHECK marks are the calls (decisions 15 and 18 on camera, the reader's face, the banner, the door
handle, G1d, D6's length, TM05's order).

## 46. 2026-12-17 — The B-roll's variations, round A: 114 FLUX.2 stills, 30 picked; seven to try again (GPU: FLUX.2)

Human interventions 38 ("Suggest other variations on the B roll ...", then "Go ahead and make them all"); decisions
22; the plan, shot by shot, in `docs/shots.md` ("The B-roll's variations (rough cut 2)").

**New**

- `config/stills.json`: stage `m4_vary` (37 items, 3 takes each): the porch's year on the closed doors
  (`door_closed_env`, `_half`, `_dec`, and `door_in_closed` from the hall), a different caroler's hand at the slot
  and the envelopes' heap (`g3_pilot`, `g3_prim`, `g3_twin`, `g3_maint`, `g3_drift`, `g3_heap`), the cards' window
  filling (`g2_q`, `g2_half`, `g2_most`, `g2_in` from inside, `g2_roof` spilling), the dark wing and the waiting five
  under deeper snow (`g7_deeper`, `g7_sill`, `g8_deeper`), the stopwatch at the door and frosted (`g8_watch_door`,
  `g8_watch_frost`), the four at the window snowed on and from inside (`g4_snow`, `g4_deep`, `g4_in`), the gauge
  (`g6_close`), the guestbook (`g9_low`, `g9_snow`), the banner sagging (`g10_sag`), the mover going back
  (`g11_back`), a lantern hung by each caroler (`hang_lead`, `hang_pilot`, `hang_prim`, `hang_twin`, `hang_maint`),
  the door handle as the winter builds (`door_handle_frost`, `_ice`, `_snow`), and W from the new house's lot
  (`w_rev`). Most are edits of an M4 pick (image 1); prompts verbatim in `log/prompts/stills/`, a row a take in
  `log/prompts/stills.md`. Stages `m4_vary_b` (17 items, 54 takes) and `m4_vary_c` (6 items, 19 takes) queued: edits
  of this round's picks and the second tries.
- `config/shot_clips.json`: 54 clips for the variations in groups `vary_a`, `vary_b`, `vary_c` (one `dropped`), each
  from its still, guided to the next state where the gift builds (`g2_flood_*`, `g7_more`/`_most`/`_last`,
  `g8_more`/`_most`) or looped.
- `scripts/cut_fx.py`: the code layers rough cut 2 will use (windows going dark or flickering from a lit and a dark
  still, the guestbook's signatures, a slow push, the snow layer); production log 47 has them.

**Run `m4_vary_a`, stopped** (`scripts/comfy_batch.sh m4_vary_a '.venv/bin/python -I scripts/stills.py --stage
m4_vary' > log/render_logs/m4_vary_a.out`; 18:01 to 18:26): the six G3 items had been written without their
reference (`"refs": ["g3_slot"]`), so `g3_pilot` came out text-only (57-60 s a take) and drew a new door each time.
Stopped after it by killing its `stills.py` (PID 623854); the cleanup freed the models and stopped the server.
1506 s; GPU 172.7 Wh (mean 413 W, peak 581 W); UPS 258.4 Wh (mean 594 W, peak 783 W); lowest available RAM 31.2 GB,
peak swap 4.1 GB, peak VRAM 31.2 GB; 36.1 GB available after. 15 takes: the four door items and `g3_pilot` v1
(rejected, kept). The G3 items given `g3_slot` as image 1; `g3_pilot` v2.

**Run `m4_vary_a2`** (the same command, `> log/render_logs/m4_vary_a2.out`; 18:27 to 21:14; resumed past the door
items): 99 takes, 92-123 s a take (one or two references). 10082 s; GPU 1184.2 Wh (mean 423 W, peak 581 W, peak
32.1 GB); UPS 1768.8 Wh (mean 635 W, peak 819 W; 12 of 10,030 UPS samples failed); lowest available RAM 31.7 GB, peak
swap 4.1 GB, peak VRAM 31.3 GB; 36.0 GB available after.

**Picks** (each take seen whole, hands, sleeves and props at 1:1; where a pick is the next state of another, the
camera's drift by ORB features and a RANSAC similarity, kept under 6 px; `config/picks.json`):

| Item | Pick | Why; the others |
| --- | --- | --- |
| door_closed_env | s1226 | Framing kept; envelopes at the right door's foot. s1225, s1227 pushed in. |
| door_closed_half | s1226 | Framing kept; the left window dark, its curtains gone; a heap. s1225, s1227 pushed in. |
| door_in_closed | s1226 | The doors ahead, the transom night-blue; the shirt close at the right, out of focus, blue damp patches at 1:1. s1225 drew the shirt reference's hall and brown stains; s1227's stain reads brown. |
| g3_pilot | v2 s1225 | A dark-skinned older hand in a black sleeve. s1226 kept the lead's sleeve; s1227 the hand lighter. |
| g3_prim | s1225 | Camel sleeve, dark shirt cuff; three blank envelopes. s1226 kept the lead's sleeve. |
| g3_twin | s1225 | Dove-grey sleeve; envelopes scattered. s1226 kept the lead's sleeve; s1227 the slot's envelope wide. |
| g3_maint | s1225 | The olive jacket, a cream knit cuff, an older brown hand; a heap. s1226 no heap; s1227 the slot's envelope wide. |
| g3_drift | s1225 | The lead's hand over a drift of envelopes. s1226 unchanged; s1227 the drift in front of the hand. |
| g3_heap | s1225 | No hand; the heap up toward the slot. s1226 a stack floating; s1227 the slot's envelope wide. |
| g2_q | s1225 | A few blank cards on the lower panes. s1226 unchanged; s1227 the lower half covered. |
| g2_most | s1225 | Six cards over all but the top row. s1226 two sheets; s1227 four big sheets like blinds. |
| g2_in | s1227 | The empty lamp-lit room, the whole window, the lanterns soft outside. s1225 the window's top cut off; s1226 snow inside the room. |
| g2_roof | s1225 | The sash pushed up, the cards spilling over the sill onto the porch roof, blank at 1:1. s1226 none out; s1227 a few, speckled. |
| g7_deeper | s1225 | Snow on every sill, a bank along the wall, icicles; 2.8 px from `g7_dark`. s1226 barely changed; s1227 the sills hardly deeper. |
| g7_sill | s1225 | One dark window close, a ridge of snow on its sill. s1226 a barn-like opening; s1227 a purple cast. |
| g8_deeper | s1225 | More snow on the five, heaped round their legs; 4.4 px. s1226 a little more, 5.8 px; s1227 unchanged. |
| g8_watch_frost | s1226 | Frost round the casing, the screen blank. s1225, s1227 cartoon snowflakes over the hand. |
| g4_snow | s1226 | Snow heavy on all four's shoulders, frost round the open pane; hands and lanterns as `g4_peer`'s at 1:1; 2.2 px. s1225 frost on every pane; s1227 unchanged. |
| g4_deep | s1225 | Deep heaps on shoulders, caps and lanterns, frost all round, the middle clear; 5.5 px. s1226 the pane frosted over; s1227 unchanged. |
| g6_close | s1225 | Frost creeping in from the rim, the needle where it was; not close: every take kept the reference's framing, so the code's push gives the closeness. |
| g9_snow | s1227 | The pages buried, the pen half-covered; 4 px. Also s1226 (a light dusting, 0.1 px) for TM57: clip `g9_dust_l`. s1225 12.7 px off. |
| g10_sag | s1226 | The banner greyed and creased, snow along its top, sagging; blank; 2.9 px. s1225 snow lumps on the pole; s1227 a satin sheen. |
| g11_back | s1227 | The mover from behind walking up the steps empty-handed, boxes either side of the doors (about twenty). s1225 the old house's doors drawn across the street; s1226 boxes everywhere. |
| hang_lead | s1225 | A pale hand in the charcoal sleeve lifting a lantern to the branch; whole at 1:1. s1226 a wide shot, an arm floating in; s1227 white shirt cuffs at both wrists. |
| hang_prim | s1227 | A hand in the camel sleeve over a dark cuff; no face. s1225 his face; s1226 the floating arm. |
| hang_twin | s1225 | A slim hand in the dove-grey sleeve, close. s1226, s1227 wide, an arm floating in. |
| door_handle_frost | s1225 | Hoar frost on the knob and plate, the keyhole glowing; 2.7 px. s1226 unchanged; s1227 heavier, 6.7 px. |
| door_handle_ice | s1227 | Heavier frost and a long icicle; 5.8 px. s1225 much like the frost pick; s1226 a step back. |
| door_handle_snow | s1225 | Snow heaped over the knob, icicles under it; 2.1 px. s1226 unchanged; s1227 a smaller cap. |
| w_rev | s1226 (base) | The old house just as `set_old_house` over the lot's fence; but the tree's lanterns are round balls, half black: v2 edits them boxy. s1225 tilted; s1227 lanterns floating across the front. |

**Not kept, tried again or replaced** (kept in `assets/gen/stills/`, logged):

- `door_closed_dec`: s1226 hung the banner low across the doors (it would hide the shirt when they open); s1225 and
  s1227 pushed in. v2 in round B: the banner's hem and pole only, above the transom; `door_open_dec` and D12's clips
  move to round C.
- `g2_half`: every take covered nearly every pane. `g2_flood_half` starts from `g2_q` s1227 (the lower half covered).
- `g8_watch_door`: s1227 was the shot, over his shoulder to the doors, but showed his bare head, without the teal
  beanie; s1225 copied the door with nobody, s1226 the stopwatch's pick. v2 in round B, his head out of the picture.
- `g4_in`: every take showed faces plainly through thin frost, young people unlike the cast. v2 in round B: the
  lower sash, the four's sleeves and gloved hands holding the lanterns to the glass. `g4_in_frost` to round C.
- `g9_low`: s1225 drew a different, narrow house beyond the gate; s1227 a misshapen book; s1226 unchanged. Dropped:
  TM57 takes `g9_dust_l`.
- `hang_pilot`, `hang_maint`: s1225 and s1227 showed the caroler's face in profile (the pilot bareheaded); s1226 the
  floating arm. Seed 1226 drew the wide shot on all five: the tree reference's framing won. v2 of each in round B,
  an edit of the `hang_lead` pick changing only the hand and sleeve; `hang_pilot_dark` to round C.
- Round B's gauge edits now say the needle points up and a little to the right, as in the pick, not straight up.

**Run:** the commands above; picks with `/tmp/.../takes.py <item>` (a labelled sheet of the takes) and an ORB
drift check, by hand. 114 PNGs, 1536x864 (manifest).

## 47. 2026-12-17 — The B-roll's variations, round B: 54 FLUX.2 stills, 15 picked; the first 26 clips, 25 picked; three small tools (GPU: FLUX.2, LTX-2.3; CPU)

Human interventions 38; decisions 22; production log 46. (Production log 46 said the code layers, `scripts/cut_fx.py`,
were in entry 47: they come with rough cut 2, a later entry.)

**New**

- `scripts/crop_still.py <in> <out> <x> <y> <w>`: a crop w wide at the picture's aspect, scaled back to its size
  (Lanczos).
- `scripts/band_mask.py <out> <w> <h> <feather> x,y ...`: a polygon mask (white = redraw) with a Gaussian edge, for an
  inpaint (`init` + `mask` + `denoise` in `config/stills.json`).
- `scripts/paste_key.py <target> <source> <out> x0,y0,x1,y1 [b_min L_min close feather]`: lays a prop back from
  another take: the source aligned to the target by ORB features and a RANSAC similarity, the prop keyed inside the box
  by warmth and lightness (Lab b* and L), closed, holes filled, its largest part kept and feathered; writes `<out>` and
  a `_paste.jpg` check.
- `config/stills.json`, stage `m4_vary_c` (10 items, round C): `g4_in_frost`, `hang_pilot_dark`, `door_open_dec`,
  `w_rev_dark`, `w_rev_banner`; and, inpainted inside a mask from a pick: `g7_deepest` v2 and `g7_buried` from
  `g7_deeper` (`assets/gen/masks/g7_deepest.png`, 37.5% of the picture, and `g7_buried.png`, 45.5%; denoise 0.92),
  `g8_buried` v2 from `g8_deeper` (`g8_buried.png`, 26.2%), `g9_snow` v2 from its own pick (`g9_snow.png`, 12.6%,
  denoise 0.9: below); `door_in_open` v2 (dark silhouettes, faces in the lanterns' shadow, `prop_lantern` as image 2).
- `config/shot_clips.json`: `g9_low_l` dropped and `g9_dust_l` (from `g9_snow` s1226) in its place; second tries in
  group `vary_c`: `g3_pilot_2`, `g3_maint_2` (one envelope, its blank back to the camera, 73 frames), `hang_twin_2`
  (the handle hooked over the branch in front, at the same height), `g9_snow_l_2` (from `g9_snow` v2's pick). Clips
  waiting on round C's picks moved to `vary_c`: `g4_in_frost_l`, `hang_pilot_dark`, `w_rev_banner_l`, `g7_most`,
  `g8_most`, `door_in_burst`, `door_in_slam`; `g8_watch_door_l`, `g4_in_l`, `hang_pilot`, `hang_maint`, `w_rev_l` to
  `vary_b`, from round B's picks.

**Run `m4_vary_b`** (`scripts/comfy_batch.sh m4_vary_b '.venv/bin/python -I scripts/stills.py --stage m4_vary_b'
'.venv/bin/python -I scripts/shot_clips.py --group vary_a' > log/render_logs/m4_vary_b.out`; 21:15:54 to 22:53:51):
54 stills (67-116 s a take), then 78 clips (26 clips, 3 takes each, 13-27 s a take). 5895 s; GPU 840.3 Wh (mean
513 W, peak 584 W, peak 32.1 GB); UPS 1140.8 Wh (mean 694 W, peak 828 W; 138 of 5,424 UPS samples failed). Stills
4259 s (GPU 611.5 Wh, UPS 839.2 Wh); clips 1615 s (228.0 Wh, 300.1 Wh). Lowest available RAM 28.9 GB, peak swap
7.0 GB, peak VRAM 31.3 GB; 35.8 GB available after.

**Picks, stills** (each take whole and at 1:1, hands, sleeves and props; drift by ORB and RANSAC against the still it
follows; `config/picks.json`):

| Item | Pick | Why; the others |
| --- | --- | --- |
| door_closed_dec | v2 s1226 | The blank banner on its snowy pole under the porch ceiling, its hem at the doors' top, the doors whole below; boxes snowed on at the far left; the envelopes' heap; 4.8 px. s1225 no banner; s1227 the pole across the doors' upper panels. |
| g8_watch_door | v1 s1227, cropped | Every v2 take failed (s1227 the bare head again and another shoulder; s1225 the door with nobody; s1226 the stopwatch pick). v1 s1227 cropped by 1.243 (`scripts/crop_still.py assets/gen/stills/g8_watch_door/g8_watch_door_s1227.png assets/gen/stills/g8_watch_door/g8_watch_door_s1227_crop.png 300 96 1236`), the head out of the picture; `g8_watch_door_l` starts from it. |
| g4_in | v2 s1227 | From the dark room, four sleeves outside the frosted lower panes, charcoal, black, camel, dove-grey, raising four lanterns to the glass; no head; hands soft behind the frost. s1225 three people, torsos to the shoulders; s1226 the arms inside the room. |
| hang_pilot | v2 s1226 | `hang_lead`'s framing, an older dark-brown hand in a long black sleeve (a white cuff's edge): each caroler's turn at the same branch. s1227 nearly the same; s1225 the lead's tweed sleeve. |
| hang_maint | v2 s1227 | An older brown hand, the olive waxed sleeve and cream knit cuff, the lanterns behind as in `hang_lead`. s1226 the lanterns gone, a yard instead; s1225 an olive tweed sleeve. |
| w_rev | v2 s1227 | The unlit lanterns now boxes on wire handles; the lit ones still round glows, which at this distance read as their bloom: marked in rough cut 2. 7.2 px from v1 s1226. s1225 a pear tree with pears in front; s1226 unchanged. |
| g2_in_cards | s1226 | Blank cards pressed over the panes, a lantern glowing through a gap, more on the floorboards; framed as `g2_in` by eye (ORB finds little in plain walls). s1225 23 px off; s1227 unchanged. |
| g2_drift | s1227 | Cards loose in the open sash, the porch roof heaped: the first frame of `g2_slow`. s1226 fewer in the air; s1225 unchanged. None put dozens in the air. |
| g6_close_snow | s1227 | A cap of snow on the rim, frost round the glass's edge, the needle where it was; a loop of its own, so 10 px off is no matter. s1226 a smaller cap; s1225 unchanged. |
| g6_close_clean | s1227 | A deep heap on the rim, the glass wiped clear, a streak at its right edge, the needle where it was. s1226 less snow; s1225 unchanged. |
| g7_sill_deep | s1227 | Snow and icicles along the sash's meeting rail, the sill's ridge higher, the window dark; 3.9 px: `g7_sill_tl`'s last frame. s1225 icicles in one corner; s1226 the window lit orange, icicles inside the glass. None drifted the snow up the pane. |
| hang_lead_dark | s1227 | The lanterns behind dark grey paper, a snapped branch hanging at the left, the house as in `hang_lead`; the hand's lantern glowing. s1225 no broken branch; s1226 the house gone. |
| door_open_env | s1228 | The doors open inward, lamplight on the porch, the empty shirt on a brass hook inside the right door, blue damp patches on its chest at 1:1, nobody; the envelopes where they were; 2.2 px. s1227 the chest stain a navy blot like ink; s1226 the shirt small in a narrow gap; s1225 barely ajar. |
| door_open_half | s1227, the envelopes laid back | The doors open on a dim hall, one lamp, the shirt on the right door's hook, blue damp patches at 1:1; every take dropped the envelopes' heap, so it is laid back from `door_closed_half`'s pick: `scripts/paste_key.py assets/gen/stills/door_open_half/door_open_half_s1227.png assets/gen/stills/door_closed_half/door_closed_half_s1226.png assets/gen/stills/door_open_half/door_open_half_s1227_env.png 690,580,1110,790 12 120 7 2` (aligned 0.6 px; a closing of 15 took in the door's panel through the heap's gaps, 7 does not). s1228 a third door in the opening; s1226 the shirt hung outside; s1225 the doors shut. |

**Not kept, tried again** (kept in `assets/gen/stills/`):

- `g7_deepest`, `g8_buried` (v1): the edits held to image 1 (0.1-10 px), the drifts as they were. v2 and `g7_buried`
  in round C inpaint a band from the pick (above).
- `door_in_open` (v1): s1226 kept the framing but drew round paper-ball lanterns; s1225, s1227 and s1228 moved the
  camera 12-17 px and showed the carolers' faces, strangers unlike the cast. v2 in round C; `door_in_burst` and
  `door_in_slam` to `vary_c`.
- `g9_snow` (round A's pick, s1227): reviewing its clip, made-up handwriting shows through the snow on the right-hand
  page, missed in round A (words on screen come from code). v2 in round C, the right-hand page inpainted under thick
  snow (`scripts/band_mask.py assets/gen/masks/g9_snow.png 1536 864 30 1030,290 1450,300 1465,440 1330,725 1060,725
  1015,470`), and clip `g9_snow_l_2` from its pick; `g9_snow_l` s1225 stands in.

**Picks, clips** (`scripts/clip_check.py <id>`: a sheet of five frames a take in `review/m4/clips/`, sharpness and
drift; every take also seen every 8-20 frames, and the stretch the cut uses frame by frame; `config/picks.json`,
"clips"):

| Clip | Pick | Why; the others |
| --- | --- | --- |
| g3_pilot | none | LTX printed on the envelopes as they fell: s1225 an address and a crest from frame 24; s1226 a letter unfolding, lines and a crest; s1227 letterheads with a red seal. `g3_pilot_2` in `vary_c`. |
| g3_prim | s1227 | An envelope out through the slot into the camel sleeve's hand, blank to frame 64 (the cut needs 58). s1225 a small crest on each; s1226 slides 16 px. |
| g3_twin | s1225 | Envelope after envelope, some caught by the dove-grey sleeve's hand, some to the heap; blank to frame 80. s1227 blank but fewer; s1226 slides 16 px. |
| g3_maint | s1227, for now | Blank to frame 44, then a faint scribble on the falling envelope; slides 25 px late. s1225 script from frame 30; s1226 print and a 70 px slide. `g3_maint_2` in `vary_c`. |
| g3_drift | s1225 | Envelopes onto the lead's hand over the drift, blank; past frame 85 the flap becomes two bars (unused). s1227 shapes like a 0 in the open slot; s1226 slides 20 px. |
| g3_heap | s1225 | Envelopes push out and tumble onto the heap, blank throughout; 0.6 px. s1226 print on each; s1227 a tripod and a handwritten list come in. |
| g2_flood_q | s1227 | From a few cards, the window floods with blank cards from frame 9, packed by 36; 1.4 px. s1225 cards fly out past it; s1226 waits, then jumps. |
| g2_flood_half | s1227 | From the lower half covered, packed by 36. s1225 a passer-by in a cap crosses in front at 33-48; s1226 waits to frame 30. |
| g2_flood_most | s1226, from 0.9 s | Still to frame 30, then cards pour in from the top, packed by 54; the sharpest. s1227 an orange blur at 18; s1225 cards fly out past it. |
| g2_spill | s1225, 2 s | Cards pour out under the raised sash onto the roof; 0.7 px. From frame 56 a stranger's gloved arm with a rake comes in at the right: the cut ends by frame 50. s1226 the window empties; s1227 zooms in 6%. |
| g4_snow_l | s1225 | The four at the frosted window, snow on their shoulders; a quiet loop, nobody turns; 0.1 px, sharpness 1.0. s1227 alike; s1226 one soft frame. |
| g4_deep_l | s1226 | Deep in snow at the window, flakes falling in front; nobody turns; 0.1 px. s1225 nearly frozen; s1227 zooms in 2%. |
| g6_close_l | s1226 | The gauge, tick marks only, the needle steady, flakes past it. All three alike; this one the most snow. |
| g7_more | s1226, from 1.7 s | The drift deep along the wing, the stars fading (frames 42-80). Every take reaches the last-frame guide through a wipe: s1225 a curtain of icicles; s1226 a slab of snow off the roof at 20-36 and a tripod at 8-12; s1227 a tripod and a walking figure. |
| g8_more | s1227 | The five wait, backs only, the snow on them and at their feet piling up over frames 0-40; smooth. s1226 jumps at 38; s1225 the door turns glazed at 30-75. |
| g8_watch_frost_l | s1226 | The camel sleeve's hand holds the frosted stopwatch up, the screen blank, three plain buttons, a tremble; sharpness 1.0. s1225 tilts it about; s1227 a little softer. |
| g9_snow_l | s1225, for now | The snowed-over book, nothing moving but flakes; but the still's handwriting (above): `g9_snow_l_2`. s1226 and s1227 a hand reaches in to brush the page. |
| g9_dust_l | s1225 | The ruled pages blank under a dusting, flakes falling; 0 px: the code's signatures go on its page. s1226 soft; s1227 a bamboo tripod and a hand at 40-110. |
| g10_sag_l | s1225, from 3.1 s | The blank banner sagging under snow, stirring (frames 78-120). A dark car drives past in front at 15-76; s1226 the banner jumps 55 px; s1227 a stranger with a tripod at 20-80. |
| g11_back | s1226 | The mover walks back up the path and steps, back to the camera, arms empty; the boxes stay; the camera creeps in 6%. s1225 pushes in 19%; s1227 a second man walks in past the camera. |
| hang_lead | s1227 | The pale hand in the charcoal sleeve hooks the boxy lantern on the branch, lets go at 24-28 and draws away; it swings; 3.3 px. s1226 the hand never lets go; s1225 a second lantern floats up, 78 px. |
| hang_prim | s1227 | The camel sleeve over the dark cuff hooks the tall lantern, lets go at 28, draws away by 56; the lanterns behind shift a little; 9.8 px. s1225 the lantern tumbles off; s1226 swings 65 px. |
| hang_twin | s1225, for now | The dove-grey sleeve sets the lantern on top of a higher branch, half out of the picture, lets go at 48. s1226 drops it; s1227 unhooks it and takes it down. `hang_twin_2` in `vary_c`. |
| door_handle_frost_l | s1225 | The frosted knob, the keyhole's glow, flakes past; 0.2 px. s1226 a flicker at 21; s1227 hardly any snow. |
| door_handle_ice_l | s1225 | The icicle stays on the knob. s1226 it fades from frame 24; s1227 hardly any snow. |
| door_handle_snow_l | s1225 | The knob under its cap of snow, icicles, flakes. s1226 jumps at 23; s1227 hardly any snow. |

LTX drew people, hands, tripods or a car into a still camera's picture in 11 of the 78 takes (a passer-by, a raking
arm, tripods, a second mover, a car, a walking figure, hands brushing a page): each is in a take not picked or outside
the stretch the cut uses.

**Run:** the command above; picks by hand from `scripts/clip_check.py`'s sheets and frame strips. 54 PNGs, 78 MP4s
(manifest). Still to come: round C's 32 stills and group `vary_b`'s 16 clips (run `m4_vary_c`, running), then group
`vary_c`'s 15.

## 48. 2026-12-17 — The B-roll's variations, round C: 32 FLUX.2 stills, 7 picked; group `vary_b`'s 16 clips, 15 picked; a clone patch (GPU: FLUX.2, LTX-2.3; CPU)

Human interventions 38; decisions 22; production log 47.

**New**

- `scripts/clone_patch.py <in> <out> <cx,cy> <w,h,angle> <dx,dy>`: covers an ellipse with the picture's own texture
  from dx,dy away (OpenCV's seamless clone, Poisson-blended): a few square centimetres of made-up writing under snow.
- `config/shot_clips.json`: `g7_most`, `g7_last` and `g8_most` lose their last-frame guides, and `g7_last` starts from
  `g7_deeper` like `g7_most` (the cut takes its later frames): the masked inpaints meant to be their last frames came
  back unchanged (below), and `g7_more`'s guide brought a wipe, not a build-up (production log 47). `hang_lead_dark_2`
  in `vary_c` (below), and `hang_pilot_dark`'s prompt rewritten the same way before its first run: the tree "hung with
  dark, unlit grey paper lanterns" (the old prompt said glowing ones, against its still), the handle hooked "over the
  snowy branch right in front of it, at the same height" (`hang_twin_2`'s), the hand drawing back "empty".

**Run `m4_vary_c`** (`scripts/comfy_batch.sh m4_vary_c '.venv/bin/python -I scripts/stills.py --stage m4_vary_c'
'.venv/bin/python -I scripts/shot_clips.py --group vary_b' > log/render_logs/m4_vary_c.out`; 22:54:37 to 23:50:56):
32 stills (61-97 s a take), then 48 clips (16 clips, 3 takes each, 10-28 s a take). 3397 s; GPU 480.2 Wh (mean
509 W, peak 583 W, peak 32.1 GB); UPS 654.3 Wh (mean 640 W, peak 837 W; 2,796 samples in 3,397 s, 77 failed).
Stills 2463 s (GPU 356.6 Wh, UPS 487.4 Wh); clips 913 s (GPU 123.1 Wh, UPS 165.7 Wh, an undercount: 730 samples,
48 failed, its mean of 416 W below the GPU's own 486 W). Lowest available RAM 30.2 GB, peak swap 8.3 GB, peak VRAM
31.3 GB; 36.0 GB available after.

**Picks, stills** (as in production log 47; `config/picks.json`):

| Item | Pick | Why; the others |
| --- | --- | --- |
| g9_snow | v2 s1226, one patch cloned over | The right-hand page under snow but for one patch of ruled lines with a squiggle, covered with the snow 100 px above it: `scripts/clone_patch.py assets/gen/stills/g9_snow/g9_snow_v2_s1226.png assets/gen/stills/g9_snow/g9_snow_v2_s1226_clean.png 1172,522 200,84,8 0,-100` (1.0% of the picture); 0.7 px from round A's pick, so the code's signatures still fit. s1225 (0.1 px) and s1227 (0 px) kept the writing. |
| g4_in_frost | s1225 | Thick frost over both panes, crystals feathering up from below, the four lanterns' glows blurred where they were, nobody to be seen; 5.8 px. s1226 alike, smoother, 9 px; s1227 unchanged, the four arms through clear glass. |
| hang_pilot_dark | s1227 | The lanterns behind now dark grey paper, a snapped twig hanging at the left, the pilot's hand and its lantern glowing as in `hang_pilot`; 4.2 px. s1225, s1226 the lanterns dark but no broken branch. |
| door_open_dec | s1228, December's props laid back | The doors wide on the lamp-lit hall, the shirt on a brass hook inside, blue damp patches at 1:1, nobody; but no banner, boxes or envelopes. Five pastes from `door_closed_dec` v2 s1226 with `scripts/paste_key.py`, each aligned (3.3-3.5 px): the banner's cloth keyed by lightness (`385,55,1130,358 -200 160 9 2`), its pole and snow as a box (`385,58,1130,136 -200 -1 1 2`), the porch floor's snow (`405,692,1110,795 -200 -1 1 3`), the boxes (`0,430,312,795 -200 -1 1 3`), the envelopes keyed by warmth (`760,630,1125,775 12 150 3 2`: L 150 and a closing of 3 keep out the shut doors' dark foot, which 120 and 7 took in); `door_open_dec_s1228_props.png`, the steps `_p1` to `_p4` beside it. The banner's hem now hides the doors' tops, and the lamplight on the floor is under the pasted snow. s1227 the banner's pole without its cloth, no envelopes; s1226 the doors still shut, the shirt hung on their face; s1225 no props. |
| door_in_open | v2 s1226 | The framing kept (0.3 px), the shirt close at the right, the doors swung in, the snowy night through the doorway: four dark figures far off on the path holding boxy lanterns low, faces in shadow at 1:1. Four, not five, and their hats and coats are not the cast's (two beanies, two aviator caps, one cream scarf): small and dark, marked in rough cut 2. s1225 79 px off, the shirt pushed aside; s1227 the shirt turned white, five or six people; s1228 mirrored. |
| w_rev_dark | s1227 | Every window of the old house black, the tree, its lanterns, the porch lamp and the doors' light as in `w_rev` v2; 0.1 px: the reverse angle's windows for the code. s1225 the lanterns turned to glowing pears; s1226 round lanterns, 6.8 px. |
| w_rev_banner | s1227 | The blank banner hung on ropes from the eaves over the house's right half, as in `g10_banner`'s pick; deeper snow beyond the fence; 0.1 px from `w_rev` v2, so its windows' masks fit. It hides all but three windows. s1225 reframed 15.9 px, the lanterns pears; s1226 a smaller sheet over the porch, 8.7 px. |

**Not kept** (kept in `assets/gen/stills/`): `g7_deepest` v2, `g8_buried` v2 and `g7_buried`, the masked inpaints
(denoise 0.92, image 1 the pick they start from): all nine takes came back as their image 1 (0.1-0.2 px; mean
difference 2.7-5.4, the drifts reshuffled, no higher). FLUX.2 keeps what image 1 shows even inside a mask (as with the
props, production log 23). A raised drift drawn on the CPU (each column's drift stretched up to a new top) smeared the
snow into vertical streaks and dragged the porch steps: not used. The later G7 and G8 returns are LTX time-lapses from
the deeper picks with no last frame (above).

**Picks, clips** (as in production log 47; `config/picks.json`, "clips"; the in-points are rough cut 2's):

| Clip | Pick | Why; the others |
| --- | --- | --- |
| g2_in_flood | s1225, from 0.5 s | The window and its lanterns, then blank cards slap onto the panes from frame 14 and blow past the lens, warm and blurred; the floor littered by 42. s1226 a dark stool with a red thing on it walks through the room (12-48); s1227 the cards blowing past carry scrawls like writing (30-40). |
| g2_slow | s1227, from 1.3 s | The most cards in the air, blank at 1:1, turning slowly down past the packed window onto the heap (30-96); 0.1 px. s1225 and s1226 fewer, mostly at the window. |
| g4_in_l | s1225 | The only take with no intruder, but held still (0.06 a frame: the lanterns and the shapes behind the frost don't move): a slow push-in in code. s1226 a tripod's arm swings through at 28-50; s1227 a tripod walks in at 30 and stays. |
| g6_close_snow_l | s1225 | The frosted, snow-capped gauge, its needle held through all 121 frames, snow falling gently behind. s1226 and s1227 hold the needle too but throw big blurred flakes across the lens (30-55). |
| g6_close_clean_l | s1225 | The gauge wiped clean under its cap, the needle where it was throughout. The others as above. |
| g7_sill_tl | s1227, from 1.36 s | The cut's 1.6 s (frames 34-74): snow builds on the sash's middle rail and icicles grow; the sill's drift barely grows. Every take turns warm at the end as its last guide comes in, like lamplight or dawn (s1225 from 48, s1226 from 87 after a jump at 37, s1227 from 79): the cut ends before. |
| g8_watch_door_l | s1225 | The camel sleeve's hand holds the stopwatch up to the closed doors, its screen blank at 1:1 for the code's 7:47; held almost still, no tremble. The three alike. |
| hang_pilot | s1227, from 0.9 s | The older hand in the black sleeve holds the lantern's handle on the branch, lets go at 44 and draws back out of the picture; the lantern hangs and sways; 3.2 px. s1226 the lantern hangs crooked and swings hard; s1225 the camera moves 67 px. |
| hang_maint | s1226, from 0.6 s | The olive waxed sleeve and cream cuff hook the lantern, let go at 28 and drop out of the picture; the lantern swings wide and settles by 72; 9.6 px. s1227 lets go cleanly but the maintainer's head and shoulder rise into the bottom right from 56; s1225 lifts the lantern off again at 36. |
| hang_lead_dark | none | All three take the lit lantern away instead of hanging it: s1225 off to the right (30-55), s1226 gone by 36 (24.7 px), s1227 down out of the picture. `hang_lead_dark_2` in `vary_c` (above). |
| door_burst_env | s1225 | The doors fly open at 11-14 with a puff of snow off the threshold, the hall lamp-lit, the shirt still on its hook, blue patches at 1:1; the envelopes stay; 4.9 px. s1226 a flame-like glare fills the doorway at 24; s1227 the shirt swings out through the opening door as if lifted (14-22). |
| door_slam_env | s1225 | The doors slam shut at 8-12; a slab of snow drops off the porch roof's edge and bursts in front of them (12-30); the envelopes stay. s1226 a bigger snow cloud hides the doors; s1227 the doors close slowly. |
| door_burst_half | s1227 | The doors part at 10-12 onto the dim hall, one wall lamp, the shirt on its hook, still to the end; 6.0 px. s1225 a pale blur with a head-like shape flies out of the doorway at 12, a brown one at 16; s1226 a shimmering blob at 20, the shirt blown about at 28. |
| door_slam_half | s1227 | The doors swing shut at 12-23, a thread of light between them, then shut; 1.5 px. s1226 jumps from open to shut at 21; s1225 a sheet of snow drops across the doorway while the doors stay open. |
| door_bang_env | s1225 | The doors bang open at 10 and a heavy curtain of snow falls off the eaves in front of them (10-26), then the lit hall and the shirt on its hook. s1226 a red-haired figure in white walks out of the doorway (30-48); s1227 the shirt flies forward off its hook and back (20-30). |
| w_rev_l | s1225, frames 87-120, looped | The camera held (0.2 px); a grey van drives across the street in front of the house from frame 20 to 86, so the cut plays 87-120 forward and back. s1226 and s1227 pull focus to the fence mid-clip, s1227 also reframing. |

LTX drew a stool, tripods, a van, a figure walking out of the doorway or a head-like blur into a still camera's
picture in 6 of the 48 takes; the one picked (`w_rev_l` s1225) is used only after its van has gone. The shirt is never worn in any
take; in two it moves off its hook as if lifted (not picked).

**Run:** the command above; picks by hand from `scripts/clip_check.py`'s sheets and frame strips. 32 PNGs plus the
clone and paste outputs, 48 MP4s (manifest). Group `vary_c`'s 16 clips are run `m4_vary_d` (next entry).

## 49. 2026-12-18 — The B-roll's variations, group `vary_c`: the last 16 clips, 15 picked (GPU: LTX-2.3)

Human interventions 38; decisions 22; production log 48.

**Run `m4_vary_d`** (`scripts/comfy_batch.sh m4_vary_d '.venv/bin/python -I scripts/shot_clips.py --group vary_c' >
log/render_logs/m4_vary_d.out`; 2026-12-17 23:51:53 to 2026-12-18 00:06:42): 48 clips (16 clips, 3 takes each,
10-27 s a take). 908 s; GPU 124.9 Wh (mean 495 W, peak 582 W, peak 32.1 GB); UPS 162.3 Wh (mean 692 W, peak 837 W;
46 samples failed). Lowest available RAM 27.9 GB, peak swap 4.5 GB, peak VRAM 31.3 GB; 36.0 GB available after.

**Picks** (as in production log 47; `config/picks.json`, "clips"; the in-points and clean frames are rough cut 2's):

| Clip | Pick | Why; the others |
| --- | --- | --- |
| g3_pilot_2 | s1227, from 0.4 s | One plain cream envelope pushes out under the brass flap, blank at 1:1; the older dark hand in the black sleeve waits below, then reaches up and takes it (48-66). s1225 and s1226 a letter with lines of print slides out instead. Replaces `g3`'s return in April (rough cut 1's). |
| g3_maint_2 | s1225, from 0.3 s | One blank envelope into the maintainer's hand (olive sleeve, cream cuff); it tips off her palm onto the heap (48-58); the door holds still by phase correlation (clip_check's 24 px is the envelope). s1226 handwriting on the paper; s1227 she misses it, then a second hand at the left edge. Replaces `g3_maint` s1227, which drew a scribble at 44. |
| g4_in_frost_l | s1225, clean frames 58-120, looped | The frosted panes and the four lanterns' blurred glows, nearly still; a dark shape like a head or a cap passes low in front of the glass at 21-57; a slow push-in in code. s1226 and s1227 a tripod walks across the window. |
| g7_most | s1225, frames 0-41 | No take builds the drift up without a last frame: s1225 the wing's windows light up from inside from 60 (they must stay dark), s1226 pans off the house, s1227 the windows glow orange and it zooms 17%. Its first 41 frames are `g7_deeper`'s picture: October's G7 shows the drift no deeper than July's end. Marked in rough cut 2. |
| g7_last | s1225, frames 0-37, pushed in | The same failure (s1225's first 48 frames match `g7_most` s1225's: the same seed and image). December's G7 is the same picture with a push-in in code. Marked. |
| g8_most | s1227, from 2.9 s | Frames 72-120: the five wait, backs only, snow on their shoulders and caps, and soft mounds of snow rise in front of them to their waists, the lanterns at their feet glowing through; the picture eases back 13% over the take. s1225 the caroler in the camel coat turns into a column of snow from 24; s1226 pulls back 27% and the five shift about. |
| g9_snow_l_2 | s1225 | The book under thick snow, both pages blank at 1:1, the pen in the gutter; held almost still (the snow layer in code adds December's flakes). s1226 and s1227 a hand reaches in to brush the page. Replaces `g9_snow_l` s1225 and its handwriting. |
| hang_twin_2 | none | All three take the lantern away again: s1225 lifts it off the branch and out of the picture, s1226 lowers it out, s1227 carries it off. `hang_twin` s1225 stays (it sets the lantern on a higher branch). The stills have the hand holding the lantern by its handle under the branch, and LTX reads that as unhooking. |
| hang_lead_dark_2 | s1226, frames 0-32 | The pale hand in the charcoal sleeve holds the lit lantern on the branch among the dark ones, lets go at 28 and draws back; at 32 the lantern hangs from the branch; from 34 it falls out of the picture, so the insert is cut to 1.3 s. s1225 and s1227 carry it away. |
| hang_pilot_dark | s1226, from 0.4 s | The older hand lets go at 26 and drops away; the lit lantern hangs among the dark ones and sways to the end; a dark shoulder at the right edge at 30-40, no face. s1225 a face comes in at the right edge at 72; s1227 carries the lantern off. The rewritten prompt's only clean hang in six takes. |
| door_burst_dec | s1225, from 0.4 s | Under the snowy banner the doors burst open at 12-14 in a blast of snow, then the hall and the shirt on its hook, blue patches; the boxes and envelopes stay. s1226 a flame-like glare in the doorway and the banner jerks; s1227 a small brown animal at the threshold at 22. |
| door_slam_dec | s1227, from 0.85 s | The doors half open on the hall and the shirt, then shut in one frame (24-25), a hard slam; the banner, boxes and envelopes hold. s1225 an avalanche off the roof wipes the banner away and it comes back; s1226 a small figure in the hall at 12 and the banner gone at 36. |
| door_slow_dec | s1225, from 0.9 s | Frames 22-70: both windows' light dims out, the doors creak open at 34-50 onto the hall and the shirt, then the windows' light comes back, filling down from the top like a blind. s1226 a snow cloud with a red spot in it bursts at the right; s1227 a tripod walks across. |
| door_in_burst | s1225, from 0.5 s | From the hall, the shirt close at the right: the doors part at 14 and swing wide by 24 onto the blue snowy night, the carolers dark against it with their lanterns low, faces in shadow; they shuffle into a row by 30. s1226 a sweep of snow across the lens; s1227 the doors open less wide. |
| door_in_slam | s1227, from 0.4 s | The doors swing shut on the carolers at 10-25, the night narrowing to a seam. s1225 alike, slower; s1226 a flash after they shut. |
| w_rev_banner_l | s1225, clean frames 0-25, looped | The banner over the house's right half, the lanterns glowing, held; then every take pulls focus to the fence at 27-95, as `w_rev_l`'s did. s1227 a figure walks along the fence. |

The door clips' in-points put each burst or slam inside its cut (rough cut 1's events there run 0.5-1.1 s): June's
`door_burst_env` 0.4 s, `door_slam_env` 0.25 s, `door_bang_env` 0.32 s; September's `door_burst_half` 0.36 s,
`door_slam_half` 0.4 s.

Without a last frame, LTX kept the time-lapse's camera but not its build-up: the snow never deepened in `g7_most` or
`g7_last`, and in four of six takes the wing's dark windows lit up. With last frames (production log 47) it wiped to
them. G7's October and December returns are marked in rough cut 2 for a deeper drift made another way, or for the
human to drop the build-up there.

LTX drew a tripod, a figure, a face, a small animal or a flash into a still camera's picture in 7 of the 48 takes,
and the hand took the lantern away in 6 of the 9 hanging takes.

**Run:** the command above; picks by hand from `scripts/clip_check.py`'s sheets and frame strips. 48 MP4s (manifest). `scripts/clip_check.py`'s
sheets for groups `vary_b` and `vary_c` (production logs 48, 49) in `review/m4/clips/`, committed with entry 49's
correction (its heading first had 14 picked).

## 50. 2026-12-18 — Rough cut 2: the B-roll's variations in the cut, and the first code layers (CPU)

Human interventions 38; decisions 22 (its "As made" added here); production logs 45-49.

- `scripts/build_rough_cut_v2.py` (new): `config/rough_cut_v2.json` from rough cut 1's `config/rough_cut.json`. It
  keeps every verse clip, every take time and the cut's order, and swaps the countdowns' returning B-roll for the
  variations: 53 new sources, used by 75 of the 171 events; 84 events new or changed. The 11 more than rough cut 1's
  160 are the lantern hung in the tree in seven verses (each tree shot after it starts later), D6's second bang and
  the appendix's door handle frosted, iced and snowed over. A variation whose clip has no pick in `config/picks.json`
  leaves rough cut 1's shot (none now). In-points and window sets are in `config/rough_cut_v2_inputs.json`; a few sources play clean frame ranges forward and back
  (`w_rev` 87-120, `w_rev_banner` 0-25, `g4_in_frost` 58-120). Each new shot carries its CHECK mark, and the
  variations' shortfalls their own: G7's October and December drift no deeper than July's (the same picture,
  December's pushed in), D10's carolers from inside are four dark strangers, the twin's lantern on top of a branch,
  W's lit lanterns round from across the street, and G4 from inside held still.
- `scripts/cut_fx.py` (new): the code layers, applied frame by frame in RGB and seeded from `config/seeds.json`.
  **Windows**: each of the old house's windows a mask where its lit still and its dark edit differ (16 on the front,
  12 from across the street), dimmed toward the dark still: in the storm's four cuts to W (TM37-38) 2, 6, 10 and 13
  of the 16 dark, each cut fading out 1-3 more after a flicker; W from the new house's lot flickers one window in
  October and one of the banner's three in December. **Signatures**: one ruled line in ten on the guestbook's page
  signed with a scribble (not words), inked only where the page is bright (G9, its October dusting). **Push**: a slow
  crop for a shot that comes back unchanged (8 events: the tree's returns, G4 from inside, December's G7). **Snow**:
  flakes in front of the outdoor B-roll, none to April, then 60, 120, 160, 220, 280 and 450 a frame by verse to
  December, none in the coda.
- `scripts/rough_cut.py`: reads `config/rough_cut_<v>.json` (`v1` keeps `config/rough_cut.json`); the picture's frames
  go to the encoder as raw RGB through `cut_fx`'s layers; each event's caption names its layers.

**Run:** `.venv/bin/python -I scripts/build_rough_cut_v2.py`, then `/usr/bin/time -v .venv/bin/python -I
scripts/rough_cut.py v2 > log/render_logs/rough_cut_v2.out 2>&1` (CPU only, 1:57, 680% CPU, peak RSS 727 MB).
`review/m5/rough_cut_v2.mp4` 5:46.80, 121.8 MB; `rough_cut_v2_send.mp4` 31.3 MB (29.8 MiB); intermediates in
`renders/rough/v2/` (338 MB). 171 events, 231 overlay spans, 73 marks (`review/m5/rough_cut_v2_marks.md`): AUDIO 25,
CODE 20, CHECK 24 (rough cut 1 had 11), GAP 4 (6). Checked by frames at every new shot and the storm's W cuts:
the windows' masks hold on their clips, the pushes and the clean loops play, the shirt hangs on its hook in every
door shot. The marks file's header was first written with rough cut 1's config and log; `rough_cut.py` now names
each cut's own.

**The variations, all told** (production logs 46-49): 200 FLUX.2 stills, 52 picked; 58 LTX-2.3 clips in 174 takes,
55 picked (the retries counted). GPU 2,802 Wh over 6.05 h of runs (`m4_vary_a` stopped, 0.42 h, 172.7 Wh; `m4_vary_a2`
2.80 h, 1,184.2 Wh; `m4_vary_b` 1.64 h, 840.3 Wh; `m4_vary_c` 0.94 h, 480.2 Wh; `m4_vary_d` 0.25 h, 124.9 Wh); the
UPS 3,984.6 Wh (an undercount where samples failed).

## 51. 2026-12-18 — M1: the human's audio cut post-filtered and mapped against the take (GPU: music-deslop; CPU)

Human interventions 39.

- **Inputs** (copied from `~/Downloads` with `cp -p`; git-ignored, in the manifest): `audio/cut/twelve-months-cut.wav`
  (the Logic master: 48 kHz stereo f32, 283.91 s, sample peak −1.04 dBFS, −13.9 LUFS, sha256 `a6740129…`) and
  `audio/cut/stems/` (eight AIFF stems, 48 kHz stereo s16, 281.94 s; the master runs 2 s longer, its reverb tail).
- **Post-filter:** music-deslop M6f, the release chain as in the earlier projects. `~/Code/music-deslop` is on its
  local branch `ryr-yue2` at `bb374a4`, clean; against `68441e2` (the commit the other projects used) it adds only
  training configs, data loaders and the audition page, nothing on the inference path, and `uv.lock` is the same.
  `scripts/power_run.sh m1_postfilter "cd ~/Code/music-deslop && /usr/bin/time -v uv run --frozen python -m
  postfilter.infer --in <repo>/audio/cut/twelve-months-cut.wav --out <repo>/audio/postfilter/.new-cut-deslopped.wav
  --ckpt ../music-deslop-data/release/m6f_10k.safetensors --source suno" > log/render_logs/m1_postfilter.log`:
  34.3 s, 7.4 GB peak RSS, peak VRAM 4.0 GB; GPU 2.28 Wh (peak 560 W), UPS 3.73 Wh; lowest available RAM 29.1 GB.
  Renamed to `audio/postfilter/twelve-months-cut-deslopped.wav`: s24, 283.91 s, sample peak −0.66 dBFS, −13.8 LUFS,
  LRA 9.2 LU, sha256 `70ef7c1a…`. Against the cut: 0-sample lag; the change is −36.5 dB re the music (−41.4 to −24.9
  dB per 2 s window, the most at 258 s, D12's shouts), in line with the earlier projects (−33 to −36); the reverb
  throws and silences are kept as they were (within 0.4 dB).
- **The edit map:** `.venv/bin/python -I scripts/edit_map.py` (new; 7 s) -> `timing/edit_map.json`. The cut's eight
  stems against the same eight of Suno's, summed to mono at 8 kHz, 1 s windows every 0.25 s: each window's offset into
  the take by normalized correlation (the running offset first, the whole take when that fails, a jump kept only if
  it holds a second); windows that match nothing are tried on the lead and backing stems alone at a neighbour's
  offset (the human muted the instruments there); each boundary placed to 5 ms. The master plays 0.98 ms (47 samples)
  behind its stems, as in All Systems Operational; the take 0 behind Suno's stems.

| Cut (s) | Take (s) | Shift | What |
| --- | --- | --- | --- |
| 0-116.25 | 0-116.25 | 0 | The intro and verses 1-7, as the take has them |
| 116.25-117.50 | — | | The hard cut after "(doesn't co-": stems silent 1.25 s, the master's reverb throw dying away (TM28, TM29) |
| 117.50-144.75 | 116.28-143.53 | +1.22 | Verse 8 and the storm, which stops on "agents" before "Developers!" (TM30-TM38) |
| 144.75-148.61 | — | | The storm's throw, then silence: stems silent 3.25 s; at 148.08 the take's own hit at 151.58 s, a click (TM40) |
| 148.61-226.81 | 152.18-230.38 | −3.58 | The interlude and verses 9-11; the 8.05 s of the storm from 143.53 to 151.58 s are gone |
| 226.81-228.00 | — | | The hard cut on "a-fail-": stems silent 1.0 s, the throw (TM64, TM65) |
| 228.00-267.82 | 231.58-271.39 | −3.58 | Verse 12, its first 1.75 s the choir's pickup alone (instruments muted) |
| 267.82-271.00 | — | | The hard cut after "pear tree": stems silent 3.18 s, the throw (TM73, TM74) |
| 271.00-281.50 | 272.94-283.44 | −1.94 | "(planted twenty twenty-one)", the lead alone (instruments muted to 272.5), then the coda and "uptime" |
| 281.50-283.91 | — | | The last chord's fade, then the master's throw (TM80) |

- Not changed: the intro (the take's 10.2 s; human interventions 39), the rests, holds and shout counts of D5-D12, the
  coda, Suno's "uptime". So the AUDIO marks of rough cuts 1 and 2 are closed: what the cut does, and the rest as the
  take has it.
- TM83 (the human's overdub session) is retired: there are no overdubs. TM79's line is Suno's.

**Run:** the two commands above. `audio/postfilter/twelve-months-cut-deslopped.wav` is the video's audio from rough
cut 3 on.

## 52. 2026-12-18 — The video notes on rough cut 2: the stills, the moving takes and the pilot's line (GPU: FLUX.2, LTX-2.3, LongCat; CPU)

Human interventions 39; production log 50.

**What the notes found** (rough cut 2's frames, and each clip's mean change a frame, 0-255, at 320x184):

- TM05 (`tm05_arrive` s1227 from `tm05_arrive_lead` s1228): the lead close to the camera, the four at the porch as
  tall as its doors; the clip walked them up onto the porch where the steps were not.
- TM06, TM07, TM11, TM18, TM26: every one locked off. `config/shot_clips.json` puts "A locked-off shot on a tripod:
  the camera does not move, zoom or pan." before every prompt (round 1's takes slid and pushed in where nothing
  should move), and the loops (`_l`) hold still by design. `g1a_l` 0.12, `shirt_lit_l` 0.21, `c1_v03_2` 0.36; the C1s
  move only their people (`c1_v01` 2.7, `c1_v07` 2.2). G1e (TM53, TM61, 3.3 and 5.1 s) and G1f (TM73, 4.7 s) are the
  same kind of tree shot, held as long: they get the same fix, unasked (marked).
- TM12 (`g3_slot_2` s1227): the take holds still for its first 21 frames (0.07-0.78 a frame), then the envelope moves.
- TM19 (`hang_twin` s1225): the hand lifts the lantern up out of the picture. TM61 (`hang_pilot_dark` s1226): from
  1.0 s the handle's top is in the air under the branch. The other hanging inserts (TM10, TM12, TM14, TM25, TM53),
  checked at their in-point, middle and last frame: each lantern's handle on the branch.

**Run `m5_fix_a`** (`scripts/comfy_batch.sh m5_fix_a '.venv/bin/python -I scripts/stills.py --stage m5_fix'
'.venv/bin/python -I scripts/shot_clips.py --group m5_motion' '.venv/bin/python -I scripts/lipsync_faces.py --config
config/lipsync_verse/v06_open.json --takes-only' > log/render_logs/m5_fix_a.out`): 2026-12-18 02:14:39 to 02:50:53,
2174 s; GPU 274.8 Wh (mean 455 W, peak 583 W, peak 32.1 GB), UPS 390.0 Wh (mean 616 W, peak 837 W; 40 samples failed); lowest
available RAM 23.1 GB, peak swap 5.3 GB, peak VRAM 31.3 GB; 36.2 GB available after. The 12 stills 1371 s (165.9 Wh),
the 15 clips 375 s (52.3 Wh, 23-31 s a take), the pilot's take 404 s (56.2 Wh).

**The stills** (FLUX.2 [dev] edits, 1536x864; stage `m5_fix`; `config/picks.json` "stills"):

| Item | Pick | Why; the others |
| --- | --- | --- |
| tm05_arrive_2 (set_old_house, cast_backs5, prop_lantern) | s1225, fixed | The five from behind halfway up the path, one lantern each (the pilot's in front of him), feet on the flat path, heads level with the porch roof but well in front of it: with the people 1.75 m and the porch posts 2.8 m, the two agree on a camera 1.3 m up. It hung the tree's lantern lit, under a branch with nothing holding it: cleared in code (`config/set_fix.json`; `scripts/set_fix.py fix tm05_arrive_2_s1225`), the night to its right mirrored in; G1a lights the tree's first lantern in the next shot. s1226 heads at the first-floor windows' tops and the house close behind: the same giants; s1227 a sixth person, the lead with two lanterns; s1228 four, at the porch, as tall as its doors. |
| hang_twin_hook (hang_twin) | s1226 | The wire handle hooked over the branch at 1:1, the lantern hanging from it; her open hand below in the dove-grey sleeve, empty. s1225 her hand still grips the branch and the handle; s1227 the hook under the branch, unclear; s1228 the handle hooked on a twig. |
| hang_pilot_dark_hook (hang_pilot_dark) | s1226 | The handle over the branch's knot, the lit lantern among the dark ones; his open hand below in the black sleeve. s1225 the hand still holds the handle; s1227 the hook into the branch's underside; s1228 hung from a blurred twig. |

**The moving takes** (LTX-2.3, 121 frames, each with its own camera sentence in place of the default; group
`m5_motion`; `review/m4/clips/<id>_takes.jpg`, `review/m4/clips/clip_check.json`):

| Clip | Pick | Why; the others |
| --- | --- | --- |
| c1_v01_m (TM06; "dolly forward") | s1225, frames 0-85 | The five sway and edge toward the doors while the picture drifts and, from 40, eases back (clip_check: 149 px, scale 0.78 by the end); backs only to 80, where the maintainer starts to turn her head (her profile from 86, not used). s1226 the lead turns his face to the camera, and from 85 everyone lifts their lanterns overhead, a sixth hanging at the top right; s1227 barely moves (12 px). |
| c1_v03_m (TM11; "track left to right") | s1227 | The camera pulls back as the five walk up the path to the door, the lead's hand on the pilot's shoulder, backs only (177 px, 0.86). s1225 the house's windows go dark at 60 and come back; s1226 tracks right and pushes in until the lead leaves the picture at 45, the maintainer's face in profile from 60. |
| c1_v07_m (TM26; "push in, drift left") | s1227 | A smooth push-in past the pilot's cap onto ChatGPT and the twin at the doors (697 px; the lead leaves at 55), the twin's cheek at the edge of her profile from 70. s1225 pulls back and the five swap places at 85-100, the twin's head a child's size; s1226 ChatGPT turns round to the camera. |
| g1a_m (TM07; "glide in, drift left") | s1227 | A slow push-in on the tree (scale 1.40), the lantern hanging by its handle from the branch throughout. s1225 a figure leaps through the picture and the lantern goes; s1226 a branch sweeps across the lens. |
| shirt_lit_m (TM18; "creep forward; the gust lifts the sleeves") | s1227, from 0.32 s | The gust swings the shirt out on its hanger and back, snow blowing in across the hall; it never leaves the hook, its damp patches blue. The camera holds (18 px): the shirt's motion is the move. s1225 the shirt flies off the hook and back; s1226 it floats free in the hall, arms out as if worn: rejected. |

**The pilot's line** (TM20, `v06_open`; human interventions 39: "TM20: don't give the line to Gemini, the voice
doesn't match the singer. maybe Copilot?"): `config/verse_clips.json` gives "my true love gave to me:" (85.03-87.05 s)
and "FIVE HUNDREDS!" (89.2-90.75 s) to the pilot, driven by the lead stem in those spans only, prompt "sings a
Christmas carol"; the twin is the base take's, singing with the choir; the pilot no longer hums the bass there.
Take `copilot_part` s1225 (480x1168 from the crop [819, 136, 1059, 720] x2; 325 s, mattes 15 s, props 49 s): mouth shut
before 85.0 s and through ChatGPT's "six degraded", singing his line, wide open on "FIVE HUNDREDS!"; the cap, goggles
and white scarf as the cast.

**Run `m5_fix2`** (`scripts/comfy_batch.sh m5_fix2 '.venv/bin/python -I scripts/shot_clips.py --group m5_fix2' >
log/render_logs/m5_fix2.out`; 02:51:14 to 02:57:00): 15 clips, 344 s; GPU 43.6 Wh (mean 455 W, peak 582 W, peak
32.0 GB), UPS 59.4 Wh (mean 602 W, peak 774 W; 15 samples failed); lowest available RAM 29.5 GB, peak swap 6.1 GB, peak
VRAM 31.2 GB; 36.1 GB available after.

| Clip | Pick | Why; the others |
| --- | --- | --- |
| tm05_arrive_2 (TM05; 121 frames; the camera follows at walking pace) | s1226, frames 0-100 | The five walk away up the flat path, the camera behind them, smaller as they go and short of the steps at the end; their heads stay below the porch roof, and the porch and the people agree on a camera about 1.35 m up. All three takes alike; s1226 eases in, s1227 jolts at 20 (clip_check 50 px), s1225 creeps in 5%. |
| hang_twin_hook (TM19; 73 frames) | s1225, frames 0-50 | Her open hand under the hooked lantern draws away at 20-30; the lantern swings on its handle, still over the branch, and settles by 50. s1226 alike, the hand gone by 18 and the lantern barely moving; s1227 the hand comes back and takes hold of it. |
| hang_pilot_dark_hook (TM61; 73 frames) | s1226, frames 0-50 | His open hand flicks up and nudges the lantern from below at 20, lets go; it swings and hangs from the branch's knot among the dark ones. s1225 the arm flies up out of the picture at 36; s1227 the lit lantern turns dark. |
| g1e_m (TM43, TM53, TM61; unasked) | s1227, x0.94 | A push-in toward the broken branch, the dark lanterns turning on it, some on the snow (scale 1.79). s1225 and s1226 a dark figure walks through the picture carrying a lantern. |
| g1f_m (TM73; unasked) | s1227 | The camera drifts along the fallen trunk toward the porch, its crown full of lanterns on the roof, the porch's hanging from it (scale 1.17). s1225 travels so far that the crown leaves the roof; s1226 alike, rougher at 40. |

**Masks** (human interventions 39: "Check masks throughout, but particularly: TM15, TM20, TM68"; `scripts/mask_scan.py`
on every clip, its sheets in `review/m4/mask_scan/`):

- **TM20** (`v06_open`): the worst spot of all 13 clips (4411) was the lead's coat at the frame's left edge, cut off
  straight down: "follow" moves his take up to 50 px right with his base, and his take's coat ran out to its crop's
  edge. New matte option `"follow_band"` (`scripts/lipsync_faces.py`, set through `scripts/verse_clips.py`): over 72
  px inside the moved take's edge, on the side named, the take fades into the base's own frame and the matte takes in
  the base's person; the seam is gone, and a faint outline along the coat stays (877). With the twin's take gone, the
  twin's lantern, hanging in front of ChatGPT and the maintainer, was drawn by both their takes a few px off the base's:
  a dark notch beside the bells (3229). An `"under"` point on it for ChatGPT's take alone moved the fault to its right
  edge (3634); on both takes, with 12 px round it for his and 10 for hers (`"under_ring"`, now passed through by
  `scripts/verse_clips.py`), the notch went and the right edge's doubled rim fell to 1483, a pale sliver beside it
  where his take, aligned to the base, moves up to 17 px; with 20 px round it for his, to 728, a faint pale edge at
  the lantern's top right late in the clip. That region (130 by 180 px round the lantern) changes from frame to frame
  by 1.61 levels, against the base's 1.47 and rough cut 2's 1.65, and stands 3.99 levels from the base, against rough
  cut 2's 8.41. The pilot sings in the composite: his mouth on the line, closed between.
- **TM15** (`v05_open`): the lead's knuckles' outline on the maintainer's scarf (259): `"include"` lays his hand there
  from his take alone, feathered; gone. The bottom edge's 2-row line (411): a `"keep"` strip of the bottom 5 rows
  brought back the base's hand under his coat as a pink strip (1750), so it went again and the line stays. After: 21
  spots, the worst the bottom edge's line (410, dark on dark), then two faint lines on coats (225, 212).
- **TM68** (`v12_shout`): clean by every measure: the mask scan finds one spot (37); the matte's edge changes from frame
  to frame less than the base does there (3.45 against 4.34 levels a frame); the pilot's white scarf by the lead's hair,
  which flickered in round 1, holds (white pixels as the base's within 2%). Nothing changed. What the human saw there is
  asked in the report.
- **The rest**, as production logs 43 and 46 left them: TM66's notch in the twin's hair (1840), TM49's straight seam
  down the lead's coat at his crop's edge (906) and grey smudge above his hair (950), TM30's (787), TM58's (521), TM08's
  (474). Not changed this round.

**Runs** (`scripts/power_run.sh`, CPU): each clip `.venv/bin/python -I scripts/lipsync_faces.py --config
config/lipsync_verse/<id>.json --composite-only`, then `.venv/bin/python -I scripts/breath_puffs.py --config ...
--video <out>/comp_s1225.mp4`, then `scripts/mask_scan.py v05_open v06_open` (28 s). `m5_comp_fix`, both clips (794 s;
GPU 3.6 Wh; UPS 32.2 Wh; lowest available RAM 27.0 GB); `m5_comp_fix2`, both (773 s; GPU 3.4 Wh; UPS 30.9 Wh; 25.1 GB);
`m5_comp_fix3`, verse 6 (446 s; GPU 1.9 Wh; UPS 17.8 Wh; 25.6 GB); `m5_comp_fix4`, verse 6 (452 s; GPU 2.0 Wh; UPS
18.2 Wh; 27.0 GB). Rough cut 2's composites are archived in `archive/lipsync/<out>/comp_rough_cut_2/`, the tries in
`comp_m5_try1/` to `comp_m5_try3/` (verse 5: `comp_m5_try1/`). The before and after, crops at 1:1 and larger:
`review/m5/masks_tm15_tm20.jpg`.

**Run:** the commands above; the picks in `config/picks.json`; the prompts in `log/prompts/stills/`,
`log/prompts/clips/` and `log/prompts/lipsync/`, by the scripts.

## 53. 2026-12-18 — M5: rough cut 3, on the human's audio cut (CPU)

Human interventions 39; production logs 51 and 52; decisions 23.

- **The cut list** (`config/rough_cut_v3.json`, by the new `scripts/build_rough_cut_v3.py` from rough cut 2's,
  `timing/edit_map.json`, `config/rough_cut_v3_inputs.json` and `config/picks.json`): 161 events, 5:26.41 with the end
  cards and the legend. The post-filtered cut plays from frame 0, the title over the street pan; every event on the
  cut's clock, keeping its take time, by which the lip-synced verses read their frames; TM03 and TM04 as 1.6 s
  cutaways at the end of verses 1's and 3's C1s; the edits on the cut's throws and silences; TM71's tilt under TM75;
  the AUDIO marks closed (decisions 23).
- **The new takes** (production log 52) replace ten sources: `arrive`, `c1_v01`, `c1_v03`, `c1_v07`, `g1a`,
  `shirt_lit` (from 0.32 s), `hang_twin`, `hang_pilot_dark`, `g1e` (at x0.94, the code's push-in off) and `g1f`; G3
  (TM12) starts at 0.85 s. Each covers its slot without a loop or a hold: TM61's G1e, the longest, needs 4.79 of its
  4.84 s. Rough cut 2's review marks on a replaced take go with it (TM19's "sets the lantern on top of a higher
  branch"), and verse 6's split mark names the pilot.
- `scripts/rough_cut.py v3`: the cut's clock (`"clock": "cut"`, `"song_at"` 0), an event's `"title"` drawn over its
  footage (rough: its design is M5's), each verse clip read by its event's `"take"` time, the timecode the cut's alone.
  The first render (03:33) encoded the picture, then stopped writing the marks file: a string beside a parenthesis,
  read as a call; fixed, and rendered again with verse 6's last composite.

**Run:** `.venv/bin/python -I scripts/build_rough_cut_v3.py`, then `scripts/power_run.sh rough_cut_v3 '/usr/bin/time
-v .venv/bin/python -I scripts/rough_cut.py v3' > log/render_logs/rough_cut_v3.out` (CPU, 1:48, 709% CPU, peak RSS
724 MB; 108 s, GPU 0.47 Wh, UPS 6.9 Wh; the power log's "whole run" spans both renders). `review/m5/rough_cut_v3.mp4`
5:26.40, 120.4 MB; `rough_cut_v3_send.mp4` 31.3 MB (29.9 MiB); intermediates in `renders/rough/v3/` (329 MB). 161
events, 220 overlay spans, 68 marks (`review/m5/rough_cut_v3_marks.md`): AUDIO 0 (rough cut 2: 25), CODE 20 (20),
CHECK 45 (24), GAP 3 (4).

**Checked:** the sound against the post-filtered master by cross-correlation at 0, 60, 200 and 275 s: lag 0.0 ms
(0.998-0.999). By frames: the title over the street from frame 0; TM05's five at the house's scale; the moving C1s
(TM06, TM11, TM26) and G1a (TM07); the shed's and the hall's cutaways; TM12 from the envelope's first move; the shirt
on its hook (TM18); TM19's and TM61's lanterns hooked over their branches; verse 6 with the pilot; the cards at the
hard cuts (TM29, TM40, TM74); TM41; G1e's push-in under TM61; TM65's freeze, December's card, G1f's drift, the tilt,
the coda and the hold on the dark house. TM05's tree shows no lantern after G1a lit one: for the human.

## 54. 2026-12-18 — M5: the masks mended, the month cards at the foot, the words on the surfaces in code; rough cut 4 (CPU)

Human interventions 40 and 41; production log 53; decisions 24.

- **The masks** (`config/verse_clips.json`, each change noted there; the configs made again by
  `scripts/verse_clips.py`, nothing else in them changed). A first pass (run `m5_masks2`) on the five clips the scan
  ranked worst, then a second (`m5_masks3`) on four of them, after the scan and the crops showed what the first had
  left or made, and more on two (`m5_masks4`; `m5_masks5` to `m5_masks7`):

  | Clip (shot) | Rough cut 3 | First pass | Then |
  | --- | --- | --- | --- |
  | v12_open (TM66) | 1840: the twin's braid over the pilot's coat | 303: the base kept from y 372 down met the take's narrower coat above, a dark notch (the base's pilot leans, his take does not) | 165 (a faint light sliver by the twin's sleeve, left): the base kept from his shoulder down, right of a line both draw dark in frames 15-118 |
  | v09_shout (TM49) | 950, 906: a grey smudge above the lead's hair; a seam down his coat | 76 | - |
  | v08_open (TM30) | 787: a cream sliver along the lead's shoulder | 733: the pilot's take's "close" did not reach it; the band between the two takes was neither's, the base's raised card in it | 136: the lead's take laid over the band ("include") put a skin-coloured blob of its own above his shoulder. Third: the pilot's take laid there instead, the lead's in front of it; left, the faint spots of before (384, 306, 180) |
  | v10_shout (TM58) | 521, 402, 348: the maintainer's fingers, her lantern's corner, a seam at the right | 258: the strip kept at the right stopped at y 560; below it the hole's fill ran 10-24 px past both coats' edges | 203 (the maintainer's hand's edge over her lantern, down from 521, left): the base kept right of a line both draw dark in frames 18-91 |
  | v02_open (TM08) | 474, 292, 178: the lanterns of ChatGPT, the pilot and the lead | 4684: the base's lantern brought back under the maintainer's take, whose own drawing of it, up to 13 px larger, showed round it | 458: 14 px round it ("under_ring"); its top face, outside the base's mask of it, still doubled. Third, 462: the base kept over the top face, no change: the clip's "patch" (human interventions 32: the base's ghost hand over ChatGPT's coat) mends the base from frames either side over a box that took in the lantern's top, which swings on its own. Fourth: the box ends above the lantern, the hand reaching no lower; left, 334, a ragged blue scrap where the twin's scarf shows between the lead's hand, string and lantern (his lantern, kept as the base has it, took only the part within 4 px). Fifth, 80: the base kept over that triangle |

  The first pass's shapes were drawn round each flaw; where the take and the base draw an edge apart, a shape's own
  border then made a new one. The second pass measured each edge in the base, the take and the composite frame by
  frame, and put each shape's border where the base and the take draw the same. The composites of each pass before
  it are in `archive/lipsync/<clip>/comp_rough_cut_3/`, `comp_masks2/`, `comp_masks3/`, `comp_masks5/` and `comp_masks6/`.
- **TM08's lanterns** (human interventions 40): all three hands hold their handles. The pilot's (the dark spike his
  fill drew), the lead's (the grey strip at its right edge, then the ragged blue scrap beside his hand) and ChatGPT's
  (the line down it, then its doubled top) are each as the base has them now.
- **The month's card at the foot of the frame** (`scripts/rough_cut.py` `CARD_Y`, 140 px from the bottom; the marks
  stack above it while it shows), off the singers' faces.
- **The surfaces tracked** (`scripts/track_surfaces.py`, new; `config/surfaces.json`; `timing/surfaces/`;
  `review/m5/surfaces/`): written for these surfaces, then rewritten before its first run on the series' method, at
  the human's pointer (human interventions 41): **taken** from Ever Present's `scripts/screen_comp.py`
  `track_register`, each frame registered by ECC (full homography) to one reference frame over the object round the
  surface, warm-started from its neighbour, a fit under 0.6 correlation or jumping 15% of the surface's size dropped
  and interpolated, the corners smoothed (zero-lag Gaussian, 1.5 frames); from its composite, the overlay shrunk to
  its shown size by area before a bicubic warp, and what passes in front kept in front; from Effective Immediately's
  `scripts/track_display.py`, the corner jerk as the check. **Not taken:** Effective Immediately's edge-detected
  corners and its edge check (these surfaces are small and soft; their corners are set by hand on a grid), and its pin
  in Remotion (decisions 24). Its first run dropped every frame: OpenCV's ECC mask is the input frame's, not the
  template's (a size mismatch, raised and caught as a failed fit); the mask is now the object's predicted region in
  each frame. 12 surfaces, correlation median 0.999-1.000; the tag's frames 100-107, where the tilt is still moving,
  fail and are interpolated (its words come in from 107).
- **The words** (`config/lettering.json`; `scripts/cut_fx.py` `Lettering`; `scripts/rough_cut.py` `lettering()`,
  through each source's in-point, speed, loop or clean ping-pong, and the street's pan): SOLD 2018 and SOLD 2020 on
  the street's two signs (TM02) and SOLD 2020 on the shed's (TM03); PLATINUM MEMBER 2016 on the hall's plaque (TM04);
  7:47 in seven segments on the three stopwatches (TM32, TM57, TM67); NOW GENERALLY AVAILABLE on the three banners
  (TM56, fading in from frame 24 as it settles; TM67 twice); December 2026 on the calendar, the model's grid wiped
  (a grey closing and a blur inside the page's corners) and the 31st circled (TM67); Planted June 2021 · technical
  preview on the nursery tag (TM75). Multiplied in, only where the surface is bright (and, on the banner coming down,
  not warm: the windows behind it); charcoal and engraving brown, no red or green (decisions 24).
- **Rough cut 4** (`config/rough_cut_v4.json`, by `scripts/build_rough_cut_v4.py` from rough cut 3's): the same 161
  events; the CODE marks the words answer become CHECK marks (10), and a CHECK mark on each mended clip, the
  reverse-angle banner and the calendar (7). The calendar is indoors: rough cut 3 snowed on it (450 flakes a frame).

**Runs:** `scripts/power_run.sh m5_masks2` (the five composites and their puffs: 1056 s; GPU 4.53 Wh, UPS 42.7 Wh;
lowest available RAM 28.1 GB), `scripts/power_run.sh m5_masks3` (four: 1007 s; GPU 4.30 Wh, UPS 40.7 Wh; lowest
available RAM 27.0 GB), `m5_masks4` (TM30: 396 s; GPU 1.68 Wh, UPS 15.7 Wh), `m5_masks5` to `m5_masks7` (TM08: 289, 288
and 289 s; GPU 1.24, 1.27 and 1.26 Wh; UPS 11.7, 11.3 and 11.5 Wh), each `.venv/bin/python -I scripts/lipsync_faces.py
--config config/lipsync_verse/<clip>.json --composite-only`, then `scripts/breath_puffs.py` for the openings;
`.venv/bin/python -I scripts/mask_scan.py <clips>`; `.venv/bin/python -I scripts/track_surfaces.py` (CPU, 2 s);
`.venv/bin/python -I scripts/build_rough_cut_v4.py`; `scripts/power_run.sh rough_cut_v4 '/usr/bin/time -v
.venv/bin/python -I scripts/rough_cut.py v4' > log/render_logs/rough_cut_v4.out` (CPU, 2:01, 645% CPU, peak RSS 722 MB;
127 s, GPU 0.79 Wh, UPS 7.9 Wh. `review/m5/rough_cut_v4.mp4` 5:26.40, 120.3 MB; the send copy at CRF 29 came to 30.02
MiB, over the 30 MiB upload limit (`archive/review/m5/rough_cut_v4_send_crf29.mp4`), and was made again by hand at CRF
30, `ffmpeg -i review/m5/rough_cut_v4.mp4 -c:v libx264 -preset slow -crf 30 -c:a aac -b:a 128k -movflags +faststart
review/m5/rough_cut_v4_send.mp4`: 28.5 MB (27.20 MiB); `scripts/rough_cut.py` now steps the CRF up until the copy is
under the limit. 161 events, 222 overlay spans, 74 marks (`review/m5/rough_cut_v4_marks.md`): AUDIO 0, CODE 10 (rough
cut 3: 20), CHECK 61 (45), GAP 3 (3)).

**Checked:** the sound against the post-filtered master by cross-correlation at 0, 60, 200 and 275 s: lag 0.0 ms
(0.999-1.000). By frames: the words on every lettered shot, TM02's two signs through the pan (clear of the title's
band), TM03, TM04, TM32, TM56 from frame 24, TM57, TM67's calendar, banners and stopwatch, TM75's tag; the month's cards
at the foot (TM06, TM08, TM66), off every face; the five mended clips at their spots' frames (TM08, TM30, TM49, TM58,
TM66); no snow over the calendar. The CODE marks left: the title's design (TM02), the breath clouds (TM06), the
envelopes' corner marks (TM12), G6's half-light (TM21), the lanterns' flashes on 'Agents!' (TM38), the eleventh box
(TM63, TM67), the ghost text and the stacked updates (TM65), the lanterns going out (TM76), the end cards (TM81).

## 55. 2026-12-18 — M5: the fact cards, one per incident where it is first sung, checked against their sources; rough cut 5 (CPU)

Human interventions 42; decisions 25; production log 54.

- **The sources read** (`log/fact_checks/2026-12-18_cards.md`): every claim on the brief's incident cards, its two
  **verify** rows and each month's count, against the pages themselves: the CTO's posts of March 11 and April 28, the
  availability reports for January to November (November's, of Dec 9, now out), the Aug 17 post, the status page
  post, the Agentic Workflows changelog and the two Nov 25 incidents on the status page. Seven web-fetch agents, each
  asked for CONFIRMED / WRONG / NOT ON PAGE with the page's words. Both **verify** rows hold, and every month's count
  on the month cards. Seven claims needed new words: Oct 28's credential "became invalid", not "expired"; the Nov 25
  afternoon's cause (a database write stall and a proxy overloaded, not "high database load") and its root cause
  analysis (not promised); the Nov 25 morning's incident title (no "Copilot" in it); Sep 13's retry loop (it made the
  incident worse; a cleanup job caused it); the deadline ("a line of sight", in GitHub's words); the status page rule's
  start (no date on the page); Aug 17's length, 7 h 47 min in the CTO's post but 7 h 35 min and 6 h 44 min in the
  August report (the card cites the post).
- **The cards** (`config/fact_cards.json`, new): 14, F01 to F12 with F08b (the retry storm) and F11a (verse 11's own
  card, with November's count, five, and both Nov 25 incidents); each anchored to its gift's shot and held its reading
  time, 1 s and then 180 words a minute (decisions 25). Shortened to fit the short verses: F02 (the services), F03 (back
  to the brief's three dates), F11a (no times); F01 and F07 come in earlier (on the lantern; on 'gave to me').
- **Drawn** (`scripts/rough_cut.py` `draw_fact`, `fact_windows`): a cream card at the foot of the frame, centred, up to
  900 px wide, the date in bold (or the month and its count), the fact wrapped to the width, the source in small type;
  the marks stack above it; the cards' windows printed and listed in the marks file. Typographic apostrophes.
- **Rough cut 5** (`config/rough_cut_v5.json`, by `scripts/build_rough_cut_v5.py` from rough cut 4's): the same 161
  events; "fact_cards" set; verse 11's month card (TM62) dropped for F11a; the 16 CHECK marks production log 54 added
  dropped (the human accepted rough cut 4: human interventions 42); four CHECK marks on the cards' choices (F07, F08b,
  F11a, F12).

**Runs:** `.venv/bin/python -I scripts/build_rough_cut_v5.py`; a test draw of each card over rough cut 4's frames
(scratch); `scripts/power_run.sh rough_cut_v5 '/usr/bin/time -v .venv/bin/python -I scripts/rough_cut.py v5' >
log/render_logs/rough_cut_v5.out` (CPU, 2:01.77, 638% CPU, peak RSS 726 MB; 129 s, GPU 0.81 Wh, UPS 7.99 Wh; lowest
available RAM 32.8 GB). `review/m5/rough_cut_v5.mp4` 5:26.40, 115.1 MB; `review/m5/rough_cut_v5_send.mp4` 30.1 MB
(28.73 MiB, CRF 29); 161 events, 232 overlay spans, 62 marks (`review/m5/rough_cut_v5_marks.md`, with the cards' table):
AUDIO 0, CODE 10, CHECK 49 (rough cut 4: 61), GAP 3.

**Checked:** the sound against the post-filtered master by cross-correlation at 0, 60, 200 and 275 s: lag 0.0 ms
(0.999-1.000). By frames (5, 27, 40, 113, 138, 219, 224 and 228 s, and each card at its start over rough cut 4 at 1:1):
every card at the foot of the frame and off the faces, the marks above it, November's card in place of the month card,
TM65 as before. The cards' windows: nine at or over their reading time; F01 (5.7 s for 6.7), F02 (6.2 for 7.0), F07
(6.8 for 7.7), F11a (5.1 for 6.3) and F11 (4.2 for 5.0) read at 171-188 words a minute without the first second.

## 56. 2026-12-18 — M5: the interlude's card in GitHub's words; the target read again; the end cards for a weekend release; rough cut 6 (CPU)

Human interventions 43; decisions 26; production log 55.

- **The sources read** (`log/fact_checks/2026-12-18_cards.md`, the later section): five web-fetch agents on the
  June to November reports, the Aug 17 post and GitHub's two Git-storage posts (Oct 21, Nov 5), each asked for the
  principle's sentence, the retry and timeout lines, and every statement on the move and its timeline; one more on
  The New Stack's Oct 29 interview with Jay Parikh, which answered 403 (not read; its "early 2027", from a search
  summary, not used); web searches for anything after Dec 9 (none on the target). "Availability, then capacity, then
  features" is in all seven monthly reports from May to November; the Aug 17 post has "consistent retry limits, retry
  budgets, and variable timeouts". The end-of-2026 target is in the July report only (Aug 12, "a line of sight"); the
  September report missed a goal (every service in Central US by Sep 30); the November report (Dec 9) has 46 of 51
  production MySQL primaries in Azure, four more this month and the last, for Git storage, in January, and no word on
  the target.
- **FL, the interlude's card** (`config/fact_cards.json`): "GitHub's own words", the two quotes, over the whole
  interlude from 'Lessons.' (9.2 s for a reading time of 9.3 s).
- **The end cards** (TM81, `scripts/build_rough_cut_v6.py`): branch C for a release before January (decisions 26):
  "Datacenter exit target: end of 2026 (GitHub, Aug 12)"; "Last database, for Git storage: expected to move in
  January (GitHub, Dec 9)", in place of "November availability report: due in December"; "Check back: January 2027".
  The slate's card style draws more than one line (`scripts/rough_cut.py`), the second card in two.
- **Rough cut 6** (`config/rough_cut_v6.json`, by `scripts/build_rough_cut_v6.py` from rough cut 5's): the same 161
  events; a CHECK mark on FL; the end cards' CODE mark names the branch; the legend names the cut (it said "Rough cut
  3" in rough cuts 4 and 5).

**Runs:** `.venv/bin/python -I scripts/build_rough_cut_v6.py`; `scripts/power_run.sh rough_cut_v6 '/usr/bin/time -v
.venv/bin/python -I scripts/rough_cut.py v6' > log/render_logs/rough_cut_v6.out` (CPU, 2:04.68, 622% CPU, peak RSS 725
MB; 131 s, GPU 0.81 Wh, UPS 8.05 Wh; lowest available RAM 33.0 GB). `review/m5/rough_cut_v6.mp4` 5:26.40, 114.9 MB;
`review/m5/rough_cut_v6_send.mp4` 30.1 MB (28.71 MiB, CRF 29); 161 events, 233 overlay spans, 63 marks
(`review/m5/rough_cut_v6_marks.md`): AUDIO 0, CODE 10, CHECK 50, GAP 3.

**Checked:** the sound against the post-filtered master by cross-correlation at 0, 60, 200 and 275 s: lag 0.0 ms
(0.999-1.000). By frames (149, 151, 154, 156.5, 285, 287.5, 290 and 312 s): FL over all four of the reader's lines,
the marks above it; the three end cards centred, the widest line 971 px; the legend's name. The other cards as in rough
cut 5 (their windows unchanged).

## 57. 2026-12-18 — M5: carol cards that land and blow away; the faces to choose from; the lettering held still; TM75 nearer the tree; rough cut 7 (CPU)

Human interventions 44; decisions 27; production log 56.

- **The cards as carol cards** (`scripts/carol_cards.py`, new; `config/cards.json`, new): the title, the month cards,
  the fact cards and the slates' cards (TM29, TM74, the end cards) are drawn as printed cards: opaque paper with a grain
  (seeded from `config/seeds.json` main and the card's id), square corners, a printed double rule, a lozenge ornament,
  dark-brown ink (no red or green), a soft drop shadow. Each lands from upwind (0.28 s: a little large, settling onto
  its shadow) and, when its time is up, blows away to the right as the snow drifts (0.8 s: it lifts off its shadow,
  rolls, tumbles over to its blank back and climbs out of frame). A moving card is drawn with a half-frame shutter,
  its samples at most about 2 px apart, so it smears and never doubles. The title is there from the first frame and
  blows off as the pan ends; a slate's card is there on the cut to black, or lands after another card (the end cards);
  TM29's, on a 1.27 s slate, holds to the cut and blows away over TM30's first 0.8 s. TM65's caption and updates, the
  GAP slates and the legend are not cards. `scripts/rough_cut.py` draws them when the cut names "cards" (the overlay
  gets a span for every frame a card moves: 1010 spans, against 233).
- **The faces** (`assets/fonts/`, new, from the google/fonts repository, each with its `OFL.txt`): IM Fell English
  (Fell types, 1670s; heads), Libre Caslon Text (body), EB Garamond, Sorts Mill Goudy, Alegreya and Fraunces, for the
  human to choose from (`scripts/card_faces.py` -> `review/m5/card_faces.jpg`: the title, a month card and a fact
  card in each, and in DejaVu Serif for comparison). Rough cut 7 sets IM Fell English heads over Libre Caslon Text.
  Ligatures are off on every card: Libre Caslon's italic sets "st" as a historical ligature ("Augu&t").
- **The lettering held still** (`scripts/rough_cut.py`): two bugs of mine. (1) TM02's pan: the code put the words at
  `int(420 * k / 105)` floored to an even pixel, in floating point, while ffmpeg's crop worked from the time with the
  duration rounded to 3 decimals; on some frames they differed by an even pixel, so the words jumped 2 px against the
  sign. Now one formula on the frame number in both (`pan_x`, `pan_filter`). (2) An in-point on a half frame (TM75's
  1.7 s = frame 42.5; TM67's sagging banner, 3.1 s = 77.5): ffmpeg's accurate seek starts on the next whole frame (43,
  78) and Python's `round()` rounds halves to even (42, 44, 44, 46...), so every other frame the words were one frame
  behind the picture. Now the code reads ffmpeg's frame (`clip_frame`).
- **TM75** starts 3.6 s into the tilt (frame 90, near the roots; it started at 1.7 s): the tag is in view from 0.56 s
  into the shot and lettered from 0.72 s (the track starts at clip frame 108: before it the tag is a blur), 2.3 s of
  words against 0.5 s; the tilt's last frame holds from 1.24 s (the camera has stopped; the tag barely sways).
- **Rough cut 7** (`config/rough_cut_v7.json`, by `scripts/build_rough_cut_v7.py` from rough cut 6's): "cards" set;
  TM75's in-point; the five CHECK marks on the cards' choices (production logs 55 and 56) dropped, the human having gone
  on; TM02's CODE mark (the title) a CHECK mark; CHECK marks on the cards and their faces (TM06), the banner (TM67) and
  TM75; the legend names the cut and the cards.

**Runs:** a test draw of the cards over rough cut 4's and 6's frames (scratch); `.venv/bin/python -I
scripts/card_faces.py`; `.venv/bin/python -I scripts/build_rough_cut_v7.py`; `scripts/power_run.sh rough_cut_v7
'/usr/bin/time -v .venv/bin/python -I scripts/rough_cut.py v7' > log/render_logs/rough_cut_v7.out` twice: the first
(3:26.35; 212 s, GPU 1.16 Wh, UPS 11.53 Wh) drew the moving cards with three sub-frame samples, which doubled the words
at speed, and faded the landing in, so its first frame was see-through: archived with its logs
(`archive/review/m5/rough_cut_v7_try1.mp4`, `archive/log/render_logs/rough_cut_v7_try1*`). The second (CPU, 2:49.77,
498% CPU, peak RSS 758 MB; 175 s, GPU 0.75 Wh, UPS 9.57 Wh; lowest available RAM 32.8 GB):
`review/m5/rough_cut_v7.mp4` 5:26.40, 114.0 MB; `review/m5/rough_cut_v7_send.mp4` 30.1 MB (28.72 MiB); 161 events,
1010 overlay spans, 61 marks (`review/m5/rough_cut_v7_marks.md`): AUDIO 0, CODE 9, CHECK 49, GAP 3.

**Checked:** the sound against the post-filtered master by cross-correlation at 0, 60, 200 and 275 s: lag 0.0 ms
(0.999-1.000). The lettering: every lettered shot's ffmpeg frames against the clip frame the code letters, offsets -2
to +2 (scratch): 0 frames off in all but w_rev_banner, whose 24 are ties on still frames (MAE 1.8 against 1.8), as in
rough cut 6; TM75 in the render itself against the clip: 0 of 77 frames off (rough cut 6: 39); TM02's ink against its
sign's quad: x sd 0.21 px, at most 0.59 px frame to frame (rough cut 6: 0.97 px and 2.85 px). By frames (1.0, 3.56 to
4.32, 12.72, 12.88, 116.8, 117.6, 175.72, 175.88, 271.6, 273.5 and 284 to 289.6 s; the cards at 1:1 in the test
draws): the cards opaque on every frame, their shadows, the landing, the smear of the blow-away, the marks stacked
above the cards, the end cards landing one after another, TM75's tag lettered.

## 58. 2026-12-18 — M5: wind made in code for the largest gaps and the end cards; rough cut 8 (CPU)

Human interventions 45; decisions 28; production log 57.

- **Where:** the inserted gaps of the human's cut (`timing/edit_map.json`: no part of the take plays there) are 1.25 s
  at 116.25 s (TM29), 3.86 s at 144.75 s (TM40), 1.2 s at 226.8 s (TM65), 3.18 s at 267.82 s (TM74) and the 0.44 s
  tail; the two largest get wind, and so do the end cards (TM81, after the master ends at 283.91 s). The master's level
  through each (50 ms RMS): TM40's throw is under -60 dBFS by 145.6 s and the flashlight click is at 148.0 s; TM74's
  under -80 dBFS by 269 s, the whisper at 271.0 s; the coda's tail under -90 dBFS by 283.2 s.
- **The wind** (`scripts/wind.py`, new; `config/wind.json`, new): noise shaped frame by frame in the frequency domain
  (STFT 4096, hop 512, 48 kHz) from a gust envelope: a pinkish rush whose low-pass opens from 250 Hz to near 3 kHz
  with the gusts, three wandering resonances (about 420, 700 and 1200 Hz) for the howl, a faint whistle near 1650 Hz
  above half strength, a little air above 4 kHz; left and right partly decorrelated (correlation 0.35); each gust
  pans from left to right, downwind (about -5 dB to +2.6 dB right against left across a gust). Seeded from
  `config/seeds.json` main and each passage's name. The gusts: TM40, 145.6 s and a smaller one at 146.85 s, all gone
  by 147.9 s, before the click; TM74, a small one at 268.95 s and the one that takes the card at 270.55 s (the card
  starts to blow away at 270.2 s), thinning under the whisper to nothing at 271.6 s; TM81, one per card, 0.35 s after
  each starts to blow away (285.95, 288.47 and 290.95 s), over a breeze, done at 291.41 s as the last card leaves.
  A card's gust is placed from the cut and `config/cards.json`, so it follows the card if the cut moves.
- **Files** (`audio/fx/wind/`, git-ignored, in the manifest; 48 kHz, 24-bit): `wind_storm_gap.wav` (144.75-147.90 s),
  `wind_pear_gap.wav` (267.85-271.60 s), `wind_end_cards.wav` (282.60-291.41 s), each starting at its passage's
  start, and `wind_bed.wav`, all three on the cut's clock from 0:00 (292.41 s), to drop into the edit at its start.
- **Rough cut 8** (`config/rough_cut_v8.json`, by `scripts/build_rough_cut_v8.py` from rough cut 7's): "wind" names the
  bed, and `scripts/rough_cut.py` mixes it under the master (ffmpeg amix, no normalising); CHECK marks on TM40, TM74
  and TM81; TM81 "in the wind", no longer "in silence"; the legend names the cut. A preview of the three passages in
  context: `review/m5/rough_cut_v8_wind_preview.mp4` (27.6 s: 142.4-150.6, 265.6-273.6 and 281.0-292.4 s of the cut).

**Runs:** `.venv/bin/python -I scripts/build_rough_cut_v8.py`; `.venv/bin/python -I scripts/wind.py` twice, the first
with a sweep of about ±2 dB and a breeze under the end cards near -50 dBFS, too timid (overwritten: the wind is
regenerated from the config and seed); a spectrogram and the levels against the master's (scratch);
`scripts/power_run.sh rough_cut_v8 '/usr/bin/time -v .venv/bin/python -I scripts/rough_cut.py v8' >
log/render_logs/rough_cut_v8.out` (CPU, 2:51.25, 499% CPU, peak RSS 762 MB; 177 s, GPU 1.01 Wh, UPS 10.27 Wh; lowest
available RAM 32.9 GB). `review/m5/rough_cut_v8.mp4` 5:26.40, 114.2 MB; `review/m5/rough_cut_v8_send.mp4` 30.3 MB
(28.86 MiB); 161 events, 1010 overlay spans, 64 marks (`review/m5/rough_cut_v8_marks.md`): AUDIO 0, CODE 9, CHECK 52,
GAP 3. The preview: ffmpeg trim and concat of the three spans (CRF 22).

**Checked:** each passage: the loudest 100 ms -25 dBFS (TM40, TM74) and -26 dBFS (TM81), sample peaks -12.0 to
-15.2 dBFS; between the fades, a median of -32 (TM40), -40 (TM74) and -43 dBFS (TM81). The render's sound: the
master alone at 0, 60, 200 and 275 s (lag 0.0 ms, r 0.997-0.999); the master and the wind in the three passages (lag
0.0 ms, r 0.994-0.998; against the master alone 0.04 and 0.88); before the click (147.80-147.97 s) -127 dBFS, the
click itself intact (peak -9.1 dBFS); silence after 291.45 s. By frames (146.0, 270.6, 286.0 and 290.9 s): the marks,
the cards blowing away over the black.

## 59. 2026-12-18 — M5: the wind overlaps the song, ducking under it; rough cut 9 (CPU)

Human interventions 46; decisions 29; production log 58.

- **The overlap** (`config/wind.json`): each passage starts under the outgoing music and runs on under the song as it
  comes back. TM40's from 143.6 s (under the storm's last second; the branch cracks at 143.92 s) to 151.4 s (through
  the click, "Lessons." and "Retry limits. Retry budgets."), against 144.75-147.9 s; TM74's from 266.6 s (under
  "pear-") to 274.2 s (through the whisper and the music's return at 272.6 s, gone as the coda starts), against
  267.85-271.6 s; the end cards' from 280.4 s (under the held "uptime"), against 282.6 s; their end is the cut to TM82,
  as before. The fades are longer where the song returns (2.6 and 2.8 s).
- **The ducking** (`scripts/wind.py` duck, config "duck"): the wind gives way under the post-filtered master as a
  compressor would, from its level over 20 ms read 30 ms early, by half of each dB above -45 dBFS, at most 10 dB, the
  give smoothed in dB (attack 30 ms, release 350 ms). Under the music it is about 10 dB down, under the spoken lines
  8 dB, and it opens in their pauses and in the silences. A first try followed the master's power with the release
  and let go too slowly (some 2.5 s from the storm's -14 dBFS), holding the first gust 8 dB down: replaced before any
  render.
- **A bug of mine:** the fades were applied twice (to the spectrum's gust envelope and to the sound), so each ran as
  the fade's 2.3rd power and the tail died early (TM40's by 150.3 s of 151.4 s); now the sound's alone.
- **Rough cut 8's wind** is archived (`archive/audio/fx/wind_rough_cut_8/`), the bed made again in its place (same
  path, same files).
- **Rough cut 9** (`config/rough_cut_v9.json`, by `scripts/build_rough_cut_v9.py` from rough cut 8's): the three wind
  marks rewritten (TM40's wind lulls for the click now), the legend names the cut; `config/wind.json` reads its cards
  from it. A preview of the three passages in context: `review/m5/rough_cut_v9_wind_preview.mp4` (32.4 s:
  142.4-152.0, 265.6-275.0 and 279.0-292.4 s of the cut).

**Runs:** `.venv/bin/python -I scripts/build_rough_cut_v9.py`; `.venv/bin/python -I scripts/wind.py` three times (the
slow follower; the compounded fades; the last kept); the levels against the master's and rough cut 8's wind
(scratch); `scripts/power_run.sh rough_cut_v9 '/usr/bin/time -v .venv/bin/python -I scripts/rough_cut.py v9' >
log/render_logs/rough_cut_v9.out` (CPU, 2:53.80, 493% CPU, peak RSS 763 MB; 179 s, GPU 1.03 Wh, UPS 10.13 Wh; lowest
available RAM 32.9 GB). `review/m5/rough_cut_v9.mp4` 5:26.40, 114.2 MB; `review/m5/rough_cut_v9_send.mp4` 30.3 MB
(28.87 MiB); 161 events, 1010 overlay spans, 64 marks (`review/m5/rough_cut_v9_marks.md`): AUDIO 0, CODE 9, CHECK 52,
GAP 3. The preview: ffmpeg trim and concat (CRF 22).

**Checked:** each passage's loudest 100 ms -26 dBFS (TM40, the end cards) and -25 dBFS (TM74), sample peaks -11.3 to
-14.4 dBFS. At the joins (100 ms RMS, wind against master): TM40's hard cut -52 against -37 dBFS, the click's lull -51
against -35, the pause after "Lessons." -46 against -32, gone under "Retry limits" by about 150.5 s; TM74's hard cut
-59 against -49, the whisper -50 against -19, the pause before the music -50 against -54, gone under it by 273.8 s;
the end cards' wind -56 under the end of "uptime" (-34). The render's sound: the master alone at 0, 60, 200 and 276
s (lag 0.0 ms, r 0.997-0.999); the master and the wind over each passage (lag 0.0 ms, r 0.994-0.998); the click's
peak -8.9 dBFS over the wind's -49.5; silence after 291.45 s.

## 60. 2026-12-18 — M6: the closing cards checked and drafted; the cross-lab audit's prompt (no GPU)

Human interventions 47; decisions 30.

- **The closing cards checked** (`log/fact_checks/2026-12-18_closing.md`): the brief's disclosure and fairness drafts
  and the set's extension cord, read against their sources by five web-fetch agents and two web searches. Wrong now:
  "the shouts, asides and last line are the creator's" (no overdubs). Overstated or unsupported: "OpenAI in January"
  and "Anthropic in June" among provider-caused incidents (January began with GitHub's own configuration error; June's
  provider is unnamed); Copilot as "mass-market" in 2021 (a technical preview); GitLab and Bitbucket under "similar"
  load (the newsletter's supposition); a Microsoft executive on competing with Cursor and Claude Code (not readable
  anywhere: dropped). Added: Microsoft's investment in Anthropic (Nov 18, 2025). The cord (AWS) holds as a report,
  which Microsoft declined to confirm.
- **The drafts** (`config/closing_cards.json`): the credit line (TM84), the disclosure card (TM85), the fairness card,
  the review line, and what each of the set's pictures stands for with its sources (for the description).
  "[creator]" stands for the creator's name. Nothing in the cut changes.
- **The prompt** (`scripts/audit_prompt.py` → `docs/audit_prompt.md`, after Chapter One's): built from the cut list
  and the configs, so every time, card and word on screen is the cut's own. Step 0 (the auditor's maker's stake, with
  the known stakes), the project, twelve checks, the output format, then the material: A the 155 events to the end of
  TM85; B the lyric as Suno was given it, timed, with the take's and the cut's differences; C every word on screen
  (title, month cards, the 15 fact cards with their windows and links, the two cards on black, TM65, the set's
  lettering, the end cards); D the closing cards; E the set's meanings; F the cast; G 35 links; H Claude's own choices
  to check first; I what the production has already checked and changed.

**Runs:** the web checks (agents and searches, summarized in the fact check); `.venv/bin/python -I
scripts/audit_prompt.py` (`docs/audit_prompt.md`, 45,299 characters, 6,427 words; Chapter One's was 39,529).

**Checked:** every link in the closing cards against the brief's Sources (all present but the five found today: the
Microsoft and Anthropic announcements, the newsletter, Business Insider and TechRadar); one link form per page (the
June report's two addresses folded into one); section I's claims against `log/fact_checks/2026-12-18_cards.md`; the
prompt read through: the lyric's asides with their words, the set's words with their meanings, the GAP shots marked
"not made yet".

## 61. 2026-12-18 — M6: the creator's Microsoft start in the audit prompt (no GPU)

Human interventions 48.

- **The prompt** (`scripts/audit_prompt.py` → `docs/audit_prompt.md`): Step 0's Microsoft stake now says the creator
  worked on Outlook and Word there from 2014 to 2017, accepted the offer while Steve Ballmer was CEO and started after
  he stepped down (February 4, 2014), never working under him as CEO; check 8 asks whether the disclosure card should
  say so. The draft card (`config/closing_cards.json`) keeps "from 2014 to 2017" until the audits answer.

**Runs:** `.venv/bin/python -I scripts/audit_prompt.py` (`docs/audit_prompt.md`, 45,560 characters).

## 62. 2026-12-18 — M6: six Shorts proposed, in the audit prompt (no GPU)

Human interventions 49; decisions 31.

- **The proposals** (`config/shorts.json`, ranked): "The Retry Storm" (TM30-TM45, 40 s: verse 8, the storm, the
  silence and the interlude), "Deadline Coming" (TM66-TM81, 62 s: verse 12, the tag, the coda, the end cards),
  "Generally Available" (TM54-TM65, 49 s: verses 10 and 11 to the four updates), "FIVE HUNDREDS!" (TM15-TM19, 21 s),
  "Doesn't Count" (TM26-TM29, 11 s: verse 7 to the 30% card) and "Left the Agents On" (TM02-TM07, 20 s: the intro and
  verse 1). Each one unbroken stretch with the video's sound from its first frame, after Chapter One's; a layout, a
  foot line and a description line proposed; not made.
- **The prompt** (`scripts/audit_prompt.py` → `docs/audit_prompt.md`): section G, the Shorts, built from the cut list:
  each one's times, what is sung, every card, sign and the shirt in its stretch, and what it loses alone; check 12 asks
  whether any misleads out of context and whether its foot line and description disclose enough; Claude's own choices
  include the stretches. The links, Claude's choices and what was checked move to H, I and J.

**Runs:** `.venv/bin/python -I scripts/audit_prompt.py` (`docs/audit_prompt.md`, 51,723 characters, 7,510 words).

**Checked:** each Short's stretch against the cut (first frame of 'from' to the last of 'to'); the cards listed
against their windows; the storm's note against the fact check (the CTO's "client-side retry loop", no client named).

## 63. 2026-12-18 — M6: the three audits filed and triaged (no GPU)

Human interventions 50.

- **Filed verbatim** (`cp`, compared byte for byte): `log/audits/2026-12-18_m6_chatgpt.md`, `_copilot.md`,
  `_gemini.md`, from `~/Downloads/twelve-months-audit-*.md`.
- **Checked at the sources** (four web-fetch agents): the August 17 post and report (a capacity failure "at their
  core"; "a latent client retry bug" on an internal authentication endpoint; no agents named); the Nov 25 incident pages
  (TM65's four updates as shown, each naming no service: the prompt's "one post per service" was a guess of mine);
  the November report (no service count after Nov 9; nothing on the target); GitHub's company news and changelog to
  Dec 18 (nothing newer on the migration); the June report (its six include Opus 4.8's on Jun 16); Copilot's
  supported models (Grok 4.5 and 4.7, GA). Locally: the coda's words in the WhisperX transcripts (the lead "some
  uptime", the backing "some more uptime"); the shirt in TM18, TM24 and TM60 (hanging, never worn: frames from rough
  cut 9); Claudia's terms (production log 6).
- **The triage** (`log/audits/2026-12-18_m6_triage.md`): 17 changes proposed, five matters for the human (the third
  end card, the shirt, the fairness card on screen, which Shorts, TM65's hold), the findings not taken up, and a stake
  check. One miss of mine found on the way: the disclosure draft left out the cast line `docs/cast.md` planned for it.

**Runs:** the agents; `ffmpeg -ss <t> -i review/m5/rough_cut_v9.mp4 -frames:v 1` at six times (scratch); `grep` in
`timing/whisper_*.json`.

## 64. 2026-12-18 — M1: the human's second audio cut post-filtered and mapped (GPU: music-deslop; CPU)

Human interventions 51.

- **Inputs** (`cp -p` from `~/Downloads`; git-ignored, in the manifest): `audio/cut/twelve-months-cut.wav` (48 kHz
  stereo f32, 285.28 s, −13.8 LUFS, LRA 9.4 LU, sha256 `343e7357…`) and `audio/cut/stems/` (the same eight AIFF stems,
  48 kHz stereo s16, 283.31 s). The first cut, its stems, its post-filtered master and its map are archived
  (`archive/audio/cut_1/`, `archive/audio/postfilter_cut_1/`, `archive/timing/edit_map_cut_1.json`).
- **Post-filter**, as production log 51 (`~/Code/music-deslop` still `ryr-yue2` at `bb374a4`, clean):
  `scripts/power_run.sh m1_postfilter_cut2 "cd ~/Code/music-deslop && /usr/bin/time -v uv run --frozen python -m
  postfilter.infer --in <repo>/audio/cut/twelve-months-cut.wav --out <repo>/audio/postfilter/.new-cut-deslopped.wav
  --ckpt ../music-deslop-data/release/m6f_10k.safetensors --source suno" > log/render_logs/m1_postfilter_cut2.log`:
  30.7 s, 7.5 GB peak RSS, peak VRAM 4.0 GB; GPU 2.29 Wh (peak 558 W), UPS 3.66 Wh; lowest available RAM 28.9 GB.
  Renamed to `audio/postfilter/twelve-months-cut-deslopped.wav`: 285.28 s, −13.7 LUFS, LRA 9.3 LU, sample peak
  −0.6 dBFS, sha256 `2918be7a…`.
- **The edit map** (`.venv/bin/python -I scripts/edit_map.py` -> `timing/edit_map.json`), against the first cut's:
  the same up to "a-fail-", whose stems still go silent at 227.00 s (the segment's fitted end moves from 226.81 to
  227.00 s); the silence after it 1.88 s (it was 1.00 s), so verse 12 starts 0.88 s later (shift −2.696, was
  −3.579); the silence after "pear-" 3.63 s (3.18 s), so the aside, the coda and the tail start 1.34 s later (shift
  −0.603, was −1.939); the master 1.37 s longer. Each event keeps its take time, so its cut time follows the map
  (production log 65).

**Runs:** the commands above; `ffprobe`, `ffmpeg -af ebur128`, `sha256sum`; `scripts/manifest.sh`.

## 65. 2026-12-18 — M6: the triage's rulings carried out; rough cut 10 on the second audio cut (CPU)

Human interventions 51; decisions 32; the triage, `log/audits/2026-12-18_m6_triage.md`.

- **The fact cards** (`config/fact_cards.json`; triage rows 2, 3, 7, 8, 9, 11): F06 says what a Degraded Performance
  incident counts on GitHub's status page (0%) and that one of June's six hit Claude Opus 4.8 (an upstream provider);
  F08 gives the outage as GitHub's CTO does (7 hours 47 minutes, "we let you down"); F08b gives GitHub's causes (a
  traffic peak past one datacenter's load balancers; in recovery a client retry bug) and says neither GitHub report
  blames AI agents; F09 the cleanup job; F11's head "Nov 9 · GitHub's latest count"; FL's head "From GitHub's
  published lessons". F08b and F11 were cut down after the first render ran them short (below).
- **The cards on black** (rows 1, 10): TM29 "Partial outage: counts 30% toward downtime" and TM74 "Degraded
  performance: counts 0% toward downtime", each with a small line naming the method ("GitHub's published uptime method
  (Apr 17)", a new `source` row in `scripts/carol_cards.py`'s slate); December's card "target: end of 2026".
- **The end cards** (TM81; human interventions 51 A): GitHub's "a line of sight" (Aug 12), the last database in
  January (Dec 9), and ChatGPT's "Target status: no newer update found (Dec 18, 2026)", to be dated again on the
  release-day check; held 4, 3.5 and 3 s (Gemini: the second was gone too soon).
- **The closing cards** (`config/closing_cards.json`, rewritten into cards; rows 4, 5, 6, 12-16; human interventions
  51 B, C): a new "closing" card kind in `scripts/carol_cards.py` (a head, an ornament, paragraphs, a foot under a rule;
  1080 px wide, 301-398 px tall) and `scripts/rough_cut.py`'s `carol_cards()`. TM84 the credit (75 words, 12 s), TM85
  and TM85a the disclosure (87 and 98 words), TM85b and TM85c the fairness card (66 and 109 words, the review line as
  the foot), each held for its words at four a second plus 2 s: 110 s in all, after TM82's 8 s. The description lines
  (what the counts are, the three Aug 17 durations, eleven = 151 − 140, the "Agents!" as the song's image, TM65's
  incident page, the cast's selection, the Ballmer line with the creator's offer, the reviewers' stakes and what each
  could see) are in the same file.
- **The Shorts** (`config/shorts.json`; human interventions 51 B, D): the foot "AI-generated satire by Claude
  (Anthropic) and Suno · sources and conflicts in the description"; a description line for each; agents_on dropped,
  with its reason.
- **TM75** (row 17): "technical preview" in DejaVu Sans Bold at 80 px (was 70 px, regular: `config/lettering.json`);
  a new `lift` layer in `scripts/rough_cut.py` (a pool of light, ×1.35 at the tag, falling off over 230 px, before the
  push), and a push-in from 1.0 to 1.8 on the tag (592, 424).
- **The cut** (`scripts/build_rough_cut_v10.py` -> `config/rough_cut_v10.json`, from rough cut 9's): through TM65
  unchanged; verse 12 to TM74 0.8822 s later and TM75 to TM80 1.3356 s later (the change in each segment's shift,
  production log 64), every event that plays the take checked against the new map to 3 ms; TM65's freeze now 2.80 s
  (was 1.92 s); the end cards from the master's end (285.277 s); the snow's steps moved with their verses; marks for
  every change; the legend "Rough cut 10". 164 events, 7:09.76; the video proper ends with TM85c at 6:53.8.
- **The wind** (`config/wind.json`): the cut v10; the passage after "pear-" 267.48-275.54 s (gust 269.83 s) and under
  the end cards 281.74-295.78 s, their "why"s updated. Rough cut 9's beds archived
  (`archive/audio/fx/wind_rough_cut_9/`); `.venv/bin/python -I scripts/wind.py` -> `audio/fx/wind/` (296.78 s; card
  gusts at 271.87, 288.83, 292.31 and 295.31 s; ducking at most 10 dB).
- **Render, first try** (archived as `archive/review/m5/rough_cut_v10_try1*`, `archive/log/render_logs/rough_cut_v10_try1*`):
  3:39, 781 MB peak RSS; GPU 1.23 Wh, UPS 13.36 Wh. Rejected: F08b ran 44 words in 10.6 s (15.7 s to read) and F11
  18 words in 4.2 s. F08b cut to 28 words (it drops the CTO's "capacity failures at their core" and the endpoint) and
  F11's "no newer count" moved into its head (16 words).
- **Render** (`scripts/power_run.sh rough_cut_v10 '/usr/bin/time -v .venv/bin/python -I scripts/rough_cut.py v10' >
  log/render_logs/rough_cut_v10.out`): 3:17, 772 MB peak RSS, 597% CPU; lowest available RAM 32.8 GB; GPU 0.90 Wh,
  UPS 12.16 Wh. `review/m5/rough_cut_v10.mp4` (118 MB), `review/m5/rough_cut_v10_send.mp4` (27.6 MiB),
  `review/m5/rough_cut_v10_marks.md` (80 marks: 9 CODE, 70 CHECK, 1 GAP). Fact cards: F08b now 10.3 s for 28 words
  (fits); F11 still short (4.2 s for 16 words; 12 words were short in rough cut 9 too), as are F01, F02, F07, F11a, FL.
- **Checks:** the sound against the post-filtered master plus the wind at 13 times (0.5 s to 287 s): lag 0 ms,
  r 0.994-0.9996; silence after 296.5 s. The picture against rough cut 9 at five times from verse 12 to the coda
  (MAE 0.3-1.6 on the shifted frame, 4.4-4.9 a frame off). Frames: TM65's updates over the longer freeze, TM74's card
  and source line, TM75's tag read at the push's end, the end cards, F06, F08b, F11, and every closing card whole on
  screen.
- **The audit prompt** (`scripts/audit_prompt.py` -> `docs/audit_prompt.md`, now from rough cut 10): reads the
  closing cards' new form and the Shorts' "dropped"; the TM65 guess ("likely one post per service") replaced by what
  the page shows; the earlier audit named. A record of what the video now says, not a new audit run.

**Runs:** the commands above; `ffmpeg -ss <t> -i review/m5/rough_cut_v10.mp4 -frames:v 1` (scratch); the sound and
picture checks in numpy (scratch); `scripts/manifest.sh`.

## 66. 2026-12-18 — M6: the release render at 1080p (candidate 2), the description, the sources, two thumbnails (CPU)

Human interventions 52; decisions 33.

- **The release's cut** (`scripts/build_release.py 2` -> `config/release.json`, from rough cut 10's): TM82 retired;
  the legend, the appendix and every mark gone; the credit held its reading time (20.8 s for 75 words); the closing
  cards from 4:55.78 (TM84) to 6:54.58; a black event, then the end at 6:55.58. 158 events.
- **The release mode** (`scripts/rough_cut.py release`): pass 1 as in the rough cuts, at 1280x720, into lossless RGB
  H.264 (`renders/rough/release/picture.mkv`, 4.9 GB); pass 2 draws the cards and TM65's words at 1920x1080
  (`scripts/carol_cards.py` `set_scale(1.5)`: at scale 1 all 20 test sprites and motion frames are byte-identical to
  rough cut 10's); pass 3 scales the picture with Lanczos, lays the layer over it in RGB, converts with the BT.709
  matrix to limited-range 4:2:0 and tags it; x264 slow, CRF 16, High; AAC 384 kb/s asked (the encoder gives 264); no
  labels, marks or timecode.
- **Candidate 1** (archived: `archive/renders/final/twelve-months_1080p_rc1*.mp4`, `archive/log/render_logs/release_rc1*`):
  6:09, 1.99 GB peak RSS, 730% CPU; GPU 1.93 Wh, UPS 23.05 Wh. Rejected: its primaries and transfer untagged (the
  frames' own unset values won over the encoder's options), and the last card blew away in the final 0.8 s, with no
  black after it. Fixed: `setparams` at the graph's end; the black as an event of its own.
- **Candidate 2** (`scripts/power_run.sh release_rc2 '/usr/bin/time -v .venv/bin/python -I scripts/rough_cut.py
  release' > log/render_logs/release_rc2.out`): 5:24, 2.03 GB peak RSS, 819% CPU; lowest available RAM 31.9 GB; GPU
  1.47 Wh, UPS 20.85 Wh. **`renders/final/twelve-months_1080p_rc2.mp4`** (290,311,220 bytes; H.264 High, yuv420p,
  1920x1080, 25 fps, 10,389 frames, 6:55.56, BT.709 primaries, transfer and matrix, limited range; AAC 48 kHz
  stereo) and `renders/final/twelve-months_1080p_rc2_send.mp4` (28.3 MiB, 1280x720).
- **Checks** (candidate 1, the same picture and sound as 2 but for the tail; the sound and the tail again on 2): the
  sound against the post-filtered master and the wind at eight times, lag 0 ms, r 0.998-1.0000, the same RMS as the
  master, peak −0.61 dBFS, silence after 296 s; the picture against the lossless 720p one scaled the same way (the
  top half, clear of the cards) within about one grey level, evenly in R, G and B, when read as BT.709 (read as
  BT.601 the channels part: the matrix is right); frames at 1080p of the title, a month card, a fact card, TM65's
  words, TM29, TM74, TM75's tag, an end card, the credit and the last card; the last card gone by 414.6 s and the last
  25 frames black.
- **The description and the sources** (`.venv/bin/python -I scripts/description.py`): `docs/youtube_description.txt`
  (4,865 characters, 4,954 bytes; 14 chapters from the cut; the notes, the set, the tools, three links and the
  repo's) and `docs/sources.md` (154 lines, 63 links: the fact cards, the cards on black, the end cards, the closing
  cards, the notes, the set). The Ballmer note trimmed to the creator's dates (`config/closing_cards.json`).
- **Thumbnails** (`.venv/bin/python -I scripts/thumbnail.py`): two candidates at 1280x720 from the lossless picture,
  the title as a carol card: `renders/final/thumbnail_tree.{png,jpg}` (TM73, the pear tree fallen on the old house,
  265.0 s; the card at 1.2x over the sky) and `thumbnail_door.{png,jpg}` (TM65's frozen frame, 227.5 s; the card
  under the faces: a first placement over them was moved).
- **`LICENSE-media.md`:** the Suno plan allows the release (human interventions 52); the licence itself still waits
  on the human (decisions 2).

**Runs:** the commands above; `ffprobe`; the frame, colour and sound checks in numpy (scratch); `scripts/manifest.sh`.

## 67. 2026-12-19 — M6: the title, the repo's link, the date; the credit's "No cloud video models"; the power card; release candidates 3 and 4; the repo for release; thumbnails; the Shorts' rough cuts; an AI upscaler tested (CPU, GPU: FLUX.2, SeedVR2)

Human interventions 53 and 54; decisions 34.

- **The release's cut** (`scripts/build_release.py 4` -> `config/release.json`): the title "The Twelve Months of
  (GitHub) Outage" on the title card; the credit (`config/closing_cards.json`) headed with it, its tools line ending
  in a bold "No cloud video models were used." and a last line, "Code, prompts, logs and every source:
  github.com/Derivative-Work/twelve-months"; the third end card "Target status: no newer update found (Dec 19,
  2026)"; after the credit, TM84a, "What it took", the power card. 159 events; the closing cards from 4:55.78 to
  7:33.98, the end at 7:34.98.
- **The power card** (`scripts/power_card.py`, `config/closing_cards.json` "power"): Ration Your RAM's card (its
  `config/credits.json` power and `video/src/scenes/Scenes3.jsx`: the columns what, runs, time and energy, the rows by
  purpose, the bold total, the headline and the note) as a carol card, a new kind in `scripts/carol_cards.py`
  (cells in columns, dashed lines between rows, a double rule under the total). Every `*_power.json` in
  `log/render_logs/` and `archive/` (180 batches): each stage a run, in the row of the scripts it ran; the UPS's
  energy, wall-clock time. 360 runs, 53:41, 32.47 kWh: stills 23.11 kWh, the sung verses 7.00, the moving shots 1.78,
  the post-filter 0.01, the cuts and renders 0.19, checks 0.02, the left-out tests 0.36. "32.5 kWh of wind energy =
  107 cubic feet of natural gas not burned for heat" (EIA, read by a subagent: 1 kWh = 3,412 Btu, 1 cubic foot =
  1,036 Btu). 1.1% of the UPS's readings had failed (1,990 of 176,478), bridged by the trapezoid. Held 36.2 s.
- **Bold in the closing cards** (`carol_cards.wrap_runs`): a paragraph with `**...**` is drawn as runs of words in
  the body face and its 700 weight; a bold span that fits a line is kept whole. Every other card is byte-identical to
  before at scales 1 and 1.5 (ten test cards).
- **Candidate 3** (`scripts/power_run.sh release_rc3 '/usr/bin/time -v .venv/bin/python -I scripts/rough_cut.py
  release'`): 5:37, 1.96 GB peak RSS, UPS 22.3 Wh; 6:57.28, the new title, the repo's line and the date checked in
  the frame, the sound at lag 0 (r 0.9999-1.0000 at seven times), silence after 296 s, BT.709 tags. Superseded by 4
  (human interventions 54) and archived with candidate 2 in `archive/renders/final/`.
- **Candidate 4** (`scripts/power_run.sh release_rc4 '/usr/bin/time -v .venv/bin/python -I scripts/rough_cut.py
  release' > log/render_logs/release_rc4.out`): 6:01, 2.04 GB peak RSS, lowest available RAM 31.6 GB; GPU 1.74 Wh,
  UPS 22.98 Wh. **`renders/final/twelve-months_1080p_rc4.mp4`** (294,960,741 bytes; H.264 High, yuv420p, 1920x1080,
  25 fps, 11,374 frames, 7:34.96, BT.709 primaries, transfer and matrix, limited range) and `_send.mp4` (28.9 MiB).
  Checked: the sound at lag 0 at six times (r 1.0000, and 0.90 at 270 s, in the pear gap's wind), silence from 296 s,
  peak at the end −240 dBFS (digital silence); the credit with its bold line and TM84a in the frame at 1080p; black at
  the end.
- **The description and the sources** (`.venv/bin/python -I scripts/description.py`): the description at 4,905
  characters, its chapter "Credits, power, disclosure and fairness", the disclosure at 5:55, the tools line without
  its markup. `docs/sources.md` is now a list to check by hand (220 lines, 63 boxes): the pages the agent could not
  read first; under each fact card and closing line the page's words as read on Dec 18 (26, from
  `log/fact_checks/2026-12-18_cards.md` and `_closing.md`); the set's lines the agent never fetched marked; the power
  card's table and EIA's page.
- **The repo for release:** `README.md` written again (Chapter One's: the release, the conflict of interest, the
  sources, how it was made, how it's staged, where things are, the licences); `LICENSE-media.md` with the new title
  and the licences confirmed (human interventions 53); the title in `CLAUDE.md`, `package.json` and
  `pyproject.toml`. Scanned: no keys or tokens in tracked files, the only addresses the fonts' designers' in their OFL
  files, no file of `assets/human/` tracked.
- **Thumbnails** (`.venv/bin/python -I scripts/thumbnail.py [id ...]`): `thumbnail_door` and `thumbnail_tree` again
  with the new title; two from the coda's still (`coda_night` s1228, scaled down), the only shot with the carolers
  and the fallen tree: `thumbnail_coda_low` and `thumbnail_coda_sky`. A front-facing still with the tree,
  `thumb_front` (`config/stills.json`; `scripts/comfy_batch.sh m6_thumb_upscale '.venv/bin/python -I
  scripts/stills.py thumb_front' ...`): 407 s and 401 s a take (FLUX.2 [dev] with seven references at 1536x864, 14 s
  a step); s1225 rejected (three carolers of five, the prim one's pin on the pilot, linked arms); the human dropped
  the idea (human interventions 54), the batch was interrupted in its third take (`POST /interrupt`) and stopped,
  the server stopped by the batch (35.4 GB available after). Its power summary made after:
  `python3 -I scripts/power_summary.py m6_thumb_upscale` (UPS 197.7 Wh). Its GPU and UPS loggers outlived the
  batch (the agent's `kill` reached the batch before its cleanup; stopped by PID at 01:06, so its CSVs run on to
  then), and the summary, made at 00:30, runs about 2.5 minutes past the batch's end: up to 15 Wh too many on the
  power card, left as is. The thumbnail is `thumbnail_door`.
- **The Shorts' rough cuts** (`scripts/power_run.sh shorts_rough '.venv/bin/python -I scripts/shorts.py'`, new):
  `renders/shorts/<id>_rough.mp4`, 1080x1920, each one stretch of candidate 3 (the same picture and sound as 4 there)
  with its sound: five_hundreds 20.8 s, doesnt_count 10.8 s, storm 40.1 s, available 50.3 s, deadline 66.0 s. The
  title as a carol card above, the frame at full width on a blurred copy of itself, the foot line under it. Not yet:
  the crops, the cards at the Shorts' size (too small inside the 16:9 frame), the captions; five_hundreds ends on the
  music, faded over 0.25 s.
- **An AI upscaler tested** (`scripts/upscale_test.py`, `scripts/upscale_compare.py`, new). SeedVR2's weights from
  Comfy-Org/SeedVR2 at a31b4bb (Apache-2.0), checked against the listing's SHA-256: `vae/seedvr2_ema_vae_fp16`,
  `diffusion_models/seedvr2_3b_int8_convrot` and `seedvr2_7b_sharp_int8_convrot` in `~/ComfyUI/models`. ComfyUI's own
  nodes in the graph of its template "Upscale Video (SeedVR2 3B Int8)", temporal chunks on (auto), colour by "lab",
  seed 1225; four 49-frame segments of the cut's sources upscaled x2: v05_open (five faces), v11_open (the lead's
  close-up), g1f_m (the fallen tree), street_l (the plate the opening pans). `scripts/comfy_batch.sh m6_upscale_test
  '.venv/bin/python -I scripts/upscale_test.py'`: 3B 279-285 s a segment at 1280x720 (5.6-5.7 s a frame), 395 s at
  1920x672 (7.9 s); 7B sharp 282 s (5.6 s a frame) on v05_open, then interrupted so the release could render (lowest
  available RAM 9.8 GB, on street_l; UPS 157.8 Wh). The sampler's one step takes 1-5 s a segment: the time is the
  tiled VAE (512-pixel tiles, 128 overlap) and the PNGs. The first run's frames were numbered one late (LoadVideo's
  preview of the input was kept as frame 1): those folders went to `archive/assets/upscale_test_misnumbered/`, the
  frames were copied again from ComfyUI's output folder, and the script now keeps only the SaveImage node's.
  Comparisons (`scripts/power_run.sh upscale_compare '.venv/bin/python -I scripts/upscale_compare.py'`):
  `review/m6/upscale_test/<segment>_f25.png` and `.mp4`, a 960x540 region at 100% of the x2 frame, Lanczos over 3B
  (over 7B sharp); `sheet.jpg`. Found: 3B far sharper (branches, the lanterns' wires, siding, window bars, skin), but
  it adds wrinkles and texture to faces, letter-like marks on the pilot's goggle strap, and dark halos on the
  lip-sync composites' matte seams; 7B sharp is close to the source and much softer than 3B. The detail it adds moves:
  the high-frequency change between frames is 1.8-2.7 times Lanczos's (3B), 1.4 (7B), against 1.4-2.0 and 1.1 times
  the detail, with a mild pulse every fourth frame (the VAE's four-frame latents), strongest on faces.

**Runs:** the commands above; `ffprobe`; the frame, colour and sound checks in numpy (scratch); `scripts/manifest.sh`.

## 68. 2026-12-19 — M6: the repo pushed; the upscale's sources, probes and batch (GPU: SeedVR2)

Human interventions 55; decisions 35.

- **The repo pushed** (`git push origin main`): main at a33263d on the private remote
  (github.com/Derivative-Work/twelve-months), for the human to read while the upscale runs. Checked first: no file
  over 5 MB among the 32 new commits, no path of `assets/human/` or `assets/capture/` in any commit, no key or token
  pattern in their added lines, the only e-mail addresses the fonts' designers' (their OFL files).
- **Which sources, which frames** (`scripts/upscale_sources.py --list` -> `review/m6/upscale_sources/plan.txt`, new;
  `config/upscale.json`, new): the release's cut read through `scripts/rough_cut.py`'s own functions: 104 sources
  (89 LTX-2.3 clips, 13 lip-sync composites, the street plate, one still), the frames the cut shows in runs widened by
  4 frames and cut into overlapping pieces of at most 49: 7,292 frames counted at 1280x720's size. A clean loop's
  source is its pick, so the loop is made again from the upscaled pick.
- **Which model:** a contact sheet of every B-roll source's middle frame (scratch OpenCV ->
  `review/m6/upscale_sources/contact_0.jpg`, `contact_1.jpg`): faces clear in three, `tm52_shush` (the carolers at
  the door), `reader_close` and `reader_read`; the rest are sets, hands or the carolers from behind. Those three and
  the 13 composites go to the 7B sharp model, the rest to the 3B (decisions 35).
- **Probes** (one 49-frame piece of verse 5, frames 40-88, the test's; `scripts/comfy_batch.sh m6_upscale_probe<N>
  '.venv/bin/python -I scripts/upscale_sources.py --probe'` -> `assets/gen/upscaled/_probe/t<tile>/`): the 7B sharp
  model with the temporal chunks overlapping by 2 latent frames and VAE tiles of 1024 px: 182.3 s (3.72 s a frame,
  against the test's 5.7 with 512-px tiles; lowest available RAM 16.6 GB, peak VRAM 17.8 GB; UPS 20.7 Wh); 1536 px:
  158.3 s (3.23 s; 16.4 GB; 17.8 Wh); the whole frame, 2560 px: 153.2 s (3.13 s; 8.7 GB, too close for the street
  plate's 3840-px frames; 17.9 Wh). 1536 taken. The sampler's one step takes 2-4 s of each; the rest is the VAE, the
  colour transfer and the PNGs. Against the test's frames: within about 1 level (the tiles) until the second chunk,
  which now starts earlier (the overlap), 3.7 levels. The overlap doesn't change the flicker (high-frequency change
  between frames 1.66 times Lanczos's, the test's 1.61) nor the pulse every fourth frame.
- **The batch** (`scripts/comfy_batch.sh m6_upscale '.venv/bin/python -I scripts/upscale_sources.py' >
  log/render_logs/m6_upscale.out`), started at 01:31 (first logged as 01:58, a guess; corrected in production log 69): the 7B sources first, then the 3B; each source's frames ->
  `assets/gen/upscaled/_frames/<source>/<model>/<first>_<last>/`, assembled into
  `assets/gen/upscaled/<source>.mp4` (every frame at x2, H.264 4:4:4 CRF 10) and `.json`. About 6.5 h at the probe's
  speed. Its results: production log 69.

**Runs:** the commands above; the frame differences and flicker in numpy (scratch).

## 69. 2026-12-19 — M6: the 1440p cut's code; the face takes at their own resolution, tested and set aside; the power card's upscale row (CPU)

Human interventions 55; decisions 35.

- **The picture at 2560x1440** (`scripts/rough_cut.py`, `scripts/cut_fx.py`): a cut's `picture_size` makes pass 1's
  picture at that size from the sources upscaled x2 (`upscaled`, the files of `scripts/upscale_sources.py`; a source
  without one stops the render), its work in `renders/rough/<v>_<height>p/` (so the 720p clean loops aren't reused);
  the layout stays in 1280x720 units (the cards, their places, the config's positions), scaled onto the picture: the
  pan's ends, the lettering's tracked corners, the pools of light, the push-ins' centres, the snow (its flakes still
  move in 720p units), the lettering's paper and blur. The windows' masks stay the 720p cut's, their darkening scaled
  up (bilinear); the guestbook's lines are found on the frame shrunk to 720p, the ink drawn at the picture's size, so
  the signatures fall where they did. Pass 2 already draws the cards at the output's size (now twice the layout's).
- **Checked:** at scale 1 the new code against release candidate 4's own pass-1 picture
  (`renders/rough/release/picture.mkv`), one event of each kind of layer (the pan with lettering, lettering, a verse,
  a push-in, snow, black, windows, a clean loop, a still, signatures, a freeze, a pool of light: TM02, TM03, TM08,
  TM12, TM18, TM29, TM37, TM38, TM44, TM47, TM65, TM75): byte-identical, all twelve (scratch harness). At 2560x1440,
  from Lanczos x2 stand-ins of their sources, shrunk back to 720p against the 720p render: mean difference 0 to 2.4
  grey levels; the difference maps show the lettering and the signatures' strokes drawn finer, and the pan's edges a
  sub-pixel apart (at 2x the pan's crop moves in steps of one 720p pixel, not two); nothing misplaced.
- **The face takes at their own resolution** (`scripts/face_detail.py`, new): each verse's face takes laid again at
  x2 over the upscaled composite, moved by twice the composite's own shift for them (their `_alpha.npz`), weighted by
  their alpha where the composite still shows the take as laid (within 3 grey levels, none past 8; so the breath
  puffs, the fills and the faces in front stay the composite's). On the probe's frames of verse 5 (52, 64, 76; the
  take covered 0.20-0.54 of each crop): every face softer than the 7B's upscale of the composite. Not used (decisions
  35): the crops, Lanczos x2 | the 7B | the 7B with the takes laid, in `review/m6/upscale_sources/face_layer_v05_f64_*.png`.
- **The first upscaled source checked:** `reader_close` (7B sharp): the reader the same person, the glasses' rim and
  the coat's weave crisper, the face in shadow as before.
- **The power card** (`scripts/power_card.py`, `config/closing_cards.json`): a row for the upscale, "The x2 upscale of
  every source, its test and probes (SeedVR2)": every run named `m6_upscale*` and every stage of
  `upscale_test.py`, `upscale_sources.py`, `upscale_compare.py` or `face_detail.py`; the tests row is the thumbnail
  stills alone. Before the batch's own: 365 runs, 53:58, 32.55 kWh. The credit's tools line names "Upscaling: SeedVR2
  (ByteDance)".
- **Release candidate 5's cut** (`scripts/build_release.py`): from candidate 5, `twelve-months_1440p_rc<n>`, its
  `picture_size` and `out_size` 2560x1440, from `assets/gen/upscaled`. Dry run (to the scratchpad; `config/release.json`
  is left as the running batch read it): 159 events, ending at 7:37.38, the credit held 24.8 s, the power card 37.8 s.
  Built when the batch's energy is logged.
- **The thumbnail** (`scripts/thumbnail.py`) takes its frame from the 1440p picture, shrunk to 1280x720 (area); the
  README's table has the upscale's row.

**Runs:** the scratch harnesses (the regression, the geometry, the face layer, in numpy and OpenCV); the dry run.

## 70. 2026-12-19 — M6: the upscale's 7B part reviewed: every verse's faces, the three B-roll shots with faces (CPU)

Human interventions 55; decisions 35. The batch of production log 68 (`m6_upscale`) still running, on the 3B sources.

- **The 7B part done** (01:31 to 03:28): 16 sources, 48 pieces, 1,904 frames in 110.2 min of sampling and decoding,
  3.47 s a frame (the probe's tile, 1536). The 3B part: 88 sources, 146 pieces, about 5,180 frames at 720p's size,
  about 5 h at that rate, so the batch ends near 08:30.
- **The review** (`scripts/upscale_review.py`, new): for each upscaled source, the middle frame of each piece against
  the same frame scaled x2 with Lanczos. Detail (the frame less a 3-px blur, its mean, upscaled over Lanczos): x1.08
  to x1.39 (the reader's shots the least, the verses x1.18 to x1.39). Marks (blobs of 300 px or more at x2 where the
  Lanczos frame is flat, local deviation under 2 grey levels, and the upscaled one is not, over 10): none in the 16.
  Table: `review/m6/upscale_sources/review.md`.
- **Every verse's faces** (`review/m6/upscale_sources/faces/<verse>.jpg`, each face's head, Lanczos | 7B, at 100%,
  13 verse composites): looked at face by face. Each caroler the same person as at 720p: eyes, brows, lashes, the
  skin's pores and lines, the beard's grey, the glasses' rims, the knit and the hat's fleece sharper; no new feature,
  no change of age or likeness, no face resembling a real person. Mouths as sung (the lip sync's shapes kept). The
  matte seams already in the composites (the thin outline beside a few heads, verses 5, 9 and 10) are as visible as
  at 720p, no worse. Nothing written, no mark, on any surface in the crops.
- **The B-roll with faces:** `reader_close` (production log 69), `reader_read` (the reader in profile at the lectern,
  the page blank and lit) and `tm52_shush` (the five at the door; heads at 100%, Lanczos above the 7B:
  `review/m6/upscale_sources/tm52_shush_heads_f16.jpg`): the same people, sharper.

**Runs:** `nice -n 10 .venv/bin/python -I scripts/upscale_review.py` (CPU, about 2 min; it reads every source's
sidecar, so it is run again when the batch ends).

## 71. 2026-12-19 — M6: the upscale's 3B part reviewed as it comes (the door approaches, the coda, the gust, the door shots); a badge's letters, the shirt's pattern and an envelope's J kept at Lanczos or cleared (CPU)

Decisions 36; AI changes 3. The batch (`m6_upscale`) still running.

- **The review, extended** (`scripts/upscale_review.py`): `changed/sheet_<n>.jpg`, for each source the place where
  it gained the most detail (its high frequencies over Lanczos's, averaged over 65 px), Lanczos | upscaled, four
  sources a sheet; `surfaces/<name>.jpg`, every surface the code letters (`config/lettering.json`'s tracked quads,
  the guestbook's quads), Lanczos above upscaled, at the middle and the last of the tracked frames the upscale covers;
  `keep/`, below. Run when the batch ends.
- **By eye, at 100%, as each source came** (scratch viewers: each source at half size with a grid, then zooms):
  - `c1_v01_m` (TM06): its most-changed place was the pilot's cap badge, which the 3B drew as a crest with letters
    (`review/m6/upscale_sources/keep/c1_v01_m_s1225_0.jpg`). The badge faces the camera to about frame 48, a sliver at
    52, gone by 56.
  - `c1_v03_m` (TM11), `c1_v07_m` (TM26), `coda`, `d5_gust_2`: the cap from behind, its strap and buckle, no badge;
    the maintainer's darned patches as knit; a wall vent's plate plain.
  - The shirt: in the porch shots the 3B drew the damp patches as line-drawn swirls (`door_burst_dec` frame 23, 4x).
    In `door_in_burst` and `door_in_slam` it hangs out of focus in front, as soft upscaled as Lanczos, the patches
    still damp.
  - The door shots: the boxes' tape, the mail slots' brass plates, the banner, the envelope piles: blank, but for one
    envelope's J-shaped mark (at 687-703, 572-586) in `door_slam_half` and `door_burst_half`, in the clip since it was
    made, which the 3B made a crisp serif J.
  - The 7B sources' most-changed places (`changed/sheet_00` to `04`): knit, the pins (the padlock a plain padlock),
    rings, faces; the pilot's shoulder patch and the maintainer's darned elbow (in the composites already) as
    embroidery-like texture, no letters.
- **Kept at Lanczos** (`scripts/upscale_keep.py`, new; `config/upscale_keep.json`, new): a box in the source's
  pixels, followed by template matching on the source or fixed, inside which (feathered over 12 px at x2) each frame
  becomes the source's own scaled x2 with Lanczos; "clear" inpaints a dark mark out of the source first (the pixels 80
  grey levels under the box's median, grown 2 px, OpenCV's Telea). The source is assembled again from its SeedVR2
  frames (one encode); the file it replaces goes to `archive/upscaled/`, the boxes per frame to
  `assets/gen/upscaled/_keep/`.
  - `c1_v01_m`: the badge tracked from frame 23 (`[384, 256, 422, 292]`, frames 0-47, lowest match 0.51) and a fixed
    box where it turns away (`[396, 252, 442, 300]`, 44-58). A running template on the whole cap was tried and
    drifted onto the pillar after frame 52: not used.
  - The shirt, a fixed box each (the union of its tracked places where matched at 0.6 or more, 12 px round; the
    gust's at its reference place, the tracker losing it behind the snow): `d5_gust_2`, `door_bang_env`,
    `door_burst`, `door_burst_env`, `door_burst_half`, `door_slow_dec`, `door_burst_dec`.
  - The J cleared: `door_slam_half` and `door_burst_half` (`[680, 565, 712, 590/592]`, the envelope still, match
    0.96-1.00). `door_burst_half` was done twice, for the shirt then for both (its first kept file in the scratchpad;
    the archive keeps the 3B's).
  - **Checked:** inside each box the kept frame against Lanczos x2 of the source: 1.0 to 1.35 grey levels (the
    codec), where the 3B's was 6.5 to 20.3; the badge a blur in frames 0 to 62; the shirt as at 720p in all seven
    (the faint lines on two of them are the clip's own); the envelopes blank. Crops, Lanczos | 3B | kept:
    `review/m6/upscale_sources/keep/` (`scripts/upscale_review.py`'s `kept()`).

- **The marks, run again** (`review.md`, `marks/`): nine door shots flagged, x1.42 to x1.95 detail (the 3B adds more
  than the 7B did, x1.08 to x1.39); the flagged blobs are thin straight lines, the siding's seams and the doors' edges
  sharpened where Lanczos is flat. But looking round them: on the door of `door_slam_half`, the grime along the bottom
  rail (at 535-600, 456-464) drawn as a row of glyphs, like a line of script, and a smudge on the siding (430-475,
  311-321) as small figures. The other door shots' weathering at about the 720p size: paint wear, cracks, streaks, no
  words; the 3B draws most of the door's marks as wear, some as script. A scratch detector (ink the upscale drew where
  Lanczos's was faint, on new edges) ranks the door's paint wear as high as the rail: not a filter. Open: the 7B on a
  door shot when the batch ends; if it draws grime as grime, the door shots again with the 7B (about 25 min), else
  those shots at Lanczos (production log 72).

**Runs:** `nice -n 10 .venv/bin/python -I scripts/upscale_keep.py <source>` for each, about 25 s each (CPU);
`scripts/upscale_review.py` (about 1 min).

## 72. 2026-12-19 — M6: the batch stopped by a GPU timeout; the 7B tested on the 3B's failures and made the model for every source; the batch run again; the van's letters cleared (GPU: SeedVR2; CPU)

Decisions 37.

- **The batch stopped** at 06:04 (`m6_upscale`, 4 h 34 min): in a piece of `g3_pilot_2`, CUDA_ERROR_LAUNCH_TIMEOUT in
  SeedVR2's colour transfer (`_lab_color_transfer_on_vae_device`), the kernel's "RC watchdog: GPU is probably locked",
  Xid 8; ComfyUI aborted and the client's connection was reset. The card drives the desktop, so the driver's watchdog
  stops a kernel that runs too long; the GPU came back by itself (idle, 271 MiB). 48 pieces of 7B and 129 of 3B done,
  41 of the 3B's sources assembled. Power, the whole run: UPS 1,830.2 Wh, GPU 1,128.7 Wh, 16,424 s
  (`log/render_logs/m6_upscale_power.json`).
- **The 7B tested on the 3B's failures** (`scripts/upscale_sources.py`, two new flags: `--model` for the sources
  chosen, `--no-assemble` for their pieces only, even where the source's file exists): `scripts/comfy_batch.sh
  m6_upscale_door7b '.venv/bin/python -I scripts/upscale_sources.py --only door_slam_half c1_v01_m --model 7b_sharp
  --no-assemble'`, 3 pieces, 430 s, UPS 46.7 Wh. Lanczos | 3B | 7B at the door's rail, the siding's smudge and the
  badge: the 7B leaves all three as the clip had them, no letters; detail x1.36 (`door_slam_half` frame 16) and x1.42
  (`c1_v01_m` frame 23) over Lanczos, the 3B's x1.7; the 7B's mean colour difference from Lanczos 3.2 to 3.6, the 3B's
  4.6 to 4.8; 3.32 to 3.87 s a frame, the 3B's 3.3 to 3.5.
- **The 7B for every source** (`config/upscale.json`: `default` 7b_sharp; the script's docstring): the 3B's 41
  sources moved to `archive/upscaled/3b/` (their files and sidecars), the 11 mended ones' kept files and records to
  `archive/upscaled/3b_kept/`; their SeedVR2 frames stay in `assets/gen/upscaled/_frames/<key>/3b/`.
- **The batch again:** `scripts/comfy_batch.sh m6_upscale_7b '.venv/bin/python -I scripts/upscale_sources.py' >
  log/render_logs/m6_upscale_7b.out`, from 06:14: the 16 sources the 7B had made are skipped, the 88 others made (two
  pieces of `c1_v01_m` and one of `door_slam_half` from the test). About 4.9 h.
- **Reviewed on the 3B's files before the switch** (05:22 group; what carries over is checked again on the 7B's):
  - The calendar (`g12_calendar`): the 3B drew the 720p's faint marks as wrong digits and the weekdays as glyphs;
    the lettering's paper (a grey closing of 22 px at x2) wipes them inside the quad: the page lettered at 1440p
    clean and right (the cut's `cut_fx.Lettering` on the upscaled frame, frames 21 and 42).
  - The banners: the unrolled one blank; the sagging one's grime as creases and dirt, no letters.
  - The van (`g12_van`, TM67): letters on its rear post, "EXL", faint in the clip since it was made (grey 57 to 88 on
    105), crisp in the 3B; its three lit marker lights with shapes drawn in them. Cleared and kept
    (`config/upscale_keep.json`; `scripts/upscale_keep.py`'s new "dark", the threshold under the box's median, 15
    here); to be done again on the 7B's file.
  - The cord's outlet and plug, the boxes, the buyer's door (paint wear), the tree's lanterns (blank), the snow: as
    the clip had them.

**Runs:** the two batches above; `nice -n 10 .venv/bin/python -I scripts/upscale_keep.py clips/g12_van/g12_van_s1225`
(CPU, then archived with the 3B's).

## 73. 2026-12-19 — M6: the 7B's porch, door and van shots reviewed; the badge, the shirt, the J and the van's letters kept or cleared again (CPU)

Decisions 36 and 37. Lanczos | 3B | 7B at each place `config/upscale_keep.json` names (scratch crops), then Lanczos |
7B | as the cut takes it (`review/m6/upscale_sources/keep/`, from `scripts/upscale_review.py`'s `kept()`, which now
passes over a source not kept yet).

- **The 7B, against Lanczos inside the boxes**, mean grey difference: the shirt 3.1 to 6.4 (the 3B 4.5 to 8.6), the
  badge 7.5 to 8.1 (14.7 and 10.1), the J 5.5 to 5.7, the van's letters 4.6 and its lights 7.5 to 8.0 (7.0; 10.5 to
  11.9).
- **The shirt:** the 7B draws no print, but in four of the seven shots (`door_bang_env`, `door_burst_env`,
  `door_slow_dec`, `door_burst_dec`) it sharpens the clip's mottle toward one, and in `door_burst` it draws an X-like
  mark on the left sleeve. All seven kept at Lanczos, as in the 720p cut: damp patches, sweat (checked in each).
- **The badge:** the 7B makes it an embossed relief whose shapes can pass for letters (frames 30, 44): kept a blur,
  as the clip has it.
- **The J** (`door_burst_half`, `door_slam_half`): the 7B leaves it as the clip has it: cleared, as decided.
- **The van** (`g12_van`): the 7B leaves the clip's own "EXL" (fainter than the 3B's): cleared; its lit marker lights
  with fainter shapes than the 3B's: kept at Lanczos. Where the letters were, the post is a touch paler than the 7B
  round it, seen at twice 1440p's size only; the shot holds 28 frames.
- **Left as the clip has it:** a faint letter-like smudge on the lower panel of the door in `door_slow_dec`, the same
  in the Lanczos frame and in rc4; the door's rail and siding grime (the 7B's grime).
- The 7B's files before the keep: `archive/upscaled/clips/...` (the keep's own archive); the 3B's in
  `archive/upscaled/3b/` and `3b_kept/`.

**Runs:** `nice -n 10 .venv/bin/python -I scripts/upscale_keep.py clips/c1_v01_m/c1_v01_m_s1225
clips/d5_gust_2/d5_gust_2_s1225 clips/door_bang_env/door_bang_env_s1225 clips/door_burst/door_burst_s1227
clips/door_burst_env/door_burst_env_s1225 clips/door_burst_half/door_burst_half_s1227
clips/door_slow_dec/door_slow_dec_s1225 clips/door_burst_dec/door_burst_dec_s1225
clips/door_slam_half/door_slam_half_s1227` (103 s, 3.7 GB); the same for `clips/g12_van/g12_van_s1225`;
`.venv/bin/python -I -c "import sys; sys.path.insert(0,'scripts'); import upscale_review as r; r.kept()"`.

## 74. 2026-12-19 — M6: the 7B's tree, flood and mail-slot shots reviewed; the marks on three envelopes in TM12 cleared, as planned at their pick (CPU)

Decisions 36 and 37.

- **The tree shots** (`g1a_m` to `g1f_m`): branches sharper, the lanterns' paper blank; in `g1f_m` the out-of-focus
  lanterns behind the branches gain a fine twig-like mesh, read as more branches.
- **The flood** (`g2_*`): the cards blank in all six shots.
- **The hands** (`g3_maint_2`, `g3_pilot_2`, `g3_prim`, `g3_twin`, `g3_slot_2`, `g3_drift`; Lanczos | 7B at 100% of
  1440p): the same hands, the fingers as in the clip, sharper skin and creases.
- **The envelopes of TM12** (`g3_slot_2` s1227): when the take was picked (production log 44's second tries) it was
  "three envelopes through the slot into the hand; a small mark at one corner of each, to paint out at M5 if it
  shows". It was not painted out, and at 1440p it shows: a round seal on the front envelope (frames 40 on), a pen-like
  scribble at the corner of the second (44 on), and a hatched stamp with a line under it on the back envelope as it
  swings down past the slot's edge (59 to 86); the cut shows frames 22 to 79. Cleared (`config/upscale_keep.json`):
  - `scripts/upscale_keep.py` takes two new options: "keys", boxes set by hand at some frames and moved in a straight
    line between them, for the stamp, which moves too fast for the template (and the clip repeats each frame from 53
    on, so each key holds for the pair); and "paper", the clearing kept inside the outline (convex hull) of the paper
    in the box, the mark closed over 9 px so a stamp's hatching goes too, the inpainting drawing on paper only, so the
    envelope's edge and the night past it stay as they were. The paper is red over 140 and over blue by 20, or the pair
    given: [120, 10] for the second envelope while it is still dim, [45, 4] for the back one in shadow (grey about 70).
  - The seal: tracked (running), dark 25. The scribble: tracked, dark 15, from frame 46 (in 44 and 45 the envelope
    is coming out of the slot and the clearing showed as a pale patch). The stamp: 14 keys, 59 to 85, dark 25.
  - Checked frame by frame (source | cleared, x3, frames 44 to 83) and in the kept file at 1440p (frames 46 to 79): the
    three envelopes blank; a faint grey dot where the seal was in a few early frames; the stamp's last trace a
    motion-blurred smear at the paper's edge in frames 77 to 79.
  - The tests' plain clear ("dark" under the box's median, no outline) inpainted the porch beside the stamp in its last
    frames, a box-shaped patch: so the outline.

**Runs:** `nice -n 10 .venv/bin/python -I scripts/upscale_keep.py clips/g3_slot_2/g3_slot_2_s1227`; the review's
`kept()` (`review/m6/upscale_sources/keep/g3_slot_2_s1227_{0,1,2}.jpg`); scratch tests of the clearing.

## 75. 2026-12-19 — M6: the 7B batch done; the last shots reviewed, the shirt in the dark hall kept at Lanczos; every face checked again (CPU)

Decisions 36 and 37.

- **The batch** (`m6_upscale_7b`, production log 72): 143 pieces, 06:14 to 11:22, 18,471 s (4.95 h of pieces),
  none failed. GPU 1,280.4 Wh (mean 249.5 W, peak 583 W, peak 19,473 MiB); the machine at the wall (UPS) 2,061.8 Wh
  (mean 404.4 W, peak 855 W; 176 readings missed and bridged); available RAM never under 12.8 GB, swap unchanged
  at 6.0 GB; ComfyUI stopped by its PID, 35.4 GB available after. `log/render_logs/m6_upscale_7b.*`.
- **The upscale's power in all**, for the power card (TM84a): the 3B batch stopped by the GPU timeout
  (`m6_upscale`, 16,424 s, UPS 1,830.2 Wh), the 7B test (`m6_upscale_door7b`, 430 s, 46.7 Wh), this batch, and the
  earlier tests and probes: 8 runs, 10:25, 4.16 kWh (`scripts/power_card.py`, every run matching `^m6_upscale`; in
  rc5's entry).
- **The shirt in the dark hall** (`shirt_dark` s1225, TM42; Lanczos | 7B at 100% of 1440p, frame 9): the 7B
  sharpens the damp patches' mottle and makes the clip's few faint brownish specks on the chest and down the front
  crisp, and crisp they read as spatter. The shirt must read as sweat (blue damp patches), so it is kept at Lanczos,
  as in the 720p cut: a static box over the whole shirt (`config/upscale_keep.json`; the shirt moves under 1 grey
  level over the frames used). `shirt_lit_m` (frame 22, the shirt swinging): the 7B the same as Lanczos, the patches
  sweat; left at 7B.
- **The last shots:** `tm05_arrive_2` (backs only; the cap's leather and the branches sharper), `n_04_l`, `shed`,
  `street_l`, `tm71_tilt`, `w_lit_l`, `w_rev_banner_l`, `w_rev_l` and the still `set_old_house_dark`: as the clips
  had them; the signs, tag and banner blank.
- **The review** (`scripts/upscale_review.py`, 2:12, 0.66 GB at most): 103 sources measured (the 19 kept places
  listed apart), no marks; detail over Lanczos x1.08 to x1.71, median x1.36. The 26 sheets of what changed most:
  fabric, bark, frost and snow more textured, no letters or marks drawn. The 14 lettered surfaces at 7B: blank. The
  13 face sheets (each sung verse, Lanczos | 7B): the same people, a little crisper, no new likeness.
- The cite in the TM12 envelopes' records read "production log 2263" (a line number): now "production log 44", in
  `config/upscale_keep.json` and `review.md`.

**Runs:** `nice -n 10 .venv/bin/python -I scripts/upscale_keep.py clips/shirt_dark/shirt_dark_s1225`;
`/usr/bin/time -v nice .venv/bin/python -I scripts/upscale_review.py > log/render_logs/m6_upscale_review.out`;
`scripts/manifest.sh` (15,937 files).

## 76. 2026-12-19 — M6: release candidate 5 at 1440p, on the upscaled sources; the power card with the upscale; the thumbnails, the Shorts and the description again (CPU)

Human interventions 55; decisions 35 to 37.

- **The release's cut** (`.venv/bin/python -I scripts/build_release.py 5` -> `config/release.json`): 159 events,
  `twelve-months_1440p_rc5`, the end at 7:37.38. The power card (TM84a) now has the upscale in its row: "The x2 upscale
  of every source, its test and probes (SeedVR2)", 8 runs, 10:25, 4.16 kWh (the stopped 3B batch, the 7B test, the 7B
  batch, the earlier tests and probes; the test that was "left out" now in it). Every logged run: 368, 63:46, 36.49
  kWh; "36.5 kWh of wind energy = 120 cubic feet of natural gas not burned for heat". Held 37.8 s (81 words and a
  table of 101). As before, the card counts every run up to this render, not the render itself.
- **The window masks** at 720p (`renders/rough/release/src/windows_{front,rev}.npz`) copied to the 1440p cut's work
  folder, `renders/rough/release_1440p/src/` (the masks are made at 720p and resized: production log 69).
- **Candidate 5** (`scripts/power_run.sh release_rc5 '/usr/bin/time -v .venv/bin/python -I scripts/rough_cut.py
  release' > log/render_logs/release_rc5.out`): 15:34, 3.66 GB peak RSS, lowest available RAM 29.8 GB; GPU 4.10 Wh,
  UPS 54.18 Wh. **`renders/final/twelve-months_1440p_rc5.mp4`** (808,010,999 bytes; H.264 High, yuv420p, 2560x1440,
  25 fps, 11,434 frames, 7:37.36, 13.9 Mb/s; BT.709 primaries, transfer and matrix, limited range; AAC 48 kHz
  stereo) and `_send.mp4` (31,096,055 bytes, 29.7 MiB, 1280x720). Checked:
  - The sound: sample for sample rc4's up to 296 s (largest difference 0); against the song at lag 0 (r 0.9998 to
    1.0000 at 5, 60, 120, 180, 240, 265, 275 and 280 s; at 270 s the song is silent, the wind alone); digital silence
    from 296 s and at the end. The fact cards' times as rc4's (the same SHORT warnings).
  - In the frame at 2560x1440 (full frames, then 100% crops): the title; TM06's cap badge a blur; TM12's envelopes
    blank; TM42's shirt damp patches, sweat; TM67's calendar lettered right (DECEMBER 2026, the 31st circled) and the
    van without letters; the credit with "Upscaling: SeedVR2 (ByteDance)"; TM84a's new row and total; the end cards.
- **rc4 archived:** `twelve-months_1080p_rc4.mp4` and `_send.mp4` to `archive/renders/final/`, its thumbnails to
  `archive/renders/final/rc4_thumbnails/`, the Shorts cut from it to `archive/renders/shorts/rc4/`.
- **The thumbnails again** (`.venv/bin/python -I scripts/thumbnail.py`, 2.5 s): from the 1440p picture shrunk to
  1280x720; `thumbnail_door` as rc4's, a little crisper.
- **The Shorts again** (`scripts/power_run.sh shorts_rough_rc5 '/usr/bin/time -v .venv/bin/python -I
  scripts/shorts.py' > log/render_logs/shorts_rough_rc5.out`): 44 s, UPS 3.65 Wh; the same five stretches, cut from
  rc5 (`renders/shorts/<id>_rough.mp4`, 4.6 to 29.7 MiB).
- **The description** (`.venv/bin/python -I scripts/description.py`): 4,937 characters, 14 chapters; the tools line
  with "Upscaling: SeedVR2 (ByteDance)"; the disclosure's time 5:58 (was 5:55, the power card longer).
  `docs/sources.md`: the power card's table and headline as on screen.
- `docs/plan.md`: M6's row.

**Runs:** as above; `scripts/manifest.sh`.

## 77. 2026-12-19 — M6: the series card at the end (TM85d); the wind under every closing card, up under the power card; release candidate 6 (CPU)

Human interventions 56; decisions 38.

- **The series card, TM85d** (`config/closing_cards.json` "series"; `scripts/build_release.py`): "Derivative Work"
  and the series' two addresses, youtube.com/@DerivativeWork and github.com/Derivative-Work, the words of the series
  cards of the series' other videos (Chapter One's `config/sleeve.json`, Sitting On It's `config/endcards.json`).
  A new carol-card kind, "series" (`scripts/carol_cards.py`): the name in the head face (56), the ornament, the
  addresses in the body face (24), centred, 1082x460 at 1440p; `scripts/rough_cut.py` takes the style "series" as it
  takes the closing cards. Held 5 s after TM85c, landing on the wind and blowing away like the others, then the
  second of black. The release is 7:42.38 (it was 7:37.38).
- **The wind** (`config/wind.json`; `scripts/wind.py`): the end cards' passage runs on from under the held "uptime"
  (281.74 s) to the end (462.377 s): a gust takes each card (13 gusts: TM81's three, then 320.11, 357.91, 381.71,
  408.23, 426.71, 455.91 and 460.91 s as each closing card goes); under the credit the breeze settles (0.3); the gust
  that takes the credit is the strongest of the closing cards (1.1) and brings the power card in; under the power card
  the breeze is up (0.55) with three slow swells (329.0, 338.5, 348.0 s); it settles again from 357.9 s; the last gust
  takes the series card and the wind fades out in the black. `wind.py` takes two optional things: a gust on any card
  that blows away (closing, power and series cards too), and "breeze_at", a breeze that rises and falls between
  times given. Its cut is now `config/release.json`: the storm and pear-gap passages come out bit for bit as before;
  the bed is the same up to 281.74 s. The passage's peak is set 0.6 dB up (−25.4 dBFS) so TM81's part is as loud as
  before; its gusts are a new draw of the noise, each within 3 dB of before. The old files in
  `archive/audio/fx/wind_rc5/`.
- **Candidate 6** (`.venv/bin/python -I scripts/build_release.py 6`; `scripts/power_run.sh release_rc6
  '/usr/bin/time -v .venv/bin/python -I scripts/rough_cut.py release' > log/render_logs/release_rc6.out`): 160
  events; 14:51, 3.65 GB peak RSS, lowest available RAM 29.6 GB; GPU 4.08 Wh, UPS 54.14 Wh.
  **`renders/final/twelve-months_1440p_rc6.mp4`** (814,824,998 bytes; H.264 High, yuv420p, 2560x1440, 25 fps,
  11,559 frames, 7:42.36; BT.709, limited range) and `_send.mp4` (30,783,590 bytes, 29.4 MiB, 1280x720). The power
  card counts candidate 5's render and Shorts now: 370 runs, 64:03, 36.54 kWh ("36.5 kWh of wind energy = 120 cubic
  feet of natural gas"). Checked:
  - The sound: sample for sample rc5's up to 281.6 s; after the song, the wind bed (r 0.9994); the wind's level, the
    loudest 100 ms and the mean: under TM81 −26.0 and −37.9 dBFS, the credit −25.9 (the gust that takes it) and
    −44.0, the power card −27.6 and −35.6, the disclosure and fairness cards −26.1 and −43.0, the series card −28.8
    and −38.7, the black −42.0 and −47.4, the last 0.1 s −85.
  - In the frame: the power card's numbers; TM85c blowing away; the series card landing, held, blowing away; black
    to the last frame (0 in every channel).
- **rc5 archived** (`archive/renders/final/twelve-months_1440p_rc5*.mp4`; its Shorts in `archive/renders/shorts/rc5/`).
- **The Shorts again** (`scripts/power_run.sh shorts_rough_rc6 '/usr/bin/time -v .venv/bin/python -I
  scripts/shorts.py' > log/render_logs/shorts_rough_rc6.out`, 50 s, UPS 3.63 Wh): the deadline Short ends on TM81's
  end cards, where the wind is new. The thumbnails are not made again: their frames (227.5 s and 265.0 s) and the
  coda's still are as rc5's.
- **The description** (`.venv/bin/python -I scripts/description.py`): unchanged (its chapters end before the series
  card); `docs/sources.md` with the power card's new numbers.
- **The README:** the series line the siblings' READMEs carry ("A series: Derivative Work" and the two addresses);
  the wind under the end and closing cards; the series card among the carol cards; the upscale row now "SeedVR2 7B
  sharp (its 3B tried and set aside)" (decisions 37).
- `docs/plan.md`: M6's row.

**Runs:** as above; `.venv/bin/python -I scripts/wind.py`; `scripts/manifest.sh`.

## 78. 2026-12-19 — M6: a 25-second test of a distant carillon under the credit, the storm in bells (CPU)

Human interventions 57. Not in the release: candidate 6 is unchanged.

- **The notes, from the take:** `librosa.pyin` (70–1,000 Hz, 22.05 kHz, hop 256) on the cut's lead vocal stem
  (`audio/cut/stems/0 Lead Vocals.aif`), the median of each word's voiced frames, the words' times from
  `timing/whisper_lead.json` (the take's clock; the cut's is 1.22 s later from 117.5 to 144.75 s: `timing/edit_map.json`).
  Verse 1's first line is the carol's own tune in F major, "In the first month of outage my true love gave to me" on
  C C C F F F E F G A B♭ G A (C3 to A3); verse 5's "FIVE HUNDREDS!" runs A4, B♭4, F4, C4; in the storm Suno's
  "Developers" and "agents" sit on A♭4, F4 and B♭4, a turn to F minor.
- **The bells** (`scripts/bells_test.py`, numpy, seeded from `config/seeds.json` main and each bell's name): each
  strike adds a carillon bell's partials to the strike note (hum 0.5, prime 1, minor-third tierce 1.2, quint 1.5,
  nominal 2, then 2.5, 2.67, 3, 4, 5, 5.33, 6, 8), each a beating pair (0.2–2.5 Hz) with its own decay (the hum's
  T60 14 s × (262 Hz / f)^0.9, the upper partials shorter), a soft strike darker than a hard one, and a clapper's
  click. A bell is the same bell every strike. Measured on the lone F3 bell: 86, 174, 209, 264, 348, 435, 466, 524 and
  698 Hz (0.49, 1.00, 1.20, 1.51, 1.99, 2.49, 2.67, 3.00, 4.00 of 174.6 Hz).
- **The score**, on the release's clock under the credit (TM84, 295.777 s): one bell alone (F3, 296.3 s); the tune's
  first line at the take's word times, an octave and a fifth up (C5 to B♭5), with F3 and C4 under it (298.0–302.0
  s); then verse 8 on the take's word times, moved so its hard cut (the cut's 144.75 s) falls as the credit starts to
  blow away (319.76 s): "FIVE HUNDREDS!" as a full chord (304.0 s), the nine "Developers!" as four bells falling (A♭4,
  F4, C4, then F3 or C3), unevenly, by a person's hand, growing; each "(Agents!)" as one small bell (C6) struck twice
  on the sixteenth-note grid, every strike the same, with echoes an eighth apart that multiply from one to six as the
  storm goes on. Everything cuts out at 319.76 s, the echo too; the wind goes on alone (226 strikes, 202 before the
  cut).
- **The distance:** a 12 dB/octave low-pass at 2.2 kHz (air and snow) and a high-pass at 70 Hz; a 4.5 s stereo echo
  (T60 3.4 s below 900 Hz, 1.6 s above; five reflections off the street, 83–410 ms), mostly echo; the tower a little
  to the left; the bells rise with the wind's gusts (0.3 dB a dB, −3 to +4 dB) and drift with a slow seeded
  turbulence (±1.2 dB).
- **The levels**, A-weighted (at this level the big bells' hums barely count to the ear): the bells' loudest 100 ms
  set at −38 dB(A), under the gust that takes the credit (−26.6 dB(A)). The mean and the loudest 100 ms, bells against
  the wind: the one bell −54.0/−48.1 against −45.0/−41.5; the line −51.4/−46.9 against −49.6/−40.9 (about level: a
  bell's partials carry over noise of the same power); FIVE HUNDREDS and the first "Developers!" −44.6/−38.8 against
  −49.5/−42.1; the "Developers, agents" groups −51.1/−46.5 against −54.3/−49.3; the agents multiplying −46.7/−38.1
  against −49.8/−34.8; after the cut, the wind alone. The mix's sample peak −13.6 dBFS.
- **Out:** `audio/fx/bells/test/bells_test_in_wind.wav` (the wind bed's 295.777–322.3 s with the bells, as the
  release would mix them) and `bells_test_bells_only.wav` (the bells alone, 12 dB up); a first pass with the tune
  quieter, the agents' bell louder and the level set unweighted (the storm about 11 dB over the wind) was not kept.
  **`renders/tests/bells_test_480p.mp4`**, candidate 6's credit with this sound (`ffmpeg -ss 295.777 -t 26.523 -i
  renders/final/twelve-months_1440p_rc6.mp4 -i audio/fx/bells/test/bells_test_in_wind.wav -map 0:v -map 1:a -vf
  scale=-2:480 -c:v libx264 -preset medium -crf 23 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags
  +faststart`).

**Runs:** `.venv/bin/python -I scripts/bells_test.py` (6 s); the ffmpeg above; `scripts/manifest.sh`.

## 79. 2026-12-19 — M6: a carillon under all the end cards, arranged to be played, the storm in F minor; the closing cards held half as long; release candidate 7 (CPU)

Human interventions 58, 59 and 60; decisions 39.

- **The holds** (`scripts/build_release.py`, HOLD = 0.5 from candidate 7; `.venv/bin/python -I
  scripts/build_release.py 7`): the closing cards and the power card hold half their reading time (at least 4 s): the
  credit (TM84) 12.4 s from 295.777 s, the power card (TM84a) 18.9 s from 308.177 s, the disclosure (TM85, TM85a)
  11.9 and 13.2 s, the fairness card (TM85b, TM85c) 9.2 and 14.6 s, the series card (TM85d) 5 s from 375.977 s, the
  second of black: the end at 381.977 s (6:21.98; it was 7:42.38). The end cards (TM81) are as they were. 160 events.
  The cut names its bells ("bells": `audio/fx/bells/bells_bed.wav`); `scripts/rough_cut.py` mixes them with the
  wind under the master (a third input to the same amix, on the same clock).
- **The wind** (`config/wind.json`; `.venv/bin/python -I scripts/wind.py`): the end cards' passage ends at 381.977 s;
  its breeze set again on the new times (the power card's 0.55 from 310.1 to 324.2 s), two swells under the power card
  (314.2 and 320.5 s) for its 18.9 s; the gusts on the cards follow them (288.83, 292.31, 295.31, 307.71, 326.63,
  338.51, 351.71, 360.91, 375.51, 380.51 s). The bed is bit for bit the same up to 281.74 s, the storm and pear-gap
  passages too (checked). The old files in `archive/audio/fx/wind_rc6/`. (A first run of `wind.py` had read the old
  `wind.json` against the new cut, an edit to the config having failed; it was run again on the right one.)
- **The bells** (`scripts/bells.py`, numpy; `.venv/bin/python -I scripts/bells.py`, 23 s): the test's bells and
  distance (production log 78), a new arrangement, placed by the cards (decisions 39). As first arranged (verse 1 at
  92 bpm, the storm at 122 bpm in the brief's five bars with sweeps and a trill, a hard cut at the credit's exit and at
  "pear-"), its level was set by the storm's loudest 100 ms, -38 dB(A) as in the test, the tune lifted per section to
  the test's balance in the bells' band (500-2,500 Hz): an audio preview went to the human; then 6 dB up (human
  interventions 59); then made playable, ringing out, and 6 dB up again (human interventions 60): the first
  arrangement's script and bed in `archive/scripts/bells_draft1.py` and `archive/audio/fx/bells_draft1/`. As kept:
  264 strikes (191 bell sounds); verse 1 from 286.03 s at 92 bpm; the storm from 296.06 s at 100.9 bpm, its last
  strike 306.82 s, before the credit's exit (307.36 s), its ringing taken by the wind by 315.36 s; the recovery from
  327.66 s at 96 bpm; verse 12 from 351.39 s at 84 bpm slowing to 62, "pear-" at 380.16 s, the series card's exit,
  ringing into the black with the wind's fade. By limb: the right hand at least 0.27 s between strikes (at most 4 a
  second, in the storm), the left hand 0.27 s, the feet 0.59 s; at most three bells at once; the machine's bells each
  at most once a beat (0.59 s); low bells (below C4) 18 strikes, never two different ones within 3 s. Levels, dB(A),
  the mean and the loudest 100 ms, the bells against the wind: verse 1 -32.2/-27.5 against -39.7/-28.1; the storm
  -32.1/-26.9 against -47.5/-36.0; its ringing -41.6/-29.0; the recovery -35.6/-28.8 against -46.3/-31.8; verse 12
  -36.0/-26.7 against -44.5/-28.4. In the bells' band the bells are 6.5 dB over the wind under the end cards, 15.5 dB
  in the storm, 8.4 to 8.7 dB under the disclosure and fairness cards. The bed's sample peak -12.6 dBFS, with the wind
  -8.9 dBFS. Out: `audio/fx/bells/bells_bed.wav`, `bells_only_12db.wav`, `preview_end_cards.wav` (the song's master,
  the wind and the bells from 278 s; the audio previews the human heard were made the same way at each step).
- **Candidate 7** (`scripts/power_run.sh release_rc7 '/usr/bin/time -v .venv/bin/python -I scripts/rough_cut.py
  release' > log/render_logs/release_rc7.out`): 14:02, 3.66 GB peak RSS, lowest available RAM 29.2 GB; GPU 3.76 Wh,
  UPS 50.66 Wh. Two starts before it are not in it: one queued behind `scripts/wait_idle.sh` while another project's
  batch ran, stopped before it began to make the bells louder (`log/render_logs/release_rc7_wait.out`), and one
  stopped 3 minutes in (99 of 160 events) when the human asked for playable bells (`release_rc7_stopped1_*`, no
  power summary). **`renders/final/twelve-months_1440p_rc7.mp4`** (806,298,377 bytes; H.264, 2560x1440, 9,549
  frames, 6:21.96; BT.709, limited range; AAC 48 kHz) and `_send.mp4` (29,030,014 bytes, 27.7 MiB). The power card
  counts candidate 6's render and Shorts: 372 runs, 64:19, 36.60 kWh ("36.6 kWh of wind energy = 121 cubic feet of
  natural gas not burned for heat"). Checked:
  - The sound: sample for sample candidate 6's up to 281.71 s (where the end cards' wind, a new draw, begins); after
    the song the wind and the bells (r 0.9999; with the wind alone 0.40); the last 0.1 s at -80 dBFS.
  - In the frame: TM81's card, the credit, the credit blowing away as the bells stop, the power card's numbers, the
    disclosure and fairness cards at their new times, the series card and its exit, the black.
  - `renders/tests/rc7_end_cards_480p.mp4`: from 278 s to the end at 480p, for the human.
- **rc6 archived** (`archive/renders/final/twelve-months_1440p_rc6*.mp4`; its Shorts in `archive/renders/shorts/rc6/`).
- **The Shorts again** (`scripts/power_run.sh shorts_rough_rc7 '/usr/bin/time -v .venv/bin/python -I
  scripts/shorts.py' > log/render_logs/shorts_rough_rc7.out`, 44 s, UPS 3.65 Wh): the deadline Short ends on TM81's
  end cards, which now have verse 1 in bells.
- **The description** (`.venv/bin/python -I scripts/description.py`): the disclosure card at 5:27 (it was 5:58); the
  chapters as before (14); 4,937 characters. `docs/sources.md` with the power card's numbers.
- The README's audio row (the carillon); `docs/plan.md`: M6's row.

**Runs:** as above; `scripts/manifest.sh`.

## 80. 2026-12-19 — M6: candidate 7 for the upload; the subtitles; the Shorts with their words at their own size (CPU)

Human interventions 61; decisions 40.

- **The gate:** candidate 7 (`renders/final/twelve-months_1440p_rc7.mp4`, production log 79) is the one to upload;
  the human ticks `docs/sources.md` before the repository goes public.
- **The subtitles** (`scripts/srt.py`, after Chapter One's; `.venv/bin/python -I scripts/srt.py`, 1 s):
  `subtitles/twelve-months.en.srt`, 111 cues from 0:00.757 to 4:41.355, the shortest 0.82 s on screen; and
  `timing/lines.json`, the same 111 cues with the heard words' times, for the Shorts. The lines as the cut sings
  them (decisions 40), timed by WhisperX's words on the lead, song and backing stems (`timing/whisper_*.json`, in that
  order for a word the one before missed) moved onto the cut's clock (`timing/edit_map.json`). Of the 116 lines, 110
  had every word heard and six at least one ("two cache stampedes" in verse 6, sung as "cash-stamped peas"; the
  spoken "(seven forty-seven)" in verse 8; "ten percent a-failing" in verses 10 and 12; the two lines cut
  mid-word). Five short lines joined the cue before them (the
  asides "(seven forty-seven)" in verses 10 and 12, "FIVE HUNDREDS!" in verses 8, 10 and 12 after "(doesn't
  count)", verse 12's lone "Developers!"). No cue runs past one of the edit's cuts into the wind (116.25, 144.75,
  227.0, 268.7 s).
- **The Shorts made again** (`scripts/shorts.py`, rewritten; `scripts/power_run.sh shorts_rc7 '/usr/bin/time -v
  .venv/bin/python -I scripts/shorts.py' > log/render_logs/shorts_rc7.out`; 1:55, 2.7 GB peak RSS, UPS 6.76 Wh):
  1080x1920, 25 fps, H.264 CRF 18, BT.709, AAC 256 kb/s from candidate 7's sound. The picture from the release's
  pass 1 (`renders/rough/release_1440p/picture.mkv`, before its words), the cards drawn again with
  `scripts/carol_cards.py` at the Short's size (the release's own list of cards, from `scripts/rough_cut.py`), the
  sung line from `timing/lines.json`, TM65's caption, ghost text and updates. The cards' sizes, against the video's
  design: month cards 2.2x, fact cards 1.54x to 2.01x, the slates 1.25x to 1.69x (the rough cuts showed them at
  0.84x). Out, `renders/shorts/`: `storm.mp4` (40.12 s, 17.7 MB), `deadline.mp4` (65.96 s, 27.1 MB),
  `available.mp4` (50.28 s, 21.3 MB), `five_hundreds.mp4` (20.80 s, 8.8 MB), `doesnt_count.mp4` (10.80 s, 4.6 MB);
  the layers in `renders/shorts/work/<id>/`. The rough cuts from candidate 7 (production log 79) in
  `archive/renders/shorts/rough_rc7/`. A first run of `doesnt_count` alone (not logged by power_run, 10 s) failed
  on a scale the font helper reset; its second reused a layer image saved under the first's name without the month
  card: the layers are now named by their content, as the release's overlay is, and every Short was made fresh.
- **Checked:**
  - The frames, in sheets: every card legible, landing and blowing away as in the video; TM29's card leaving at
    the storm's start; the storm's black (TM40) empty; TM65's caption with its grey "ing", then the updates stacking;
    the end cards (TM81) over the black picture.
  - The picture against candidate 7's, in the top 300 rows of its box, at 12 frames across the five Shorts, offset
    by -2 to +2 frames: the least difference at 0 every time.
  - Within y = 140 to 1500: the title from 150, the foot line to about 1490.

**Runs:** as above; `scripts/manifest.sh`.

## 81. 2026-12-19 — M6: the upload sheet, METADATA.md; the description's quotes straight (CPU)

Human interventions 62.

- **`scripts/metadata.py`** (new, after Chapter One's; `.venv/bin/python -I scripts/metadata.py rc7`, 1 s) writes
  `METADATA.md`: what is left before the upload (the sources ticked, GitHub's blog and status page checked, the
  repository made public, the main video's link in the Shorts after it is up), then the main video (its file, 6:22.0,
  806.3 MB; the thumbnail `thumbnail_door`; the subtitles; four titles, the human's first; the description; 22 tags,
  320 characters; the settings: Music, not for kids, altered content yes and why, the standard licence, the end screen
  over the series card from 6:16.0, 6.0 s), then the five Shorts in `config/shorts.json`'s order, each with its file,
  title and description. A Short's description: the foot line's first half, a line it sings
  (`timing/lines.json`; checked to be sung inside its stretch), the description's first sentence, its own note
  (`config/shorts.json`), the shared paragraph with `[link]` for the main video (the `VIDEO` constant fills it once
  the video is up) and the repository. Checked by the script: the description under 5,000 bytes with no angle
  brackets, the tags under 500 characters, the titles under 100, each Short's file as long as its stretch (within
  0.1 s), the end screen 5 to 20 s, the thumbnail under 2 MB.
- **The description's quotes straight** (`scripts/description.py`; `.venv/bin/python -I scripts/description.py`):
  it was 4,937 characters but 5,026 bytes in UTF-8, and the YouTube Data API's limit for a description is 5,000
  bytes (Studio's help page says 5,000 characters): its 26 curly quotes and apostrophes, 3 bytes each, are now
  straight, as in the series' other descriptions; now 4,937 characters, 4,974 bytes. The bullets stay. No word
  changed; `docs/sources.md`, written by the same script, came out the same. The script now checks the bytes.
- `README.md` lists `METADATA.md`.

**Runs:** as above.

## 82. 2026-12-19 — M6: the sources read by the human; the upload sheet says so (CPU)

Human interventions 63.

- The human read the sources (`docs/sources.md`): "the facts check out". No card, line or description changes.
- `scripts/metadata.py`: the sources' item in "Before uploading" now records the read and its date
  (`.venv/bin/python -I scripts/metadata.py rc7`, 1 s; `METADATA.md` written again). `docs/sources.md` is left as
  generated, its boxes empty for any reader to tick.
- Left before the upload: GitHub's blog and status page checked for anything newer than Dec 18, the repository made
  public (the human), then the upload, the Shorts after the main video with its link.

**Runs:** as above.

## 83. 2026-12-19 — The release: the main video public; its link in the README and the Shorts' descriptions (CPU)

Human interventions 64.

- Checked: the repository is public (`gh repo view Derivative-Work/twelve-months --json visibility`: PUBLIC), and
  YouTube's oEmbed for https://www.youtube.com/watch?v=27sTzfIRxZI gives the title "The Twelve Months of (GitHub)
  Outage: GitHub's 2026 as a Christmas Carol" (METADATA.md's title 2) on the channel Derivative Work.
- `scripts/metadata.py`: `VIDEO` set to the link, which replaces `[link]` in the five Shorts' descriptions;
  `UPLOADED` marks title 2 as uploaded; "Before uploading" records the human's checks (GitHub's blog and status page,
  nothing new on Dec 19; the repository public). `METADATA.md` written again (`.venv/bin/python -I
  scripts/metadata.py rc7`, 1 s).
- `config/shorts.json`: the "deadline" Short's description reads "No newer word on the target as of Dec 19" (was Dec
  18), the day the human checked. Its video is unchanged: the Shorts draw no description.
- `README.md`: "Watch it on YouTube" under the opening paragraph, as Chapter One's. `docs/plan.md`: M6 done, released.
- Left: the five Shorts, for the human to upload from `METADATA.md`, each with the main video as its related video.

**Runs:** as above.

## 84. 2026-12-19 — The release v1.0, staged and drafted (CPU, network)

Human interventions 65; decisions 41.

- **The About box:** `gh repo edit Derivative-Work/twelve-months --description … --homepage
  https://www.youtube.com/watch?v=27sTzfIRxZI` was refused (HTTP 403, "Resource not accessible by personal access
  token"); the text is for the human to paste.
- **`scripts/release.sh`** (new, after Chapter One's) and **`docs/release_notes.md`** (new). Staged:
  `nice -n 19 ionice -c3 scripts/release.sh > log/render_logs/release_stage.out` (about 2 minutes, at low priority
  beside Sugar Push's CPU jobs; no GPU), into `release/` (git-ignored, added to `.gitignore`): the video and the
  Shorts hard-linked, the captions and thumbnail copied, `inputs-suno.tar` (13 files, 708 MB), `inputs-mix.tar` (17
  files, 1.02 GB), `takes-1.tar` (1,379 files, 1.90 GB), `takes-2.tar` (1,253 files, 1.90 GB), `takes-3.tar` (475
  files, 793 MB), `SHA256SUMS`. Checked by the script: each asset under 2 GiB; no tar holds `assets/human`, the
  hand's still or an upscale; every file in the tars is listed in `MANIFEST.sha256`, and the manifest's hashes still
  match them, the videos and the thumbnail. Disk 58 GB free before, 52 GB after.
- **The draft:** `scripts/release.sh --create` makes the release v1.0 as a draft on main with the notes and uploads
  the 15 files (about 7.1 GB), skipping any already up at the same size, so a stopped upload resumes with the same
  command. Its outcome is in `log/render_logs/release_upload.out`.
  Done: the draft "The Twelve Months of (GitHub) Outage v1.0" on main, all 15 assets uploaded at their local sizes;
  the tars staged again came out the same (`SHA256SUMS` identical to the first staging's). The tag v1.0 is made
  when the human publishes it.
- `README.md` lists the release script.

**Runs:** as above.
