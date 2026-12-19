# The upscaled sources reviewed

`scripts/upscale_review.py`: per source, the middle frame of each piece upscaled against Lanczos x2. Detail: high-frequency energy over Lanczos's. Marks: blobs of 300 px or more (at x2) where the upscaler drew strong edges on what the source shows flat; the largest of each source in `marks/`. Faces: `faces/<verse>.jpg`. Where each source gained the most detail (its high frequencies over Lanczos's, over 65 px), Lanczos | upscaled, four sources a sheet in the table's order: `changed/sheet_<n>.jpg`.

| Source | Model | Pieces | Detail | Marks |
| --- | --- | --- | --- | --- |
| clips/c1_v01_m/c1_v01_m_s1225 | 7b_sharp | 2 | x1.42 | 0 |
| clips/c1_v03_m/c1_v03_m_s1227 | 7b_sharp | 3 | x1.52 | 0 |
| clips/c1_v07_m/c1_v07_m_s1227 | 7b_sharp | 3 | x1.43 | 0 |
| clips/coda/coda_s1226 | 7b_sharp | 4 | x1.38 | 0 |
| clips/d5_gust_2/d5_gust_2_s1225 | 7b_sharp | 2 | x1.34 | 0 |
| clips/door_bang_env/door_bang_env_s1225 | 7b_sharp | 1 | x1.49 | 0 |
| clips/door_burst/door_burst_s1227 | 7b_sharp | 1 | x1.57 | 0 |
| clips/door_burst_dec/door_burst_dec_s1225 | 7b_sharp | 1 | x1.43 | 0 |
| clips/door_burst_env/door_burst_env_s1225 | 7b_sharp | 1 | x1.58 | 0 |
| clips/door_burst_half/door_burst_half_s1227 | 7b_sharp | 1 | x1.38 | 0 |
| clips/door_in_burst/door_in_burst_s1225 | 7b_sharp | 1 | x1.48 | 0 |
| clips/door_in_slam/door_in_slam_s1227 | 7b_sharp | 1 | x1.33 | 0 |
| clips/door_slam_dec/door_slam_dec_s1227 | 7b_sharp | 1 | x1.15 | 0 |
| clips/door_slam_env/door_slam_env_s1225 | 7b_sharp | 1 | x1.35 | 0 |
| clips/door_slam_half/door_slam_half_s1227 | 7b_sharp | 1 | x1.37 | 0 |
| clips/door_slow_dec/door_slow_dec_s1225 | 7b_sharp | 2 | x1.22 | 0 |
| clips/e_cord_l/e_cord_l_s1227 | 7b_sharp | 1 | x1.14 | 0 |
| clips/g10_sag_l/g10_sag_l_s1225 | 7b_sharp | 1 | x1.21 | 0 |
| clips/g10_unroll/g10_unroll_s1225 | 7b_sharp | 2 | x1.38 | 0 |
| clips/g11/g11_s1226 | 7b_sharp | 2 | x1.47 | 0 |
| clips/g11_back/g11_back_s1226 | 7b_sharp | 2 | x1.45 | 0 |
| clips/g12_calendar/g12_calendar_s1225 | 7b_sharp | 1 | x1.3 | 0 |
| clips/g12_van/g12_van_s1225 | 7b_sharp | 1 | x1.56 | 0 |
| clips/g1a_m/g1a_m_s1227 | 7b_sharp | 3 | x1.34 | 0 |
| clips/g1a_on/g1a_on_s1227 | 7b_sharp | 1 | x1.32 | 0 |
| clips/g1b_l/g1b_l_s1225 | 7b_sharp | 2 | x1.25 | 0 |
| clips/g1c_l/g1c_l_s1225 | 7b_sharp | 2 | x1.24 | 0 |
| clips/g1d_crack/g1d_crack_s1227 | 7b_sharp | 1 | x1.3 | 0 |
| clips/g1d_l/g1d_l_s1225 | 7b_sharp | 2 | x1.22 | 0 |
| clips/g1e_m/g1e_m_s1227 | 7b_sharp | 3 | x1.56 | 0 |
| clips/g1f_m/g1f_m_s1227 | 7b_sharp | 3 | x1.55 | 0 |
| clips/g2_flood/g2_flood_s1227 | 7b_sharp | 2 | x1.52 | 0 |
| clips/g2_flood_half/g2_flood_half_s1227 | 7b_sharp | 2 | x1.4 | 0 |
| clips/g2_flood_most/g2_flood_most_s1226 | 7b_sharp | 2 | x1.46 | 0 |
| clips/g2_flood_q/g2_flood_q_s1227 | 7b_sharp | 2 | x1.58 | 0 |
| clips/g2_in_flood/g2_in_flood_s1225 | 7b_sharp | 2 | x1.38 | 0 |
| clips/g2_slow/g2_slow_s1227 | 7b_sharp | 2 | x1.36 | 0 |
| clips/g2_spill/g2_spill_s1225 | 7b_sharp | 2 | x1.48 | 0 |
| clips/g3_drift/g3_drift_s1225 | 7b_sharp | 2 | x1.49 | 0 |
| clips/g3_heap/g3_heap_s1225 | 7b_sharp | 2 | x1.52 | 0 |
| clips/g3_maint_2/g3_maint_2_s1225 | 7b_sharp | 2 | x1.52 | 0 |
| clips/g3_pilot_2/g3_pilot_2_s1227 | 7b_sharp | 2 | x1.44 | 0 |
| clips/g3_prim/g3_prim_s1227 | 7b_sharp | 2 | x1.5 | 0 |
| clips/g3_slot_2/g3_slot_2_s1227 | 7b_sharp | 2 | x1.35 | 0 |
| clips/g3_twin/g3_twin_s1225 | 7b_sharp | 2 | x1.64 | 0 |
| clips/g4_deep_l/g4_deep_l_s1226 | 7b_sharp | 2 | x1.52 | 0 |
| clips/g4_in_frost_l/g4_in_frost_l_s1225 | 7b_sharp | 2 | x1.71 | 0 |
| clips/g4_in_l/g4_in_l_s1225 | 7b_sharp | 2 | x1.52 | 0 |
| clips/g4_peer_l/g4_peer_l_s1226 | 7b_sharp | 2 | x1.34 | 0 |
| clips/g4_snow_l/g4_snow_l_s1225 | 7b_sharp | 2 | x1.35 | 0 |
| clips/g6_close_clean_l/g6_close_clean_l_s1225 | 7b_sharp | 1 | x1.5 | 0 |
| clips/g6_close_l/g6_close_l_s1226 | 7b_sharp | 2 | x1.41 | 0 |
| clips/g6_close_snow_l/g6_close_snow_l_s1225 | 7b_sharp | 1 | x1.57 | 0 |
| clips/g6_dim/g6_dim_s1227 | 7b_sharp | 1 | x1.26 | 0 |
| clips/g6_hold/g6_hold_s1225 | 7b_sharp | 1 | x1.38 | 0 |
| clips/g7_dark/g7_dark_s1225 | 7b_sharp | 3 | x1.42 | 0 |
| clips/g7_last/g7_last_s1225 | 7b_sharp | 1 | x1.63 | 0 |
| clips/g7_more/g7_more_s1226 | 7b_sharp | 1 | x1.34 | 0 |
| clips/g7_most/g7_most_s1225 | 7b_sharp | 1 | x1.67 | 0 |
| clips/g7_sill_tl/g7_sill_tl_s1227 | 7b_sharp | 1 | x1.45 | 0 |
| clips/g8_more/g8_more_s1227 | 7b_sharp | 2 | x1.44 | 0 |
| clips/g8_most/g8_most_s1227 | 7b_sharp | 2 | x1.54 | 0 |
| clips/g8_stopwatch/g8_stopwatch_s1225 | 7b_sharp | 1 | x1.14 | 0 |
| clips/g8_timelapse/g8_timelapse_s1226 | 7b_sharp | 1 | x1.24 | 0 |
| clips/g8_watch_door_l/g8_watch_door_l_s1225 | 7b_sharp | 1 | x1.17 | 0 |
| clips/g8_watch_frost_l/g8_watch_frost_l_s1226 | 7b_sharp | 1 | x1.26 | 0 |
| clips/g9/g9_s1226 | 7b_sharp | 1 | x1.24 | 0 |
| clips/g9_dust_l/g9_dust_l_s1225 | 7b_sharp | 2 | x1.17 | 0 |
| clips/g9_snow_l_2/g9_snow_l_2_s1225 | 7b_sharp | 2 | x1.52 | 0 |
| clips/hall/hall_s1226 | 7b_sharp | 1 | x1.24 | 0 |
| clips/hang_lead/hang_lead_s1227 | 7b_sharp | 2 | x1.34 | 0 |
| clips/hang_lead_dark_2/hang_lead_dark_2_s1226 | 7b_sharp | 1 | x1.26 | 0 |
| clips/hang_maint/hang_maint_s1226 | 7b_sharp | 2 | x1.26 | 0 |
| clips/hang_pilot/hang_pilot_s1227 | 7b_sharp | 2 | x1.18 | 0 |
| clips/hang_pilot_dark_hook/hang_pilot_dark_hook_s1226 | 7b_sharp | 2 | x1.27 | 0 |
| clips/hang_prim/hang_prim_s1227 | 7b_sharp | 2 | x1.59 | 0 |
| clips/hang_twin_hook/hang_twin_hook_s1225 | 7b_sharp | 2 | x1.33 | 0 |
| clips/n_04_l/n_04_l_s1225 | 7b_sharp | 1 | x1.67 | 0 |
| clips/reader_close/reader_close_s1226 | 7b_sharp | 3 | x1.11 | 0 |
| clips/reader_read/reader_read_s1227 | 7b_sharp | 2 | x1.08 | 0 |
| clips/shed/shed_s1226 | 7b_sharp | 1 | x1.6 | 0 |
| clips/shirt_dark/shirt_dark_s1225 | 7b_sharp | 1 | x1.33 | 0 |
| clips/shirt_lit_m/shirt_lit_m_s1227 | 7b_sharp | 1 | x1.39 | 0 |
| clips/street_l/street_l_s1225 | 7b_sharp | 3 | x1.34 | 0 |
| clips/tm05_arrive_2/tm05_arrive_2_s1226 | 7b_sharp | 3 | x1.56 | 0 |
| clips/tm52_shush/tm52_shush_s1226 | 7b_sharp | 1 | x1.28 | 0 |
| clips/tm71_tilt/tm71_tilt_s1225 | 7b_sharp | 1 | x1.47 | 0 |
| clips/w_lit_l/w_lit_l_s1225 | 7b_sharp | 1 | x1.27 | 0 |
| clips/w_rev_banner_l/w_rev_banner_l_s1225 | 7b_sharp | 1 | x1.27 | 0 |
| clips/w_rev_l/w_rev_l_s1225 | 7b_sharp | 1 | x1.27 | 0 |
| lipsync/faces/verse_02/v02_open_v3/comp_s1225_puffs | 7b_sharp | 4 | x1.35 | 0 |
| lipsync/faces/verse_04/v04_open/comp_s1225_puffs | 7b_sharp | 3 | x1.39 | 0 |
| lipsync/faces/verse_05/v05_open/comp_s1225_puffs | 7b_sharp | 4 | x1.26 | 0 |
| lipsync/faces/verse_06/v06_open/comp_s1225_puffs | 7b_sharp | 5 | x1.37 | 0 |
| lipsync/faces/verse_08/v08_shout/comp_s1225 | 7b_sharp | 1 | x1.26 | 0 |
| lipsync/faces/verse_08_snap/v08_open/comp_s1225_puffs | 7b_sharp | 4 | x1.34 | 0 |
| lipsync/faces/verse_09/v09_shout/comp_s1225 | 7b_sharp | 2 | x1.25 | 0 |
| lipsync/faces/verse_09_snap/v09_open/comp_s1225_puffs | 7b_sharp | 4 | x1.23 | 0 |
| lipsync/faces/verse_10/v10_open/comp_s1225_puffs | 7b_sharp | 4 | x1.31 | 0 |
| lipsync/faces/verse_10/v10_shout/comp_s1225 | 7b_sharp | 1 | x1.32 | 0 |
| lipsync/faces/verse_11/v11_open/comp_s1225_puffs | 7b_sharp | 6 | x1.31 | 0 |
| lipsync/faces/verse_12/v12_open/comp_s1225_puffs | 7b_sharp | 3 | x1.18 | 0 |
| lipsync/faces/verse_12/v12_shout/comp_s1225 | 7b_sharp | 1 | x1.18 | 0 |

## The lettered surfaces

The tracked quad and 48 px round it, at the middle and the last of the tracked frames the upscale covers: Lanczos above, upscaled below.

| Surface | Clip | Crops |
| --- | --- | --- |
| street_house_sign | street_l_s1225 | surfaces/street_house_sign.jpg |
| street_shed_sign | street_l_s1225 | surfaces/street_shed_sign.jpg |
| shed_sign | shed_s1226 | surfaces/shed_sign.jpg |
| hall_plaque | hall_s1226 | surfaces/hall_plaque.jpg |
| watch_g8 | g8_stopwatch_s1225 | surfaces/watch_g8.jpg |
| watch_door | g8_watch_door_l_s1225 | surfaces/watch_door.jpg |
| watch_frost | g8_watch_frost_l_s1226 | surfaces/watch_frost.jpg |
| banner_unroll | g10_unroll_s1225 | surfaces/banner_unroll.jpg |
| banner_rev | w_rev_banner_l_s1225 | surfaces/banner_rev.jpg |
| banner_sag | g10_sag_l_s1225 | surfaces/banner_sag.jpg |
| tilt_tag | tm71_tilt_s1225 | surfaces/tilt_tag.jpg |
| calendar_page | g12_calendar_s1225 | surfaces/calendar_page.jpg |
| guestbook_g9 | g9_s1226 | surfaces/guestbook_g9.jpg |
| guestbook_g9_dust | g9_dust_l_s1225 | surfaces/guestbook_g9_dust.jpg |

## Kept at Lanczos (scripts/upscale_keep.py)

Each place, Lanczos x2 | SeedVR2's | as the cut takes it.

| Source | What | Crops |
| --- | --- | --- |
| clips/c1_v01_m/c1_v01_m_s1225 | the pilot's cap badge, from behind: the 3B drew letters on it, the 7B a relief whose shapes can pass for letters; kept a blur, as the clip has it | keep/c1_v01_m_s1225_0.jpg |
| clips/c1_v01_m/c1_v01_m_s1225 | the badge turning away with his head (as above, 3B and 7B) | keep/c1_v01_m_s1225_1.jpg |
| clips/d5_gust_2/d5_gust_2_s1225 | the shirt on its hook: the 3B drew its damp patches as line patterns, a print, not sweat; the 7B sharpens their mottle toward one in four of these shots; kept as in the 720p cut, in all seven | keep/d5_gust_2_s1225_0.jpg |
| clips/door_bang_env/door_bang_env_s1225 | the shirt on its hook: the 3B drew its damp patches as line patterns, a print, not sweat; the 7B sharpens their mottle toward one in four of these shots; kept as in the 720p cut, in all seven | keep/door_bang_env_s1225_0.jpg |
| clips/door_burst/door_burst_s1227 | the shirt on its hook: the 3B drew its damp patches as line patterns, a print, not sweat; the 7B sharpens their mottle toward one in four of these shots; kept as in the 720p cut, in all seven | keep/door_burst_s1227_0.jpg |
| clips/door_burst_env/door_burst_env_s1225 | the shirt on its hook: the 3B drew its damp patches as line patterns, a print, not sweat; the 7B sharpens their mottle toward one in four of these shots; kept as in the 720p cut, in all seven | keep/door_burst_env_s1225_0.jpg |
| clips/door_burst_half/door_burst_half_s1227 | the shirt on its hook: the 3B drew its damp patches as line patterns, a print, not sweat; the 7B sharpens their mottle toward one in four of these shots; kept as in the 720p cut, in all seven | keep/door_burst_half_s1227_0.jpg |
| clips/door_burst_half/door_burst_half_s1227 | a letter-like mark (a J) on an envelope in the pile, in the clip since it was made; cleared | keep/door_burst_half_s1227_1.jpg |
| clips/door_slow_dec/door_slow_dec_s1225 | the shirt on its hook: the 3B drew its damp patches as line patterns, a print, not sweat; the 7B sharpens their mottle toward one in four of these shots; kept as in the 720p cut, in all seven | keep/door_slow_dec_s1225_0.jpg |
| clips/door_slam_half/door_slam_half_s1227 | a letter-like mark (a J) on an envelope in the pile, in the clip since it was made; cleared | keep/door_slam_half_s1227_0.jpg |
| clips/g12_van/g12_van_s1225 | letters on the van's rear post (EXL), faint in the clip since it was made, crisp in the 3B; cleared | keep/g12_van_s1225_0.jpg |
| clips/g12_van/g12_van_s1225 | the lit marker lights over its door: the 3B drew shapes in them (the 7B fainter ones) | keep/g12_van_s1225_1.jpg |
| clips/g12_van/g12_van_s1225 | the lit marker lights over its door: the 3B drew shapes in them (the 7B fainter ones) | keep/g12_van_s1225_2.jpg |
| clips/g12_van/g12_van_s1225 | the lit marker lights over its door: the 3B drew shapes in them (the 7B fainter ones) | keep/g12_van_s1225_3.jpg |
| clips/door_burst_dec/door_burst_dec_s1225 | the shirt on its hook: the 3B drew its damp patches as line patterns, a print, not sweat; the 7B sharpens their mottle toward one in four of these shots; kept as in the 720p cut, in all seven | keep/door_burst_dec_s1225_0.jpg |
| clips/g3_slot_2/g3_slot_2_s1227 | a round seal on the front envelope, in the clip since it was made (production log 44: 'a small mark at one corner of each, to paint out at M5 if it shows'); the 7B draws it plainer; cleared | keep/g3_slot_2_s1227_0.jpg |
| clips/g3_slot_2/g3_slot_2_s1227 | a pen-like scribble at the corner of the second envelope, in the clip since it was made (production log 44: 'a small mark at one corner of each, to paint out at M5 if it shows'); the 7B draws it plainer; cleared; from frame 46 (in 44 and 45 the envelope comes out of the slot and the clearing would show) | keep/g3_slot_2_s1227_1.jpg |
| clips/g3_slot_2/g3_slot_2_s1227 | a stamp on the back envelope as it swings down past the slot's edge, in the clip since it was made (production log 44: 'a small mark at one corner of each, to paint out at M5 if it shows'); the 7B draws it plainer; cleared; boxes set by hand (it moves too fast for the template); the paper in shadow (red over 45) | keep/g3_slot_2_s1227_2.jpg |
| clips/shirt_dark/shirt_dark_s1225 | the shirt on its hook in the dark hall (TM42): the 7B makes the clip's faint brownish specks crisp, read as spatter (it must read as sweat: blue damp patches); kept as in the 720p cut | keep/shirt_dark_s1225_0.jpg |
