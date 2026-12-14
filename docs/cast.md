# The cast: five agents at the door

Draft 3, 2026-12-13, for the human's approval at M3 (human interventions 7, 8, 11, 14 and 15; decisions 7 and 8). The developers "went
home for Christmas and left the agents on", and the agents went carolling at GitHub's door. Four of the carolers are
stand-ins for four makers' coding agents; the fifth, the percussionist, for the open-source agents no single maker owns. The lantern each one carries, and the lanterns they hang in the pear tree,
are their running instances. Each stand-in wears its maker's colour and has one accessory in a generic shape: no logo,
mark, name or lettering on any of them. They are visibly different people, adults with grown-up faces, and none may
resemble a real person: not the makers' executives, and Ballmer above all.

Each caroler is held by two things, as the Claudia kit holds her: the identity text below, written into every prompt
of that caroler word for word, and a character sheet (below), whose hero is the reference image of every still that
shows the caroler (decisions 8).

| Caroler | Stands in for | Voice | Colour | Accessory | Role in the cut |
| --- | --- | --- | --- | --- | --- |
| The lead | Claude (Anthropic): a male recast of Claudia | Lead tenor (Suno's lead) | Clay orange (#D97757), the canon's streak | The canon's clay eight-pointed star clip | C2, the lip-synced close-ups |
| The pilot | Copilot (GitHub, Microsoft): the house's own agent, the eldest (2021) | Bass | Black and white (GitHub's own palette; purple would clash with the Gemini stand-in) | Round vintage aviator goggles on a leather aviator cap | Lives here: knows the door |
| The prim one | ChatGPT and Codex (OpenAI), which powered Copilot's 2021 preview | Prim tenor (the creator's asides) | Teal green (ChatGPT's) | A small teal-green speech-bubble pin | The stopwatch at 7:47 (G8); "(planted twenty twenty-one)" |
| The twin | Gemini (Google) | Harmony | A blue-to-violet ombre | Two matching blue-violet glass bead earrings ("Gemini": twins) | |
| The maintainer | Open-source agents: no single maker, built in the open by many hands | Vocal percussion (Suno's drums and percussion stems), and the sleigh bells (human interventions 19) | None: a scarf knitted from mismatched wool, a jacket darned in different wools | A small plain brass lapel pin shaped like an open padlock, its shackle swung open; in later takes a plain strap of brass sleigh bells in her hand, no marks | Keeps the beat |

## Identity text

Draft 2 (decisions 8): sides in each caroler's own terms, so that profiles and backs read right; views from the front
add the sides as the picture shows them. The costume goes with the identity in every prompt.

- **The lead (Claude):** a 28-year-old Caucasian American man with a grown-up angular face, defined cheekbones and a
  strong jawline, clean-shaven, pale skin and light freckles across his nose, calm blue-grey eyes, glossy black hair
  longer on top with a heavy straight fringe to his brows and short at the sides, one clay-orange streak through the
  fringe on his right side, a small flat clay-orange eight-pointed star clip in his hair above his left ear; a charcoal
  wool overcoat over a dark grey sweater and a thick oatmeal knit scarf loosened below his chin; full length, dark grey
  wool trousers and black leather boots. Face-on: from the front, the streak falls on the left of the picture and the
  star clip sits on the right.
  - Claudia is an open character by anabology (claudia.gallery); credited in the description and the end credits.
    The canon's bob becomes a men's cut with its heavy fringe: the bob itself read as a wig on him (production log 5).
- **The pilot (Copilot):** a broad-shouldered Black man in his mid-fifties with a warm, steady face, a close-cropped
  grey beard and deep-set brown eyes, a vintage brown leather aviator cap with sheepskin-lined ear flaps down over his
  ears, round vintage aviator goggles with dark lenses pushed up on the cap; a long black wool overcoat and a plain
  white knit scarf; full length, black trousers and dark brown leather boots.
- **The prim one (ChatGPT):** a trim Latino man in his late thirties with a neat, precise face, clean-shaven, short dark
  hair, thin silver wire-rimmed glasses, a teal-green knit beanie; a buttoned-up camel overcoat over a dark shirt, with
  a small teal-green enamel speech-bubble pin on its left lapel; full length, slim charcoal trousers and polished brown
  leather shoes. Face-on: from the front, the pin is on the right of the picture.
- **The twin (Gemini):** an East Asian woman in her mid-forties with a lively, open face and laugh lines, a long black
  braid over her right shoulder, a long knit scarf dyed in a smooth ombre from bright blue to violet, a pair of
  earrings, each one round blue-violet glass bead on a short drop; a dove-grey wool coat; full length, dark trousers and
  black snow boots. Face-on: from the front, the braid hangs on the left of the picture.
- **The maintainer (open-source agents):** a South Asian woman in her early sixties with a lean, weathered face, high
  cheekbones, deep crow's feet and bright, quick dark eyes, short cropped silver hair; a worn olive-green waxed cotton
  field jacket with its elbows darned in different wools, over a cream fisherman's sweater, a long patchwork scarf
  knitted from mismatched stripes of grey, brown, moss-green and cream wool, and a small plain brass lapel pin on her
  left lapel in the shape of an open padlock, its shackle raised and swung open; full length, faded dark jeans and
  scuffed brown leather hiking boots. Face-on: from the front, the padlock pin is on the right of the picture.
  - The pin, not a real padlock: of twelve takes only the pin's s1227 showed the lock open; the real locks came out
    closed, or with the collar through the shackle, or with an emblem on the body (production log 15; human
    interventions 16). No maker's colour: open source has no single maker, and its colours are everyone's leftovers.
    No microphone (the brief's guardrail on beatboxers).

## Character sheets

After the Claudia kit's face sheet and reference sheet: `config/sheets.json` and `scripts/sheets.py` (production log
12). Each caroler's face sheet is a studio hero, face-on, upright and neutral, with a row of angles and a row of
expressions; the reference sheet adds three full-length views. They are references, never shown in the film.

| Caroler | Face sheet | Reference sheet | Hero (the reference for every still) |
| --- | --- | --- | --- |
| The lead (Claude) | `assets/gen/sheets/claude_face_sheet.png` | `assets/gen/sheets/claude_reference_sheet.png` | `sheet_claude_hero` in `config/picks.json` |
| The pilot (Copilot) | `assets/gen/sheets/copilot_face_sheet.png` | `assets/gen/sheets/copilot_reference_sheet.png` | `sheet_copilot_hero` in `config/picks.json` |
| The prim one (ChatGPT) | `assets/gen/sheets/chatgpt_face_sheet.png` | `assets/gen/sheets/chatgpt_reference_sheet.png` | `sheet_chatgpt_hero` in `config/picks.json` |
| The twin (Gemini) | `assets/gen/sheets/gemini_face_sheet.png` | `assets/gen/sheets/gemini_reference_sheet.png` | `sheet_gemini_hero` in `config/picks.json` |

**Using them:** a still that shows a caroler's face takes that caroler's hero as its reference, beside the identity text
above. A still with several faces gets a face pass (`scripts/face_pass.py`, production log 13): at 1280x720 a face in
a group is about 170 px, too few for the model to hold it from four references at once, so each head is made again at
about 1 MP from its crop and its hero, then laid back inside that person's SAM 3.1 matte. Where the model copies an
accessory onto the side that shows (the lead's clip onto his right ear), the panel is an edit that takes it out
(production log 12), and side views of him in the film get the same check.

## What changes in the brief

- **The narrator** is the four agents, not four developers. The lyric is unchanged: the intro's "we" is the developers,
  sung over the opening pan, and the picture answers it with the agents arriving at the door (TM05).
- **The guardrail on makers' colours** is lifted for these four accents only. Logos and marks stay banned everywhere,
  and no maker's name or lettering is generated in the picture (the code-made cards name them where the facts do), and
  no other GitHub, Microsoft, OpenAI, Google or Anthropic colour comes into the sets.
- **The disclosure card** says the four carolers stand in for Claude, Copilot, ChatGPT and Gemini, as fan
  personifications not affiliated with or endorsed by their makers, and that the lead is a recast of Claudia.
