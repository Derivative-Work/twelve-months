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

## The B-roll's variations (rough cut 2)

So the countdowns' returning lines don't repeat one clip (human interventions 38; decisions 22; production logs 46 and
47): each gift keeps its composition and action and builds through the year. Stills in `config/stills.json` stages
`m4_vary`, `m4_vary_b`, `m4_vary_c`; clips in `config/shot_clips.json` groups `vary_a`, `vary_b`, `vary_c`; the cut in
`config/rough_cut_v2.json`.

| Shot | Returns | Variations, in order |
| --- | --- | --- |
| G1 | TM10, TM12, TM14, TM19, TM25, TM53, TM61 | One more lantern hung before the tree, a different caroler each verse: `hang_lead`, `hang_pilot`, `hang_prim`, `hang_twin`, `hang_maint`, then among the dark ones `hang_lead_dark`, `hang_pilot_dark`; the tree's returns pushed in (code) |
| G2 | TM12, TM14, TM19, TM25, TM61, TM72 | `g2_flood_q`, `g2_flood_half` (the flood on a fuller pane), `g2_in_flood` (from inside), `g2_flood_most`, `g2_spill` (onto the porch roof), `g2_slow` (slow motion) |
| G3 | TM14, TM19, TM25, TM53, TM61, TM72 | `g3_pilot`, `g3_prim`, `g3_twin`, `g3_maint`, `g3_drift` (the lead), `g3_heap` (nobody); the dropped ones pile up |
| G4 | TM19, TM25, TM61, TM72 | `g4_in_l` (from inside), `g4_snow_l`, `g4_in_frost_l`, `g4_deep_l` |
| G6 | TM28, TM57, TM67 | The gauge close: `g6_close_l`, `g6_close_snow_l`, `g6_close_clean_l` |
| G7 | TM33, TM48, TM57, TM67 | The time-lapse goes on: `g7_more`, `g7_sill_tl` (one sill), `g7_most`, `g7_last` |
| G8 | TM57, TM67 | `g8_more`, `g8_most`; the stopwatch `g8_watch_door_l`, `g8_watch_frost_l` (7:47 in code) |
| G9 | TM47, TM57, TM67 | Signatures in code on `g9`; `g9_low_l`; `g9_snow_l` |
| G10 | TM55, TM67 | W from the new house's lot (`w_rev_l`, `w_rev_banner_l`), a different tenth of the windows flickering (code); `g10_sag_l` |
| G11 | TM67 | `g11_back`: back for another, still eleven |
| The doors | TM24, TM37-TM39, TM51, TM60, TM70 | The porch keeps the year: `door_bang_env`, `door_burst_env`, `door_slam_env` (the post-mortems at the door), `door_burst_half`, `door_slam_half` (September's half light), `door_in_burst`, `door_in_slam` (from inside the hall), `door_burst_dec`, `door_slam_dec`, `door_slow_dec` (the banner's edge, the boxes) |
| The rests | TM23 to TM69 | `door_handle_frost_l`, `door_handle_ice_l`, `door_handle_snow_l` |
| W, the storm | TM37, TM38 | One more window going out at each cut (code, from `set_old_house` and `set_old_house_dark`) |
