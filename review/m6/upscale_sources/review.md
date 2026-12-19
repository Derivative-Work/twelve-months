# The upscaled sources reviewed

`scripts/upscale_review.py`: per source, the middle frame of each piece upscaled against Lanczos x2. Detail: high-frequency energy over Lanczos's. Marks: blobs of 300 px or more (at x2) where the upscaler drew strong edges on what the source shows flat; the largest of each source in `marks/`. Faces: `faces/<verse>.jpg`. Where each source gained the most detail (its high frequencies over Lanczos's, over 65 px), Lanczos | upscaled, four sources a sheet in the table's order: `changed/sheet_<n>.jpg`.

| Source | Model | Pieces | Detail | Marks |
| --- | --- | --- | --- | --- |
| clips/c1_v01_m/c1_v01_m_s1225 | 3b | 2 | x1.74 | 0 |
| clips/c1_v03_m/c1_v03_m_s1227 | 3b | 3 | x1.79 | 0 |
| clips/c1_v07_m/c1_v07_m_s1227 | 3b | 3 | x1.72 | 1 |
| clips/coda/coda_s1226 | 3b | 4 | x1.61 | 0 |
| clips/d5_gust_2/d5_gust_2_s1225 | 3b | 2 | x1.43 | 0 |
| clips/door_bang_env/door_bang_env_s1225 | 3b | 1 | x1.75 | 1 |
| clips/door_burst/door_burst_s1227 | 3b | 1 | x1.95 | 3 |
| clips/door_burst_dec/door_burst_dec_s1225 | 3b | 1 | x1.59 | 0 |
| clips/door_burst_env/door_burst_env_s1225 | 3b | 1 | x1.86 | 2 |
| clips/door_burst_half/door_burst_half_s1227 | 3b | 1 | x1.59 | 1 |
| clips/door_in_burst/door_in_burst_s1225 | 3b | 1 | x1.62 | 2 |
| clips/door_in_slam/door_in_slam_s1227 | 3b | 1 | x1.42 | 1 |
| clips/door_slam_dec/door_slam_dec_s1227 | 3b | 1 | x1.34 | 0 |
| clips/door_slam_env/door_slam_env_s1225 | 3b | 1 | x1.78 | 2 |
| clips/door_slam_half/door_slam_half_s1227 | 3b | 1 | x1.7 | 4 |
| clips/door_slow_dec/door_slow_dec_s1225 | 3b | 2 | x1.32 | 0 |
| clips/e_cord_l/e_cord_l_s1227 | 3b | 1 | x1.02 | 0 |
| clips/g10_sag_l/g10_sag_l_s1225 | 3b | 1 | x1.39 | 0 |
| clips/reader_close/reader_close_s1226 | 7b_sharp | 3 | x1.11 | 0 |
| clips/reader_read/reader_read_s1227 | 7b_sharp | 2 | x1.08 | 0 |
| clips/tm52_shush/tm52_shush_s1226 | 7b_sharp | 1 | x1.28 | 0 |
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
| street_house_sign | street_l_s1225 | not upscaled yet |
| street_shed_sign | street_l_s1225 | not upscaled yet |
| shed_sign | shed_s1226 | not upscaled yet |
| hall_plaque | hall_s1226 | not upscaled yet |
| watch_g8 | g8_stopwatch_s1225 | not upscaled yet |
| watch_door | g8_watch_door_l_s1225 | not upscaled yet |
| watch_frost | g8_watch_frost_l_s1226 | not upscaled yet |
| banner_unroll | g10_unroll_s1225 | surfaces/banner_unroll.jpg |
| banner_rev | w_rev_banner_l_s1225 | not upscaled yet |
| banner_sag | g10_sag_l_s1225 | surfaces/banner_sag.jpg |
| tilt_tag | tm71_tilt_s1225 | not upscaled yet |
| calendar_page | g12_calendar_s1225 | not upscaled yet |
| guestbook_g9 | g9_s1226 | not upscaled yet |
| guestbook_g9_dust | g9_dust_l_s1225 | not upscaled yet |

## Kept at Lanczos (scripts/upscale_keep.py)

Each place, Lanczos x2 | SeedVR2's | as the cut takes it.

| Source | What | Crops |
| --- | --- | --- |
| clips/c1_v01_m/c1_v01_m_s1225 | the pilot's cap badge, from behind (3B drew letters on it) | keep/c1_v01_m_s1225_0.jpg |
| clips/c1_v01_m/c1_v01_m_s1225 | the badge turning away with his head | keep/c1_v01_m_s1225_1.jpg |
| clips/d5_gust_2/d5_gust_2_s1225 | the shirt on its hook: 3B drew its damp patches as line patterns, a print, not sweat; kept as in the 720p cut | keep/d5_gust_2_s1225_0.jpg |
| clips/door_bang_env/door_bang_env_s1225 | the shirt on its hook: 3B drew its damp patches as line patterns, a print, not sweat; kept as in the 720p cut | keep/door_bang_env_s1225_0.jpg |
| clips/door_burst/door_burst_s1227 | the shirt on its hook: 3B drew its damp patches as line patterns, a print, not sweat; kept as in the 720p cut | keep/door_burst_s1227_0.jpg |
| clips/door_burst_env/door_burst_env_s1225 | the shirt on its hook: 3B drew its damp patches as line patterns, a print, not sweat; kept as in the 720p cut | keep/door_burst_env_s1225_0.jpg |
| clips/door_burst_half/door_burst_half_s1227 | the shirt on its hook: 3B drew its damp patches as line patterns, a print, not sweat; kept as in the 720p cut | keep/door_burst_half_s1227_0.jpg |
| clips/door_burst_half/door_burst_half_s1227 | a letter-like mark (a J) on an envelope in the pile, in the clip since it was made; cleared | keep/door_burst_half_s1227_1.jpg |
| clips/door_slow_dec/door_slow_dec_s1225 | the shirt on its hook: 3B drew its damp patches as line patterns, a print, not sweat; kept as in the 720p cut | keep/door_slow_dec_s1225_0.jpg |
| clips/door_slam_half/door_slam_half_s1227 | a letter-like mark (a J) on an envelope in the pile, in the clip since it was made; cleared | keep/door_slam_half_s1227_0.jpg |
| clips/door_burst_dec/door_burst_dec_s1225 | the shirt on its hook: 3B drew its damp patches as line patterns, a print, not sweat; kept as in the 720p cut | keep/door_burst_dec_s1225_0.jpg |
