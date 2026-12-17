# The shots (M4)

What each generated shot of the cut list is made from, for M4 (brief, Shot and cut list; production log 44). The verse
openings and the FIVE HUNDREDS shouts are the 13 lip-synced verse clips (decisions 11; `config/verse_clips.json`).
Everything else that is generated is an LTX-2.3 clip from a FLUX.2 still (`config/shot_clips.json`,
`scripts/shot_clips.py`), the still from `config/stills.json` (stage `m4_stills`) or an M3 pick. Where a shot changes
state (a door opens, windows go dark, snow piles up, a banner unrolls), its end is an edit of its start's pick, and the
clip is guided from one to the other.

Words never come from a model: the signs, the plaque, the nursery tag, the stopwatch, the calendar, the banner and
the guestbook's signatures are blank in the stills and drawn in code at M5, with the cards, captions, breath clouds,
the window states and the lanterns flashing and going out.

The carolers are seen from behind in every shot but the verse clips and the shush (TM52), so their faces need no face
pass: their full-length backs from the sheets are one reference (`scripts/cast_refs.py`). Clips run longer than their
shots, since the human's audio edits are still to come; the cut trims them.

A still-camera clip guides its last frame back to its first, or LTX-2.3 pushes in and pulls the focus (decisions 20):
its clip is named with `_l` (`w_lit_l`) where a first round without the guide came before. The picks are in
`config/picks.json` (stills) and the production log (clips); all are the agent's, for the human at M4.

| Shot | Cut | Still | Clip | Notes |
| --- | --- | --- | --- | --- |
| The street | TM02-TM04 | `set_street` | `street` (1920x672, 9.6 s) | The pan is a moving 16:9 window in code over a still camera |
| The shed, the hall | TM03, TM04 | `set_shed`, `set_hall` | `shed`, `hall` | A slow dolly, for closer cuts on the sign and the plaque |
| The arrival | TM05 | `tm05_arrive` (an edit of `set_old_house`), then `tm05_arrive_lead` (the lead added) | `tm05_arrive` | The tree's lantern unlit |
| G1a switches on | TM05 | `tree_g1a_off` -> `tree_g1a` | `g1a_on` | |
| C1 | TM06, TM11, TM26 | `c1_v01`, `c1_v03`, `c1_v07` | the same | Verse 3 with the house in view; snow builds |
| G1a-G1f | TM07 and every "pear tree" | the M3 picks | `g1a`-`g1e`, `g1f_wide` | `g1d_crack` for TM39; G1d's steady takes have a passer-by (the pick's frames 15-79), so the rough cut uses its clean frames (production log 45) |
| G2 | TM09 and on | `g2_window` -> `g2_cards` | `g2_flood` | The cards flood against the glass |
| G3 | TM12 and on | `g3_slot` | `g3_slot` | The lead's hand catches them |
| N | TM13 and the verse plates | the M3 picks | `n_01`-`n_12` | |
| G4 | TM14 and on | `g4_peer` | `g4_peer` | Four, not five: the four fools are the four makers' agents |
| The rests | TM17, TM23, TM36, TM50, TM59, TM69 | `door_handle` | `door_handle` | |
| D5 | TM18 | `d5_backs` (its shirt's stain mended in code: `d5_backs_s1226_fix`); `shirt` | `d5_gust`; `shirt_lit` | The shirt on its hook, never worn |
| E | TM20 | `set_neighbor` | `e_cord` | |
| G6 | TM21 and on | `g6_gauge` -> `g6_dim` | `g6_dim` | Six windows dim; the gauge's needle never moves |
| D6, D8-D12 | TM24, TM37-TM39, TM51, TM60, TM70 | `door_closed` -> `door_open` | `door_burst`, `door_slam`, `door_bang`, `door_slow` | D8's speeds and D9's spacing in the cut |
| G7 | TM27 and on | `g7_wing` -> `g7_dark` | `g7_dark` | Time-lapse |
| G8 | TM31 and on | `g8_wait` -> `g8_wait_snow`; `g8_stopwatch` | `g8_timelapse`; `g8_stopwatch` | 7:47 in code |
| W | throughout | `set_old_house`, `set_old_house_dark` | `w_lit`, `w_dark` | The window states in code from the two |
| The interlude | TM41, TM43, TM45 | `reader` | `reader_read`, `reader_close` | The prim one, his face in shadow |
| S1 in the dark | TM42 | `shirt_dark` | `shirt_dark` | |
| G9 | TM47 and on | `g9_guestbook` | `g9` | One signature in ten, in code |
| The shush | TM52 | the verse 9 plate | `tm52_shush` | Seen from the door, as the shout before it |
| G10 | TM55-TM56 and on | `set_old_house` -> `g10_banner` (`g10_rolled` unused) | `g10_unroll` | Every tenth window flickers in code |
| G11 | TM63, TM67 | `g11_mover`, then `g11_eleven` | `g11` | Eleven boxes; the mover from behind |
| G12 | TM67 | `g12_van`, `g12_calendar` | `g12_van`, `g12_calendar` | December 31 and its circle in code |
| The tilt | TM71 | `tree_g1f_wide` -> `nursery_tag_fallen` | `tm71_tilt`, `tag_fallen` | |
| The coda | TM76-TM79 | `coda_dark`, then `coda_night` (the house dark, four lanterns) | `coda` | Four lanterns lit; one goes out a phrase, in code |
| The dark house | TM80 | `set_old_house_dark` | `w_dark` | |

Not generated: the title, the cards and the end cards (code), the closing real footage (TM82, TM83: the human's), and
the black of TM29, TM40, TM74 and TM75.
