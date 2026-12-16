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
