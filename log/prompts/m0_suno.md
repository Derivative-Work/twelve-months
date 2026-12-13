# M0: Suno take (run by the human)

Clip `f6f18945-fb02-407d-be18-349db9aaa961` ("The Twelve Months of (GitHub) Outage" on Suno),
https://suno.com/s/fPalGrY80AwQdbp7, created 2026-12-13T02:59:48.681Z, updated 03:13:11.903Z, `batch_index` 0.
Record: `docs/suno/clip.json`. Lyrics as pasted: `lyrics/as_pasted.txt`.

## Settings

Model v6 (`chirp-hawk`), task `cover` of Suno's public seed "The Twelve Days of Christmas" (clip
`2d29eab3-1a63-455d-90a4-f3aad762a1cc`, by `suno`; attribution type `remix`), not instrumental, 283.6 s. Slider
`aug_creativity` 1; `is_max_mode` true; no `style_weight` or `weirdness` in the record. No seed is exposed. Stems
available (`has_stem`). Suno's display tags: "pop, a cappella". Not public. The record carries no ownership field
(Chapter One's carried "subscribed").

## Style prompt as the record has it (verbatim, `metadata.tags`)

```
Modern pop a cappella, holiday a cappella, 110 bpm punchy bright groove; bright male tenor lead with crooning legato phrasing, falsetto runs and layered octave doubles, five-part close harmony; glossy studio production with heavy vocal compression, transparent pitch correction and wide stereo vocal stacks; deep sub-bass vocal bass, crisp beatbox kick and snare, mouth sleigh bells and hi-hats, layered “doo” and “dm” backing syllables, stacked vocal pads and swells, vocal brass stabs, tight cutoffs and a big final-verse lift.
```

## Exclude styles as the record has them (verbatim, `metadata.negative_tags`)

```
piano, organ, strings, orchestra, synth, guitar, live drums, choir hall reverb, operatic vibrato, church choir, gospel, barbershop, doo-wop, EDM drop, trap hi-hats, audible autotune, lo-fi
```

## The brief's style prompt (v1.0, rev 79), for comparison

```
modern pop a cappella, all-vocal arrangement, no instruments, holiday a cappella, five-part close harmony, bright tenor lead with falsetto runs, deep sub-bass vocal bass, crisp beatbox percussion with tight kick and snare, mouth sleigh bells and hi-hats, layered "doo" and "dm" backing syllables, stacked vocal pads and swells, tight cutoffs, vocal brass stabs, glossy studio production, heavy vocal compression, transparent pitch correction, wide stereo vocal stacks, punchy and bright, 110 bpm, big final-verse lift
```

## Against the brief and the planning chat

- The exclude list is the brief's, word for word. The style prompt names the same ingredients in sentences, without
  "all-vocal arrangement, no instruments", and adds "male", "crooning legato phrasing", "layered octave doubles" and
  "punchy bright groove". The record doesn't say who reworded it (the human, or a Suno feature that rewrites prompts).
  Chapter One's record had the same kind of rewording, with the same added phrase "layered octave doubles".
- No artist, group or song name appears in the prompt or the lyrics (brief, Arrangement and voices).
- The record's `created_at` is 29 s after the planning chat's message 22 (the style prompt, 02:59:19Z) and before
  message 24 (the paste-ready lyrics block, 03:04:18Z). The human had made takes before message 19 (02:52:49Z: "Of the
  takes I had it make"). What `created_at` marks for a cover isn't documented in the record.

## Lyrics as pasted

Not the brief's paste-ready block. It is the brief's **full script** (with the human's overdub lines, the whispers, the
spoken asides, the cut markers and the silences), in an earlier wording than rev 79's: five more `[Choir]` tags, the
three asides "agents", "planted twenty twenty-one" and "uptime" without their parentheses, and the coda tag "[Coda -
four voices, quiet; the copies drop out one per line]" (the Tuna Fish-era wording of planning chat 12, replaced in
rev 79 by "the generated voices thin out, and you sing the last line alone"). `diff` against rev 79's full script:
nine differences (five added lines, four changed), all listed above. What the take sings of the overdub lines is in `log/ai_changes.md`.
