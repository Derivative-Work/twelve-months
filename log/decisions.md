# Decisions

Append-only. Deviations from the brief and choices it leaves open, each with why and who decided.

## 1. 2026-12-13 — Folder layout, pins and scripts (agent)

- The series' layout (`audio/ timing/ docs/ lyrics/ config/ scripts/ log/ archive/ review/`, and `assets/ remotion/
  renders/ edit/` when they are needed). The brief's video plan asks for every take in `shots/prompts.md`; they go in
  `log/prompts/` (one file per kind of take, prompts verbatim beside them), where the rest of the series keeps them.
- Chapter One's environment pins (`package.json` and lock, renamed; `pyproject.toml`, renamed, with `uv.lock` resolved
  afresh: the same torch 2.8 cu128 and WhisperX 3.8.6 pins) and its capture, mirror, manifest, idle-wait, audio-check,
  transcription, ComfyUI client and batch scripts, adapted. Same author and MIT, so they are copied, not linked; the
  siblings stay untouched.
- The project's main seed is 1225 (`config/seeds.json`).

## 2. 2026-12-13 — Licences: the series default (agent; for the human to confirm)

- MIT for code (`LICENSE`) and CC BY-NC-SA 4.0 for the video and assets (`LICENSE-media.md`), as in the rest of the
  series. The Suno record carries no ownership field, and the brief leaves open whether the human's plan covers
  remixes of the holiday seeds.

## 3. 2026-12-13 — LongCat-Video-Avatar 1.6 in the existing ComfyUI, through a community node pack (agent)

- **No core support yet.** ComfyUI's own LongCat Avatar support is an open pull request (Comfy-Org/ComfyUI 17831,
  "feat: Support LongCatAvatar (CORE-720)", open and unmerged on 2026-12-13, last updated 2026-11-28). The latest
  release is v0.48.0; ours is v0.42.1.
- **The node pack:** PedroMarinhoDev/ComfyUI-LongCat-Avatar ("LongCat Avatar Native", GPL-3.0 code), cloned into
  `~/ComfyUI/custom_nodes/` at `31fbd2209aea` (2026-11-19, its latest). It runs the model as a native `MODEL` on
  ComfyUI's own samplers, LoRA patches and memory manager, and needs no packages beyond ComfyUI's. It was reviewed
  before install: no network, subprocess or pickle use.
- **ComfyUI stays at v0.42.1.** The pack declares `requires-comfyui >= 0.44.0` (tested on 0.44.0), but every ComfyUI
  symbol it imports is in our v0.42.1 (checked one by one: `comfy.storage`, `model_prefetch`, `CoreModelPatcher`,
  `convert_old_quants`, `detect_layer_quantization`, `ComfyAttention`, `MultiTalkAudioProjModel`, `Guider_DualCFG`,
  and comfy-kitchen 0.2.39's `adaln` and `rms_rope`). Upgrading the shared install would change it under the other
  projects, whose clips and stills were made on v0.42.1. If the pack fails on v0.42.1 at run time, the fallback is a
  second ComfyUI checkout at a newer release that shares the model folders, not an upgrade in place.
- **Files** (into `~/ComfyUI/models/_hf/<repo>/`, linked from the model folders, as the LTX-2.3 and FLUX.2 files are),
  each pinned to its repository's revision of the day:
  - from PedroMarinhoDev/LongCat-Video-Avatar-1.6-ComfyUI (`229fc63c`, MIT): the int8 ConvRot transformer (14.88 GiB),
    the DMD and OPSD LoRAs (1.55 GiB each) and the Whisper large-v3 encoder (1.19 GiB). The pack's own files: Comfy-Org's
    int8 transformer has a different hash and is made for the core pull request's loader.
  - from Comfy-Org/LongCat-Video-Avatar (`440839e1`, MIT): `umt5_xxl_fp16` (10.59 GiB) and `wan_2.1_vae` (0.24 GiB),
    which the pack says are Wan 2.1's own files. The fp16 text encoder rather than Comfy-Org's int8 ConvRot one: it is
    Wan 2.1's standard file and the one the pack names, and it runs once per prompt, so its size costs little.
- **The 8-step distilled path** (the brief's choice): the pack's "LongCat Avatar Video (distilled, 8 steps)" node, the
  release's DMD-then-OPSD mix at cfg 1.

## 4. 2026-12-13 — The lip-sync test before M1, on the draft take (human, with the agent's choices)

- The human asked for the test right after setup (human interventions 4), so the brief's M2 runs before M1. The take
  is the draft straight from Suno; the test uses its own lead stem, which the human's edits are expected not to change
  within a verse.

## 5. 2026-12-13 — The test line is verse 10's opening; the test still is a male recast (agent)

- **Verse 10, not verse 5.** The brief chose verse 5's opening for its three lip closures; every verse opening has the
  same three ("month", "my", "me"). In the take, verse 5's opening has the backing choir over the lead, so the lead
  stem there carries the choir's bleed, and a one-singer close-up would be driven by more than one voice. Verse 10's
  opening is sung by the lead alone, from a near-silent lead-in (production log 5). The C2 shots stay where the brief
  puts them (TM15, TM46, TM66); only the test moves.
- **The recast's still.** The human is weighing a Claudia video with a male recast (human interventions 5), so the
  test's start image is a recast (v2, seed 1227): if the look is chosen, the test is on the face that will sing; if
  not, the lip sync is judged the same way on any close face. Both stills are local and free; the generic caroler's
  takes are kept.

## 6. 2026-12-13 — M2: LongCat-Video-Avatar 1.6, ungated (human)

- **The tool:** LongCat-Video-Avatar 1.6 through the node pack (decisions 3), the distilled 8-step path, for the C2
  close-ups (TM15, TM46, TM66), on the 5090. The other candidates (LTX-2.3, InfiniteTalk, the cloud fallback) were not
  run. The disclosure card names LongCat-Video-Avatar 1.6 (Meituan) as the lip-sync model.
- **Ungated:** the human judged the ungated takes good on playback, where the agent's frame sheets had failed them for
  the mouth moving in the rests (production log 7). The close-ups are driven by the lead stem as it is; the gate stays
  in `lipsync_test.py` as an option (`"gate": true`), not the default.

## 7. 2026-12-13 — The four carolers are the makers' agents (human, with the agent's design)

- **The human's call** (human interventions 7 and 8): the lead stays a Claude stand-in, a male recast of Claudia, and
  the other three stand in for Copilot, ChatGPT and Gemini. The carolers are the agents, left on when the developers
  went home. This answers open question 2: the Claude colour is no longer one-sided, because every maker at the door
  wears its own.
- **Deviations from the brief:**
  - Narrator: four agents, not "four carolers (developers)". The lyric is unchanged.
  - Guardrails: the makers' colours are allowed on the four carolers' accents only (clay orange, black and white, teal
    green, a blue-to-violet ombre), with one accessory each in a generic shape. Logos and marks stay banned everywhere, no
    maker's name or lettering is generated in the picture, and the sets get none of the makers' colours.
  - Disclosure: the card names the four stand-ins as fan personifications not affiliated with or endorsed by Anthropic,
    GitHub, Microsoft, OpenAI or Google, and credits Claudia ("Claudia is an open character by anabology
    (claudia.gallery)"). The M6 auditors are told; Microsoft Copilot among them sees its own stand-in.
- **The agent's design choices** (`docs/cast.md`, for the human at M3): who sings which part (the lead tenor for
  Claude; the bass for Copilot, the eldest, whose house it is; the prim tenor, with the creator's asides and the
  stopwatch, for ChatGPT, which powered Copilot's 2021 preview; the harmony for Gemini); the colours (black and white for
  Copilot, GitHub's own palette, because a purple would clash with Gemini's ombre); the accessories (Claudia's star clip,
  aviator goggles, a speech-bubble pin, twin bead earrings); four visibly different adults, of different ages, builds
  and backgrounds, none cast to echo a maker's executive.
