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

## 2. 2026-12-13 — Licences: the series default (agent; confirmed by the human, human interventions 28)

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

## 8. 2026-12-13 — Each caroler is held by a character sheet (human, with the agent's method)

- **The human's call** (human interventions 11): a character sheet per caroler, like the Claudia kit's.
- **The agent's method** (`config/sheets.json`, `scripts/sheets.py`), after the kit's face sheet and reference sheet
  (claudia.gallery/kit; its wiki page on consistency):
  - A studio hero per caroler, made from the cast pick: head and shoulders, face-on, upright, neutral, lips closed, in
    costume, on a plain light grey backdrop. The kit's sheets show her in a white tank because her clothes change with
    every film; the carolers wear one costume all night, so it is on their sheets.
  - The rest made from the picked hero: five angles (both three-quarters, both profiles, the back), four expressions
    (a closed-mouth smile, an open "ah", eyes closed on an "oo", and a beat of each character's own), and three
    full-length views (front, three-quarters, back), each by FLUX.2 with the hero as its one reference.
  - Laid out in code like the kit's: the hero large on the left, a row of angles and a row of expressions on the right,
    the full-length row below on the reference sheet. No words on the sheets.
- **How they are used:** every still of a caroler (first frames, plates) is made by FLUX.2 with that caroler's hero as a
  reference beside the identity text, never the night picks; the sheets are the M3 record each plate is checked
  against. LongCat takes one start image, so a face holds in a take when its start still came from the sheet.
- **Identity text, draft 2** (`docs/cast.md`): sides in each caroler's own terms (the lead's streak on his right, the
  clip above his left ear; the twin's braid over her right shoulder; the pin on the left lapel), with the face-on sides
  added only to views from the front, so profiles and backs read right. ChatGPT's glasses become "thin silver
  wire-rimmed", which FLUX.2 drew every time for "rimless" (production log 9); the twin's earrings are one bead each,
  where the takes drew one, two or a cluster.

## 9. 2026-12-13 — Group composites are matted with SAM 3.1 (agent)

- **Why:** the ellipse let the base take's head show through its soft edge (human interventions 12).
- **What:** SAM 3.1 (Meta, SAM License), the checkpoint ComfyUI's own video-segmentation blueprint names
  (`Comfy-Org/sam3.1` at `7bb8374`, `sam3.1_multiplex_fp16.safetensors`, 1.75 GB, SHA-256 checked; its licence and
  README beside it in `~/ComfyUI/models/_hf/Comfy-Org/sam3.1/`), run through ComfyUI's native SAM 3 nodes. The licence
  allows use and modification; nothing of the model is redistributed, and the film carries only its masks' effect.
  The disclosure card's tool list gains it.
- **How** (`scripts/lipsync_faces.py`): each person tracked through both takes; a face take laid inside the union of
  its person's two mattes, widened a few pixels into the background but never into the other carolers, and feathered
  outside that; the crop holds the whole figure down to the frame's edge, so no seam crosses the body.

## 10. 2026-12-13 — Group stills get a face pass from the sheets (agent)

- **Why:** at 1280x720 a face in a group of four is about 170 px. FLUX.2 cannot hold four faces from four references
  at that size: the group still from the four heroes drifted where the night portraits held (production log 12).
- **What** (`scripts/face_pass.py`, `config/face_pass.json`):
  - Each person's head and shoulders are cut from the group still and made again at about 1 MP: img2img from the crop,
    which keeps its layout, pose and light, with the caroler's sheet hero as the reference for the face.
  - The result goes back inside that person's SAM 3.1 matte (decisions 9), aligned by phase correlation, widened a
    few pixels into the background but never into another person, and feathered.
  - `scripts/stills.py` gains img2img for this (an item's `"init"` and `"denoise"`); every other item is unchanged.
- **Applies to:** every group plate with more than one face, before lip sync. A plate keeps its pre-pass take, and
  both are logged.

## 11. 2026-12-13 — The singing carolers from the front, in nine verses (human, with the agent's placement)

- **The human's call** (human interventions 13): the visibly singing carolers get more of the cut than the brief gave
  them, and the FIVE HUNDREDS stays Suno's shout.
- **Deviations from the brief:**
  - The brief kept the front angles wide with scarves up, and lip sync to the three C2 close-ups (TM15, TM46, TM66),
    about 16 s. Now the four are seen from the door, lip-synced, in nine of twelve verse openings (2, 4, 5, 6, 8, 9, 10,
    11, 12) and on the six FIVE HUNDREDS; verses 1, 3 and 7 stay over the shoulders (C1): the arrival, one verse with
    the house in view, and July's hard cut. About 60 to 70 s of lip sync.
  - A recurring shot joins the brief's: **C3**, the carolers from the door, one plate per verse, snow building on them
    and the new house across the street in its state for the month (N). Its shots keep their IDs: TM08, TM13, TM15–16,
    TM20 and TM22, TM30, TM35, TM46, TM49, TM54, TM58, TM62 and TM64 (verse 11's freeze is the lead mid-"a-fail-"
    instead of G10), TM66, TM68. The FIVE HUNDREDS shots are about 1 s, not the brief's 4 s push-ins.
  - The gift lines, the door's "Developers!", the lanterns' "Agents!" and "(agents)", and the interlude's reader stay
    as the brief has them.
- **The agent's placement:**
  - A caroler only visibly sings what their stem sings: the lead the lead stem, the others the backing stem (until
    the experiments of human interventions 14 say otherwise); whoever has nothing keeps their lips shut.
  - Every plate is a different angle and depth (high, close, from either end of the porch, wide through the door
    frame, huddled, low and wide), never a line of singers on a backdrop.
  - Verse 2 uses the group plate already made (`cast_front_v3_s1226_fp`, the timber frame across the street).
  - The clips cover only what the human's audio edits should leave alone: the verse openings and the shouts
    (`config/verse_clips.json`). The verse 9 "Shh!" and the coda wait for the edit.

## 12. 2026-12-13 — A fifth caroler, the maintainer: open-source agents, the vocal percussion (human, with the agent's design)

- **The human's call** (human interventions 14 to 16): a fifth member sings the vocal percussion. She stands in for
  the open-source agents, and her accessory is an open padlock: of twelve takes the human picked the lapel pin
  (`cast_oss_pin_v3_s1227`), the only one where the lock reads open.
- **Deviations from the brief:**
  - Five carolers, not four. The style prompt already asked for "five-part close harmony… crisp beatbox percussion",
    so the picture now has a face for each part Suno's separator found: the lead, the backing harmony (the prim one and
    the twin), the bass (the pilot, if the experiments hold) and the percussion.
  - The guardrail "no beatboxer at a mic" holds: no microphone, and she stands with the others at the door, not in a
    line.
  - The disclosure card's list of stand-ins gains "open-source agents", which names no maker.
- **The agent's design** (`docs/cast.md` draft 3, for the human at M3): a South Asian woman in her early sixties, so
  that the five are visibly different in age, build and background, and two of them women; no maker's colour (open
  source has no single maker), but a scarf knitted from mismatched wool and a jacket darned in different wools; her
  beat is keeping time.
- **Effect:** the verse plates are made again with five people (version 2; production log 15 kept version 1's seven
  takes), and every group clip gains her face, driven by the percussion in whatever form the experiments find LongCat
  can follow.

## 13. 2026-12-15 — The sets: one street, made to match the verse plates (agent, for the human at M3)

- The brief's M3 stills (the cul-de-sac, old house, new house, neighbour's house, shed and hall; the six tree states;
  the shirt on its hook; the nursery tag) are designed in `docs/sets.md` to match what the verse plates already show
  from the old house's door: grey-blue clapboard, white trim, a porch of white columns, the new house across the street.
- Every state of a set (the new house's five, the tree's six) is an edit of one pick, so the house and the tree stay
  the same from verse to verse; the old house's windows go dark in code and edits at M4.
- Every sign, plaque and tag is prompted blank (CLAUDE.md: words on screen come from code). The hall has no steeple or
  cross (secular imagery); the parcels carry no labels.
- A new still style, `set`: the film style's night, film stock and grain, with nobody in the picture.

## 14. 2026-12-15 — The pilot hums, the maintainer mouths the beat (human, from the agent's four pairings)

- Round 3 (human interventions 17 and 28): option 3, `x3_v02_bc`. The pilot's part is the bass, hummed with his lips
  closed (`copilot_hum`: the bass stem, "hums the low bass part of a Christmas carol with his lips closed") with a breath
  puff on each bass note; the maintainer's is the vocal percussion as sung consonants (`oss_psyll`:
  `audio/stems/derived/perc_syll.wav`), the only drive that has moved her mouth in time with the drums. The breath
  puffs stay a prototype (`scripts/breath_puffs.py`) until the code layer at M5.

## 15. 2026-12-15 — On the FIVE HUNDREDS shouts the whole choir sings (agent, an open choice for the human)

- Option 3 (decisions 14) is every verse opening's. The four shout clips (`v08_shout`, `v09_shout`, `v10_shout`,
  `v12_shout`) hold the line before the shout, the shout and the first "Developers!", and the brief has the choir belt
  "FIVE HUNDREDS!": a pilot humming with his lips closed through it, or the maintainer mouthing drum hits, would look as
  if they sat it out.
- So in those four only the lead has a take of his own (the lead stem); the pilot and the maintainer stay the base
  take's, driven by the backing stem like the twin and ChatGPT, and there are no breath puffs. For the human to confirm
  when the clips are reviewed; the other way is option 3's faces on the shouts too.


## 16. 2026-12-15 — G1f: the tree has fallen onto the roof, seen wide (human, with the agent's pick)

- The brief's G1f is "full again, bowing onto the roof (Dec)", and TM73 "G1f wide, the tree bowing onto the roof". The
  human read version 3, whose trunk rose behind the porch roof's edge, as "growing through the roof, not falling onto
  it like the brief asks" (human interventions 32). So the tree now falls: the whole tree leans over onto the house,
  its roots torn half out of the snow, its crown lying across the porch roof.
- One picture for both of G1f's shots: `tree_g1f_wide_s1225`, from further back than G1a-G1e, which keep G1a's framing.
  TM71's tilt down the trunk to the nursery tag follows the fallen trunk to its root ball (production log 40).

## 17. 2026-12-15 — Snaps found by an audio tagger (agent)

- "Check for snaps in the drums/percussion stems" (human interventions 32): the onsets alone cannot tell a finger snap
  from a beatbox rim click, so `scripts/snaps.py` asks the Audio Spectrogram Transformer fine-tuned on AudioSet
  (`MIT/ast-finetuned-audioset-10-10-0.4593` at `f826b80`, BSD-3-Clause, through Hugging Face transformers, already in
  the venv), whose labels include "Finger snapping", and keeps the click-like onsets inside the stretches it names.
- Where they fall: verse 8's opening on every beat, verse 9 in eighths, short runs in verses 11 and 12 (production log
  40). A caroler snaps in the verse clips they cover (verse 8's and 9's openings), and the wide shots that cover the
  others are to show one too.

## 18. 2026-12-15 — Verse 6's lead line shared out (human, with the agent's parts)

- "TM20: the lead audio should be split between different singers rather than giving it all to the Claude standin,
  like an actual group would do in an arrangement" (human interventions 32). Verse 6's opening is the lead stem alone
  (the backing stem there is only its leakage), so the lead stem drives each singer only in their own stretch, by the
  lead's WhisperX words: Claude "In the sixth month of outage," (82.3-85.03 s); the twin "my true love gave to me:"
  (85.03-87.05); ChatGPT "six degraded" (87.05-88.9); all three "FIVE HUNDREDS!" (89.2-90.75); and Claude the
  "Developers!" after it, as on the shout clips. The pilot keeps the bass and the maintainer the beat (decisions 14).
  The voice is still Suno's one lead: the parts are seen, not heard.
- For the human to confirm with the clip; the other verses whose opening is the lead stem alone (10, 11) could share
  theirs the same way.
- The lead's part take is the third (production log 41): no lantern in the prompt (he holds none on verse 6), his
  hands at his sides, his head steady, laid with "follow" onto the base's lead, who leans towards the others and back.

## 19. 2026-12-16 — ChatGPT snaps: his arm drawn into the plate, his hand moved by the human's own snaps (human, with the agent's takes)

- "At least one person should be visibly snapping" (human interventions 32), in the verse clips the snaps cover
  (decisions 17): ChatGPT, the prim one, at the back with room for a raised hand, on verse 8's and 9's openings (TM30,
  TM46). The other 47 of the 71 hits fall on shots with no carolers. He snaps and does not sing those lines; the
  others sing them.
- The motion is the human's: LongCat-Video-Avatar moved no hand, and LTX-2.3 alone never read as a snap ("uh none of
  these are reading as snaps", human interventions 33). The human filmed their own snaps; their hand's edges, retimed
  onto the hits, guide his hand through LTX-2.3's IC-LoRA. The footage stays private (`assets/human/`, git-ignored)
  and only the hand's edges and matte reach a take.
- His raised arm is drawn into the final plate by FLUX.2 (`config/prop_pass/verse_0{8,9}_snap.json`; plates
  `verse_08_snap`, `verse_09_snap`), and his LTX take starts from that plate. A sleeve painted into a start frame and
  composited over the plate was the first way (snap_j to snap_r), and the human dropped it: "they've all looked
  unnatural to some extent" (human interventions 33, 34).
- Left as they are, for the human: on verse 9 the hand turns from the plate's palm-out pinch to the human's
  back-of-hand curl over the first snap and back at the end; on verse 8 his take is LTX's seed 1226 (eight of the nine
  snaps within a frame of their hits, the last 3.7 frames early).


## 20. 2026-12-17 — M4's other shots: stills, then LTX-2.3 clips; the carolers from behind (agent, for the human at M4)

- "Generate the rest of what else can be generated at this point" (human interventions 36): every generated shot of
  the cut list that the verse clips do not cover (`docs/shots.md`). Each is an LTX-2.3 clip from a FLUX.2 still, as
  the brief's plan has it; a shot that changes state (a door opening, windows going dark, snow piling up, a banner
  unrolling) is guided from its still to an edit of that still, so the change lands where the stills say.
- **The carolers from behind.** Outside the verse clips they are seen from behind (C1, the arrival, G4, G8, D5, the
  coda), as the brief's C1 is, so no face is generated and none needs the face pass; their full-length backs from the
  sheets go in as one reference image (`scripts/cast_refs.py`), not five. The shush (TM52) is seen from the door, from
  verse 9's plate, as the shout before it.
- **Four at the dark window (G4).** The fact card says "the four fools are the four carolers"; with five, the four
  makers' agents peer in and the maintainer is not in the shot.
- **The interlude's reader is the prim one,** whose voice in the cast is the creator's asides (`docs/cast.md`), his face
  in shadow as the brief asks; the shirt hangs in the dark doorway behind him.
- **The coda's four lanterns** are four still lit in the fallen tree (the brief: "then only the four lanterns in the
  dark"), the carolers holding none; one goes out a phrase in code at M5.
- **In code at M5, not in a model:** every word (the signs, the plaque, the tag, the stopwatch's 7:47, the calendar's
  date and circle, the banner, the guestbook's signatures, one line in ten), the old house's window states (from the
  lit and the dark picks), the lanterns' flashes, and the opening pan, a moving 16:9 window over a still-camera clip of
  the street, so it can be timed to the human's edit.
- **A still camera, held.** Asked for a locked-off shot, LTX-2.3 pushed in, slid or pulled the focus on most takes of
  the set clips (the old house: a 10% push-in and 62 px of slide; seed 1225 softened to a sixth of the still's
  detail). A clip may guide its last frame back to its first (`"loop"` in `config/shot_clips.json`): on the test, two
  seeds of three held within a pixel at the still's sharpness, the snow still falling; the third pulled the focus.
  The shots that change state, move a person through the frame or move the camera keep their own guides or none.
- **G10 unrolls from the old house's pick,** not from a rolled-up banner: the banner is an edit of that pick, and the
  rolled-up takes hung the roll lower than the banner's top edge.

## 21. 2026-12-17 — Rough cut 1 on the take as it is (agent, for the human)

- "Make me a rough cut with what you have, marking what needs to change" (human interventions 37). The cut lays every
  shot on the Suno take unedited: nothing is retimed, so the 13 verse clips stay lip-synced, and the cut list's times
  come from WhisperX's words on the take. Where the brief needs room the take does not give (the intro's hum, the
  one-beat rests, the whisper, the storm's build and hard cut, the three seconds of silence, the "Shh!", the held
  chord, the slowdown, the coda's phrases), the shots are squeezed and an AUDIO mark says what the edit needs.
- **What the take forced:** the lantern switches on (TM05) before the carolers reach the door, since "on" comes at
  5.1 s; the door handle's rests and TM71's tilt have no room, so they go in an appendix after the end; the storm's
  23 s are cut on its shouts, the doors on each "Developers!", the tree on each "Agents!"; D6's 2 s clip is filled
  with D5's gust; verse 6's "six degraded" stays on ChatGPT, whose line it is (decisions 18), and the cut goes to G6
  for "(doesn't count)".
- **Placeholders in code:** the verse cards, the title, the black cards, the end cards, verse 11's ghost text and
  stacked updates are drawn plainly, as text, to time the cut; their design is M5's. The closing footage, the credit
  line and the disclosure card are slates.

## 22. 2026-12-17 — The B-roll's variations (agent, at the human's request, for the human)

- "Go ahead and make them all" (human interventions 38). The brief makes the recurring shots "once and reused every
  time their line comes back", and "each countdown re-cuts the same shots in order"; this keeps the order and each
  gift's composition and action, so a gift still reads in the late countdowns' two seconds, and changes what is in
  the shot as the year goes on. At most one other angle a gift.
- **The gifts:** G2's flood starts on a fuller pane each return (a quarter, half, most), May's from inside the room,
  October's cards spilling onto the porch roof, December's drifting in slow motion. G3: a different caroler catches
  the post-mortems each time (sleeves and hands only), the dropped ones piling on the step; in December nobody catches
  them. G4 from inside the dark room in May and October (shapes behind frosted glass, no faces), the snow on the four
  as their verse's. G6's gauge close in July, October and December, frosting, snowed on, wiped clean, the needle where
  it was. G7's and G8's time-lapses go on from where they ended (each return's first frame is the last one's end
  still), one sill close in September; the stopwatch held up to the doors, then frosted (still 7:47). G9 low from the
  gate in October, snowed on in December. G10's banner already up and sagging with snow in December. G11: the mover
  back for another, still eleven.
- **The tree:** the brief has the carolers hang their lanterns in the tree each verse, and no shot showed it: an insert
  of a hand hanging one more lantern, a different caroler each verse, February to June, and in September and October
  among the dark ones; then the tree, its returns pushed in slowly.
- **The porch keeps the year:** the dropped post-mortems at the foot of the doors from June (G3's pile, below the letter
  slot), half the light in September (half the windows lit, brief W), the banner's edge, the eleven boxes and deep snow
  in December. D6 bangs twice (rough cut 1 filled it with D5's gust). D10 from inside the hall, past the shirt on its
  hook, the carolers small in the doorway. The rests' door handle frosts, ices and snows over. D8's storm keeps its
  repetition: it is the point.
- **Not as suggested:** the orange cord across the porch from June. E has the cord go in at a side window
  (`set_neighbor`), so the porch would not show it; the post-mortems carry the porch's year instead.
- **In code (rough here, M5's to finish):** the old house's windows going out at each of the storm's cuts to W, G10's
  one window in ten flickering (a different window each time), the guestbook's signed line in ten, slow push-ins on
  the tree's returns, and a snow layer in front of the outdoor B-roll, from May, heavier to December
  (`scripts/cut_fx.py`).
- **W from the new house's lot** in October and December (G10's lines), the old house across the street.
- The agent picks the takes for the human at M4, as before; the old picks stay, used where the cut still has them.
- **As made** (production logs 46-50): G9 low from the gate dropped (no take kept the house or the book; production log 46) and
  October's G9 is the guestbook under a dusting, its signatures in code; December's under thick snow, a patch of the
  model's handwriting cloned over. G7's build-up stops at July's end: FLUX.2's masked inpaints for a deeper drift came
  back unchanged and LTX without a last frame never deepened it, so October's and December's G7 are the same picture,
  December's pushed in (marked for the human). G8's waist-deep snow came from LTX as mounds rising in front of the
  five. The twin's lantern goes on top of a higher branch: in every try at hooking it under the branch the hand took
  it away. G4 from inside held still in every take: the push-in is code. December's porch: the banner, the boxes and
  the envelopes laid back into the open-door still from the shut one (`scripts/paste_key.py`), every edit having
  dropped them. D10's carolers from inside are four dark strangers, not the cast (marked). G10's flicker from across
  the street is one window in twelve in October, and in December one of the three the banner leaves.

## 23. 2026-12-18 — Rough cut 3 on the human's audio cut: where the intro's shots go, and the notes (agent, for the human)

Human interventions 39 (the audio cut and the notes on rough cut 2); production logs 51-53.

- **The audio from the first frame.** The cut's post-filtered master plays from frame 0, with no black, slate or legend
  before it; the title sits over the street pan (TM02), and rough cut 2's legend moves to the end, after the end
  cards. The human: "The audio needs to start immediately with the video -- anything else is also a viewer retention
  risk."
- **The intro stays 10.2 s.** TM01's black and slate are gone. TM02 (the street, the title) and TM05 (the arrival)
  fill it. TM03 (the shed) and TM04 (the hall) were to come between them: each is now a 1.6 s cutaway at the end of
  an over-the-shoulder C1, the shed in verse 1 (TM06) and the hall in verse 3 (TM11), each marked.
- **The hard cuts and the storm** come from the cut: TM28/TM29, TM39-TM41, TM64/TM65, TM73/TM74 and TM80 sit on its
  throws and silences. The storm's last shot is G1d's branch cracking (`g1d_crack`) on the storm's hard cut; TM40's
  black holds the silence until the click; TM65 freezes verse 11's last frame for the throw on "a-fail-".
- **TM71's tilt goes under TM75.** "(planted twenty twenty-one)" now has its own 1.9 s, the lead alone after the
  hard cut; the tilt to the nursery tag plays under it instead of TM75's black.
- **TM83 retired** (no overdubs), and TM79 keeps Suno's voice; the AUDIO marks of rough cuts 1 and 2 are closed.
- **The pilot sings the line in verse 6** (TM20): "my true love gave to me:" and "FIVE HUNDREDS!", as the human
  suggested; the twin sings with the choir in the base take.
- **Moving cameras** where the notes found the shots static, each with its own camera sentence; the default stays
  "locked off" for the rest. Unasked: G1e (TM43, TM53, TM61) and G1f (TM73), held as long as G1a and as still, get the
  same fix, marked.
- **TM05's tree lantern:** the arrival still hung it lit and floating under a branch; it is cleared in code, and G1a
  lights the tree's first lantern before the arrival, as in rough cut 2.

## 24. 2026-12-18 — The words on the surfaces: drawn in code on tracked corners, in the cut's Python (agent, for the human)

Human interventions 40 and 41; production log 54.

- **Where each kind of word is made.** The brief has the code layers in Remotion ("one look layer over everything").
  The words that belong to a surface in the shot (the SOLD signs, the plaque, the stopwatch's 7:47, the banner, and
  next the calendar's date and the nursery tag) are drawn in the rough cut's own Python (`scripts/cut_fx.py`
  `Lettering`), pinned frame by frame to corners tracked through the clip (`scripts/track_surfaces.py`), because the
  picture is assembled there and each surface's frames are known there. The words over the picture (the month cards,
  captions, ghost text, the stacked updates, the end cards, the credits) stay for Remotion with the look layer, at
  M5's design pass (as `../chapter-one` sets it up). Effective Immediately pinned its screens in Remotion; the
  tracking method is the same (human interventions 41).
- **The tracker** is the series': ECC homography to one reference frame over the object round the surface, as Ever
  Present's `screen_comp.py` does; not Effective Immediately's edge-detection start and check, since these surfaces
  are small and soft-edged and their corners are set by hand on a grid at the reference frame.
- **The look.** The ink is multiplied in, so it takes the surface's light, folds and shade, and goes only where the
  surface is bright, so what passes in front stays in front. The signs and the banner in charcoal, the plaque in an
  engraving brown; no red (npm's colour) and no green (GitHub's), so the SOLD signs are not estate agents' red. The
  stopwatch's digits are drawn as seven segments, not set in a font. The type is DejaVu Sans and Serif Bold (free
  licence, on the machine) for now: the typefaces are M5's design pass.
- **The banner's words fade in as it settles** (TM56, from frame 24): while it unrolls the cloth hangs lower than its
  settled corners and the words would ride off it; they are not shown unrolling.

## 25. 2026-12-18 — The fact cards: one per incident where it is first sung, worded to the sources (agent, for the human)

Human interventions 42; production log 55; `config/fact_cards.json`; `log/fact_checks/2026-12-18_cards.md`.

- **Which cards.** One per incident, from the brief's Fact cards table: the eleven months' gifts (F02 to F12), the
  agents' growth under "left the agents on" (F01, the brief's card for the intro and verse 1), and the retry storm as a
  second card for Aug 17 (F08b), where the storm is (the brief's row; the human may drop it). Not on screen yet, as
  not incidents: Ballmer's chant, the interlude's lessons, the limited-functionality line in verse 9, the coda's, and
  the set's cards (SOLD 2018, SOLD 2020, the plaque, the tag, the roots).
- **Where.** Each card comes in on its gift's own shot, which sits on the sung word, and stays its reading time (1 s,
  then 180 words a minute, Effective Immediately's pace for its credit cards), giving way before the next month card,
  slate, freeze or card. Verses 1, 2, 7 and 11 leave less: five cards read at 171-188 words a minute without the first
  second. F07 comes in 2.3 s before its gift, as July's card goes. Verse 11's card (TM62) is the brief's Nov 25 card,
  and both Nov 25 incidents come up on it (F11a): TM65's freeze, where they are sung about, lasts 1.92 s in the human's
  cut. November's count (five, from the report of Dec 9) joins it, like every other month's.
- **The words follow the sources where the brief does not** (each in the fact-check record): Oct 28's credential
  "became invalid" (not "expired"); Nov 25's afternoon incident was a database write stall and a proxy overloaded (not
  "high database load"), and no root cause analysis was promised, so the card names neither; Sep 13's retry loop made it
  worse but was not its cause; the deadline is GitHub's own sentence, "a line of sight ... by the end of CY2026",
  quoted and dated (Aug 12); the status page's rule has no start date on the page, so no "since Apr 17". Aug 17's
  7 hours 47 minutes is the CTO's post's (the August report has 7 h 35 min and 6 h 44 min); the card cites the post.
  The two **verify** rows (F01, F03) are confirmed against the CTO's posts themselves.
- **The look** is rough, as the month cards': a carol-sheet card at the foot of the frame, the date in bold, the fact,
  its source in small type; the design (and the move to Remotion) is M5's design pass (decisions 24).
- **Open for the human:** the November report (Dec 9) expects the last database, for Git storage, to move in January,
  and the end card "November availability report: due in December" is out of date; the ending's branch (brief, Ending
  branches) is the human's to choose. The brief's Fact cards table is not changed; the differences are here.

## 26. 2026-12-18 — The interlude's card, and the end cards for a release before January (agent, for the human)

Human interventions 43; production log 56; `log/fact_checks/2026-12-18_cards.md` (the later section).

- **The interlude's card (FL)** quotes GitHub on both lessons: the Aug 17 post's "consistent retry limits, retry
  budgets, and variable timeouts", and "availability, then capacity, then features", which every monthly report from
  May to November carries (worded "continues to guide us" or "remains the same"). One card over the whole interlude
  (9.2 s): the reader's four lines come too close together for one card each. GitHub's words, not Microsoft's: nothing
  from Microsoft itself was found, and the one Microsoft executive's interview (Jay Parikh's, The New Stack) could not
  be read.
- **The end cards** for the human's plan to release on the weekend before Christmas: the brief's branch C ("no word
  by release"), since GitHub has said neither that the target is met nor that it slipped. The brief's second card,
  "November availability report: due in December", is wrong now (the report came out on Dec 9); it becomes the
  report's latest word on the move: "Last database, for Git storage: expected to move in January (GitHub, Dec 9)".
  The first is dated to where GitHub gave the target ("Datacenter exit target: end of 2026 (GitHub, Aug 12)"); the
  third stays ("Check back: January 2027"). Laid side by side, they claim no slip: the target is GitHub's for "dotcom
  production traffic", the January move is one database's, and the reader draws the line.
- **Before release:** read GitHub's blog and status page again on the day; a statement after Dec 18 (met, slipped, a
  December report) changes the cards (brief, Ending branches).

## 27. 2026-12-18 — The cards as carol cards, their faces, and the lettering on ffmpeg's frames (agent, for the human)

Human interventions 44; production log 57.

- **The look:** a printed carol card, as asked ("opaque, have shadow, square corners (not rounded), and have the
  animation"): cream paper with a grain, a double rule, a lozenge ornament, dark-brown ink. No red or green: the
  guardrails keep those for nothing (no brand colours). One card style for the title, the months, the facts and the
  slates' lines, so the cards read as one set; the month cards in tracked capitals.
- **The animation** follows the snow's wind (`scripts/cut_fx.py` Snow, +x): a card lands from upwind and blows away
  downwind, up and out of the frame, tumbling to its blank back. The exit starts where the card's time ends (its
  reading time is untouched; the exit may cross the next card's landing). The title is on the first frame (music from
  frame 0: human interventions 39). TM29's card, on a slate of 1.27 s, would get under half a second to read if it
  blew away inside the slate, so it holds to the cut and blows across TM30's first 0.8 s, over the carolers: a CHECK
  for the human.
- **The faces:** six OFL serifs in `assets/fonts/` (in git, 4.1 MB, each with its licence; `LICENSE-media.md` names
  them), for the human to pick (`review/m5/card_faces.jpg`). Rough cut 7's pick, IM Fell English heads over Libre
  Caslon Text, for its period letterpress feel without the ubiquity of Garamond; the body in Caslon because Fell's
  rough small sizes blur in a 1280x720 frame. A change of face is one line in `config/cards.json`.
- **The lettering on ffmpeg's frames:** the code that letters a surface now reads the clip frame and the pan's crop as
  ffmpeg makes them (`clip_frame`, `pan_x`, `pan_filter` in `scripts/rough_cut.py`), and a pan with a speed or an
  in-point is refused, since the crop counts frames from the clip's first.
- **Moving to Remotion** (decisions 24) is not done here: the cards are Pillow and OpenCV sprites on the cut's overlay,
  enough for the rough cuts; the final design pass may move them.

## 28. 2026-12-18 — Wind in the largest gaps and under the end cards: against the brief, at the human's request (agent, for the human)

Human interventions 45; production log 58.

- **Against the brief:** the brief keeps the flashlight click as "the video's only sound effect" (TM40) and the end
  cards "in silence" (TM81). The human asked for wind in the largest inserted gaps and under the end cards, so the
  wind goes in, marked CHECK on each, and the click keeps its place: the wind in TM40's black is gone 0.1 s before
  it, so the click still lands alone in silence.
- **Which gaps:** the two longest the cut inserts (TM40's 3.9 s, TM74's 3.2 s). TM29's and TM65's (about 1.2 s each)
  are left as they are: most of each is the reverb throw, and TM65's is the freeze with the ghost text. Each is one
  more entry in `config/wind.json`.
- **The sound:** synthesised, seeded and in code, as asked, from shaped noise (no recordings, no samples, so nothing
  to license). It blows from left to right, the snow's and the cards' way, and its gusts are timed to the cards that
  blow away (TM74, each end card), so the wind is what takes them. Levels: gusts at -25 to -26 dBFS (100 ms RMS),
  about 11 dB under the master's -13.9 LUFS, a weather in the silence and not a sound over the song; breezes of -32
  to -43 dBFS between them.
- **For the edit:** `audio/fx/wind/wind_bed.wav` drops into the human's Logic session at the cut's start; the three
  passages are also files of their own, their start times in `config/wind.json`. The rough cut mixes the bed under
  the post-filtered master; the wind does not go through the post-filter (it is not the generator's sound).

## 29. 2026-12-18 — The wind overlaps the song and ducks under it; the click over its lull (agent, at the human's request)

Human interventions 46; production log 59; decisions 28.

- **After the post-filter, as before:** the human agrees the wind is best mixed after the post-filter, which would
  likely mangle its wide stereo. It stays a bed on the cut's clock, mixed under the post-filtered master.
- **Overlap, mostly where the song comes back:** about a second under the outgoing music (where the music masks the
  fade-in, so the hard cut reveals a wind that is already there) and 2.6-2.8 s under the returning song.
- **Ducking, not a fixed level:** a fixed bed would either vanish under the song or sit on top of the spoken lines;
  ducked like a compressor's sidechain (2:1 above -45 dBFS, at most 10 dB), the wind backs off under the voices and
  shows in their pauses, as weather would. The depth and threshold are the config's, for the human to change.
- **The click** now lands over the wind's lull (about 40 dB under the click's peak), not in silence, as decisions 28
  had it: the human asked for the wind to run on where the song comes back, and the click is the take's own (the
  song's return in TM40). Still marked CHECK against the brief's "the video's only sound effect".

## 30. 2026-12-18 — The closing cards against the brief; the audit's material (agent, for the human)

Human interventions 47; production log 60.

- **The brief's drafts corrected before the audit**, not after (`log/fact_checks/2026-12-18_closing.md`): an auditor's
  time is better spent on what the production can't see than on claims a source already contradicts. What changed:
  every voice is Suno's; Claude Code's share is OfficeChai's report of SemiAnalysis's data; the Claude incidents are
  told apart (GitHub's misconfiguration in November 2025, an unnamed provider in June 2026); "several" provider
  incidents become two named ones (Opus 4.8, Kimi K3); "since April"; "technical preview"; the newsletter's point as
  its supposition. Microsoft's investment in Anthropic is added to the disclosure: it cuts against the video's tilt in
  both directions and an auditor would ask.
- **The executive's remark dropped:** the brief cites Business Insider for a Microsoft executive speaking of
  overhauling GitHub to compete with Cursor and Claude Code. No page that could be read carries it (RuntimeWire served
  no article, Business Insider refused the fetch, TechRadar has only its own sentence). The disclosure keeps the plain
  fact that Claude Code competes with Copilot. The human can restore the line from Business Insider's text.
- **The cord kept, as a report:** the set's orange cord stands for capacity Business Insider reported GitHub sourcing
  from AWS; Microsoft spoke of a multi-cloud strategy and declined to discuss AWS. The description says "reportedly";
  the audit asks whether the picture claims more.
- **The set's meanings go in the description**, not on screen (the brief's set cards): the prompt says so; whether
  any goes on screen is the human's call.
- **The auditors** (the series': Chapter One ran Copilot, ChatGPT and Gemini; All Systems Operational's plan added
  Grok and an open-weights control): the human's choice. The prompt asks each to state its maker's stake first, and
  lists Microsoft's, Amazon's, OpenAI's, Google's, Moonshot's and xAI's, and Anthropic's first.

## 31. 2026-12-18 — Six Shorts proposed; none carries the disclosure card (agent, for the human)

Human interventions 49; production log 62.

- **One unbroken stretch each, with the video's own sound**, as in Chapter One: a Short that re-edits the song would
  need its own audio edit and its own check. Each starts on a verse's or the intro's first frame (music from frame 0).
- **Six, ranked, for the human to cut down:** the storm and the interlude first (the song's centre and GitHub's own
  lessons); the last verse with the end cards; the two GitHub-phrase punchlines ("generally available", "The
  degradation has been mitigated."); the first chant; the 30% joke; the premise for Christmas week. All six go to the
  audit, since a Short added after it would need an audit of its own.
- **No disclosure card in a Short:** a foot line names the makers ("AI-generated satire by Claude and Suno") and the
  description carries Claude's stake and links the full video. Each Short's "what it loses alone" is in the prompt, so
  the auditors judge the out-of-context reading, the Ballmer echo in two of them above all.

## 32. 2026-12-18 — The triage carried out: what was trimmed, and the closing cards' length (agent, for the human)

Human interventions 51; production log 65.

- **"Not to agents" left off the fairness card.** The triage proposed "not a reliability ranking, and its reports trace
  many of them to its own changes and capacity limits, not to agents". GitHub's CTO links the load's growth to agentic
  workflows (F01), so "not to agents" says more than GitHub's reports do; the card says what they trace incidents to,
  and F08b says neither Aug 17 report blames AI agents, which they support.
- **F08b and F11 cut for reading time,** after the first render: F08b drops the CTO's "capacity failures at their core"
  (the description keeps it) and the "internal authentication endpoint"; F11's "GitHub has published no newer count"
  becomes its head, "Nov 9 · GitHub's latest count". F11 is still short in TM63's 4.2 s.
- **The review's scope in the description,** not on the card: what each auditor could see (Copilot: the web, no video;
  ChatGPT: the web, then the rough cut; Gemini: no web, then the rough cut). The card's foot names the three, the date,
  their makers' stakes, and "Not a certification".
- **The closing cards run 110 s** (1:50) after TM82: the credit 12 s, the rest four words a second plus 2 s. That is
  long for a video whose song runs 4:45. Lines can move to the description (the credit's tool list; the disclosure's
  Azure and Amazon line; the Pragmatic Engineer critique) or the hold can drop to the reader's pause key; the human's
  call. They blow away in silence: the wind ends with the end cards (a CHECK).
- **TM75:** bold lettering at 80 px, a pool of light, and a push to 1.8x, all in code; no new generation.
- **The 30% and 0% cards name their source on the card,** in a small italic line, rather than in a fact card: they
  sit on black between verses, where a fact card would need its own window.

## 33. 2026-12-18 — The release: how the 1080p is made, the credit's hold, what stays as it is (agent, for the human)

Human interventions 52; production log 66.

- **1080p from the 720p clips by Lanczos, the words drawn at 1080p.** Every clip is 1280x736 (LTX-2.3; the lip sync
  at 1280x720). No AI upscaler: none is installed, and a video one would mean a new node pack and model, an hour or
  more on the GPU, and every face checked again against the guardrails (an upscaler can change a face), the night
  before the release. The picture is made exactly as in the rough cuts, at 1280x720 with its code layers (the
  lettering on the signs, the windows, the push-ins, the snow), kept lossless in RGB, then scaled to 1920x1080 with
  Lanczos. What lies over the picture (the cards, TM65's words) is drawn at 1920x1080 by the same code at 1.5 times its
  sizes (`carol_cards.set_scale`, byte-identical to before at scale 1), so the words are sharp. A 1080p upload also
  streams at a higher bitrate on YouTube than a 720p one. Offered to the human: an AI upscaler after the release.
- **BT.709, tagged:** the rough cuts went from RGB to 4:2:0 with ffmpeg's default (BT.601) matrix, untagged, which
  players read as BT.709 at HD sizes (a small colour shift; Chapter One met the same). The release converts with the
  BT.709 matrix and tags it.
- **The credit is held for its reading time** (20.8 s for 75 words, as the other closing cards), not rough cut 10's
  12 s, too short for its words. Or the tool list goes to the description and the credit takes 12 s: the human's call.
  The Azure and Amazon line and The Pragmatic Engineer's critique stay on the cards (triage rows 6, 12: the auditors
  asked for them), so the closing cards run 1:59 (118.8 s).
- **The marks accepted as they stand** (human interventions 52): six code effects stay unmade (breath clouds, the
  envelopes' marks, G6's half-light, the lanterns' flashes, the eleventh box, the lanterns going out); TM65's words
  and the end cards keep their rough-cut form; the closing cards play without wind. No move to Remotion: the cards
  stay in Pillow, in the faces the human approved.
- **One second of black** after the last card blows away.
- **The description** (`docs/youtube_description.txt`, from `scripts/description.py`): under YouTube's
  5,000 characters, so the full list of sources goes to `docs/sources.md` in the repo, linked from it (the repo is
  private: it has to be public for the link to work). The Ballmer note in `config/closing_cards.json` keeps only the
  creator's dates; the set's line on the chant already says the rest. January's verse (9.4 s) shares the first
  chapter, under YouTube's 10 s.
- **The third end card stays dated Dec 18,** the day of the last check of GitHub's blog and status page; for a
  release on Dec 19 the check is to be made again that day, and the card re-dated (a 15-minute render).

## 34. 2026-12-19 — The title, the repo's link, the date; thumbnails with the carolers and the tree; the Shorts' rough form; an AI upscaler before the code layers (agent, for the human)

Human interventions 53; production log 67.

- **The title** is the human's, "The Twelve Months of (GitHub) Outage": on the title card, the credit's head, the
  thumbnails and the Shorts' cards, and in the README, `LICENSE-media.md`, `CLAUDE.md` and the package descriptions.
  The brief, the audit prompt and rough cut 10's list keep the old title: they record what was briefed and audited.
- **The credit links the repo** in words, "Code, prompts, logs and every source: github.com/Derivative-Work/twelve-months"
  (a card can't be clicked; the description carries the link). The tool list stays (the human). The credit now holds
  22.5 s for its 82 words, so the closing cards run 2:01.5; the video, 6:57.28.
- **The third end card is dated Dec 19, 2026,** the day of release. The human checks GitHub's blog and status page
  before publishing; if GitHub has said the target is met or missed, that card changes (the brief's ending branches),
  and the release is rendered again (6 minutes).
- **The sources as a list to tick** (`docs/sources.md`, from `scripts/description.py`): a box for every claim; under
  each fact card, what its page said when the agents read it on Dec 18 (the quotes in `log/fact_checks/`); first, the
  pages the agent could not read (Business Insider's report behind the extension cord, relayed by TechRadar;
  SemiAnalysis's own estimate, relayed by OfficeChai) and the set's lines it never fetched (the two SOLD signs, the
  plaque, the roots, the chant and the shirt, the coda). Generated, so it follows the configs.
- **The thumbnail with the carolers and the tree:** they do share one shot, the coda (TM80), from behind. Its still
  (`coda_night` s1228, 1536x864, sharper than any frame of the video) was offered whole, with the title card in two
  places. A picture with their faces was started as a new FLUX.2 still (`thumb_front`): the five side by side at the
  same distance, none in front, because the lead is Claude's own stand-in and a thumbnail is advertising. Its first
  take was rejected (three people, not five; the prim one's pin on the pilot; linked arms), and the human dropped the
  idea before the rest came (human interventions 54: the carolers too small beside the tree, or covering it): the
  thumbnail is `thumbnail_door`, the carolers at the door, with the new title. Two takes made, kept as rejects.
- **The Shorts in a rough form:** each an unbroken stretch of the release with its own sound, the 16:9 frame at full
  width on a blurred copy of itself, the Short's title as a carol card over it and the foot line under it. Not yet:
  the crop to what matters in each shot, the cards redrawn at the Shorts' size (inside the 16:9 frame they are too
  small to read on a phone) and the sung lines as captions.
- **"No cloud video models were used."** in bold after the credit's RTX 5090 sentence (human interventions 54). True
  of every picture: FLUX.2 [dev], LTX-2.3, LongCat-Video-Avatar and SAM 3.1 all ran on this machine. The cloud did
  the rest: Suno made the music and the voices, Claude wrote and directed (Anthropic's servers), and the auditors
  read the cards and, two of them, watched a rough cut. The card says what it says; the disclosure says the rest. The
  bold sentence keeps to its own line rather than breaking.
- **What it took (TM84a),** Ration Your RAM's power card on a carol card: its columns (what, runs, time, energy), its
  rows by purpose, its bold total over a double rule, a headline and a note. Cubic feet of natural gas for BTU (the
  human): 1 kWh = 3,412 Btu and 1 cubic foot = 1,036 Btu (EIA's units page). Kept from Ration: "wind energy" (the
  creator's framing there) and "not burned for heat" for Ration's "not heated via". A run is one command, a stage of
  a batch, as Ration counted its run folders: a batch's stages go to their own rows (by the scripts they ran), so M4's
  batches of stills then clips count in both rows; what a batch spent outside its stages goes to its largest row. The
  energy is the UPS's, the whole machine at the wall; about 1.1% of its readings failed and the trapezoid bridges
  them (Ration's card said "a floor"; here it isn't one). Not counted, and the note says so: the first transcripts
  and test stills before the meter (production log 5), the servers of Suno, Claude and the auditors, and the render
  of the cut that shows the card. The card holds 36.2 s by the pace rule (its prose at four words a second, its
  table at Ration's scanning pace); the closing cards now run 2:39, the video 7:35. Shorter if the human wants it.


## 35. 2026-12-19 — The upscale: SeedVR2 x2 on every source, a 1440p picture (agent, the human's go-ahead)

Human interventions 53 and 55; production logs 67 on. (Decisions 34's title names the upscaler; its reasoning is
here.)

- **Why the release looked soft:** not a bilinear filter (pass 3 scales with Lanczos): every source is 720p (LTX-2.3
  at 1280x736, the lip-sync composites at 1280x720), the push-ins enlarge a 720p frame up to 1.8x with bicubic before
  that, and the opening's pan crops the street plate (672 rows) and scales it to 720. Detail the sources don't have,
  no resampling filter adds; an upscaler that draws detail, run on the sources before any code layer, does.
- **The options weighed:** SeedVR2 (ByteDance, Apache-2.0; ComfyUI v0.42.1 runs it natively), tested (production log
  67); FlashVSR, faster but not installed and reported to flicker; LTX-2.3's own x2 latent upscaler, installed, which
  diffuses the motion again and would move the mouths off the song; per-frame upscalers (Real-ESRGAN and its kind),
  which flicker on video (fine for stills, and the cut has one). SeedVR2 taken.
- **Which model where:** the 3B draws far more detail (branches, the lanterns' wires, siding, window bars) but
  wrinkles faces and draws letter-like marks on the pilot's goggle strap (a "no lettering from the model" problem),
  and dark rims on the composites' seams; the 7B sharp model keeps faces as they are and gains less. So: 3B for the
  sets and the B-roll, 7B sharp for the verses and the three B-roll shots with faces in them (tm52_shush,
  reader_close, reader_read: a contact sheet of every source, production log 68).
- **Not done: the face takes laid at their own resolution** (the recommendation the human approved: the face takes
  and the plates upscaled apart, so the composite's seams aren't sharpened). LongCat made each face take at 1.25-2.4
  times its crop and the composite shrank it, so the takes were laid again at x2 over the upscaled composite, where it
  still shows them as laid (`scripts/face_detail.py`, production log 69): on verse 5 every face came out softer than
  the 7B's upscale of the composite (the takes are soft at their own size, the lead's made at only 1.25 times), and
  the 7B left the composite's seams as they were in the 720p. So the verses are the 7B's upscale of their composites;
  upscaling the takes on their own with SeedVR2 as well would have cost about 1.5 h more of the GPU for what the 7B
  already gives. Every face is still checked in the cut.
- **The settings:** the template's graph; VAE tiles of 1536 px (the template's 512 took 5.7 s a frame, 1024 3.7 s,
  1536 3.2 s, the whole frame 3.1 s but with 8.7 GB of RAM left; production log 68); the temporal chunks overlapping
  by 2 latent frames (it doesn't change the flicker, measured, but nothing jumps between chunks); 49-frame pieces (the
  test's: RAM), overlapping by 8 frames and cross-faded. The flicker the upscaler adds stays: high-frequency change
  between frames about 1.6 times Lanczos's on faces with the 7B, a mild pulse every fourth frame (the VAE's four-frame
  latents). Judged in the cut.
- **The picture at 2560x1440:** the cut's layout stays in 720p units (the cards, their places, TM65's words); pass 1
  makes the picture at 2560x1440 from the upscaled sources, every code layer scaled to it (the windows' darkening, the
  signatures, the lettering's corners, the push-ins' centres, the snow, the pan); the windows' masks and the
  guestbook's lines are still measured at 720p, so they fall where they did. Uploaded at 1440p (YouTube's higher
  bitrate for 1440p uploads also reaches 1080p viewers); a 1080p copy if the human wants one.

## 36. 2026-12-19 — Where the upscale is not kept: letters the upscaler drew, the shirt's sweat, a stray letter (agent)

The review of the 3B part (production log 71) found the upscaler adding what the brief rules out, in three kinds of
place. Each is put back to the 720p cut's own picture, scaled x2 with Lanczos, inside a box that follows it
(`scripts/upscale_keep.py`, `config/upscale_keep.json`), the rest of the frame SeedVR2's; the file it replaces is kept
in `archive/upscaled/`. Before | after crops: `review/m6/upscale_sources/keep/`.

- **Letters:** the pilot's cap has a small badge on its back (not in `docs/cast.md`; the clip made it, a blur at
  720p). In TM06 (C1, the five walking to the door, `c1_v01_m`) the 3B drew it as a crest with letters on it. Words
  on screen come from code, and a lettered badge is a mark: kept as the blur it was, while it faces the camera (frames
  0 to 58). The other shots of the cap from behind (C1 in verses 3 and 7, the coda, the gust) show no badge.
- **The shirt:** in the porch shots, where it hangs in the doorway at mid-distance, the 3B drew its damp patches as
  crisp line-drawn swirls, a print or embroidery; the shirt must read as sweat. Kept as at 720p in all seven (TM15's
  gust, the door shots of verses 4 to 8 and 11). In the two shots inside, where it hangs out of focus in front, the 3B
  left it as soft as Lanczos and the patches still read damp: left as upscaled.
- **A stray letter:** one envelope in the pile on the porch carries a dark mark shaped like a J, from the clip itself,
  so it is in release candidate 4 too (TM51 and the half-open door's shot; about half a second each). The 3B made it
  a crisp serif J. Cleared (the mark inpainted out of the source's frames, then Lanczos): the envelope blank, as the
  brief asks of every page. A change from candidate 4, for the human to see.
- **Why Lanczos and not a fix of the upscale:** it is what the cut showed at 720p, so it needs no new judgement; the
  boxes are small (the badge 38x36 px at 720p, the shirt about 150x250, the envelope 32x27), and at 1440p they are as
  sharp as the 720p cut was. A softer patch in a sharp frame can show; at these sizes, in these places (a cap's back,
  a shirt in a doorway, a pile of envelopes), it reads as focus.
- **The check that missed it:** `scripts/upscale_review.py`'s marks only flag strong edges drawn on what the source
  shows flat; the badge, the shirt and the envelope are not flat. No OCR is installed and none was downloaded for
  this; the review is by eye: the place in each source where the upscaler added the most detail, every lettered
  surface, and every small prop that could take a letter (caps, pins, boxes, envelopes, plates, dials, the van, the
  pages), at 100%.

## 37. 2026-12-19 — The 7B for every source, the 3B set aside (agent)

Decisions 35 gave the 3B the sets and the B-roll, as the sharper on branches, siding and wires (production log 67),
and the 7B sharp the faces. The 3B then drew letters into the pilot's cap badge, a print into the shirt's sweat, and a
line of script into a door's grime (decisions 36, production log 71). The 7B on the same pieces (production log 72):
the badge a blur, the grime grime, the siding's smudge a smudge, at x1.36 to x1.42 Lanczos's detail where the 3B gave
x1.7, and at the same speed (3.4 s a frame: the VAE takes most of the time, not the model). So every source is
upscaled with the 7B sharp, the 3B's 41 finished sources made again (about 4.9 h of the GPU; the release still this
evening). The 3B's files are kept in `archive/upscaled/3b/` and, as mended, `3b_kept/`. Every place decisions 36 kept
at Lanczos is looked at again in the 7B's files: what the 7B leaves as the clip had it stays upscaled; marks the clip
itself carries (the envelope's J, the van's letters) are still cleared.

## 38. 2026-12-19 — The series card and the wind under the closing cards (agent; human interventions 56)

- **The series card** is TM85d, a letter after the last closing card (shot IDs never change; inserts take a letter).
  Its words are the series cards' words (Chapter One's `config/sleeve.json`, Sitting On It's `config/endcards.json`,
  Ration Your RAM's): the name and the two addresses, nothing more. It is set as a carol card of a new kind,
  "series", the title card's arrangement (the name in the head face, the ornament, the addresses in the body face,
  centred), as each sibling sets its series card in its own look; type from code, no logo. It is held 5 s, as Chapter
  One's (the shortest end screen the video site allows), lands on the wind after TM85c and blows away like every other
  card, then the second of black, which stays the end (release candidate 1 had the last card leave in its final
  0.8 s). The video is 5 s longer: 7:42.38.
- **The wind** is the end cards' passage carried on, not a new one, so there is no seam where TM81's last card
  leaves: one passage from under the held "uptime" to the end. A gust takes each card, as under TM81. The emphasis on
  the wind energy: the gust that takes the credit is the strongest of the closing cards and brings the power card in;
  under the power card the breeze is up (0.55 against 0.3) with three slow swells, about 7 to 11 dB over the other
  closing cards on average; it falls back as the power card goes, so the disclosure and fairness cards, read for
  longer, have a quieter wind. The last gust takes the series card and the wind dies away in the black.
- The wind reads the release's cut (`config/release.json`) from now: it has the same song and the same times as rough
  cut 10 up to TM81, so the storm and pear-gap passages are made bit for bit as before (checked). The TM81 part is a
  new draw of the same noise (the passage is longer): its gusts each within 3 dB of before, 1.6 dB louder on average.

## 39. 2026-12-19 — A carillon under the end cards; the closing cards held half as long (agent; human interventions 57, 58)

- **The holds: half, not a third.** The human gave "half or a third". At half the closing cards ask about 8 words a
  second (the disclosure's 87 words in 11.9 s), enough to skim; at a third, 12 a second, they could only be paused
  on, and the disclosure and fairness cards carry the conflict of interest. The share is one number
  (`scripts/build_release.py` HOLD, from candidate 7; at least 4 s a card). The end cards (TM81: 4, 3.5 and 3 s,
  already short and timed to the song's last note) and the series card (5 s, the shortest end screen) keep theirs.
  The release goes from 7:42.38 to 6:21.98.
- **The bells are made in code**, as the wind is, from the notes of the take (pitch-tracked, production log 78): no
  samples, no AI audio model, nothing to license. The human kept the test's sound and distance; the arrangement is
  new. It is written for the instrument: the tune on top; the left hand breaking the chord a beat at a time (root,
  fifth, octave), the "vamp", with a bass bell only where the harmony changes; in major no third below C5, where it
  would rub against the lower bell's own minor-third partial (in F minor the third is the bell's own); a low bell
  (below C4) only if no other low bell rang in the last six beats, so at most one low bell rings at a time (checked:
  at most one in any 3 s, the closest 1.3 s apart); one bell never struck twice at once; rests between the phrases
  and around the chant. Verse 12 is broader (84 bpm, the feet and the left hand on each change, slowing to 62 bpm into "pear-").
- **The storm**, as first arranged, followed the brief's design for verse 8 (five bars: "Developers!" on quarters,
  eighths, sixteenths, a hard cut) at 122 bpm, with sweeps across the tower and the agents' trill: the human heard it
  as "*way* too fast to be playable on a carillon" (human interventions 60). As arranged now, in F minor (Suno's own
  turn in the take's storm, its A♭), it quickens by adding hands, not speed: FIVE HUNDREDS, a beat's rest, then four
  bars at about 101 bpm (what fits between the credit's landing and its exit): the right hand's "Developers!" falling
  through Fm, D♭, B♭m and C in eighths, the left hand on the beats (bar 1), then rising against it between its notes
  (bars 2 and 3: the two hands make sixteenths, each hand eighths), then both hands climbing the dominant in
  alternation (bar 4), the feet on each change, a last crash. Every figure is checked by limb: each hand at least
  0.27 s between strikes (at most 4 a second), the feet at least 0.59 s, at most three bells at once. The chant
  everywhere is in eighths. The "(Agents!)" bells are the tower's automatic play, not the player: exact and always the
  same, one small bell a beat, then two, then three (each bell at most once a beat).
- **Nothing is cut** (human interventions 60: "don't cut it out immediately for the wind storm"): bells can't be
  damped, so where the song cuts out the player stops, and the bells ring on into the gust that takes the credit and
  the power card's wind, which takes them over 8 s (a raised-cosine fade); "pear-" too is struck as the series card
  blows away, left without its "tree", and rings into the black, fading with the wind's own fade to the end.
- **Where:** verse 1 under the end cards (TM81); the storm under the credit, the player stopping as the credit blows
  away; under the power card the storm's ringing dying in the wind, then the wind alone (the song's silence after its
  storm, and the wind-energy card's wind); the
  recovery (verses 9 and 10: the chant capped at three, rests of 1, 2 and 4 beats, each call lower) under the
  disclosure; verse 12 under the fairness and series cards, "Developers?" rising, the machine's two small bells for
  "(agents)", and "pear-" as the series card blows away. Each section is placed by the cards' times
  and fits its tempo between them, so the bells follow the cards if the holds change again.
- **The level:** the test's balance (the human: "Sound is fine, as is distance"), measured in the bells' band (500 to
  2,500 Hz), where the ear hears them against the wind: the storm about 4 dB over the wind, the tune about 3.5 dB
  under it (5.5 dB under TM81's gusts, so the storm stays the loudest part). Then, on the human's "just make it
  louder" (human interventions 59), all of it 6 dB up, the balance between the sections kept: the storm's loudest
  100 ms at -32 dB(A); in the bells' band the tune now level with the wind or 2.5 dB over it, the storm 9.6 dB over.
  Then "also make the bells even louder" (human interventions 60): 6 dB more, as a fixed gain (the one heard, x2), so a
  lighter arrangement doesn't move the rest; the playable storm, sparser and 3 dB quieter at that gain, gets its 3 dB
  back so it stays the loudest part (its loudest 100 ms -26.9 dB(A)). In the bells' band the tune is now 6.5 to 8.7 dB
  over the wind and the storm 15.5 dB over: no longer under the wind, as the human asked.

## 40. 2026-12-19 — The subtitles as sung; the Shorts' words drawn at their own size (agent; human interventions 61)

- **The subtitles are the cut's words, not the lyric Suno was given:** four "Developers!" in verse 5, eight in verse
  6, six in verse 9, seven in verses 10 and 12 (verse 12's "Developers?" and whispered "agents" not sung); the storm
  as the lead sings it and as the cut keeps it, "Developers! (Agents! Agents! Agents!)", the shouts in parentheses as
  the lyric has the echo choir's; the lines the edit cuts end on their hyphen ("(doesn't co-", "ten percent a-fail-",
  "and an agent in a pear-"); the coda's "(more)" as in the list of differences in the audit prompt. The asides keep
  their parentheses. WhisperX's spellings ("cash stampies", "Free postmortems", "Planet 2021") are matched to the
  lyric, never copied. A line on screen less than 0.7 s (an aside, a shout) joins the cue before it as a second line,
  so nothing flashes by. The wind and the bells have no cues: there are no words in them.
- **The Shorts follow Chapter One's:** the words come out of the picture and are set at the Short's size; the
  picture is the release's before its words, so no card is drawn twice. The cards keep the video's paper, faces and
  motion (landing, then blown away), each laid out again: a card on black over the picture, as large as fits; a month
  or fact card in a band under the picture, a fact card at the width (520 to 960 design pixels) that makes its words
  largest, from 1.5x to 2.2x the video's design size (the video's own, in the Shorts' rough cut, came out at 0.84x).
  TM65's four status updates move from the top of the frozen frame to that band, and its caption and ghost text to
  the caption line. The sung line is added under the picture (as Chapter One's pad, but plain words on the night
  background, an aside in italic): the video has no captions, a Short is often watched without sound.
- **Not done, as `config/shorts.json` proposed:** the picture enlarged and cropped to what matters in each shot. It
  stays whole at full width (1080x608): five carolers across a door don't survive a square crop, and a view per shot
  for the Shorts' 53 shots is a pass of its own. The words on surfaces (signs, stopwatch, banner, calendar) are in the
  picture at its size.
- **The background** is a plain winter-night gradient (no blurred copy of the picture, which put a second, unreadable
  copy of every card behind the first), no brand's colour.

## 41. 2026-12-19 — What the v1.0 release holds, and what it leaves out (agent; human interventions 65)

- **As the series does** (Chapter One's `scripts/release.sh`, read for method): the upload files under their release
  names (the video, the five Shorts, the captions, the thumbnail), Suno's audio, the mix and what it is made from, and
  every generated take under `assets/gen`, used or not, in tars under GitHub's 2 GiB per asset; checksums for all; a
  draft release the human publishes.
- **The takes in three tars by size,** not by folder: the stills alone are 2.35 GB, over one asset's limit. In name
  order, cut at 1.9 GB, so the same files give the same tars.
- **Left out: the SeedVR2 upscales** (`assets/gen/upscaled`, 49 GB, and `upscale_test`, 2 GB). The cut is built on
  them, so the release does not rebuild the 1440p picture without a run of the upscaler (logged, with its seeds and
  models, production logs 68 to 76). Twenty-six more assets of 1.9 GB is more than the record needs, and the disk has
  52 GB free. Every upscaled file is in `MANIFEST.sha256` with its hash.
- **Left out: the still of the creator's hand** (`assets/gen/snap_plate/snap_hand_ref2_f86.png`), a cut-out of their
  own snap footage, which stays in the git-ignored `assets/human/` with the rest of it. The snap guides
  (`assets/gen/lipsync/faces/verse_0{8,9}_snap/`) are kept: they hold only the hand's edges, drawn white on black.
  `release.sh` fails if a tar holds `assets/human`, `snap_plate` or an upscale.
- **Also left out,** as in Chapter One: the frames and layers of every render, the derived stems that drive the lip
  sync, the audio tests and the bells' test and preview, the earlier candidates and every reject (`archive/`), and the
  session transcript.
- **The repository's About box** (description, website) is the human's to fill in: the agent's token is refused
  repository settings (HTTP 403), as in All Systems Operational.
