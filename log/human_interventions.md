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

## 33. 2026-12-16 — The human's own snaps drive ChatGPT's hand; composited arms dropped

- **What:** on ChatGPT's standin snapping in verse 8's and 9's openings (production log 41):
  - On the takes where LTX-2.3 raised his hand by itself: "uh none of these are reading as snaps". Asked what to do,
    the human filmed their own snaps: "I filmed a snap for you to drive the generated hand - it's at
    ~/Downloads/20261216_083855-clean.mp4. Handheld selfie camera only unfortunately, but you might be able to
    register using my face and/or the chalkboard behind me. Snaps start at ~6s, and correlate to the snaps at ~3:54 in
    Suno's unedited take."
  - "Sugar Push may have some useful research into getting generated hands -- check there".
  - On the hand matte of that clip, made with the human's face greyed out: "that's mask is still covering my hand a
    bit"; then, on the first guided take: "I see the problem -- the angles are far too different for them to match
    correctly".
  - "Refilmed. See ~/Downloads/20261216_090807-clean.mp4 instead. Snapping starts roughly at 3 seconds (might want to
    skip the first one or two to find where the view and focus are stable)." And: "(don't worry too much about my face
    leaking into anything committed; I've already done a face reveal on the channel)".
  - On take snap_h (`review/m4/snap_h_v08.mp4`): "no, he has two thumbs in this take. maybe try different hand angles
    that more closely match my videos? the snaps should match the audio."
  - On take snap_i (`review/m4/snap_i_v08.mp4`): "Yes, but the hand is positioned weirdly relative to the jacket - it
    looks like his arm is absurdly short".
  - On the snap_j start stills (the hand lower, a forearm rising straight up his side): "From the stills, the angle
    still
    seems a little harsh"; on the elbow-out stills at FLUX.2 denoise 0.75 (`review/m4/snap_start_lean_picks.jpg`): "None
    of them drew right unfortunately but the geometry would otherwise make sense"; on the arm redrawn at 0.85-0.95
    (`review/m4/snap_start_arm_picks.jpg`): "Much better, but it still needs to re-angle the upper arm too, which would
    expose the background behind him a little".
  - On take snap_j5 (`review/m4/snap_j5_v08.mp4`): "Much better placement and hand wise, but the arm is too narrow".
  - On take snap_j6 (`review/m4/snap_j6_v08.mp4`, from start frame 1 of `review/m4/snap_start_wide_arm.jpg`): "Much
    better, just clean up the masks around him and Gemini".
  - On snap_j7 (`review/m4/snap_j7_v08.mp4`, `review/m4/snap_j7_masks.jpg`: the same take, composited with the band to
    those in front closed): "There's a little of his sleeve left over next to his torso".
  - On snap_j8 (`review/m4/snap_j8_v08.mp4`, `review/m4/snap_j8_arm.jpg`: a new start frame and take, the forearm
    running out to an elbow behind the back of Gemini's head and the night below it): "Now it's reading as disconnected;
    just go back to the previous one and keep going for now".
  - On verse 9's snapper, snap_q3 (`review/m4/snap_q3_v09.mp4`, `review/m4/snap_q3_arm.jpg`: verse 8's arm and hand, his
    crop scaled so that his head is verse 8's size, the elbow rounded and in the open): "No, the size is way off
    compared to his other arm and it's also reading disconnected".
  - On snap_r (`review/m4/snap_r_v09.mp4`, `review/m4/snap_r_arm.jpg`: the arm at his own arm's size, from the shoulder
    seam to an elbow at his waist, the hand at his chest; start frame `review/m4/snap_r_start.jpg`): "much better, but
    check the masks especially to the right of him and the background layer below him".
  - On the mask fixes (`review/m4/snap_r_masks.jpg`, `review/m4/snap_r_masks_v09.mp4`): "I don't think this approach of
    re
    compositing the arm is working at all, they've all looked unnatural to some extent. It's probably worth just
    remaking
    the plates with the arm in the right place to begin with and try again. How many cuts need this?"
  - Answered: two cuts, TM30 (verse 8's opening, 9 snaps; its last two in "eight hours a-waiting", G8's words, so TM30
    runs to its clip's end) and TM46 (verse 9's, 15); the other 47 of 71 snaps fall on shots with no carolers. Asked
    whether to draw his raised arm into the existing plates rather than make fresh ones: "Yes go ahead"
    (production log 41: the snap plates).
- **Why:** LTX-2.3 alone raised an open palm or held a pinch that never flicked. The first clip showed the back of the
  hand at the chest, which the guide turned 90 degrees to fit beside his face. snap_h started from a still whose hand
  was a side-on pinch and LTX made up a digit between it and the guide's front-on hand. In snap_i the hand sat beside
  his cheek with its sleeve running sideways into his shoulder, so no forearm fitted between them. The composited arms
  that followed (snap_j to snap_r: a sleeve painted into a start frame, redrawn by FLUX.2, laid over the plate) were
  too narrow, disconnected, the wrong size or ragged round their masks, one after another.
- **Effect:** the human's footage is reference only and stays out of git (`assets/human/`, git-ignored); only their
  hand's edges and matte reach a take, as an IC-LoRA guide (scripts/snap_guide.py). Their face is no longer greyed
  before SAM. The snaps are retimed onto the clicks in the drum and percussion stems (timing/snaps.json). snap_i
  read as a snap. snap_j7 (snap_j6's take with the band to those in front closed) went into verse 8's opening as
  the human's "keep going for now"; verse 9's composited arm (snap_q to snap_r) never went in. Then composited arms
  were dropped altogether: his arm is drawn into the plate (human interventions 34; production log 41).

## 34. 2026-12-16 — The snap plates; verse 8's arm drawn again; both openings switched

- **What:** on the snap-plate clips, his raised arm drawn into verse 8's and verse 9's final plates by FLUX.2
  (`review/m4/snapplate_v08.mp4`, `snapplate_v09.mp4`, `snapplate_frames.jpg`; production log 41): "The arm is merging
  into the torso in the verse 8 take..."; and, while the second arm was being drawn: "Like I said earlier: the verse 8
  clip has the arm merged into the torso". On the second verse 8 arm (`review/m4/snap_plate_v08_arm2.jpg`, the clip
  `review/m4/snapplate_v08.mp4` on LTX seed 1226, `snapplate_v08_frames.jpg`), asked whether to switch the verse 8 and
  verse 9 opening clips (TM30, TM46) to the snap-plate versions: "Yes, and keep going".
- **Why:** the first verse 8 arm (snap_arm s1228) rose out of his coat front in the coat's own camel, with no edge or
  shadow against his body, so it read as a cuff on his coat; LTX softened it further.
- **Effect:** verse 8's plate redrawn (snap_arm2 s1226: the forearm across his coat with its own outline, cuff and
  shadow, the elbow low behind Gemini's shoulder), its clip made again; `v08_open` and `v09_open` now take the snap
  plates and the snapper (`config/verse_clips.json`); the composited-arm takes and the superseded composites archived.

## 35. 2026-12-17 — Check the masks throughout

- **What:** on the reel, the mask sheet (`review/m4/masks_before_after.jpg`) and the G1f sheet, sent with the 12 px
  correction and the open approvals (production log 42): "Check the masks throughout".
- **Why:** the before-and-after sheet showed only the twelve spots flagged by eye; the masks between them had not
  been checked frame by frame, clip by clip.
- **Effect:** `scripts/mask_scan.py` (new) checks every frame of the 13 clips for edges the composite has that
  neither the base nor any take laid there has; the faults it found came from the fills behind the faces, whose
  rules were mended, and every clip was composited again (production log 43).

## 36. 2026-12-17 — Generate the rest of what can be generated

- **What:** after the mask check (production log 43): "After that's done/once the GPU is idle, generate the rest of
  what else can be generated at this point".
- **Why:** M4's verse clips were done; the cut list's other generated shots (the sets, the pear tree's states, the
  gifts G2 to G12, C1, the arrival, the doors, the coda, the interlude's reader) had no stills or clips yet.
- **Effect:** every generated shot the verse clips do not cover, as FLUX.2 stills and then LTX-2.3 clips (decisions
  20; `docs/shots.md`; production log 44). The agent picks the takes for the human at M4.

## 37. 2026-12-17 — A rough cut with what there is

- **What:** after M4's other shots (production log 44): "I know I still owe you audio: make me a rough cut with what
  you have, marking what needs to change".
- **Why:** the human's audio edit of the Suno take (cuts, rests, holds, overdubs) is still to come, and every
  generated shot now has a pick.
- **Effect:** rough cut 1, on the take as it is, with the marks for the audio edit, the code to come at M5, the
  human's calls and the gaps (decisions 21; production log 45; `review/m5/rough_cut_v1.mp4`).

## 38. 2026-12-17 — The B-roll varied

- **What:** after rough cut 1 (production log 45): "Suggest other variations on the B roll for the non-singing shots
  so there's less visual repetition as the song repeats lines". The agent suggested, gift by gift, states that build
  through the year, a porch that keeps the year, a different caroler catching the post-mortems and hanging a lantern
  each verse, a few reverse angles, and layers in code (about 40 new shots, 3 to 4 hours of GPU, it estimated); the
  human answered "Go ahead and make them all".
- **Why:** rough cut 1 played each gift from one clip, mostly from the same in-point: G2 and G3 came back seven times,
  G4, G6 and G7 five, and D9, D10 and D12 were cut from the same two door clips as the verse 8 storm (29 cuts).
- **Effect:** decisions 22; the variations' stills and clips (production log 46) and rough cut 2 (production log 47).

## 39. 2026-12-18 01:41-01:42 (file times) — The audio cut; notes on rough cut 2

- **What:** the human's edit of the Suno take and its stems, then notes on rough cut 2 (production log 50):
  - "New audio cut is in ~/Downloads/twelve-months-cut.wav (still needs the postfilter). Corresponding stems are in
    ~/Downloads/twelve-months-cut-stems. I did not lengthen the intro, as that is a viewer retention risk, so the shots
    that were supposed to go there will need a new home. I also left the mini-storms alone as they were already mostly
    aligned, and the shushing carries the policy change. I also left the generated "uptime" alone at the end. Since I
    don't have any of my own audio in here now, the shot of me recording is also no longer necessary. I did add the hard
    cuts (with reverb throws so they read as intentional) as well as shorten the big storm."
  - Video notes: "The audio needs to start immediately with the video -- anything else is also a viewer retention
    risk. This means that the title card will need to be over footage."; "TM05: the singers are all too tall relative
    to the house, and step on an imaginary step"; "Many of the shots are far too static: TM06, TM07, TM11, TM18,
    TM26"; "TM12 is frozen at the beginning"; "Check masks throughout, but particularly: TM15, TM20, TM68"; "TM19:
    where is that lantern going"; "TM20: don't give the line to Gemini, the voice doesn't match the singer. maybe
    Copilot?"; "TM61: lantern hanging in thin air".
- **Files** (copied to `audio/cut/`, git-ignored, in the manifest): `twelve-months-cut.wav`, the Logic master, 48 kHz
  stereo f32, 283.91 s, sample peak −1.04 dBFS, −13.9 LUFS, sha256 `a6740129…`; `stems/` the eight stems Logic
  exported (lead and backing vocals, drums, bass, guitar, keyboard, percussion, synth), AIFF 48 kHz stereo s16,
  281.94 s each. Suno's other four stems (strings, other, brass, woodwinds) are not among them.
- **Why:** M1's edit (the brief: cuts, rests, holds, overdubs), done by the human in Logic; no overdubs: the take's
  own voices throughout, Suno's "uptime" included.
- **Effect:** M1 resumes: the post-filter, the edit mapped against the take (`timing/edit_map.json`), the cut list
  retimed. TM83 (the overdub session) is retired; TM79 keeps Suno's voice; D9, D10 and D12 keep the take's shouts
  (their AUDIO marks closed). The intro stays as the take has it (10.2 s), and the audio starts on the first frame.
  The video notes: production logs 51 on.

## 40. 2026-12-18 — Rough cut 3 approved but for the masks, TM08's lanterns and the month cards

- **What:** after rough cut 3 (production log 53) and the agent's offer to fix the mask spots left in TM66, TM49,
  TM30, TM58 and TM08 by re-compositing those clips and rendering again: "yes, then keep going. also check the
  lanterns at TM08. put the month titles at the bottom so they don't cover the singers' faces. it's otherwise good".
- **Why:** the month's card (the verse card, "JANUARY / 2 incidents") was drawn near the top of the frame, over the
  faces in the shots facing the door (TM66's December over the pilot's).
- **Effect:** production log 54: the five clips' masks, TM08's lanterns, the cards at the bottom
  (`scripts/rough_cut.py`), rough cut 4; then M5 goes on.

## 41. 2026-12-18 — The sibling projects' trackers

- **What:** while the agent was writing a tracker for the cut's lettered surfaces (`scripts/track_surfaces.py`, not
  yet run): "you might also want to see the trackers from the sibling projects - particularly Effective Immediately
  and Ever Present".
- **Why:** both pinned code-drawn screens onto moving footage, and Ever Present's notes record what failed there (KLT
  and rigid trackers that drifted and warped; aliasing, then blur, in the composite).
- **Effect:** production log 54: the tracker rewritten on their method before its first run (ECC homography to one
  reference frame, warm-started, outliers dropped and interpolated, zero-lag smoothing; the composite's area
  prefilter, bicubic warp and occluders kept on top). Both read, neither changed.

## 42. 2026-12-18 — Rough cut 4 accepted; fact cards for each incident

- **What:** after rough cut 4 (production log 54): "eh good enough, keep going. I'd also like this one to have fact cards
  for each incident (the first time they come up)".
- **Why:** the cut showed each month's name and GitHub's count, but not what happened: the brief's fact cards (one
  per line, in verse order) were not yet on screen.
- **Effect:** production log 55: the brief's fact cards on screen where each line is first sung; then M5's code
  layers go on.

## 43. 2026-12-18 — The interlude's lessons in GitHub's words; the target checked for a weekend release

- **What:** after rough cut 5 (production log 55): "Doesn't GitHub or Microsoft have a statement to the effect of the
  interlude's lessons that could be referenced here? Check the facts as they are regarding the target and the November
  report. The current plan is to release this at some point this weekend (the weekend before Christmas)".
- **Why:** the interlude ("Lessons. Retry limits. Retry budgets. Timeouts. Availability, then capacity, then
  features.") had no card; the end cards were drafted before the November report came out.
- **Effect:** production log 56: the interlude's card quotes GitHub (the Aug 17 post; every monthly report since May);
  GitHub's statements on the target read again, newest first; the end cards set for a release before January (the
  brief's branch C), the second one corrected to the November report (decisions 26).

## 44. 2026-12-18 — Carol cards that blow away; other serifs; the lettering's jumps; TM75 nearer the tree

- **What:** after rough cut 6 (production log 56): "Keep going. Let's make all of the cards (title, facts, etc.) look
  like actual carol cards that blow away in the wind when they're done. It mostly just needs to be opaque, have shadow,
  square corners (not rounded), and have the animation. Suggest other serif fonts that could work for this -- this one
  seems a bit overused in this space. Also double check the composited text: it's jumping between positions in some
  cuts (particularly bad at TM02). Make TM75 start closer to the tree so that there's more time for the tag to be
  visible."
- **Why:** the cards were rough placeholders (translucent, rounded, DejaVu Serif); the words on the surfaces jump in
  some shots; TM75's tag shows for only the tilt's last moments.
- **Effect:** production log 57.

## 45. 2026-12-18 — Wind in the largest gaps, and under the end cards

- **What:** after rough cut 7 (production log 57): "Generate some wind sounds in code for use in the largest inserted
  gaps", then, while that was under way, "(also for the end cards)".
- **Why:** the hard cuts' silences (the human's audio cut, human interventions 39) and the end cards play over
  nothing; the cards now blow away in a wind that makes no sound.
- **Effect:** production log 58: wind made in code (`scripts/wind.py`, `config/wind.json`) for the two largest
  inserted gaps (TM40, 3.9 s at 144.75 s; TM74, 3.2 s at 267.82 s) and under the end cards (TM81), a gust for each
  card that blows away; mixed under the master in rough cut 8 (decisions 28: the brief keeps the flashlight click as
  the only sound effect and the end cards in silence).

## 46. 2026-12-18 — The wind after the post-filter; more overlap with the song

- **What:** after rough cut 8 (production log 58): "This is probably best added after the fact, the way you did it, so
  that the postfilter doesn't mess it up (this has plenty of stereo and is likely to). Make it so that it overlaps with
  the track a little more in both directions (but particularly when the song comes back in) so it doesn't sound pasted
  in"
- **Why:** each passage started at the gap's hard cut and stopped before the song came back, so it sat in the gaps
  like a patch.
- **Effect:** production log 59: the wind stays out of the post-filter, mixed after it (decisions 28); each passage
  starts under the outgoing music and runs on under the returning song for 2.6-2.8 s, ducking under the master so it
  backs off under the singing and the spoken lines and opens in their pauses (decisions 29).

## 47. 2026-12-18 — What's left before the full render; the audit prompt

- **What:** after rough cut 9 (production log 59): "much better -- what's left prior to the full resolution render?
  IIRC I still need to run the audits (which could end up changing the contents of the cards) -- make the audit
  prompt"
- **Why:** M6: the audits come before the cards are locked and the full-resolution render.
- **Effect:** production log 60: the closing cards checked against their sources and drafted
  (`config/closing_cards.json`), the audit prompt generated (`docs/audit_prompt.md`) for the human to run in the other
  labs' apps; decisions 30.

## 48. 2026-12-18 — The creator's Microsoft start, against Ballmer's tenure

- **What:** asked whether they started at Microsoft before Steve Ballmer stepped down as CEO (February 4, 2014): "No,
  but I had already accepted the offer for my position by then"
- **Why:** the video echoes Ballmer's chant and hangs his shirt by the door; the disclosure names the creator's years
  at Microsoft (2014 to 2017).
- **Effect:** production log 61: the audit prompt's Step 0 says so, and its check 8 asks the auditors whether the
  disclosure card should. The card's draft is unchanged.

## 49. 2026-12-18 — Shorts, to be audited too

- **What:** "Oh also suggest some shorts (these will need to be audited too)"
- **Why:** the Shorts go out with the video, each without its disclosure and fairness cards.
- **Effect:** production log 62: six Shorts proposed (`config/shorts.json`), each in the audit prompt with what it
  shows and what it loses alone, and a check of their own; decisions 31. The human picks which to make.

## 50. 2026-12-18 — The audits are in

- **What:** "Audits are in, see ~/Downloads/twelve-months-audit-*.md"
- **Done by the human:** ran `docs/audit_prompt.md` (as of production log 62) in three other labs' apps: ChatGPT
  (OpenAI; web access; then rough cut 9 attached), Copilot (Microsoft; web access; no video) and Gemini (Google; no
  web access; then rough cut 9 attached).
- **Done by the agent:** production log 63: the three filed verbatim in `log/audits/`, their claims checked at the
  sources, a triage written (`log/audits/2026-12-18_m6_triage.md`). Nothing in the video, the cards, the Shorts or the
  configs is changed: the human rules on the triage first, as in Chapter One.
- **Why:** M6; "any audit finding Claude rejects goes to the human".

## 51. 2026-12-18 — The rulings on the audit triage; the audio cut again

- **What:** on the triage's matters (`log/audits/2026-12-18_m6_triage.md`): "A: go with ChatGPT's suggestion"; "B: keep
  and add the Ballmer line"; "C: yes, add the fairness card"; "D: yes, drop agents_on"; "E: updated audio placed in
  ~/Downloads, same places as at initial import. I adjusted the timings of the both the suggested cut and also the
  final one, and slightly modified the processing."; "Row 6: yes, do this".
- **Read as** (the agent's reading): every "take up" row of the triage is approved as proposed. A: the third end card
  is ChatGPT's "Target status: no newer update found (Dec 18, 2026)", dated again on the release-day check. B: the
  shirt stays in the video and the Shorts, with the Ballmer line in the descriptions. C: the fairness card goes on
  screen after the disclosure. D: the Shorts are storm, deadline, available, five_hundreds and doesnt_count. E: a new
  Logic export of the cut and its eight stems (`~/Downloads/twelve-months-cut.wav`, `twelve-months-cut-stems/`), with
  a longer silence after "a-fail-" (TM65) and after "pear-" (TM74). Row 6: the disclosure says the 4% is a share of
  commits, not a measure of GitHub's load.
- **Effect:** production log 64 (the audio); production log 65 (the cards, the closing cards, rough cut 10).
- **Why:** M6.

## 52. 2026-12-18 — The release: TM82 cut, the marks accepted, 1080p, a release on December 19

- **What:** "Let's cut TM82." "I'm calling the marks good at this point." "For the full-resolution render, let's do
  the 1080p upscale. I'm good with the font that's in the preview renders. The Suno plan does allow release." "I'm
  going with a release tomorrow (December 19)." "Clarify what you're suggesting regarding the closing cards".
- **Read as** (the agent's reading): TM82 retires (no screen recordings); every mark of rough cut 10 is accepted as it
  stands, the nine CODE marks included (the effects not yet made are not made: breath clouds, the envelopes' marks,
  G6's half-light, the lanterns' flashes, the eleventh box, the lanterns going out; TM65's text and the end cards as
  they are), and the closing cards play in silence (TM84's CHECK); the release at 1920x1080 from the 720p clips; the
  cards' faces as in the review renders, so no move to Remotion (decisions 24); the human's Suno plan covers
  releasing the cover; the release on Dec 19, 2026.
- **Effect:** production log 66 (the release render); the closing cards' clarification in the reply.
- **Why:** M6.

## 53. 2026-12-19 — The credit keeps its tools; the end card dated Dec 19; the licence; the title; thumbnails, Shorts, upscaling

- **What:** "1. Keep the tool list. Also put a link to this repository. 2. Re-date it for tomorrow. I'll check it for
  release. (Also clean up the repository for release, including the sources this relies on so I can manually check
  those as well.) 3. I will make it public prior to release. 4. License is good. 5. Suggest some other thumbnails: I
  want one that has both the carolers and the downed tree (may need to composite them together or regenerate since
  they never actually appear in the same shot). I'm probably going to go with "The Twelve Months of (GitHub) Outage"
  -- more clickable as that's what the video actually delivers 6. Make me rough cuts of the shorts for now." And:
  "This is turning out rather soft due to the upscaling -- based on how it looks, I assume you're using bilinear
  filtering? Suggest some other options for upscaling that could work better -- perhaps local AI upscaling models?
  This will need to be run prior to any compositing and pan/zooms so the end result is as crisp as possible"
- **Read as** (the agent's reading): the credit keeps its tool list and gains a line linking the repo; the third end
  card reads "(Dec 19, 2026)", the human checking GitHub's blog and status page before release; the repo made ready
  for release (README, the sources as a list to check by hand); the repo public before release (the human); the
  licences confirmed (decisions 2: CC BY-NC-SA 4.0 for the video and assets, MIT for the code); the title "The Twelve
  Months of (GitHub) Outage" on the title card, the credit and the thumbnails; thumbnail candidates with the carolers
  and the fallen tree together; rough cuts of the five Shorts; upscaling options, an AI upscaler run on the sources
  before any code layer, pan or push-in.
- **Effect:** production log 67.
- **Why:** M6.

## 54. 2026-12-19 — The thumbnail with only the carolers; the credit's "No cloud video models"; the power card

- **What:** "hm, if that's the size, the carolers are going to be way too small to be legible on the thumbnail, but if
  they become bigger, then they cover the tree. Yeah, that's not going to work. I'll stick with the one with just the
  carolers -- the characters themselves sell it." And: "oh for the tools card: add something to the effect of "No
  cloud video models were used" in bold after the 5090 sentence. This one could also use the power disclosure on the
  card immediately afterwards -- copy Ration's format for this, but use cubic feet of natural gas instead of BTU"
- **Read as** (the agent's reading): the thumbnail is `thumbnail_door` (the carolers at the door, TM65's frame); the
  front-facing still with the fallen tree (`thumb_front`) is dropped and its remaining takes stopped (two made, kept
  as rejects); the coda thumbnails stay candidates the human didn't take. The credit's tools line ends with a bold
  "No cloud video models were used."; a new card after the credit, TM84a, is Ration Your RAM's power card (its
  columns, its rows by purpose, its total, its headline and note) with cubic feet of natural gas for BTU; the release
  is rendered again.
- **Effect:** production log 67.
- **Why:** M6.

## 55. 2026-12-19 — The upscaled release at 1440p; its power on the card; the repo pushed

- **What:** "go ahead with your recommendation. log the power and put it in the end card too. also prep the repo and
  push now so I can inspect it while it's running"
- **Read as** (the agent's reading): the agent's recommendation (production log 67's report): every source the cut
  reads upscaled x2 with SeedVR2 before any code layer, pan or push-in: 3B for the sets and B-roll, the 7B sharp model
  for the lip-synced verses, the face takes laid over them at their own resolution rather than sharpened through the
  composite's seams, every face checked again; the picture made at 2560x1440 with every code layer scaled to it, and
  the release uploaded at 1440p, an evening release. The upscale's energy logged like every run and counted on the
  power card (TM84a) in a row of its own. The repo as it stands pushed to its private GitHub remote now (main), so the
  human can read it while the upscale runs; pushed again as the work lands.
- **Effect:** production logs 68 on.
- **Why:** M6.

## 56. 2026-12-19 — The series card at the end; the wind under the end cards

- **What:** "Also put a "Derivative Work" card at the end following the others, and make the wind go throughout the
  end cards (emphasizing the wind energy point)"
- **Read as** (the agent's reading): after the last closing card, a card of the series, as the series' other videos
  end (Ration Your RAM, (Not) Immediate and Widespread, Chapter One: the name "Derivative Work" and the two addresses
  under it, youtube.com/@DerivativeWork and github.com/Derivative-Work), set in this video's look, a carol card that
  lands and blows away like the others; the wind, which stopped as TM81's end cards left, runs on under every closing
  card to the end, up under the power card, whose headline is "... kWh of wind energy". Release candidate 6.
- **Effect:** production log 77; decisions 38.
- **Why:** M6.

## 57. 2026-12-19 — A distant carillon under the end cards: options, then a test

- **What:** "The cards are dragging. I'm thinking about having a distant and quiet carillon bells version in the
  background under the wind. Suno doesn't seem to be able to generate this convincingly. Suggest options to generate
  this based on the track -- I particularly want to have the "DEVELOPERS" storm represented here (which obviously
  won't be in any existing arrangements)." Then, on the agent's options (the notes from the take and the bells made in
  code, recommended; the same notes as MIDI on a sampled carillon; the storm's own audio ringing tuned resonators; AI
  audio models, not recommended) and its draft of where the bells would fall on the cards: "yes try the 20-second
  test"
- **Read as** (the agent's reading): a short sound test of the recommended route (one bell, a phrase of the tune and
  the storm), as a file to hear, not yet in the release.
- **Effect:** production log 78.
- **Why:** M6.

## 58. 2026-12-19 — The carillon: a carillonneur's arrangement, the storm minor; the holds shorter

- **What** (on the test, production log 78): "Sound is fine, as is distance. The arrangement could use being more like
  a carillon player would actually do: arpeggios and vamps instead of repeated notes, more space so there's less mud
  if listened closer to the bells, etc. Yes make the storm go minor. Let's also shorten the holds - maybe half or a
  third what they are now"
- **Read as** (the agent's reading): keep the bells' sound and distance; arrange the whole end for the carillon as a
  player would (the tune over broken chords and a light bass pattern, few low bells, rests between phrases), the
  storm in F minor; the closing cards held half as long (the agent's pick in the range given: decisions 39); the
  bells under all the end cards, as the plan the agent drafted with the options; release candidate 7.
- **Effect:** production log 79; decisions 39.
- **Why:** M6.

## 59. 2026-12-19 — The bells louder

- **What** (on the preview of the end with the new arrangement and the halved holds): "much better, just make it
  louder"
- **Read as** (the agent's reading): the arrangement as it is, the whole carillon up a clear step against the wind; the
  agent's pick, 6 dB (the storm's loudest 100 ms from -38 to -32 dB(A)), the sections' balance kept.
- **Effect:** production log 79.
- **Why:** M6.

## 60. 2026-12-19 — Playable arpeggios, the storm ringing out; the bells louder again

- **What** (on the louder preview): "hm after listening more closely: those arpeggios are *way* too fast to be
  playable on a carillon, and don't cut it out immediately for the wind storm"; then, while the agent worked: "also
  make the bells even louder" (the app's reply in the agent's voice, which the human read: another 6 dB, the storm's
  loudest moment from -32 to -26 dB(A), the sections' balance kept).
- **Read as** (the agent's reading): every figure at a speed one carillonneur's hands and feet can play (the storm's
  sixteenths, sweeps and trill, and the chant's sixteenths, were not); bells can't be damped, so where the song cuts
  out the player stops and the bells ring on into the wind; the whole carillon 6 dB up again. The render of candidate
  7 then running (3 minutes in) was stopped, so as not to finish a candidate with the old bells.
- **Effect:** production log 79; decisions 39.
- **Why:** M6.

## 61. 2026-12-19 — Candidate 7 for the upload; the subtitles; the Shorts legible

- **What** (on candidate 7, its end at 480p and the send copy): "* rc7 is good to go (still need to go through the
  sources before making public) * Make the subtitles file * Reformat the shorts so the text is legible -- see Chapter
  One's implementation, which handles separated cards"
- **Read as** (the agent's reading): the M6 gate is passed on candidate 7
  (`renders/final/twelve-months_1440p_rc7.mp4`), the human still to tick `docs/sources.md` before the repository is
  made public; an SRT of the lines as sung, as Chapter One's (`subtitles/`), for the upload; the Shorts made again
  with their words out of the 16:9 frame and drawn at the Short's size, as Chapter One's Shorts set the card under the
  picture (`../chapter-one/remotion/src/Shorts.tsx`), the sung line as a caption as there too.
- **Effect:** production log 80; decisions 40.
- **Why:** M6, the release.

## 62. 2026-12-19 — The YouTube metadata in METADATA.md

- **What:** "put the youtube metadata in METADATA.md, like the others"
- **Read as** (the agent's reading): an upload sheet at the repository's root, as the series' other projects have
  (Chapter One's `METADATA.md` and the `scripts/metadata.py` that writes it read for method): the main video's file,
  thumbnail, captions, title, description, tags and settings, and each Short's file, title and description, from the
  files they are made from, with what is left before the upload.
- **Effect:** production log 81.
- **Why:** M6, the release.

## 63. 2026-12-19 — The sources read: the facts check out

- **What:** "read through the sources, the facts check out"
- **Read as** (the agent's reading): the human has read the pages behind every claim in `docs/sources.md` and found
  them to hold, the check asked for before the repository is made public (human interventions 53 and 61). Nothing to
  change in the video, the description or the Shorts. The list's boxes stay empty, for any reader to tick.
- **Effect:** production log 82.
- **Why:** M6, the release.

## 64. 2026-12-19 — Nothing new from GitHub; the repository public; the video public

- **What:** "Nothing new on the blog and status page. Repo is public, video is uploaded and public. YouTube URL is
  https://www.youtube.com/watch?v=27sTzfIRxZI"
- **Read as** (the agent's reading): the human checked GitHub's blog and status page on Dec 19 and found nothing
  newer, so the third end card (dated Dec 19) stands and the release is not rendered again; the human made the
  repository public and uploaded the main video, now public (YouTube gives its title as "The Twelve Months of
  (GitHub) Outage: GitHub's 2026 as a Christmas Carol", METADATA.md's title 2). The link goes in the README and the
  Shorts' descriptions; the Shorts are still to be uploaded.
- **Effect:** production log 83.
- **Why:** M6, the release.

## 65. 2026-12-19 — The About box and a draft v1.0 release

- **What** (on the agent's question, "Want me to fill in the repository's About description and set its website to
  the YouTube link, and draft a v1.0 GitHub release for you to publish?"): "yes, go ahead"
- **Read as** (the agent's reading): the repository's description and website set (refused: the agent's token has no
  access to repository settings, so the human pastes them); a release v1.0 made as the series makes them (Chapter
  One's `scripts/release.sh` and `docs/release_notes.md`), left as a draft for the human to publish.
- **Effect:** production log 84; decisions 41.
- **Why:** the release.
