# Human interventions

Append-only. Every human action: when, what, and why. Planning-chat message numbers follow
`docs/planning_chat/planning_chat.md`.

## 1. 2026-11-25 to 2026-12-13 UTC (logged retroactively) — Planning chat and brief

- **What:** "GitHub is down, again. Look at what's known about their uptime history over the past year to see if this
  could fit as a song along the others in the project, along with genre suggestions. I already know I want to include
  a shot evoking the Microsoft "DEVELOPERS DEVELOPERS DEVELOPERS DEVELOPERS" meme" (message 1). They chose the carol,
  "Draft the Christmas carol" (3; the brief, 4).
- **Microsoft's holdings:** "I feel like there could be something in here about how Microsoft bought up all of the
  developer infra (GitHub, NPM, them being the first platinum-level sponsor of the Linux Foundation (IIRC)), and how
  they literally helped brought this about in the first place via GitHub Copilot" (5); "Yes roll it in" (7: the one
  owner, the nursery tag, the "Platinum Member, 2016" plaque, "(planted twenty twenty-one)").
- **The tune:** the generators wouldn't use the public-domain tune, and the human considered singing it themselves
  with Tuna Fish (9, 11); "also make the full shot/cut list, as this is going to influence how I write the arrangement"
  (13); the Nov 25 outage, with the human's screenshot of the status page (15, 17: verse 11's card, the four identical
  updates, the longer silence).
- **Suno's holiday seeds:** "Suno ended up releasing remixable versions of common carols for the holiday season, 12
  Days of Christmas one of them. It works well" (19: two takes, a modern a cappella one and an operatic one); "give me a
  style prompt that leans even more into the sound" (21); "yes, wrap it in, including a ready-to-paste lyrics block"
  (23).
- **Lip sync:** "I get the distinct feeling that this one is going to need better lip-synced visuals than what I'm able
  to achieve with local models (unless there have been advancements since the plan was written)" (25); "yes include
  the plan. promisingly, LongCat 1.6's int8 safetensors for the base model is roughly 16 GB total" (27; the video
  generation plan and the lip-sync test, 28).
- **Evidence:** `docs/planning_chat/` (28 messages, snapshot taken 2026-12-13T14:15:58Z); the brief at rev 79
  (`docs/brief.md`).

## 2. 2026-12-13T02:59:48Z (Suno's created_at; logged retroactively) — Suno take

- **What:** The human generated the song in Suno as a cover (remix) of Suno's public-domain seed "The Twelve Days of
  Christmas" and chose this take.
- **Take:** clip `f6f18945-fb02-407d-be18-349db9aaa961`, shared as https://suno.com/s/fPalGrY80AwQdbp7, titled "The
  Twelve Months of (GitHub) Outage" under the series' Suno profile. Model v6 (`chirp-hawk`), 283.6 s, task `cover`,
  `batch_index` 0, slider `aug_creativity` 1, not public.
- **Style prompt and lyrics:** `log/prompts/m0_suno.md`. The lyrics pasted are an earlier wording of the brief's full
  script (overdub lines included), not its paste-ready block; the style prompt is a rewording of the brief's v1.0.
- **Why:** The agent has no access to Suno.

## 3. 2026-12-13 local (file times and Suno's export stamps; logged retroactively) — Song and stems

- **What:** The human exported the take as WAV (`~/Downloads/The Twelve Months of (GitHub) Outage.wav`, file time
  08:16 local; Suno's stamp 2026-12-13T13:16:48Z) and its 12 stems from Suno Studio (`… Stems.zip`, 08:22 local; Suno
  Studio's stamp 13:20:59Z).
- **Not yet:** the post-filter, the edits and the overdubs (human interventions 4).
- **Imported by the agent:** production log 2.

## 4. 2026-12-13 — Production started

- **What:** "Let's get started with the brief at https://claude.ai/artifact/GQB2eTzmScy9mzKQAoyemq#cefd7c89-1e98. The
  planning chat, which you'll need to archive, is at https://claude.ai/share/4ec9f565-183d-4337-b720-4bc9a1b9954c. The
  Suno share link, which you'll need to archive, is at https://suno.com/s/fPalGrY80AwQdbp7. See the previous projects,
  which you can look but not touch, for how to get started. The initial audio (straight from Suno, none of my edits
  yet) is at ~/Downloads/The Twelve Months of (GitHub) Outage.*. As the edits are not yet done the high-level timing is
  not yet final (but I expect individual verses to mostly stay the same). The first step after setting up the
  repository is to get the new video model installed, preferably in the existing ComfyUI install. I have asked the
  other running project (Sugar Push) to pause its production once it's done with its current work. Wait for it, then
  you can go ahead and analyze the track to find a suitable part for the test and run it."
- **Why:** Start of production. The lip-sync test (the brief's M2) runs before M1, on the draft take (decisions 4).
  The session's model is Opus 5.5.

## 5. 2026-12-13 — The singers' look: a Claudia video with a male recast?

- **What:** "for the looks for the singers: I'm considering making this a "Claudia" video https://claudia.gallery for
  how it's done and references; it's aimed at agents and targets cloud video models instead. This version needs a male
  recast, much like was done in a different creator's "Serfs" video (archived for reference only at
  ~/Downloads/Serfs*.webm) -- see how viable this is for this"
- **Why:** The singers' look is still open (M3). The brief plans the lip sync local first (LongCat, LTX-2.3,
  InfiniteTalk), with a cloud model as the fallback for the three close-ups only.
- **The agent's answer:** production log 5 and 6; the open question in `docs/plan.md`.

## 6. 2026-12-13 — Log GPU and UPS power on heavy runs

- **What:** "Oh also from here on out log GPU and UPS power like Ration did for heavy generation and rendering runs"
- **Why:** Ration Your RAM logged both for every run; this project logged only RAM, swap and VRAM.
- **Done:** `scripts/ups_log.py` (Ration's, unchanged), `scripts/power_lib.sh`, `scripts/power_summary.py` and
  `scripts/power_run.sh`; `scripts/comfy_batch.sh` logs power for every batch (production log 7).

## 7. 2026-12-13 — M2 gate: LongCat, ungated; the competitors get stand-ins

- **What:** After playing the eight takes the agent sent (the four gated, then the four ungated, each with the song):
  "Ungated longcat is good. To address the branding issues, let's lean into it more by making standins for the
  competitors"
- **Decided:** the lip-sync tool is LongCat-Video-Avatar 1.6, driven by the lead stem as it is, without the gate
  (decisions 6). The Claude-coloured lead stays, and the other carolers become stand-ins for Claude's competitors
  (open question 2; production log 9).

## 8. 2026-12-13 — The stand-ins: roster, narrator, accents

- **What:** the human's answers to the agent's three questions:
  - The other three carolers stand in for "OpenAI, Google, Copilot" (the agent's recommendation; the other options
    were OpenAI, Google and xAI, with Copilot as the pear tree only, or OpenAI, Cursor and Kimi, the makers the facts
    name).
  - The carolers are "the agents themselves" (recommended), not developers in their agents' colours.
  - Each evokes its maker with "colour + one accessory" (recommended): the maker's colour and one small accessory in a
    generic shape, never a logo's shape. The ban on logos, names and lettering stays.
- **Done:** `docs/cast.md` (draft 1) and its first look tests (decisions 7; production log 9).

## 9. 2026-12-13 — The four from the front

- **What:** "With longcat in place, it should be possible to do the four from the front too - try it once you're done"
- **Why:** The brief keeps the carolers' faces out of the wide shots (C1 from behind, breath clouds for who's singing)
  because lip sync was planned for one face in three close-ups. With LongCat chosen (decisions 6), a group shot from
  the front may sing too.
- **Done:** production log 10: one take sings all the faces to one track.

## 10. 2026-12-13 — Per-face lip sync for the group

- **What:** "Yes keep going with the per-face approach", in answer to the agent's question (after production log 10):
  try the per-face approach next, with only the lead's face singing on a lead-alone line, or work on the cast's looks
  first?
- **Done:** production log 11: the others rest while the lead sings alone.

## 11. 2026-12-13 — Character sheets for the four

- **What:** "These look good. I think they all need character sheets like Claudia has to make sure they're consistent
  between takes, there's already some drift in what you showed me" (after production log 11's composite).
- **Why:** each caroler's face came from text and one night portrait; the group plate (`cast_front_v2`) and the M2 test
  face each drew a different person from the same words. The Claudia kit holds her with a face-on reference sheet in
  every take that shows her face, beside the canon text.
- **Done:** production log 12.

## 12. 2026-12-13 — A better mask for the group shot

- **What:** "for when you do the group shot: looking at the composited one on a bigger screen, I can see the original
  take underneath the composited one a bit, so this is going to need a better mask" (production log 11's composite).
- **Why:** the ellipse's soft edge crossed the lead's hair, his scarf and the gap by the pilot, where the base take's
  head and the lead's own take sit a few pixels apart, so both showed there; the ellipse also cut across his body.
- **Done:** production log 13: SAM 3.1 mattes of the lead in both takes, and a crop that holds his whole figure.

## 13. 2026-12-13 — The twin's smile stays; the shouted FIVE HUNDREDS stays; more singing carolers

- **What:**
  - On the twin's broad smile through the lead's solo in faces_v11b (production log 14): "That's fine."
  - After the take-against-brief summary (AI changes 2): "I'm going to keep the shouted "FIVE HUNDREDS"".
  - "the visibly singing carolers are very visually compelling, and I want to feature them more than the brief
    originally called for -- see where else they could go".
- **Why:** the brief kept lip sync to three C2 shots (verses 5, 9 and 12), with the carolers mostly seen from behind.
  It also wrote the fifth line as a broad "Fi-ive hun-dreds!" of about 4 s; the take shouts it in 0.5–1.5 s.
- **Effect:** the six FIVE HUNDREDS push-ins (TM16, TM22, TM35, TM49, TM58, TM68) are cut to the shout, about 1 s
  each, not 4–5 s. The agent proposes where else lip sync could go, for the human to choose.
- **Correction:** human interventions 12's "Done" names production log 13. That work is production log 14; the face
  pass took 13.

## 14. 2026-12-13 — Experiments: the pilot on the bass, a vocal percussionist, a fifth member

- **What:** "after you do the plates, I also want some experiments driving Copilot off the "bass" stem (potentially plus
  the sibilance from the lead and backing stems since it's missing it completely). I also want experiments driving one
  of the singers as a vocal percussionist off the drums and percussion stems -- we'll need a fifth member".
- **Why:** the style prompt asks for "five-part close harmony… deep sub-bass vocal bass, crisp beatbox percussion",
  and Suno's separator put the vocal bass and the mouth percussion in its Bass, Drums and Percussion stems (production
  log 3). The group shots so far drive the three behind the lead from the backing stem alone. The bass stem has
  nothing above 5 kHz (57 dB under its own level; the vocal stems 12 dB under), so a face driven by it makes no s or t.
- **Effect:** after the verse plates, on verse 2's window (the plate already face-passed and matted): the pilot on the
  bass stem, then on the bass plus the vocal stems' sibilance (`scripts/sibilance.py`); one singer, the twin (her
  cast row already lists vocal percussion), on the drums and percussion stems, with a singing and a beatboxing prompt.
  Who the fifth member stands in for, and so how they look, is the human's call (decisions 7). The brief's guardrail
  stands: no beatboxer at a mic.

## 15. 2026-12-13 — The fifth member stands in for open-source agents; their sheet before the plates

- **What:** to the agent's question of who the percussionist stands in for: "Let's do the open source agents -- the
  accessory could be something along the lines of an open padlock", then "probably best to go ahead and make the
  contact sheet for it first before the plates...".
- **Why:** a vocal percussionist joins the four (human interventions 14), and the verse plates would otherwise be made
  with four people.
- **Effect:** the agent stopped the verse-plate batch it had started (7 of 32 takes made, kept) and drafted the fifth
  caroler (production log 15; `docs/cast.md` draft 3). The plates wait for the fifth caroler's sheet and are made again
  with five.

## 16. 2026-12-13 — The maintainer's take: the padlock pin

- **What:** "of the bunch I'd actually go with v3 s1227 -- it's the only one that has an open padlock. your pick has the
  collar go through it instead".
- **Why:** the agent had picked `cast_oss_lock_v2_s1227` for a plain lock body and an open shackle; in it the jacket's
  collar runs through the shackle, so the lock doesn't read as open.
- **Effect:** `cast_oss_pin_v3_s1227` is the reference for her sheet's hero (`config/picks.json`; `config/sheets.json`'s
  `pick` is now `cast_oss_pin`). Her identity text takes the pin's wording: "a small plain brass lapel pin on her left
  lapel in the shape of an open padlock, its shackle raised and swung open" (`docs/cast.md`). Her sheet's items are
  written (`scripts/sheets.py expand`: 13 sheet items and `cast_oss_v2`); they run when the experiments free the GPU.

## 17. 2026-12-13 — Try every option for the bass and the percussion

- **What:** after round 2 (production log 17), the agent offered two options each for the parts LongCat will not
  animate. For the bass: (a) the pilot sings the backing part and stays closed where only the bass plays, or (b) he hums
  with his lips closed, with a code-made breath puff on each bass note. For the percussion: (c) one more try, a beatbox
  made of real sung consonants placed on the drum hits, or (d) closed lips and a breath puff on each hit. It suggested
  (b) and (c), with (d) as the fallback. The human: "once you're done, try them all so I can compare".
- **Effect:** after the five-person plates, all four pairs on verse 2's plate (`verse_02_s1227`, the maintainer as the
  percussionist), one composite each: experiments `x3_v02_ac`, `_ad`, `_bc`, `_bd` in `config/verse_clips.json`.
  - The consonant drive is `audio/stems/derived/perc_syll.wav` (`scripts/proxy_drives.py perc_syll`).
  - The breath puffs are a Python prototype (`scripts/breath_puffs.py`) for this comparison; the film's breath clouds
    stay the brief's code layer at M5.

## 18. 2026-12-13 — Sleigh bells, for later takes

- **What:** "noting for later takes, don't stop now: someone needs to hold sleigh bells and potentially move them along
  with where they are in the stem (likely either or both of percussion or drums) -- probably Copilot since he's already
  doing the VP".
- **Note:** in the round-3 takes the vocal percussion is the maintainer's (decisions 12) and the pilot's part is the
  bass; which of them holds the bells is to confirm with the human. Where the bells are: a first look (6-12 kHz, 2 s
  windows) puts the percussion stem mostly above 6 kHz (its median share there -5.9 dB, against the drums' -14.5 dB,
  whose highs are likely the hi-hats); both are active through most of the song, with gaps at about 84-90, 108-116,
  184-192 and 262-274 s. To confirm by ear, then find the bells' own onsets for the hand's shakes.
- **Effect:** none yet; the bells (a plain strap of brass bells, no marks) join the prop list for the later plates and
  takes. The current work (the plates' face passes, the round-3 pick) goes on.

## 19. 2026-12-13 — The maintainer holds the sleigh bells

- **What:** "I mixed the two up; yes give the maintainer the sleigh bells".
- **Effect:** the bells are hers (human interventions 18): the vocal percussionist holds them, a plain strap of brass
  bells with no marks, in the later plates and takes, shaking with the bells' onsets in the percussion stem.

## 20. 2026-12-13 — The lanterns, one design, from a plate of their own

- **What:** "The lanterns are not the same in the plates (which need to be redone anyway to reflect the sleigh
  bells...) -- once you're able to start back up, these should probably be in a plate of their own too".
- **Why:** the nine five-person plates give the carolers square paper bags, round paper lanterns and cylinders, a
  different set in each.
- **Effect:** two prop stills, made alone like the sheets' heroes: `prop_lantern` (one handheld paper lantern design,
  lit) and `prop_bells` (the maintainer's strap of sleigh bells, human interventions 19). The verse plates are redone as
  version 3 with both as references: every caroler carries the lantern of the prop still, and the maintainer holds the
  bells in her other hand. The same lantern hangs in the pear tree later. The GPU waits for the other project's renders
  (production log 20).

## 21. 2026-12-14 — A closer look at the props

- **What:** on the seven picked version-3 plates: "look more closely at them: the lanterns are floating in some, and
  the bells are not consistent between takes".
- **Effect:** the picks looked at again at full size, hand by hand (production log 23): floating lanterns in six of
  seven, four kinds of bells, none the prop's. A prop pass (`scripts/prop_pass.py`) clears what is wrong and inpaints
  the prop's bells and the missing hands, region by region, before the face pass.

## 22. 2026-12-14 — "Copilot has two right arms"

- **What:** on verse 02 after its first prop pass: "no, now Copilot has two right arms".
- **Why:** the plate's own: the lead's hand holds his lantern just under the pilot's hand, both out of the same black
  coats, so the pilot reads as having two right arms. The agent's look at the props had not checked arms.
- **Effect:** every plate's hands and arms checked against their people (production log 23): besides verse 02's, two
  where an added hand made three (verse 09's twin, and its lead with a hand at the door edge) and two people with two
  lanterns. Each gets a region in the prop pass; checking every person's hands is now part of reviewing a plate.

## 23. 2026-12-14 — Hands without their arms

- **What:** on the nine prop-passed plates (production log 28): "Check the arms and hands -- there's still a few places
  where a hand was added without moving the rest of the arm".
- **Why:** the prop pass added hands at lantern handles inside masks around the hand only, so the person's arm still
  hangs at their side and the hand comes out of the coat with no sleeve to it. The agent's review checked that each
  hand had a sleeve near it, not that the arm bent to it.
- **Effect:** every arm traced from the shoulder, against the original plates: seven added hands with the arm left
  hanging (verse 02's twin, verse 04's twin and lead, verse 08's twin, verse 09's lead, verse 11's twin and ChatGPT)
  and two with no arm of their own (verse 05's lantern hand; verse 10's hand on the bells, whose arm is the one raised
  to the middle lantern). Each gets an edit region whose mask runs from the shoulder to the hand (production log 29).

## 24. 2026-12-14 — Hands in implausible places; the blending

- **What:** on the plates after the arm fixes (production log 29): "Better, but check the hands some more - some are
  in implausible locations, and some of the blending between takes is not very good".
- **Why:** the fixes checked that each hand had an arm, not where a person could hold a lantern from where they stand;
  and each region was looked at by itself, at the size of its crop, not for its seams in the plate.
- **Effect:** every hand judged against the body it belongs to, and every region's edge looked at in the plate at
  full size (production log 30).

## 25. 2026-12-14 — A new take of verse 05; the lead's bent arm in verse 04 and 08

- **What:** on the nine plates after production log 30, asked whether to keep verse 05's raised hands or make a new
  take of the plate: "Yes, new take. Verse 4 and 8 are also showing an impossibly bent right arm on the Claude standin
  and might need to be redone as well".
- **Why:** the prop pass moves a hand onto a lantern's handle inside a crop; in verse 04 and 08 it put the lead's right
  hand at his chest with no elbow between it and his shoulder (verse 04) or with the wrist folded back into his coat
  (verse 08), and the agent's review traced arms to their sleeves without asking whether the elbow could bend that way.
  Three approaches could not lower verse 05's hands without a new scene.
- **Effect:** verse 04, 05 and 08 made again as new versions of the plate whose prompts say how each person holds their
  lantern, and their takes reviewed arm by arm, shoulder, elbow and wrist (production log 31).

## 26. 2026-12-15 — The nine plates approved; keep going

- **What:** on the nine plates after production log 31 (verse 04, 05 and 08 made again): "much better, keep going".
- **Effect:** the nine picks stand (`config/picks.json`). Next in M3, the face pass on them: each caroler's head made
  again from their sheet hero and laid back inside their matte (production log 20's method, on the prop-passed plates;
  the faces are still the plates' own). The verse 05 maintainer's lantern and bells in one hand, and the back row's
  lanterns out of sight, stay as they are.

## 27. 2026-12-15 — Go ahead with the rest of M3; resend what needs review

- **What:** after the face pass on the nine plates (production log 32), asked whether to start on the rest of M3: "Yes
  go ahead, and also resend me what needs to be reviewed".
- **Effect:** the items waiting on the human sent again: round 3's four pairings (`review/m4/x3_v02_grid.mp4`,
  `x3_v02_grid_close.mp4`; options 1-4 = `x3_v02_ac`, `_ad`, `_bc`, `_bd`, the agent's suggestion 3), the nine
  face-passed plates (`review/m3/verse_plates_fp2.jpg`) and the licences (decisions 2). M3 goes on with the sets, the
  tree's states, the shirt and the nursery tag.

## 28. 2026-12-15 — Round 3 picked; the plates and the licences approved

- **What:** on the items sent again (human interventions 27): "Yes option 3 is good. They are reading as the same
  people. Licenses are correct."
- **Effect:**
  - Round 3: option 3, `x3_v02_bc`: the pilot hums the bass with his lips closed, with a breath puff on each bass note
    (b), and the maintainer mouths the drum hits as sung consonants (c) (decisions 14). The 13 verse clips can start.
  - The nine face-passed plates read as the same five people: they stand as the verse plates.
  - The licences: MIT for the code, CC BY-NC-SA 4.0 for the video and assets, confirmed (decisions 2).

## 29. 2026-12-15 — The shirt must read as sweat, not blood

- **What:** on the shirt's takes (`review/m3/shirt_takes.jpg`): "Careful with the shirt: many of those are reading as
  blood-soaked, not sweat".
- **Effect:** all four takes drew the stains dark brown to black; the pick (s1225) had already been recoloured in code
  to a deeper shade of the shirt's own blue (production log 33). On a closer look its small scattered drops below the
  chest still read as spatter, a blood cue: healed from the cloth round them, leaving only the damp patches on the
  chest (production log 34; `review/m3/shirt_s1225_fix_close.jpg`). Every later shot of the shirt (D5, S1 at M4) is to
  be checked for brown or red stains and for spatter.

## 30. 2026-12-15 — More pit stains

- **What:** on the shirt with the chest patches only (human interventions 29): "Not quite, it needs more pit stains for
  it to properly read as it".
- **Effect:** pit stains added in code under both arms, joining the chest patches (production log 35;
  `review/m3/shirt_s1225_fix_close.jpg`: the take, the chest-only pick, the pick with pit stains, at 1:1 and at the
  frame's size). For the human to look at again.

## 31. 2026-12-15 — The shirt's pit stains approved

- **What:** on the shirt with pit stains (human interventions 30, production log 35): "Pit stains are much better now".
- **Effect:** `shirt_s1225_fix` stands as the shirt (S1, D5). Its shots at M4 are checked for the same: blue damp
  patches with pit stains, no brown or red, no spatter.

## 32. 2026-12-15 — G1f falls onto the roof; the masks; the lead split; snaps

- **What:** on the M3 sheet and the 13 verse clips (production log 39; `review/m3/sets_m3.jpg`,
  `review/m4/verse_clips_reel_send.mp4`):
  - "Stills: G1f shows the tree growing through the roof, not falling onto it like the brief asks".
  - "The video's masks aren't quite right in some spots": TM08 (v02_open), "the maintainer on ChatGPT's standin shows
    ghosting, and Gemini's standin shows ghosting behind her"; TM13 (v04_open), "Copilot's standin shows motion behind
    him, potentially from being cut out from a completely unrelated take"; TM20 (v06_open), "the maintainer has
    ghosting behind her"; TM30 (v08_open), TM49 (v09_shout), TM54 (v10_open) and TM68 (v12_shout), behind Claude; TM62
    (v11_open), "Gemini's, Copilot's, and ChatGPT's lanterns".
  - "TM20: the lead audio should be split between different singers rather than giving it all to the Claude standin,
    like an actual group would do in an arrangement".
  - "Check for snaps in the drums/percussion stems - at least one person should be visibly snapping for these".
  - Then, while the agent was looking: "you might need to do some motion tracking on the clips to get the masks right".
- **Why:** G1f v3 drew the porch roof's edge in front of the trunk's upper limbs, so the trunk rose behind it. The
  agent's first look at the masks found each face take's background sliding against the base take's (up to 12 px on
  verse 8's lead), so the background that comes with each person's matte moves on its own; and the mattes kept the
  other people out of a take's reach but not the lanterns they hold.
- **Effect:** M3 and M4 are not approved yet; decision 15 (the shouts) is still open. G1f made again; the composite
  reworked (each take aligned to the base, the base's own background behind each person, the other carolers' props
  kept out); verse 6's lead line shared out among the carolers; the drum stems checked for snaps.
