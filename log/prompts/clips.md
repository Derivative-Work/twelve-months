# Clips: prompts and takes

Append-only: every clip, kept or rejected (scripts/shot_clips.py). LTX-2.3: `ltx-2.3-22b-distilled-fp8.safetensors`, text encoder `gemma_3_12B_it_fp4_mixed.safetensors`; 8 steps, CFG 1.0, euler_ancestral, linear_quadratic; 25 fps; ComfyUI v0.42.1. Prompts verbatim in `log/prompts/clips/<id>.txt` (the camera sentence, then the clip's); the negative prompt in `config/shot_clips.json` (without effect at CFG 1). Seeds from `config/seeds.json`.

| Clip | Seed | Frames | Size | First frame | Last frame (strength) | Output | Seconds | When |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| w_lit | 1225 | 121 | 1280x736 | `set_old_house` | — | `assets/gen/clips/w_lit/w_lit_s1225.mp4` | 33.5 | 2026-12-17T05:56:28-05:00 |
| w_lit | 1226 | 121 | 1280x736 | `set_old_house` | — | `assets/gen/clips/w_lit/w_lit_s1226.mp4` | 24.0 | 2026-12-17T05:56:52-05:00 |
| w_lit | 1227 | 121 | 1280x736 | `set_old_house` | — | `assets/gen/clips/w_lit/w_lit_s1227.mp4` | 24.0 | 2026-12-17T05:57:16-05:00 |
| n_01 | 1225 | 121 | 1280x736 | `set_new_house` | — | `assets/gen/clips/n_01/n_01_s1225.mp4` | 28.0 | 2026-12-17T05:57:44-05:00 |
| n_01 | 1226 | 121 | 1280x736 | `set_new_house` | — | `assets/gen/clips/n_01/n_01_s1226.mp4` | 24.0 | 2026-12-17T05:58:08-05:00 |
| n_01 | 1227 | 121 | 1280x736 | `set_new_house` | — | `assets/gen/clips/n_01/n_01_s1227.mp4` | 24.0 | 2026-12-17T05:58:32-05:00 |
| n_04 | 1225 | 121 | 1280x736 | `set_new_house_04` | — | `assets/gen/clips/n_04/n_04_s1225.mp4` | 27.3 | 2026-12-17T05:59:00-05:00 |
| n_04 | 1226 | 121 | 1280x736 | `set_new_house_04` | — | `assets/gen/clips/n_04/n_04_s1226.mp4` | 24.1 | 2026-12-17T05:59:24-05:00 |
| n_04 | 1227 | 121 | 1280x736 | `set_new_house_04` | — | `assets/gen/clips/n_04/n_04_s1227.mp4` | 24.0 | 2026-12-17T05:59:48-05:00 |
| n_07 | 1225 | 121 | 1280x736 | `set_new_house_07` | — | `assets/gen/clips/n_07/n_07_s1225.mp4` | 28.0 | 2026-12-17T06:00:16-05:00 |
| n_07 | 1226 | 121 | 1280x736 | `set_new_house_07` | — | `assets/gen/clips/n_07/n_07_s1226.mp4` | 24.1 | 2026-12-17T06:00:40-05:00 |
| n_07 | 1227 | 121 | 1280x736 | `set_new_house_07` | — | `assets/gen/clips/n_07/n_07_s1227.mp4` | 24.0 | 2026-12-17T06:01:05-05:00 |
| n_10 | 1225 | 121 | 1280x736 | `set_new_house_10` | — | `assets/gen/clips/n_10/n_10_s1225.mp4` | 27.2 | 2026-12-17T06:01:32-05:00 |
| n_10 | 1226 | 121 | 1280x736 | `set_new_house_10` | — | `assets/gen/clips/n_10/n_10_s1226.mp4` | 24.0 | 2026-12-17T06:01:56-05:00 |
| n_10 | 1227 | 121 | 1280x736 | `set_new_house_10` | — | `assets/gen/clips/n_10/n_10_s1227.mp4` | 24.0 | 2026-12-17T06:02:20-05:00 |
| n_12 | 1225 | 121 | 1280x736 | `set_new_house_12` | — | `assets/gen/clips/n_12/n_12_s1225.mp4` | 24.0 | 2026-12-17T06:02:44-05:00 |
| n_12 | 1226 | 121 | 1280x736 | `set_new_house_12` | — | `assets/gen/clips/n_12/n_12_s1226.mp4` | 23.4 | 2026-12-17T06:03:08-05:00 |
| n_12 | 1227 | 121 | 1280x736 | `set_new_house_12` | — | `assets/gen/clips/n_12/n_12_s1227.mp4` | 24.0 | 2026-12-17T06:03:32-05:00 |
| e_cord | 1225 | 121 | 1280x736 | `set_neighbor` | — | `assets/gen/clips/e_cord/e_cord_s1225.mp4` | 28.1 | 2026-12-17T06:04:00-05:00 |
| e_cord | 1226 | 121 | 1280x736 | `set_neighbor` | — | `assets/gen/clips/e_cord/e_cord_s1226.mp4` | 24.0 | 2026-12-17T06:04:24-05:00 |
| e_cord | 1227 | 121 | 1280x736 | `set_neighbor` | — | `assets/gen/clips/e_cord/e_cord_s1227.mp4` | 24.0 | 2026-12-17T06:04:48-05:00 |
| shed | 1225 | 121 | 1280x736 | `set_shed` | — | `assets/gen/clips/shed/shed_s1225.mp4` | 28.0 | 2026-12-17T06:05:16-05:00 |
| shed | 1226 | 121 | 1280x736 | `set_shed` | — | `assets/gen/clips/shed/shed_s1226.mp4` | 24.0 | 2026-12-17T06:05:40-05:00 |
| shed | 1227 | 121 | 1280x736 | `set_shed` | — | `assets/gen/clips/shed/shed_s1227.mp4` | 24.0 | 2026-12-17T06:06:04-05:00 |
| hall | 1225 | 121 | 1280x736 | `set_hall` | — | `assets/gen/clips/hall/hall_s1225.mp4` | 28.0 | 2026-12-17T06:06:33-05:00 |
| hall | 1226 | 121 | 1280x736 | `set_hall` | — | `assets/gen/clips/hall/hall_s1226.mp4` | 24.1 | 2026-12-17T06:06:57-05:00 |
| hall | 1227 | 121 | 1280x736 | `set_hall` | — | `assets/gen/clips/hall/hall_s1227.mp4` | 24.0 | 2026-12-17T06:07:21-05:00 |
| street | 1225 | 241 | 1920x672 | `set_street` | — | `assets/gen/clips/street/street_s1225.mp4` | 97.1 | 2026-12-17T06:08:58-05:00 |
| street | 1226 | 241 | 1920x672 | `set_street` | — | `assets/gen/clips/street/street_s1226.mp4` | 93.1 | 2026-12-17T06:10:31-05:00 |
| g1a | 1225 | 121 | 1280x736 | `tree_g1a` | — | `assets/gen/clips/g1a/g1a_s1225.mp4` | 27.3 | 2026-12-17T06:10:59-05:00 |
| g1a | 1226 | 121 | 1280x736 | `tree_g1a` | — | `assets/gen/clips/g1a/g1a_s1226.mp4` | 24.0 | 2026-12-17T06:11:23-05:00 |
| g1a | 1227 | 121 | 1280x736 | `tree_g1a` | — | `assets/gen/clips/g1a/g1a_s1227.mp4` | 24.0 | 2026-12-17T06:11:47-05:00 |
| g1b | 1225 | 121 | 1280x736 | `tree_g1b` | — | `assets/gen/clips/g1b/g1b_s1225.mp4` | 25.3 | 2026-12-17T06:12:13-05:00 |
| g1b | 1226 | 121 | 1280x736 | `tree_g1b` | — | `assets/gen/clips/g1b/g1b_s1226.mp4` | 24.0 | 2026-12-17T06:12:37-05:00 |
| g1b | 1227 | 121 | 1280x736 | `tree_g1b` | — | `assets/gen/clips/g1b/g1b_s1227.mp4` | 24.0 | 2026-12-17T06:13:01-05:00 |
| g1c | 1225 | 121 | 1280x736 | `tree_g1c` | — | `assets/gen/clips/g1c/g1c_s1225.mp4` | 25.4 | 2026-12-17T06:13:26-05:00 |
| g1c | 1226 | 121 | 1280x736 | `tree_g1c` | — | `assets/gen/clips/g1c/g1c_s1226.mp4` | 24.0 | 2026-12-17T06:13:50-05:00 |
| g1c | 1227 | 121 | 1280x736 | `tree_g1c` | — | `assets/gen/clips/g1c/g1c_s1227.mp4` | 24.0 | 2026-12-17T06:14:14-05:00 |
| g1d | 1225 | 121 | 1280x736 | `tree_g1d` | — | `assets/gen/clips/g1d/g1d_s1225.mp4` | 26.0 | 2026-12-17T06:14:41-05:00 |
| g1d | 1226 | 121 | 1280x736 | `tree_g1d` | — | `assets/gen/clips/g1d/g1d_s1226.mp4` | 24.0 | 2026-12-17T06:15:05-05:00 |
| g1d | 1227 | 121 | 1280x736 | `tree_g1d` | — | `assets/gen/clips/g1d/g1d_s1227.mp4` | 24.0 | 2026-12-17T06:15:29-05:00 |
| g1d_crack | 1225 | 121 | 1280x736 | `tree_g1d` | — | `assets/gen/clips/g1d_crack/g1d_crack_s1225.mp4` | 25.4 | 2026-12-17T06:15:54-05:00 |
| g1d_crack | 1226 | 121 | 1280x736 | `tree_g1d` | — | `assets/gen/clips/g1d_crack/g1d_crack_s1226.mp4` | 24.0 | 2026-12-17T06:16:18-05:00 |
| g1d_crack | 1227 | 121 | 1280x736 | `tree_g1d` | — | `assets/gen/clips/g1d_crack/g1d_crack_s1227.mp4` | 24.0 | 2026-12-17T06:16:42-05:00 |
| g1e | 1225 | 121 | 1280x736 | `tree_g1e` | — | `assets/gen/clips/g1e/g1e_s1225.mp4` | 25.3 | 2026-12-17T06:17:08-05:00 |
| g1e | 1226 | 121 | 1280x736 | `tree_g1e` | — | `assets/gen/clips/g1e/g1e_s1226.mp4` | 24.0 | 2026-12-17T06:17:32-05:00 |
| g1e | 1227 | 121 | 1280x736 | `tree_g1e` | — | `assets/gen/clips/g1e/g1e_s1227.mp4` | 23.4 | 2026-12-17T06:17:55-05:00 |
| g1f_wide | 1225 | 121 | 1280x736 | `tree_g1f_wide` | — | `assets/gen/clips/g1f_wide/g1f_wide_s1225.mp4` | 25.4 | 2026-12-17T06:18:21-05:00 |
| g1f_wide | 1226 | 121 | 1280x736 | `tree_g1f_wide` | — | `assets/gen/clips/g1f_wide/g1f_wide_s1226.mp4` | 24.0 | 2026-12-17T06:18:45-05:00 |
| g1f_wide | 1227 | 121 | 1280x736 | `tree_g1f_wide` | — | `assets/gen/clips/g1f_wide/g1f_wide_s1227.mp4` | 24.0 | 2026-12-17T06:19:09-05:00 |
| shirt_lit | 1225 | 121 | 1280x736 | `shirt` | — | `assets/gen/clips/shirt_lit/shirt_lit_s1225.mp4` | 25.3 | 2026-12-17T06:19:35-05:00 |
| shirt_lit | 1226 | 121 | 1280x736 | `shirt` | — | `assets/gen/clips/shirt_lit/shirt_lit_s1226.mp4` | 24.0 | 2026-12-17T06:19:59-05:00 |
| shirt_lit | 1227 | 121 | 1280x736 | `shirt` | — | `assets/gen/clips/shirt_lit/shirt_lit_s1227.mp4` | 24.0 | 2026-12-17T06:20:23-05:00 |
| tm52_shush | 1225 | 73 | 1280x736 | `assets/gen/stills/verse_09/verse_09_v3_s1225_pp_fp.png` | — | `assets/gen/clips/tm52_shush/tm52_shush_s1225.mp4` | 15.0 | 2026-12-17T06:20:38-05:00 |
| tm52_shush | 1226 | 73 | 1280x736 | `assets/gen/stills/verse_09/verse_09_v3_s1225_pp_fp.png` | — | `assets/gen/clips/tm52_shush/tm52_shush_s1226.mp4` | 13.2 | 2026-12-17T06:20:51-05:00 |
| tm52_shush | 1227 | 73 | 1280x736 | `assets/gen/stills/verse_09/verse_09_v3_s1225_pp_fp.png` | — | `assets/gen/clips/tm52_shush/tm52_shush_s1227.mp4` | 13.2 | 2026-12-17T06:21:04-05:00 |
| w_lit_l | 1225 | 121 | 1280x736 | `set_old_house` | the first (loop, 1.0) | `assets/gen/clips/w_lit_l/w_lit_l_s1225.mp4` | 33.1 | 2026-12-17T06:22:24-05:00 |
| w_lit_l | 1226 | 121 | 1280x736 | `set_old_house` | the first (loop, 1.0) | `assets/gen/clips/w_lit_l/w_lit_l_s1226.mp4` | 25.0 | 2026-12-17T06:22:49-05:00 |
| w_lit_l | 1227 | 121 | 1280x736 | `set_old_house` | the first (loop, 1.0) | `assets/gen/clips/w_lit_l/w_lit_l_s1227.mp4` | 25.3 | 2026-12-17T06:23:15-05:00 |
| n_01_l | 1225 | 121 | 1280x736 | `set_new_house` | the first (loop, 1.0) | `assets/gen/clips/n_01_l/n_01_l_s1225.mp4` | 27.0 | 2026-12-17T06:23:42-05:00 |
| n_01_l | 1226 | 121 | 1280x736 | `set_new_house` | the first (loop, 1.0) | `assets/gen/clips/n_01_l/n_01_l_s1226.mp4` | 25.0 | 2026-12-17T06:24:07-05:00 |
| n_01_l | 1227 | 121 | 1280x736 | `set_new_house` | the first (loop, 1.0) | `assets/gen/clips/n_01_l/n_01_l_s1227.mp4` | 25.2 | 2026-12-17T06:24:32-05:00 |
| e_cord_l | 1225 | 121 | 1280x736 | `set_neighbor` | the first (loop, 1.0) | `assets/gen/clips/e_cord_l/e_cord_l_s1225.mp4` | 27.1 | 2026-12-17T06:24:59-05:00 |
| e_cord_l | 1226 | 121 | 1280x736 | `set_neighbor` | the first (loop, 1.0) | `assets/gen/clips/e_cord_l/e_cord_l_s1226.mp4` | 25.0 | 2026-12-17T06:25:24-05:00 |
| e_cord_l | 1227 | 121 | 1280x736 | `set_neighbor` | the first (loop, 1.0) | `assets/gen/clips/e_cord_l/e_cord_l_s1227.mp4` | 25.2 | 2026-12-17T06:25:50-05:00 |
| street_l | 1225 | 241 | 1920x672 | `set_street` | the first (loop, 1.0) | `assets/gen/clips/street_l/street_l_s1225.mp4` | 98.1 | 2026-12-17T06:27:28-05:00 |
| street_l | 1226 | 241 | 1920x672 | `set_street` | the first (loop, 1.0) | `assets/gen/clips/street_l/street_l_s1226.mp4` | 96.1 | 2026-12-17T06:29:04-05:00 |
| g1a_l | 1225 | 121 | 1280x736 | `tree_g1a` | the first (loop, 1.0) | `assets/gen/clips/g1a_l/g1a_l_s1225.mp4` | 27.1 | 2026-12-17T06:29:31-05:00 |
| g1a_l | 1226 | 121 | 1280x736 | `tree_g1a` | the first (loop, 1.0) | `assets/gen/clips/g1a_l/g1a_l_s1226.mp4` | 25.0 | 2026-12-17T06:29:56-05:00 |
| g1a_l | 1227 | 121 | 1280x736 | `tree_g1a` | the first (loop, 1.0) | `assets/gen/clips/g1a_l/g1a_l_s1227.mp4` | 25.3 | 2026-12-17T06:30:22-05:00 |
| g1b_l | 1225 | 121 | 1280x736 | `tree_g1b` | the first (loop, 1.0) | `assets/gen/clips/g1b_l/g1b_l_s1225.mp4` | 35.6 | 2026-12-17T07:34:41-05:00 |
| g1b_l | 1226 | 121 | 1280x736 | `tree_g1b` | the first (loop, 1.0) | `assets/gen/clips/g1b_l/g1b_l_s1226.mp4` | 25.2 | 2026-12-17T07:35:06-05:00 |
| g1b_l | 1227 | 121 | 1280x736 | `tree_g1b` | the first (loop, 1.0) | `assets/gen/clips/g1b_l/g1b_l_s1227.mp4` | 26.0 | 2026-12-17T07:35:32-05:00 |
| g1c_l | 1225 | 121 | 1280x736 | `tree_g1c` | the first (loop, 1.0) | `assets/gen/clips/g1c_l/g1c_l_s1225.mp4` | 28.1 | 2026-12-17T07:36:01-05:00 |
| g1c_l | 1226 | 121 | 1280x736 | `tree_g1c` | the first (loop, 1.0) | `assets/gen/clips/g1c_l/g1c_l_s1226.mp4` | 25.2 | 2026-12-17T07:36:26-05:00 |
| g1c_l | 1227 | 121 | 1280x736 | `tree_g1c` | the first (loop, 1.0) | `assets/gen/clips/g1c_l/g1c_l_s1227.mp4` | 26.0 | 2026-12-17T07:36:52-05:00 |
| g1d_l | 1225 | 121 | 1280x736 | `tree_g1d` | the first (loop, 1.0) | `assets/gen/clips/g1d_l/g1d_l_s1225.mp4` | 27.0 | 2026-12-17T07:37:19-05:00 |
| g1d_l | 1226 | 121 | 1280x736 | `tree_g1d` | the first (loop, 1.0) | `assets/gen/clips/g1d_l/g1d_l_s1226.mp4` | 25.1 | 2026-12-17T07:37:44-05:00 |
| g1d_l | 1227 | 121 | 1280x736 | `tree_g1d` | the first (loop, 1.0) | `assets/gen/clips/g1d_l/g1d_l_s1227.mp4` | 25.4 | 2026-12-17T07:38:10-05:00 |
| g1e_l | 1225 | 121 | 1280x736 | `tree_g1e` | the first (loop, 1.0) | `assets/gen/clips/g1e_l/g1e_l_s1225.mp4` | 27.1 | 2026-12-17T07:38:37-05:00 |
| g1e_l | 1226 | 121 | 1280x736 | `tree_g1e` | the first (loop, 1.0) | `assets/gen/clips/g1e_l/g1e_l_s1226.mp4` | 25.1 | 2026-12-17T07:39:02-05:00 |
| g1e_l | 1227 | 121 | 1280x736 | `tree_g1e` | the first (loop, 1.0) | `assets/gen/clips/g1e_l/g1e_l_s1227.mp4` | 25.3 | 2026-12-17T07:39:27-05:00 |
| g1f_wide_l | 1225 | 121 | 1280x736 | `tree_g1f_wide` | the first (loop, 1.0) | `assets/gen/clips/g1f_wide_l/g1f_wide_l_s1225.mp4` | 27.1 | 2026-12-17T07:39:55-05:00 |
| g1f_wide_l | 1226 | 121 | 1280x736 | `tree_g1f_wide` | the first (loop, 1.0) | `assets/gen/clips/g1f_wide_l/g1f_wide_l_s1226.mp4` | 25.0 | 2026-12-17T07:40:20-05:00 |
| g1f_wide_l | 1227 | 121 | 1280x736 | `tree_g1f_wide` | the first (loop, 1.0) | `assets/gen/clips/g1f_wide_l/g1f_wide_l_s1227.mp4` | 25.3 | 2026-12-17T07:40:45-05:00 |
| n_04_l | 1225 | 121 | 1280x736 | `set_new_house_04` | the first (loop, 1.0) | `assets/gen/clips/n_04_l/n_04_l_s1225.mp4` | 27.1 | 2026-12-17T07:41:12-05:00 |
| n_04_l | 1226 | 121 | 1280x736 | `set_new_house_04` | the first (loop, 1.0) | `assets/gen/clips/n_04_l/n_04_l_s1226.mp4` | 25.0 | 2026-12-17T07:41:37-05:00 |
| n_04_l | 1227 | 121 | 1280x736 | `set_new_house_04` | the first (loop, 1.0) | `assets/gen/clips/n_04_l/n_04_l_s1227.mp4` | 25.1 | 2026-12-17T07:42:02-05:00 |
| n_07_l | 1225 | 121 | 1280x736 | `set_new_house_07` | the first (loop, 1.0) | `assets/gen/clips/n_07_l/n_07_l_s1225.mp4` | 27.1 | 2026-12-17T07:42:30-05:00 |
| n_07_l | 1226 | 121 | 1280x736 | `set_new_house_07` | the first (loop, 1.0) | `assets/gen/clips/n_07_l/n_07_l_s1226.mp4` | 25.0 | 2026-12-17T07:42:55-05:00 |
| n_07_l | 1227 | 121 | 1280x736 | `set_new_house_07` | the first (loop, 1.0) | `assets/gen/clips/n_07_l/n_07_l_s1227.mp4` | 25.2 | 2026-12-17T07:43:20-05:00 |
| n_10_l | 1225 | 121 | 1280x736 | `set_new_house_10` | the first (loop, 1.0) | `assets/gen/clips/n_10_l/n_10_l_s1225.mp4` | 27.1 | 2026-12-17T07:43:47-05:00 |
| n_10_l | 1226 | 121 | 1280x736 | `set_new_house_10` | the first (loop, 1.0) | `assets/gen/clips/n_10_l/n_10_l_s1226.mp4` | 25.0 | 2026-12-17T07:44:12-05:00 |
| n_10_l | 1227 | 121 | 1280x736 | `set_new_house_10` | the first (loop, 1.0) | `assets/gen/clips/n_10_l/n_10_l_s1227.mp4` | 25.1 | 2026-12-17T07:44:37-05:00 |
| n_12_l | 1225 | 121 | 1280x736 | `set_new_house_12` | the first (loop, 1.0) | `assets/gen/clips/n_12_l/n_12_l_s1225.mp4` | 25.2 | 2026-12-17T07:45:03-05:00 |
| n_12_l | 1226 | 121 | 1280x736 | `set_new_house_12` | the first (loop, 1.0) | `assets/gen/clips/n_12_l/n_12_l_s1226.mp4` | 25.3 | 2026-12-17T07:45:28-05:00 |
| n_12_l | 1227 | 121 | 1280x736 | `set_new_house_12` | the first (loop, 1.0) | `assets/gen/clips/n_12_l/n_12_l_s1227.mp4` | 25.3 | 2026-12-17T07:45:54-05:00 |
| shirt_lit_l | 1225 | 121 | 1280x736 | `shirt` | the first (loop, 1.0) | `assets/gen/clips/shirt_lit_l/shirt_lit_l_s1225.mp4` | 27.0 | 2026-12-17T07:46:21-05:00 |
| shirt_lit_l | 1226 | 121 | 1280x736 | `shirt` | the first (loop, 1.0) | `assets/gen/clips/shirt_lit_l/shirt_lit_l_s1226.mp4` | 25.0 | 2026-12-17T07:46:46-05:00 |
| shirt_lit_l | 1227 | 121 | 1280x736 | `shirt` | the first (loop, 1.0) | `assets/gen/clips/shirt_lit_l/shirt_lit_l_s1227.mp4` | 25.3 | 2026-12-17T07:47:11-05:00 |
| c1_v01 | 1225 | 121 | 1280x736 | `c1_v01` | the first (loop, 1.0) | `assets/gen/clips/c1_v01/c1_v01_s1225.mp4` | 32.2 | 2026-12-17T07:47:47-05:00 |
| c1_v01 | 1226 | 121 | 1280x736 | `c1_v01` | the first (loop, 1.0) | `assets/gen/clips/c1_v01/c1_v01_s1226.mp4` | 25.4 | 2026-12-17T07:48:12-05:00 |
| c1_v01 | 1227 | 121 | 1280x736 | `c1_v01` | the first (loop, 1.0) | `assets/gen/clips/c1_v01/c1_v01_s1227.mp4` | 25.4 | 2026-12-17T07:48:37-05:00 |
| c1_v07 | 1225 | 121 | 1280x736 | `c1_v07` | the first (loop, 1.0) | `assets/gen/clips/c1_v07/c1_v07_s1225.mp4` | 25.4 | 2026-12-17T07:49:03-05:00 |
| c1_v07 | 1226 | 121 | 1280x736 | `c1_v07` | the first (loop, 1.0) | `assets/gen/clips/c1_v07/c1_v07_s1226.mp4` | 25.3 | 2026-12-17T07:49:28-05:00 |
| c1_v07 | 1227 | 121 | 1280x736 | `c1_v07` | the first (loop, 1.0) | `assets/gen/clips/c1_v07/c1_v07_s1227.mp4` | 25.3 | 2026-12-17T07:49:54-05:00 |
| g1a_on | 1225 | 49 | 1280x736 | `tree_g1a_off` | `tree_g1a` (0.8) | `assets/gen/clips/g1a_on/g1a_on_s1225.mp4` | 13.0 | 2026-12-17T07:50:07-05:00 |
| g1a_on | 1226 | 49 | 1280x736 | `tree_g1a_off` | `tree_g1a` (0.8) | `assets/gen/clips/g1a_on/g1a_on_s1226.mp4` | 10.3 | 2026-12-17T07:50:17-05:00 |
| g1a_on | 1227 | 49 | 1280x736 | `tree_g1a_off` | `tree_g1a` (0.8) | `assets/gen/clips/g1a_on/g1a_on_s1227.mp4` | 10.3 | 2026-12-17T07:50:28-05:00 |
| g4_peer | 1225 | 121 | 1280x736 | `g4_peer` | — | `assets/gen/clips/g4_peer/g4_peer_s1225.mp4` | 25.4 | 2026-12-17T07:50:53-05:00 |
| g4_peer | 1226 | 121 | 1280x736 | `g4_peer` | — | `assets/gen/clips/g4_peer/g4_peer_s1226.mp4` | 24.1 | 2026-12-17T07:51:18-05:00 |
| g4_peer | 1227 | 121 | 1280x736 | `g4_peer` | — | `assets/gen/clips/g4_peer/g4_peer_s1227.mp4` | 24.0 | 2026-12-17T07:51:42-05:00 |
| g3_slot | 1225 | 121 | 1280x736 | `g3_slot` | — | `assets/gen/clips/g3_slot/g3_slot_s1225.mp4` | 26.0 | 2026-12-17T07:52:08-05:00 |
| g3_slot | 1226 | 121 | 1280x736 | `g3_slot` | — | `assets/gen/clips/g3_slot/g3_slot_s1226.mp4` | 24.0 | 2026-12-17T07:52:32-05:00 |
| g3_slot | 1227 | 121 | 1280x736 | `g3_slot` | — | `assets/gen/clips/g3_slot/g3_slot_s1227.mp4` | 24.0 | 2026-12-17T07:52:56-05:00 |
| g8_stopwatch | 1225 | 73 | 1280x736 | `g8_stopwatch` | the first (loop, 1.0) | `assets/gen/clips/g8_stopwatch/g8_stopwatch_s1225.mp4` | 17.0 | 2026-12-17T07:53:13-05:00 |
| g8_stopwatch | 1226 | 73 | 1280x736 | `g8_stopwatch` | the first (loop, 1.0) | `assets/gen/clips/g8_stopwatch/g8_stopwatch_s1226.mp4` | 15.0 | 2026-12-17T07:53:28-05:00 |
| g8_stopwatch | 1227 | 73 | 1280x736 | `g8_stopwatch` | the first (loop, 1.0) | `assets/gen/clips/g8_stopwatch/g8_stopwatch_s1227.mp4` | 15.0 | 2026-12-17T07:53:43-05:00 |
| d5_gust | 1225 | 73 | 1280x736 | `d5_backs` | the first (loop, 1.0) | `assets/gen/clips/d5_gust/d5_gust_s1225.mp4` | 17.0 | 2026-12-17T07:54:00-05:00 |
| d5_gust | 1226 | 73 | 1280x736 | `d5_backs` | the first (loop, 1.0) | `assets/gen/clips/d5_gust/d5_gust_s1226.mp4` | 15.0 | 2026-12-17T07:54:15-05:00 |
| d5_gust | 1227 | 73 | 1280x736 | `d5_backs` | the first (loop, 1.0) | `assets/gen/clips/d5_gust/d5_gust_s1227.mp4` | 15.0 | 2026-12-17T07:54:31-05:00 |
| door_handle | 1225 | 49 | 1280x736 | `door_handle` | — | `assets/gen/clips/door_handle/door_handle_s1225.mp4` | 11.0 | 2026-12-17T07:54:42-05:00 |
| door_handle | 1226 | 49 | 1280x736 | `door_handle` | — | `assets/gen/clips/door_handle/door_handle_s1226.mp4` | 9.0 | 2026-12-17T07:54:51-05:00 |
| door_handle | 1227 | 49 | 1280x736 | `door_handle` | — | `assets/gen/clips/door_handle/door_handle_s1227.mp4` | 9.0 | 2026-12-17T07:55:00-05:00 |
| shirt_dark | 1225 | 121 | 1280x736 | `shirt_dark` | the first (loop, 1.0) | `assets/gen/clips/shirt_dark/shirt_dark_s1225.mp4` | 27.0 | 2026-12-17T07:55:27-05:00 |
| shirt_dark | 1226 | 121 | 1280x736 | `shirt_dark` | the first (loop, 1.0) | `assets/gen/clips/shirt_dark/shirt_dark_s1226.mp4` | 25.0 | 2026-12-17T07:55:52-05:00 |
| shirt_dark | 1227 | 121 | 1280x736 | `shirt_dark` | the first (loop, 1.0) | `assets/gen/clips/shirt_dark/shirt_dark_s1227.mp4` | 25.3 | 2026-12-17T07:56:17-05:00 |
| w_dark | 1225 | 121 | 1280x736 | `set_old_house_dark` | the first (loop, 1.0) | `assets/gen/clips/w_dark/w_dark_s1225.mp4` | 27.0 | 2026-12-17T07:56:45-05:00 |
| w_dark | 1226 | 121 | 1280x736 | `set_old_house_dark` | the first (loop, 1.0) | `assets/gen/clips/w_dark/w_dark_s1226.mp4` | 25.0 | 2026-12-17T07:57:10-05:00 |
| w_dark | 1227 | 121 | 1280x736 | `set_old_house_dark` | the first (loop, 1.0) | `assets/gen/clips/w_dark/w_dark_s1227.mp4` | 25.3 | 2026-12-17T07:57:35-05:00 |
| g9 | 1225 | 121 | 1280x736 | `g9_guestbook` | the first (loop, 1.0) | `assets/gen/clips/g9/g9_s1225.mp4` | 27.0 | 2026-12-17T07:58:02-05:00 |
| g9 | 1226 | 121 | 1280x736 | `g9_guestbook` | the first (loop, 1.0) | `assets/gen/clips/g9/g9_s1226.mp4` | 25.2 | 2026-12-17T07:58:27-05:00 |
| g9 | 1227 | 121 | 1280x736 | `g9_guestbook` | the first (loop, 1.0) | `assets/gen/clips/g9/g9_s1227.mp4` | 25.3 | 2026-12-17T07:58:53-05:00 |
| g12_van | 1225 | 121 | 1280x736 | `g12_van` | the first (loop, 1.0) | `assets/gen/clips/g12_van/g12_van_s1225.mp4` | 27.1 | 2026-12-17T07:59:20-05:00 |
| g12_van | 1226 | 121 | 1280x736 | `g12_van` | the first (loop, 1.0) | `assets/gen/clips/g12_van/g12_van_s1226.mp4` | 25.0 | 2026-12-17T07:59:45-05:00 |
| g12_van | 1227 | 121 | 1280x736 | `g12_van` | the first (loop, 1.0) | `assets/gen/clips/g12_van/g12_van_s1227.mp4` | 25.1 | 2026-12-17T08:00:10-05:00 |
| g12_calendar | 1225 | 73 | 1280x736 | `g12_calendar` | the first (loop, 1.0) | `assets/gen/clips/g12_calendar/g12_calendar_s1225.mp4` | 16.5 | 2026-12-17T08:00:27-05:00 |
| g12_calendar | 1226 | 73 | 1280x736 | `g12_calendar` | the first (loop, 1.0) | `assets/gen/clips/g12_calendar/g12_calendar_s1226.mp4` | 15.0 | 2026-12-17T08:00:42-05:00 |
| g12_calendar | 1227 | 73 | 1280x736 | `g12_calendar` | the first (loop, 1.0) | `assets/gen/clips/g12_calendar/g12_calendar_s1227.mp4` | 15.0 | 2026-12-17T08:00:57-05:00 |
| g10_unroll | 1225 | 73 | 1280x736 | `set_old_house` | `g10_banner` (0.7) | `assets/gen/clips/g10_unroll/g10_unroll_s1225.mp4` | 18.0 | 2026-12-17T08:01:16-05:00 |
| g10_unroll | 1226 | 73 | 1280x736 | `set_old_house` | `g10_banner` (0.7) | `assets/gen/clips/g10_unroll/g10_unroll_s1226.mp4` | 15.5 | 2026-12-17T08:01:31-05:00 |
| g10_unroll | 1227 | 73 | 1280x736 | `set_old_house` | `g10_banner` (0.7) | `assets/gen/clips/g10_unroll/g10_unroll_s1227.mp4` | 15.4 | 2026-12-17T08:01:46-05:00 |
| tm71_tilt | 1225 | 121 | 1280x736 | `tree_g1f_wide` | `nursery_tag_fallen` (0.6) | `assets/gen/clips/tm71_tilt/tm71_tilt_s1225.mp4` | 29.1 | 2026-12-17T08:02:16-05:00 |
| tm71_tilt | 1226 | 121 | 1280x736 | `tree_g1f_wide` | `nursery_tag_fallen` (0.6) | `assets/gen/clips/tm71_tilt/tm71_tilt_s1226.mp4` | 27.1 | 2026-12-17T08:02:43-05:00 |
| tm71_tilt | 1227 | 121 | 1280x736 | `tree_g1f_wide` | `nursery_tag_fallen` (0.6) | `assets/gen/clips/tm71_tilt/tm71_tilt_s1227.mp4` | 27.2 | 2026-12-17T08:03:10-05:00 |
| tag_fallen | 1225 | 73 | 1280x736 | `nursery_tag_fallen` | the first (loop, 1.0) | `assets/gen/clips/tag_fallen/tag_fallen_s1225.mp4` | 17.0 | 2026-12-17T08:03:28-05:00 |
| tag_fallen | 1226 | 73 | 1280x736 | `nursery_tag_fallen` | the first (loop, 1.0) | `assets/gen/clips/tag_fallen/tag_fallen_s1226.mp4` | 15.0 | 2026-12-17T08:03:43-05:00 |
| tag_fallen | 1227 | 73 | 1280x736 | `nursery_tag_fallen` | the first (loop, 1.0) | `assets/gen/clips/tag_fallen/tag_fallen_s1227.mp4` | 15.0 | 2026-12-17T08:03:58-05:00 |
| g4_peer_l | 1225 | 121 | 1280x736 | `g4_peer` | the first (loop, 1.0) | `assets/gen/clips/g4_peer_l/g4_peer_l_s1225.mp4` | 33.1 | 2026-12-17T08:05:05-05:00 |
| g4_peer_l | 1226 | 121 | 1280x736 | `g4_peer` | the first (loop, 1.0) | `assets/gen/clips/g4_peer_l/g4_peer_l_s1226.mp4` | 25.1 | 2026-12-17T08:05:30-05:00 |
| g4_peer_l | 1227 | 121 | 1280x736 | `g4_peer` | the first (loop, 1.0) | `assets/gen/clips/g4_peer_l/g4_peer_l_s1227.mp4` | 25.3 | 2026-12-17T08:05:56-05:00 |
| d5_gust_2 | 1225 | 73 | 1280x736 | `d5_backs` | the first (loop, 1.0) | `assets/gen/clips/d5_gust_2/d5_gust_2_s1225.mp4` | 17.0 | 2026-12-17T08:06:13-05:00 |
| d5_gust_2 | 1226 | 73 | 1280x736 | `d5_backs` | the first (loop, 1.0) | `assets/gen/clips/d5_gust_2/d5_gust_2_s1226.mp4` | 15.0 | 2026-12-17T08:06:28-05:00 |
| d5_gust_2 | 1227 | 73 | 1280x736 | `d5_backs` | the first (loop, 1.0) | `assets/gen/clips/d5_gust_2/d5_gust_2_s1227.mp4` | 15.0 | 2026-12-17T08:06:43-05:00 |
| door_handle_2 | 1225 | 49 | 1280x736 | `door_handle` | the first (loop, 1.0) | `assets/gen/clips/door_handle_2/door_handle_2_s1225.mp4` | 12.0 | 2026-12-17T08:06:55-05:00 |
| door_handle_2 | 1226 | 49 | 1280x736 | `door_handle` | the first (loop, 1.0) | `assets/gen/clips/door_handle_2/door_handle_2_s1226.mp4` | 10.0 | 2026-12-17T08:07:05-05:00 |
| door_handle_2 | 1227 | 49 | 1280x736 | `door_handle` | the first (loop, 1.0) | `assets/gen/clips/door_handle_2/door_handle_2_s1227.mp4` | 10.0 | 2026-12-17T08:07:15-05:00 |
| g2_flood | 1225 | 73 | 1280x736 | `g2_window` | `g2_cards` (0.7) | `assets/gen/clips/g2_flood/g2_flood_s1225.mp4` | 23.2 | 2026-12-17T08:07:42-05:00 |
| g2_flood | 1226 | 73 | 1280x736 | `g2_window` | `g2_cards` (0.7) | `assets/gen/clips/g2_flood/g2_flood_s1226.mp4` | 16.0 | 2026-12-17T08:07:58-05:00 |
| g2_flood | 1227 | 73 | 1280x736 | `g2_window` | `g2_cards` (0.7) | `assets/gen/clips/g2_flood/g2_flood_s1227.mp4` | 16.1 | 2026-12-17T08:08:14-05:00 |
| g6_dim | 1225 | 97 | 1280x736 | `g6_gauge` | `g6_dim` (0.7) | `assets/gen/clips/g6_dim/g6_dim_s1225.mp4` | 23.1 | 2026-12-17T08:08:38-05:00 |
| g6_dim | 1226 | 97 | 1280x736 | `g6_gauge` | `g6_dim` (0.7) | `assets/gen/clips/g6_dim/g6_dim_s1226.mp4` | 21.3 | 2026-12-17T08:08:59-05:00 |
| g6_dim | 1227 | 97 | 1280x736 | `g6_gauge` | `g6_dim` (0.7) | `assets/gen/clips/g6_dim/g6_dim_s1227.mp4` | 21.3 | 2026-12-17T08:09:20-05:00 |
| g7_dark | 1225 | 121 | 1280x736 | `g7_wing` | `g7_dark` (0.7) | `assets/gen/clips/g7_dark/g7_dark_s1225.mp4` | 28.5 | 2026-12-17T08:09:49-05:00 |
| g7_dark | 1226 | 121 | 1280x736 | `g7_wing` | `g7_dark` (0.7) | `assets/gen/clips/g7_dark/g7_dark_s1226.mp4` | 27.1 | 2026-12-17T08:10:16-05:00 |
| g7_dark | 1227 | 121 | 1280x736 | `g7_wing` | `g7_dark` (0.7) | `assets/gen/clips/g7_dark/g7_dark_s1227.mp4` | 27.1 | 2026-12-17T08:10:44-05:00 |
| g8_timelapse | 1225 | 121 | 1280x736 | `g8_wait` | `g8_wait_snow` (0.7) | `assets/gen/clips/g8_timelapse/g8_timelapse_s1225.mp4` | 28.4 | 2026-12-17T08:11:12-05:00 |
| g8_timelapse | 1226 | 121 | 1280x736 | `g8_wait` | `g8_wait_snow` (0.7) | `assets/gen/clips/g8_timelapse/g8_timelapse_s1226.mp4` | 27.1 | 2026-12-17T08:11:39-05:00 |
| g8_timelapse | 1227 | 121 | 1280x736 | `g8_wait` | `g8_wait_snow` (0.7) | `assets/gen/clips/g8_timelapse/g8_timelapse_s1227.mp4` | 27.1 | 2026-12-17T08:12:07-05:00 |
| door_burst | 1225 | 49 | 1280x736 | `door_closed` | `door_open` (0.7) | `assets/gen/clips/door_burst/door_burst_s1225.mp4` | 12.2 | 2026-12-17T08:12:19-05:00 |
| door_burst | 1226 | 49 | 1280x736 | `door_closed` | `door_open` (0.7) | `assets/gen/clips/door_burst/door_burst_s1226.mp4` | 10.4 | 2026-12-17T08:12:30-05:00 |
| door_burst | 1227 | 49 | 1280x736 | `door_closed` | `door_open` (0.7) | `assets/gen/clips/door_burst/door_burst_s1227.mp4` | 10.4 | 2026-12-17T08:12:40-05:00 |
| door_slam | 1225 | 49 | 1280x736 | `door_open` | `door_closed` (0.7) | `assets/gen/clips/door_slam/door_slam_s1225.mp4` | 12.2 | 2026-12-17T08:12:53-05:00 |
| door_slam | 1226 | 49 | 1280x736 | `door_open` | `door_closed` (0.7) | `assets/gen/clips/door_slam/door_slam_s1226.mp4` | 10.4 | 2026-12-17T08:13:03-05:00 |
| door_slam | 1227 | 49 | 1280x736 | `door_open` | `door_closed` (0.7) | `assets/gen/clips/door_slam/door_slam_s1227.mp4` | 10.4 | 2026-12-17T08:13:14-05:00 |
| door_bang | 1225 | 49 | 1280x736 | `door_closed` | `door_open` (0.7) | `assets/gen/clips/door_bang/door_bang_s1225.mp4` | 12.2 | 2026-12-17T08:13:27-05:00 |
| door_bang | 1226 | 49 | 1280x736 | `door_closed` | `door_open` (0.7) | `assets/gen/clips/door_bang/door_bang_s1226.mp4` | 10.4 | 2026-12-17T08:13:37-05:00 |
| door_bang | 1227 | 49 | 1280x736 | `door_closed` | `door_open` (0.7) | `assets/gen/clips/door_bang/door_bang_s1227.mp4` | 10.4 | 2026-12-17T08:13:47-05:00 |
| door_slow | 1225 | 121 | 1280x736 | `door_closed` | `door_open` (0.7) | `assets/gen/clips/door_slow/door_slow_s1225.mp4` | 29.1 | 2026-12-17T08:14:17-05:00 |
| door_slow | 1226 | 121 | 1280x736 | `door_closed` | `door_open` (0.7) | `assets/gen/clips/door_slow/door_slow_s1226.mp4` | 27.1 | 2026-12-17T08:14:44-05:00 |
| door_slow | 1227 | 121 | 1280x736 | `door_closed` | `door_open` (0.7) | `assets/gen/clips/door_slow/door_slow_s1227.mp4` | 27.1 | 2026-12-17T08:15:11-05:00 |
| c1_v03 | 1225 | 121 | 1280x736 | `c1_v03` | the first (loop, 1.0) | `assets/gen/clips/c1_v03/c1_v03_s1225.mp4` | 32.2 | 2026-12-17T08:15:47-05:00 |
| c1_v03 | 1226 | 121 | 1280x736 | `c1_v03` | the first (loop, 1.0) | `assets/gen/clips/c1_v03/c1_v03_s1226.mp4` | 25.0 | 2026-12-17T08:16:12-05:00 |
| c1_v03 | 1227 | 121 | 1280x736 | `c1_v03` | the first (loop, 1.0) | `assets/gen/clips/c1_v03/c1_v03_s1227.mp4` | 25.3 | 2026-12-17T08:16:37-05:00 |
| tm05_arrive | 1225 | 121 | 1280x736 | `tm05_arrive_lead` | — | `assets/gen/clips/tm05_arrive/tm05_arrive_s1225.mp4` | 25.2 | 2026-12-17T08:17:02-05:00 |
| tm05_arrive | 1226 | 121 | 1280x736 | `tm05_arrive_lead` | — | `assets/gen/clips/tm05_arrive/tm05_arrive_s1226.mp4` | 24.0 | 2026-12-17T08:17:26-05:00 |
| tm05_arrive | 1227 | 121 | 1280x736 | `tm05_arrive_lead` | — | `assets/gen/clips/tm05_arrive/tm05_arrive_s1227.mp4` | 24.0 | 2026-12-17T08:17:51-05:00 |
| reader_read | 1225 | 121 | 1280x736 | `reader` | — | `assets/gen/clips/reader_read/reader_read_s1225.mp4` | 25.1 | 2026-12-17T08:18:16-05:00 |
| reader_read | 1226 | 121 | 1280x736 | `reader` | — | `assets/gen/clips/reader_read/reader_read_s1226.mp4` | 24.0 | 2026-12-17T08:18:40-05:00 |
| reader_read | 1227 | 121 | 1280x736 | `reader` | — | `assets/gen/clips/reader_read/reader_read_s1227.mp4` | 23.4 | 2026-12-17T08:19:03-05:00 |
| reader_close | 1225 | 97 | 1280x736 | `reader` | — | `assets/gen/clips/reader_close/reader_close_s1225.mp4` | 20.0 | 2026-12-17T08:19:23-05:00 |
| reader_close | 1226 | 97 | 1280x736 | `reader` | — | `assets/gen/clips/reader_close/reader_close_s1226.mp4` | 18.1 | 2026-12-17T08:19:41-05:00 |
| reader_close | 1227 | 97 | 1280x736 | `reader` | — | `assets/gen/clips/reader_close/reader_close_s1227.mp4` | 18.1 | 2026-12-17T08:19:59-05:00 |
| coda | 1225 | 161 | 1280x736 | `coda_night` | the first (loop, 1.0) | `assets/gen/clips/coda/coda_s1225.mp4` | 36.3 | 2026-12-17T08:20:36-05:00 |
| coda | 1226 | 161 | 1280x736 | `coda_night` | the first (loop, 1.0) | `assets/gen/clips/coda/coda_s1226.mp4` | 35.1 | 2026-12-17T08:21:11-05:00 |
| coda | 1227 | 161 | 1280x736 | `coda_night` | the first (loop, 1.0) | `assets/gen/clips/coda/coda_s1227.mp4` | 35.1 | 2026-12-17T08:21:46-05:00 |
| g11 | 1225 | 161 | 1280x736 | `g11_eleven` | — | `assets/gen/clips/g11/g11_s1225.mp4` | 35.0 | 2026-12-17T08:22:22-05:00 |
| g11 | 1226 | 161 | 1280x736 | `g11_eleven` | — | `assets/gen/clips/g11/g11_s1226.mp4` | 33.1 | 2026-12-17T08:22:55-05:00 |
| g11 | 1227 | 161 | 1280x736 | `g11_eleven` | — | `assets/gen/clips/g11/g11_s1227.mp4` | 33.0 | 2026-12-17T08:23:28-05:00 |
| g2_hold | 1225 | 121 | 1280x736 | `g2_cards` | the first (loop, 1.0) | `assets/gen/clips/g2_hold/g2_hold_s1225.mp4` | 32.2 | 2026-12-17T08:24:03-05:00 |
| g2_hold | 1226 | 121 | 1280x736 | `g2_cards` | the first (loop, 1.0) | `assets/gen/clips/g2_hold/g2_hold_s1226.mp4` | 25.2 | 2026-12-17T08:24:28-05:00 |
| g2_hold | 1227 | 121 | 1280x736 | `g2_cards` | the first (loop, 1.0) | `assets/gen/clips/g2_hold/g2_hold_s1227.mp4` | 25.4 | 2026-12-17T08:24:54-05:00 |
| g6_hold | 1225 | 121 | 1280x736 | `g6_dim` | the first (loop, 1.0) | `assets/gen/clips/g6_hold/g6_hold_s1225.mp4` | 27.1 | 2026-12-17T08:25:21-05:00 |
| g6_hold | 1226 | 121 | 1280x736 | `g6_dim` | the first (loop, 1.0) | `assets/gen/clips/g6_hold/g6_hold_s1226.mp4` | 25.0 | 2026-12-17T08:25:46-05:00 |
| g6_hold | 1227 | 121 | 1280x736 | `g6_dim` | the first (loop, 1.0) | `assets/gen/clips/g6_hold/g6_hold_s1227.mp4` | 25.3 | 2026-12-17T08:26:11-05:00 |
| g7_hold | 1225 | 121 | 1280x736 | `g7_dark` | the first (loop, 1.0) | `assets/gen/clips/g7_hold/g7_hold_s1225.mp4` | 27.0 | 2026-12-17T08:26:39-05:00 |
| g7_hold | 1226 | 121 | 1280x736 | `g7_dark` | the first (loop, 1.0) | `assets/gen/clips/g7_hold/g7_hold_s1226.mp4` | 25.1 | 2026-12-17T08:27:04-05:00 |
| g7_hold | 1227 | 121 | 1280x736 | `g7_dark` | the first (loop, 1.0) | `assets/gen/clips/g7_hold/g7_hold_s1227.mp4` | 25.3 | 2026-12-17T08:27:29-05:00 |
| w_dark_2 | 1225 | 121 | 1280x736 | `set_old_house_dark` | the first (loop, 1.0) | `assets/gen/clips/w_dark_2/w_dark_2_s1225.mp4` | 33.1 | 2026-12-17T08:28:41-05:00 |
| w_dark_2 | 1226 | 121 | 1280x736 | `set_old_house_dark` | the first (loop, 1.0) | `assets/gen/clips/w_dark_2/w_dark_2_s1226.mp4` | 25.0 | 2026-12-17T08:29:06-05:00 |
| w_dark_2 | 1227 | 121 | 1280x736 | `set_old_house_dark` | the first (loop, 1.0) | `assets/gen/clips/w_dark_2/w_dark_2_s1227.mp4` | 25.3 | 2026-12-17T08:29:31-05:00 |
| g3_slot_2 | 1225 | 121 | 1280x736 | `g3_slot` | — | `assets/gen/clips/g3_slot_2/g3_slot_2_s1225.mp4` | 25.2 | 2026-12-17T08:29:56-05:00 |
| g3_slot_2 | 1226 | 121 | 1280x736 | `g3_slot` | — | `assets/gen/clips/g3_slot_2/g3_slot_2_s1226.mp4` | 24.0 | 2026-12-17T08:30:20-05:00 |
| g3_slot_2 | 1227 | 121 | 1280x736 | `g3_slot` | — | `assets/gen/clips/g3_slot_2/g3_slot_2_s1227.mp4` | 24.0 | 2026-12-17T08:30:44-05:00 |
| c1_v03_2 | 1225 | 121 | 1280x736 | `c1_v03` | the first (loop, 1.0) | `assets/gen/clips/c1_v03_2/c1_v03_2_s1225.mp4` | 27.1 | 2026-12-17T08:31:12-05:00 |
| c1_v03_2 | 1226 | 121 | 1280x736 | `c1_v03` | the first (loop, 1.0) | `assets/gen/clips/c1_v03_2/c1_v03_2_s1226.mp4` | 25.0 | 2026-12-17T08:31:37-05:00 |
| c1_v03_2 | 1227 | 121 | 1280x736 | `c1_v03` | the first (loop, 1.0) | `assets/gen/clips/c1_v03_2/c1_v03_2_s1227.mp4` | 25.0 | 2026-12-17T08:32:02-05:00 |
| g3_pilot | 1225 | 121 | 1280x736 | `g3_pilot` | — | `assets/gen/clips/g3_pilot/g3_pilot_s1225.mp4` | 34.4 | 2026-12-17T22:27:31-05:00 |
| g3_pilot | 1226 | 121 | 1280x736 | `g3_pilot` | — | `assets/gen/clips/g3_pilot/g3_pilot_s1226.mp4` | 24.1 | 2026-12-17T22:27:55-05:00 |
| g3_pilot | 1227 | 121 | 1280x736 | `g3_pilot` | — | `assets/gen/clips/g3_pilot/g3_pilot_s1227.mp4` | 23.4 | 2026-12-17T22:28:19-05:00 |
| g3_prim | 1225 | 121 | 1280x736 | `g3_prim` | — | `assets/gen/clips/g3_prim/g3_prim_s1225.mp4` | 27.1 | 2026-12-17T22:28:46-05:00 |
| g3_prim | 1226 | 121 | 1280x736 | `g3_prim` | — | `assets/gen/clips/g3_prim/g3_prim_s1226.mp4` | 24.0 | 2026-12-17T22:29:10-05:00 |
| g3_prim | 1227 | 121 | 1280x736 | `g3_prim` | — | `assets/gen/clips/g3_prim/g3_prim_s1227.mp4` | 23.4 | 2026-12-17T22:29:33-05:00 |
| g3_twin | 1225 | 121 | 1280x736 | `g3_twin` | — | `assets/gen/clips/g3_twin/g3_twin_s1225.mp4` | 25.3 | 2026-12-17T22:29:59-05:00 |
| g3_twin | 1226 | 121 | 1280x736 | `g3_twin` | — | `assets/gen/clips/g3_twin/g3_twin_s1226.mp4` | 24.0 | 2026-12-17T22:30:23-05:00 |
| g3_twin | 1227 | 121 | 1280x736 | `g3_twin` | — | `assets/gen/clips/g3_twin/g3_twin_s1227.mp4` | 23.3 | 2026-12-17T22:30:46-05:00 |
| g3_maint | 1225 | 121 | 1280x736 | `g3_maint` | — | `assets/gen/clips/g3_maint/g3_maint_s1225.mp4` | 25.2 | 2026-12-17T22:31:12-05:00 |
| g3_maint | 1226 | 121 | 1280x736 | `g3_maint` | — | `assets/gen/clips/g3_maint/g3_maint_s1226.mp4` | 24.0 | 2026-12-17T22:31:36-05:00 |
| g3_maint | 1227 | 121 | 1280x736 | `g3_maint` | — | `assets/gen/clips/g3_maint/g3_maint_s1227.mp4` | 23.4 | 2026-12-17T22:31:59-05:00 |
| g3_drift | 1225 | 121 | 1280x736 | `g3_drift` | — | `assets/gen/clips/g3_drift/g3_drift_s1225.mp4` | 25.2 | 2026-12-17T22:32:25-05:00 |
| g3_drift | 1226 | 121 | 1280x736 | `g3_drift` | — | `assets/gen/clips/g3_drift/g3_drift_s1226.mp4` | 24.0 | 2026-12-17T22:32:49-05:00 |
| g3_drift | 1227 | 121 | 1280x736 | `g3_drift` | — | `assets/gen/clips/g3_drift/g3_drift_s1227.mp4` | 23.4 | 2026-12-17T22:33:12-05:00 |
| g3_heap | 1225 | 121 | 1280x736 | `g3_heap` | — | `assets/gen/clips/g3_heap/g3_heap_s1225.mp4` | 25.2 | 2026-12-17T22:33:38-05:00 |
| g3_heap | 1226 | 121 | 1280x736 | `g3_heap` | — | `assets/gen/clips/g3_heap/g3_heap_s1226.mp4` | 24.0 | 2026-12-17T22:34:02-05:00 |
| g3_heap | 1227 | 121 | 1280x736 | `g3_heap` | — | `assets/gen/clips/g3_heap/g3_heap_s1227.mp4` | 23.4 | 2026-12-17T22:34:25-05:00 |
| g2_flood_q | 1225 | 73 | 1280x736 | `g2_q` | `g2_cards` (0.7) | `assets/gen/clips/g2_flood_q/g2_flood_q_s1225.mp4` | 18.1 | 2026-12-17T22:34:44-05:00 |
| g2_flood_q | 1226 | 73 | 1280x736 | `g2_q` | `g2_cards` (0.7) | `assets/gen/clips/g2_flood_q/g2_flood_q_s1226.mp4` | 15.5 | 2026-12-17T22:34:59-05:00 |
| g2_flood_q | 1227 | 73 | 1280x736 | `g2_q` | `g2_cards` (0.7) | `assets/gen/clips/g2_flood_q/g2_flood_q_s1227.mp4` | 15.5 | 2026-12-17T22:35:15-05:00 |
| g2_flood_half | 1225 | 73 | 1280x736 | `assets/gen/stills/g2_q/g2_q_s1227.png` | `g2_cards` (0.7) | `assets/gen/clips/g2_flood_half/g2_flood_half_s1225.mp4` | 17.2 | 2026-12-17T22:35:32-05:00 |
| g2_flood_half | 1226 | 73 | 1280x736 | `assets/gen/stills/g2_q/g2_q_s1227.png` | `g2_cards` (0.7) | `assets/gen/clips/g2_flood_half/g2_flood_half_s1226.mp4` | 15.5 | 2026-12-17T22:35:48-05:00 |
| g2_flood_half | 1227 | 73 | 1280x736 | `assets/gen/stills/g2_q/g2_q_s1227.png` | `g2_cards` (0.7) | `assets/gen/clips/g2_flood_half/g2_flood_half_s1227.mp4` | 15.5 | 2026-12-17T22:36:03-05:00 |
| g2_flood_most | 1225 | 73 | 1280x736 | `g2_most` | `g2_cards` (0.7) | `assets/gen/clips/g2_flood_most/g2_flood_most_s1225.mp4` | 17.2 | 2026-12-17T22:36:21-05:00 |
| g2_flood_most | 1226 | 73 | 1280x736 | `g2_most` | `g2_cards` (0.7) | `assets/gen/clips/g2_flood_most/g2_flood_most_s1226.mp4` | 16.1 | 2026-12-17T22:36:37-05:00 |
| g2_flood_most | 1227 | 73 | 1280x736 | `g2_most` | `g2_cards` (0.7) | `assets/gen/clips/g2_flood_most/g2_flood_most_s1227.mp4` | 15.5 | 2026-12-17T22:36:52-05:00 |
| g2_spill | 1225 | 73 | 1280x736 | `g2_roof` | — | `assets/gen/clips/g2_spill/g2_spill_s1225.mp4` | 15.0 | 2026-12-17T22:37:08-05:00 |
| g2_spill | 1226 | 73 | 1280x736 | `g2_roof` | — | `assets/gen/clips/g2_spill/g2_spill_s1226.mp4` | 13.2 | 2026-12-17T22:37:21-05:00 |
| g2_spill | 1227 | 73 | 1280x736 | `g2_roof` | — | `assets/gen/clips/g2_spill/g2_spill_s1227.mp4` | 13.2 | 2026-12-17T22:37:34-05:00 |
| g4_snow_l | 1225 | 121 | 1280x736 | `g4_snow` | the first (loop, 1.0) | `assets/gen/clips/g4_snow_l/g4_snow_l_s1225.mp4` | 27.0 | 2026-12-17T22:38:01-05:00 |
| g4_snow_l | 1226 | 121 | 1280x736 | `g4_snow` | the first (loop, 1.0) | `assets/gen/clips/g4_snow_l/g4_snow_l_s1226.mp4` | 25.1 | 2026-12-17T22:38:27-05:00 |
| g4_snow_l | 1227 | 121 | 1280x736 | `g4_snow` | the first (loop, 1.0) | `assets/gen/clips/g4_snow_l/g4_snow_l_s1227.mp4` | 25.1 | 2026-12-17T22:38:52-05:00 |
| g4_deep_l | 1225 | 121 | 1280x736 | `g4_deep` | the first (loop, 1.0) | `assets/gen/clips/g4_deep_l/g4_deep_l_s1225.mp4` | 27.0 | 2026-12-17T22:39:19-05:00 |
| g4_deep_l | 1226 | 121 | 1280x736 | `g4_deep` | the first (loop, 1.0) | `assets/gen/clips/g4_deep_l/g4_deep_l_s1226.mp4` | 25.1 | 2026-12-17T22:39:44-05:00 |
| g4_deep_l | 1227 | 121 | 1280x736 | `g4_deep` | the first (loop, 1.0) | `assets/gen/clips/g4_deep_l/g4_deep_l_s1227.mp4` | 25.3 | 2026-12-17T22:40:09-05:00 |
| g6_close_l | 1225 | 121 | 1280x736 | `g6_close` | the first (loop, 1.0) | `assets/gen/clips/g6_close_l/g6_close_l_s1225.mp4` | 27.0 | 2026-12-17T22:40:37-05:00 |
| g6_close_l | 1226 | 121 | 1280x736 | `g6_close` | the first (loop, 1.0) | `assets/gen/clips/g6_close_l/g6_close_l_s1226.mp4` | 25.1 | 2026-12-17T22:41:02-05:00 |
| g6_close_l | 1227 | 121 | 1280x736 | `g6_close` | the first (loop, 1.0) | `assets/gen/clips/g6_close_l/g6_close_l_s1227.mp4` | 25.2 | 2026-12-17T22:41:27-05:00 |
| g7_more | 1225 | 121 | 1280x736 | `g7_dark` | `g7_deeper` (0.7) | `assets/gen/clips/g7_more/g7_more_s1225.mp4` | 29.1 | 2026-12-17T22:41:56-05:00 |
| g7_more | 1226 | 121 | 1280x736 | `g7_dark` | `g7_deeper` (0.7) | `assets/gen/clips/g7_more/g7_more_s1226.mp4` | 27.1 | 2026-12-17T22:42:24-05:00 |
| g7_more | 1227 | 121 | 1280x736 | `g7_dark` | `g7_deeper` (0.7) | `assets/gen/clips/g7_more/g7_more_s1227.mp4` | 27.1 | 2026-12-17T22:42:51-05:00 |
| g8_more | 1225 | 121 | 1280x736 | `g8_wait_snow` | `g8_deeper` (0.7) | `assets/gen/clips/g8_more/g8_more_s1225.mp4` | 28.5 | 2026-12-17T22:43:20-05:00 |
| g8_more | 1226 | 121 | 1280x736 | `g8_wait_snow` | `g8_deeper` (0.7) | `assets/gen/clips/g8_more/g8_more_s1226.mp4` | 27.1 | 2026-12-17T22:43:47-05:00 |
| g8_more | 1227 | 121 | 1280x736 | `g8_wait_snow` | `g8_deeper` (0.7) | `assets/gen/clips/g8_more/g8_more_s1227.mp4` | 27.1 | 2026-12-17T22:44:14-05:00 |
| g8_watch_frost_l | 1225 | 73 | 1280x736 | `g8_watch_frost` | the first (loop, 1.0) | `assets/gen/clips/g8_watch_frost_l/g8_watch_frost_l_s1225.mp4` | 17.0 | 2026-12-17T22:44:31-05:00 |
| g8_watch_frost_l | 1226 | 73 | 1280x736 | `g8_watch_frost` | the first (loop, 1.0) | `assets/gen/clips/g8_watch_frost_l/g8_watch_frost_l_s1226.mp4` | 15.0 | 2026-12-17T22:44:46-05:00 |
| g8_watch_frost_l | 1227 | 73 | 1280x736 | `g8_watch_frost` | the first (loop, 1.0) | `assets/gen/clips/g8_watch_frost_l/g8_watch_frost_l_s1227.mp4` | 15.0 | 2026-12-17T22:45:01-05:00 |
| g9_snow_l | 1225 | 121 | 1280x736 | `g9_snow` | the first (loop, 1.0) | `assets/gen/clips/g9_snow_l/g9_snow_l_s1225.mp4` | 27.0 | 2026-12-17T22:45:28-05:00 |
| g9_snow_l | 1226 | 121 | 1280x736 | `g9_snow` | the first (loop, 1.0) | `assets/gen/clips/g9_snow_l/g9_snow_l_s1226.mp4` | 25.1 | 2026-12-17T22:45:54-05:00 |
| g9_snow_l | 1227 | 121 | 1280x736 | `g9_snow` | the first (loop, 1.0) | `assets/gen/clips/g9_snow_l/g9_snow_l_s1227.mp4` | 25.2 | 2026-12-17T22:46:19-05:00 |
| g9_dust_l | 1225 | 121 | 1280x736 | `assets/gen/stills/g9_snow/g9_snow_s1226.png` | the first (loop, 1.0) | `assets/gen/clips/g9_dust_l/g9_dust_l_s1225.mp4` | 27.1 | 2026-12-17T22:46:46-05:00 |
| g9_dust_l | 1226 | 121 | 1280x736 | `assets/gen/stills/g9_snow/g9_snow_s1226.png` | the first (loop, 1.0) | `assets/gen/clips/g9_dust_l/g9_dust_l_s1226.mp4` | 25.1 | 2026-12-17T22:47:11-05:00 |
| g9_dust_l | 1227 | 121 | 1280x736 | `assets/gen/stills/g9_snow/g9_snow_s1226.png` | the first (loop, 1.0) | `assets/gen/clips/g9_dust_l/g9_dust_l_s1227.mp4` | 25.4 | 2026-12-17T22:47:36-05:00 |
| g10_sag_l | 1225 | 121 | 1280x736 | `g10_sag` | the first (loop, 1.0) | `assets/gen/clips/g10_sag_l/g10_sag_l_s1225.mp4` | 27.0 | 2026-12-17T22:48:04-05:00 |
| g10_sag_l | 1226 | 121 | 1280x736 | `g10_sag` | the first (loop, 1.0) | `assets/gen/clips/g10_sag_l/g10_sag_l_s1226.mp4` | 25.1 | 2026-12-17T22:48:29-05:00 |
| g10_sag_l | 1227 | 121 | 1280x736 | `g10_sag` | the first (loop, 1.0) | `assets/gen/clips/g10_sag_l/g10_sag_l_s1227.mp4` | 25.4 | 2026-12-17T22:48:54-05:00 |
| g11_back | 1225 | 121 | 1280x736 | `g11_back` | — | `assets/gen/clips/g11_back/g11_back_s1225.mp4` | 25.4 | 2026-12-17T22:49:20-05:00 |
| g11_back | 1226 | 121 | 1280x736 | `g11_back` | — | `assets/gen/clips/g11_back/g11_back_s1226.mp4` | 24.0 | 2026-12-17T22:49:44-05:00 |
| g11_back | 1227 | 121 | 1280x736 | `g11_back` | — | `assets/gen/clips/g11_back/g11_back_s1227.mp4` | 24.0 | 2026-12-17T22:50:08-05:00 |
| hang_lead | 1225 | 73 | 1280x736 | `hang_lead` | — | `assets/gen/clips/hang_lead/hang_lead_s1225.mp4` | 15.1 | 2026-12-17T22:50:23-05:00 |
| hang_lead | 1226 | 73 | 1280x736 | `hang_lead` | — | `assets/gen/clips/hang_lead/hang_lead_s1226.mp4` | 13.3 | 2026-12-17T22:50:37-05:00 |
| hang_lead | 1227 | 73 | 1280x736 | `hang_lead` | — | `assets/gen/clips/hang_lead/hang_lead_s1227.mp4` | 13.2 | 2026-12-17T22:50:50-05:00 |
| hang_prim | 1225 | 73 | 1280x736 | `hang_prim` | — | `assets/gen/clips/hang_prim/hang_prim_s1225.mp4` | 15.2 | 2026-12-17T22:51:05-05:00 |
| hang_prim | 1226 | 73 | 1280x736 | `hang_prim` | — | `assets/gen/clips/hang_prim/hang_prim_s1226.mp4` | 13.4 | 2026-12-17T22:51:19-05:00 |
| hang_prim | 1227 | 73 | 1280x736 | `hang_prim` | — | `assets/gen/clips/hang_prim/hang_prim_s1227.mp4` | 13.3 | 2026-12-17T22:51:32-05:00 |
| hang_twin | 1225 | 73 | 1280x736 | `hang_twin` | — | `assets/gen/clips/hang_twin/hang_twin_s1225.mp4` | 15.1 | 2026-12-17T22:51:47-05:00 |
| hang_twin | 1226 | 73 | 1280x736 | `hang_twin` | — | `assets/gen/clips/hang_twin/hang_twin_s1226.mp4` | 13.3 | 2026-12-17T22:52:00-05:00 |
| hang_twin | 1227 | 73 | 1280x736 | `hang_twin` | — | `assets/gen/clips/hang_twin/hang_twin_s1227.mp4` | 13.2 | 2026-12-17T22:52:14-05:00 |
| door_handle_frost_l | 1225 | 49 | 1280x736 | `door_handle_frost` | the first (loop, 1.0) | `assets/gen/clips/door_handle_frost_l/door_handle_frost_l_s1225.mp4` | 12.0 | 2026-12-17T22:52:26-05:00 |
| door_handle_frost_l | 1226 | 49 | 1280x736 | `door_handle_frost` | the first (loop, 1.0) | `assets/gen/clips/door_handle_frost_l/door_handle_frost_l_s1226.mp4` | 10.0 | 2026-12-17T22:52:36-05:00 |
| door_handle_frost_l | 1227 | 49 | 1280x736 | `door_handle_frost` | the first (loop, 1.0) | `assets/gen/clips/door_handle_frost_l/door_handle_frost_l_s1227.mp4` | 10.0 | 2026-12-17T22:52:46-05:00 |
| door_handle_ice_l | 1225 | 49 | 1280x736 | `door_handle_ice` | the first (loop, 1.0) | `assets/gen/clips/door_handle_ice_l/door_handle_ice_l_s1225.mp4` | 12.0 | 2026-12-17T22:52:58-05:00 |
| door_handle_ice_l | 1226 | 49 | 1280x736 | `door_handle_ice` | the first (loop, 1.0) | `assets/gen/clips/door_handle_ice_l/door_handle_ice_l_s1226.mp4` | 10.0 | 2026-12-17T22:53:08-05:00 |
| door_handle_ice_l | 1227 | 49 | 1280x736 | `door_handle_ice` | the first (loop, 1.0) | `assets/gen/clips/door_handle_ice_l/door_handle_ice_l_s1227.mp4` | 10.0 | 2026-12-17T22:53:18-05:00 |
| door_handle_snow_l | 1225 | 49 | 1280x736 | `door_handle_snow` | the first (loop, 1.0) | `assets/gen/clips/door_handle_snow_l/door_handle_snow_l_s1225.mp4` | 12.0 | 2026-12-17T22:53:31-05:00 |
| door_handle_snow_l | 1226 | 49 | 1280x736 | `door_handle_snow` | the first (loop, 1.0) | `assets/gen/clips/door_handle_snow_l/door_handle_snow_l_s1226.mp4` | 10.0 | 2026-12-17T22:53:41-05:00 |
| door_handle_snow_l | 1227 | 49 | 1280x736 | `door_handle_snow` | the first (loop, 1.0) | `assets/gen/clips/door_handle_snow_l/door_handle_snow_l_s1227.mp4` | 10.0 | 2026-12-17T22:53:51-05:00 |
| g2_in_flood | 1225 | 73 | 1280x736 | `g2_in` | `g2_in_cards` (0.7) | `assets/gen/clips/g2_in_flood/g2_in_flood_s1225.mp4` | 27.2 | 2026-12-17T23:36:10-05:00 |
| g2_in_flood | 1226 | 73 | 1280x736 | `g2_in` | `g2_in_cards` (0.7) | `assets/gen/clips/g2_in_flood/g2_in_flood_s1226.mp4` | 16.1 | 2026-12-17T23:36:27-05:00 |
| g2_in_flood | 1227 | 73 | 1280x736 | `g2_in` | `g2_in_cards` (0.7) | `assets/gen/clips/g2_in_flood/g2_in_flood_s1227.mp4` | 16.1 | 2026-12-17T23:36:43-05:00 |
| g2_slow | 1225 | 121 | 1280x736 | `g2_drift` | the first (loop, 1.0) | `assets/gen/clips/g2_slow/g2_slow_s1225.mp4` | 37.9 | 2026-12-17T23:37:21-05:00 |
| g2_slow | 1226 | 121 | 1280x736 | `g2_drift` | the first (loop, 1.0) | `assets/gen/clips/g2_slow/g2_slow_s1226.mp4` | 28.6 | 2026-12-17T23:37:49-05:00 |
| g2_slow | 1227 | 121 | 1280x736 | `g2_drift` | the first (loop, 1.0) | `assets/gen/clips/g2_slow/g2_slow_s1227.mp4` | 28.3 | 2026-12-17T23:38:18-05:00 |
| g4_in_l | 1225 | 121 | 1280x736 | `g4_in` | the first (loop, 1.0) | `assets/gen/clips/g4_in_l/g4_in_l_s1225.mp4` | 38.1 | 2026-12-17T23:38:56-05:00 |
| g4_in_l | 1226 | 121 | 1280x736 | `g4_in` | the first (loop, 1.0) | `assets/gen/clips/g4_in_l/g4_in_l_s1226.mp4` | 26.1 | 2026-12-17T23:39:22-05:00 |
| g4_in_l | 1227 | 121 | 1280x736 | `g4_in` | the first (loop, 1.0) | `assets/gen/clips/g4_in_l/g4_in_l_s1227.mp4` | 26.1 | 2026-12-17T23:39:48-05:00 |
| g6_close_snow_l | 1225 | 121 | 1280x736 | `g6_close_snow` | the first (loop, 1.0) | `assets/gen/clips/g6_close_snow_l/g6_close_snow_l_s1225.mp4` | 35.1 | 2026-12-17T23:40:24-05:00 |
| g6_close_snow_l | 1226 | 121 | 1280x736 | `g6_close_snow` | the first (loop, 1.0) | `assets/gen/clips/g6_close_snow_l/g6_close_snow_l_s1226.mp4` | 25.1 | 2026-12-17T23:40:49-05:00 |
| g6_close_snow_l | 1227 | 121 | 1280x736 | `g6_close_snow` | the first (loop, 1.0) | `assets/gen/clips/g6_close_snow_l/g6_close_snow_l_s1227.mp4` | 25.3 | 2026-12-17T23:41:14-05:00 |
| g6_close_clean_l | 1225 | 121 | 1280x736 | `g6_close_clean` | the first (loop, 1.0) | `assets/gen/clips/g6_close_clean_l/g6_close_clean_l_s1225.mp4` | 27.1 | 2026-12-17T23:41:41-05:00 |
| g6_close_clean_l | 1226 | 121 | 1280x736 | `g6_close_clean` | the first (loop, 1.0) | `assets/gen/clips/g6_close_clean_l/g6_close_clean_l_s1226.mp4` | 25.4 | 2026-12-17T23:42:07-05:00 |
| g6_close_clean_l | 1227 | 121 | 1280x736 | `g6_close_clean` | the first (loop, 1.0) | `assets/gen/clips/g6_close_clean_l/g6_close_clean_l_s1227.mp4` | 25.3 | 2026-12-17T23:42:32-05:00 |
| g7_sill_tl | 1225 | 121 | 1280x736 | `g7_sill` | `g7_sill_deep` (0.7) | `assets/gen/clips/g7_sill_tl/g7_sill_tl_s1225.mp4` | 29.1 | 2026-12-17T23:43:02-05:00 |
| g7_sill_tl | 1226 | 121 | 1280x736 | `g7_sill` | `g7_sill_deep` (0.7) | `assets/gen/clips/g7_sill_tl/g7_sill_tl_s1226.mp4` | 27.1 | 2026-12-17T23:43:29-05:00 |
| g7_sill_tl | 1227 | 121 | 1280x736 | `g7_sill` | `g7_sill_deep` (0.7) | `assets/gen/clips/g7_sill_tl/g7_sill_tl_s1227.mp4` | 27.1 | 2026-12-17T23:43:56-05:00 |
| g8_watch_door_l | 1225 | 73 | 1280x736 | `assets/gen/stills/g8_watch_door/g8_watch_door_s1227_crop.png` | the first (loop, 1.0) | `assets/gen/clips/g8_watch_door_l/g8_watch_door_l_s1225.mp4` | 17.0 | 2026-12-17T23:44:13-05:00 |
| g8_watch_door_l | 1226 | 73 | 1280x736 | `assets/gen/stills/g8_watch_door/g8_watch_door_s1227_crop.png` | the first (loop, 1.0) | `assets/gen/clips/g8_watch_door_l/g8_watch_door_l_s1226.mp4` | 15.2 | 2026-12-17T23:44:28-05:00 |
| g8_watch_door_l | 1227 | 73 | 1280x736 | `assets/gen/stills/g8_watch_door/g8_watch_door_s1227_crop.png` | the first (loop, 1.0) | `assets/gen/clips/g8_watch_door_l/g8_watch_door_l_s1227.mp4` | 15.0 | 2026-12-17T23:44:43-05:00 |
| hang_pilot | 1225 | 73 | 1280x736 | `hang_pilot` | — | `assets/gen/clips/hang_pilot/hang_pilot_s1225.mp4` | 15.2 | 2026-12-17T23:44:59-05:00 |
| hang_pilot | 1226 | 73 | 1280x736 | `hang_pilot` | — | `assets/gen/clips/hang_pilot/hang_pilot_s1226.mp4` | 13.2 | 2026-12-17T23:45:12-05:00 |
| hang_pilot | 1227 | 73 | 1280x736 | `hang_pilot` | — | `assets/gen/clips/hang_pilot/hang_pilot_s1227.mp4` | 13.2 | 2026-12-17T23:45:25-05:00 |
| hang_maint | 1225 | 73 | 1280x736 | `hang_maint` | — | `assets/gen/clips/hang_maint/hang_maint_s1225.mp4` | 15.1 | 2026-12-17T23:45:41-05:00 |
| hang_maint | 1226 | 73 | 1280x736 | `hang_maint` | — | `assets/gen/clips/hang_maint/hang_maint_s1226.mp4` | 13.2 | 2026-12-17T23:45:54-05:00 |
| hang_maint | 1227 | 73 | 1280x736 | `hang_maint` | — | `assets/gen/clips/hang_maint/hang_maint_s1227.mp4` | 13.2 | 2026-12-17T23:46:07-05:00 |
| hang_lead_dark | 1225 | 73 | 1280x736 | `hang_lead_dark` | — | `assets/gen/clips/hang_lead_dark/hang_lead_dark_s1225.mp4` | 15.0 | 2026-12-17T23:46:22-05:00 |
| hang_lead_dark | 1226 | 73 | 1280x736 | `hang_lead_dark` | — | `assets/gen/clips/hang_lead_dark/hang_lead_dark_s1226.mp4` | 13.2 | 2026-12-17T23:46:36-05:00 |
| hang_lead_dark | 1227 | 73 | 1280x736 | `hang_lead_dark` | — | `assets/gen/clips/hang_lead_dark/hang_lead_dark_s1227.mp4` | 13.2 | 2026-12-17T23:46:49-05:00 |
| door_burst_env | 1225 | 49 | 1280x736 | `door_closed_env` | `door_open_env` (0.7) | `assets/gen/clips/door_burst_env/door_burst_env_s1225.mp4` | 12.4 | 2026-12-17T23:47:02-05:00 |
| door_burst_env | 1226 | 49 | 1280x736 | `door_closed_env` | `door_open_env` (0.7) | `assets/gen/clips/door_burst_env/door_burst_env_s1226.mp4` | 10.4 | 2026-12-17T23:47:12-05:00 |
| door_burst_env | 1227 | 49 | 1280x736 | `door_closed_env` | `door_open_env` (0.7) | `assets/gen/clips/door_burst_env/door_burst_env_s1227.mp4` | 10.4 | 2026-12-17T23:47:23-05:00 |
| door_slam_env | 1225 | 49 | 1280x736 | `door_open_env` | `door_closed_env` (0.7) | `assets/gen/clips/door_slam_env/door_slam_env_s1225.mp4` | 12.2 | 2026-12-17T23:47:35-05:00 |
| door_slam_env | 1226 | 49 | 1280x736 | `door_open_env` | `door_closed_env` (0.7) | `assets/gen/clips/door_slam_env/door_slam_env_s1226.mp4` | 11.1 | 2026-12-17T23:47:46-05:00 |
| door_slam_env | 1227 | 49 | 1280x736 | `door_open_env` | `door_closed_env` (0.7) | `assets/gen/clips/door_slam_env/door_slam_env_s1227.mp4` | 10.4 | 2026-12-17T23:47:57-05:00 |
| door_burst_half | 1225 | 49 | 1280x736 | `door_closed_half` | `door_open_half` (0.7) | `assets/gen/clips/door_burst_half/door_burst_half_s1225.mp4` | 12.3 | 2026-12-17T23:48:10-05:00 |
| door_burst_half | 1226 | 49 | 1280x736 | `door_closed_half` | `door_open_half` (0.7) | `assets/gen/clips/door_burst_half/door_burst_half_s1226.mp4` | 10.4 | 2026-12-17T23:48:20-05:00 |
| door_burst_half | 1227 | 49 | 1280x736 | `door_closed_half` | `door_open_half` (0.7) | `assets/gen/clips/door_burst_half/door_burst_half_s1227.mp4` | 10.4 | 2026-12-17T23:48:31-05:00 |
| door_slam_half | 1225 | 49 | 1280x736 | `door_open_half` | `door_closed_half` (0.7) | `assets/gen/clips/door_slam_half/door_slam_half_s1225.mp4` | 12.2 | 2026-12-17T23:48:43-05:00 |
| door_slam_half | 1226 | 49 | 1280x736 | `door_open_half` | `door_closed_half` (0.7) | `assets/gen/clips/door_slam_half/door_slam_half_s1226.mp4` | 10.3 | 2026-12-17T23:48:54-05:00 |
| door_slam_half | 1227 | 49 | 1280x736 | `door_open_half` | `door_closed_half` (0.7) | `assets/gen/clips/door_slam_half/door_slam_half_s1227.mp4` | 10.3 | 2026-12-17T23:49:04-05:00 |
| door_bang_env | 1225 | 49 | 1280x736 | `door_closed_env` | `door_open_env` (0.7) | `assets/gen/clips/door_bang_env/door_bang_env_s1225.mp4` | 12.3 | 2026-12-17T23:49:17-05:00 |
| door_bang_env | 1226 | 49 | 1280x736 | `door_closed_env` | `door_open_env` (0.7) | `assets/gen/clips/door_bang_env/door_bang_env_s1226.mp4` | 10.4 | 2026-12-17T23:49:27-05:00 |
| door_bang_env | 1227 | 49 | 1280x736 | `door_closed_env` | `door_open_env` (0.7) | `assets/gen/clips/door_bang_env/door_bang_env_s1227.mp4` | 10.4 | 2026-12-17T23:49:38-05:00 |
| w_rev_l | 1225 | 121 | 1280x736 | `w_rev` | the first (loop, 1.0) | `assets/gen/clips/w_rev_l/w_rev_l_s1225.mp4` | 27.1 | 2026-12-17T23:50:05-05:00 |
| w_rev_l | 1226 | 121 | 1280x736 | `w_rev` | the first (loop, 1.0) | `assets/gen/clips/w_rev_l/w_rev_l_s1226.mp4` | 25.1 | 2026-12-17T23:50:30-05:00 |
| w_rev_l | 1227 | 121 | 1280x736 | `w_rev` | the first (loop, 1.0) | `assets/gen/clips/w_rev_l/w_rev_l_s1227.mp4` | 25.3 | 2026-12-17T23:50:55-05:00 |
| g3_pilot_2 | 1225 | 73 | 1280x736 | `g3_pilot` | — | `assets/gen/clips/g3_pilot_2/g3_pilot_2_s1225.mp4` | 22.0 | 2026-12-17T23:52:16-05:00 |
| g3_pilot_2 | 1226 | 73 | 1280x736 | `g3_pilot` | — | `assets/gen/clips/g3_pilot_2/g3_pilot_2_s1226.mp4` | 13.0 | 2026-12-17T23:52:29-05:00 |
| g3_pilot_2 | 1227 | 73 | 1280x736 | `g3_pilot` | — | `assets/gen/clips/g3_pilot_2/g3_pilot_2_s1227.mp4` | 13.0 | 2026-12-17T23:52:42-05:00 |
| g3_maint_2 | 1225 | 73 | 1280x736 | `g3_maint` | — | `assets/gen/clips/g3_maint_2/g3_maint_2_s1225.mp4` | 15.0 | 2026-12-17T23:52:57-05:00 |
| g3_maint_2 | 1226 | 73 | 1280x736 | `g3_maint` | — | `assets/gen/clips/g3_maint_2/g3_maint_2_s1226.mp4` | 13.3 | 2026-12-17T23:53:10-05:00 |
| g3_maint_2 | 1227 | 73 | 1280x736 | `g3_maint` | — | `assets/gen/clips/g3_maint_2/g3_maint_2_s1227.mp4` | 13.3 | 2026-12-17T23:53:24-05:00 |
| g4_in_frost_l | 1225 | 121 | 1280x736 | `g4_in_frost` | the first (loop, 1.0) | `assets/gen/clips/g4_in_frost_l/g4_in_frost_l_s1225.mp4` | 27.0 | 2026-12-17T23:53:51-05:00 |
| g4_in_frost_l | 1226 | 121 | 1280x736 | `g4_in_frost` | the first (loop, 1.0) | `assets/gen/clips/g4_in_frost_l/g4_in_frost_l_s1226.mp4` | 25.1 | 2026-12-17T23:54:16-05:00 |
| g4_in_frost_l | 1227 | 121 | 1280x736 | `g4_in_frost` | the first (loop, 1.0) | `assets/gen/clips/g4_in_frost_l/g4_in_frost_l_s1227.mp4` | 25.3 | 2026-12-17T23:54:41-05:00 |
| g7_most | 1225 | 121 | 1280x736 | `g7_deeper` | — | `assets/gen/clips/g7_most/g7_most_s1225.mp4` | 25.3 | 2026-12-17T23:55:07-05:00 |
| g7_most | 1226 | 121 | 1280x736 | `g7_deeper` | — | `assets/gen/clips/g7_most/g7_most_s1226.mp4` | 24.0 | 2026-12-17T23:55:31-05:00 |
| g7_most | 1227 | 121 | 1280x736 | `g7_deeper` | — | `assets/gen/clips/g7_most/g7_most_s1227.mp4` | 23.4 | 2026-12-17T23:55:54-05:00 |
| g7_last | 1225 | 121 | 1280x736 | `g7_deeper` | — | `assets/gen/clips/g7_last/g7_last_s1225.mp4` | 25.2 | 2026-12-17T23:56:20-05:00 |
| g7_last | 1226 | 121 | 1280x736 | `g7_deeper` | — | `assets/gen/clips/g7_last/g7_last_s1226.mp4` | 24.0 | 2026-12-17T23:56:44-05:00 |
| g7_last | 1227 | 121 | 1280x736 | `g7_deeper` | — | `assets/gen/clips/g7_last/g7_last_s1227.mp4` | 24.0 | 2026-12-17T23:57:08-05:00 |
| g8_most | 1225 | 121 | 1280x736 | `g8_deeper` | — | `assets/gen/clips/g8_most/g8_most_s1225.mp4` | 25.2 | 2026-12-17T23:57:33-05:00 |
| g8_most | 1226 | 121 | 1280x736 | `g8_deeper` | — | `assets/gen/clips/g8_most/g8_most_s1226.mp4` | 24.0 | 2026-12-17T23:57:57-05:00 |
| g8_most | 1227 | 121 | 1280x736 | `g8_deeper` | — | `assets/gen/clips/g8_most/g8_most_s1227.mp4` | 24.0 | 2026-12-17T23:58:21-05:00 |
| g9_snow_l_2 | 1225 | 121 | 1280x736 | `g9_snow` | the first (loop, 1.0) | `assets/gen/clips/g9_snow_l_2/g9_snow_l_2_s1225.mp4` | 27.1 | 2026-12-17T23:58:49-05:00 |
| g9_snow_l_2 | 1226 | 121 | 1280x736 | `g9_snow` | the first (loop, 1.0) | `assets/gen/clips/g9_snow_l_2/g9_snow_l_2_s1226.mp4` | 25.1 | 2026-12-17T23:59:14-05:00 |
| g9_snow_l_2 | 1227 | 121 | 1280x736 | `g9_snow` | the first (loop, 1.0) | `assets/gen/clips/g9_snow_l_2/g9_snow_l_2_s1227.mp4` | 25.2 | 2026-12-17T23:59:39-05:00 |
| hang_twin_2 | 1225 | 73 | 1280x736 | `hang_twin` | — | `assets/gen/clips/hang_twin_2/hang_twin_2_s1225.mp4` | 15.1 | 2026-12-17T23:59:54-05:00 |
| hang_twin_2 | 1226 | 73 | 1280x736 | `hang_twin` | — | `assets/gen/clips/hang_twin_2/hang_twin_2_s1226.mp4` | 13.3 | 2026-12-18T00:00:07-05:00 |
| hang_twin_2 | 1227 | 73 | 1280x736 | `hang_twin` | — | `assets/gen/clips/hang_twin_2/hang_twin_2_s1227.mp4` | 13.2 | 2026-12-18T00:00:21-05:00 |
| hang_lead_dark_2 | 1225 | 73 | 1280x736 | `hang_lead_dark` | — | `assets/gen/clips/hang_lead_dark_2/hang_lead_dark_2_s1225.mp4` | 15.1 | 2026-12-18T00:00:36-05:00 |
| hang_lead_dark_2 | 1226 | 73 | 1280x736 | `hang_lead_dark` | — | `assets/gen/clips/hang_lead_dark_2/hang_lead_dark_2_s1226.mp4` | 13.2 | 2026-12-18T00:00:49-05:00 |
| hang_lead_dark_2 | 1227 | 73 | 1280x736 | `hang_lead_dark` | — | `assets/gen/clips/hang_lead_dark_2/hang_lead_dark_2_s1227.mp4` | 13.2 | 2026-12-18T00:01:02-05:00 |
| hang_pilot_dark | 1225 | 73 | 1280x736 | `hang_pilot_dark` | — | `assets/gen/clips/hang_pilot_dark/hang_pilot_dark_s1225.mp4` | 15.0 | 2026-12-18T00:01:18-05:00 |
| hang_pilot_dark | 1226 | 73 | 1280x736 | `hang_pilot_dark` | — | `assets/gen/clips/hang_pilot_dark/hang_pilot_dark_s1226.mp4` | 13.2 | 2026-12-18T00:01:31-05:00 |
| hang_pilot_dark | 1227 | 73 | 1280x736 | `hang_pilot_dark` | — | `assets/gen/clips/hang_pilot_dark/hang_pilot_dark_s1227.mp4` | 13.2 | 2026-12-18T00:01:44-05:00 |
| door_burst_dec | 1225 | 49 | 1280x736 | `door_closed_dec` | `door_open_dec` (0.7) | `assets/gen/clips/door_burst_dec/door_burst_dec_s1225.mp4` | 12.3 | 2026-12-18T00:01:57-05:00 |
| door_burst_dec | 1226 | 49 | 1280x736 | `door_closed_dec` | `door_open_dec` (0.7) | `assets/gen/clips/door_burst_dec/door_burst_dec_s1226.mp4` | 11.0 | 2026-12-18T00:02:08-05:00 |
| door_burst_dec | 1227 | 49 | 1280x736 | `door_closed_dec` | `door_open_dec` (0.7) | `assets/gen/clips/door_burst_dec/door_burst_dec_s1227.mp4` | 10.4 | 2026-12-18T00:02:18-05:00 |
| door_slam_dec | 1225 | 49 | 1280x736 | `door_open_dec` | `door_closed_dec` (0.7) | `assets/gen/clips/door_slam_dec/door_slam_dec_s1225.mp4` | 12.3 | 2026-12-18T00:02:31-05:00 |
| door_slam_dec | 1226 | 49 | 1280x736 | `door_open_dec` | `door_closed_dec` (0.7) | `assets/gen/clips/door_slam_dec/door_slam_dec_s1226.mp4` | 11.0 | 2026-12-18T00:02:42-05:00 |
| door_slam_dec | 1227 | 49 | 1280x736 | `door_open_dec` | `door_closed_dec` (0.7) | `assets/gen/clips/door_slam_dec/door_slam_dec_s1227.mp4` | 10.4 | 2026-12-18T00:02:53-05:00 |
| door_slow_dec | 1225 | 121 | 1280x736 | `door_closed_dec` | `door_open_dec` (0.7) | `assets/gen/clips/door_slow_dec/door_slow_dec_s1225.mp4` | 29.1 | 2026-12-18T00:03:22-05:00 |
| door_slow_dec | 1226 | 121 | 1280x736 | `door_closed_dec` | `door_open_dec` (0.7) | `assets/gen/clips/door_slow_dec/door_slow_dec_s1226.mp4` | 27.1 | 2026-12-18T00:03:49-05:00 |
| door_slow_dec | 1227 | 121 | 1280x736 | `door_closed_dec` | `door_open_dec` (0.7) | `assets/gen/clips/door_slow_dec/door_slow_dec_s1227.mp4` | 27.1 | 2026-12-18T00:04:16-05:00 |
| door_in_burst | 1225 | 49 | 1280x736 | `door_in_closed` | `door_in_open` (0.7) | `assets/gen/clips/door_in_burst/door_in_burst_s1225.mp4` | 12.3 | 2026-12-18T00:04:29-05:00 |
| door_in_burst | 1226 | 49 | 1280x736 | `door_in_closed` | `door_in_open` (0.7) | `assets/gen/clips/door_in_burst/door_in_burst_s1226.mp4` | 11.0 | 2026-12-18T00:04:40-05:00 |
| door_in_burst | 1227 | 49 | 1280x736 | `door_in_closed` | `door_in_open` (0.7) | `assets/gen/clips/door_in_burst/door_in_burst_s1227.mp4` | 10.4 | 2026-12-18T00:04:51-05:00 |
| door_in_slam | 1225 | 49 | 1280x736 | `door_in_open` | `door_in_closed` (0.7) | `assets/gen/clips/door_in_slam/door_in_slam_s1225.mp4` | 12.2 | 2026-12-18T00:05:03-05:00 |
| door_in_slam | 1226 | 49 | 1280x736 | `door_in_open` | `door_in_closed` (0.7) | `assets/gen/clips/door_in_slam/door_in_slam_s1226.mp4` | 11.0 | 2026-12-18T00:05:14-05:00 |
| door_in_slam | 1227 | 49 | 1280x736 | `door_in_open` | `door_in_closed` (0.7) | `assets/gen/clips/door_in_slam/door_in_slam_s1227.mp4` | 10.4 | 2026-12-18T00:05:25-05:00 |
| w_rev_banner_l | 1225 | 121 | 1280x736 | `w_rev_banner` | the first (loop, 1.0) | `assets/gen/clips/w_rev_banner_l/w_rev_banner_l_s1225.mp4` | 27.0 | 2026-12-18T00:05:52-05:00 |
| w_rev_banner_l | 1226 | 121 | 1280x736 | `w_rev_banner` | the first (loop, 1.0) | `assets/gen/clips/w_rev_banner_l/w_rev_banner_l_s1226.mp4` | 25.1 | 2026-12-18T00:06:17-05:00 |
| w_rev_banner_l | 1227 | 121 | 1280x736 | `w_rev_banner` | the first (loop, 1.0) | `assets/gen/clips/w_rev_banner_l/w_rev_banner_l_s1227.mp4` | 25.4 | 2026-12-18T00:06:42-05:00 |
| c1_v01_m | 1225 | 121 | 1280x736 | `c1_v01` | — | `assets/gen/clips/c1_v01_m/c1_v01_m_s1225.mp4` | 30.7 | 2026-12-18T02:38:04-05:00 |
| c1_v01_m | 1226 | 121 | 1280x736 | `c1_v01` | — | `assets/gen/clips/c1_v01_m/c1_v01_m_s1226.mp4` | 24.0 | 2026-12-18T02:38:28-05:00 |
| c1_v01_m | 1227 | 121 | 1280x736 | `c1_v01` | — | `assets/gen/clips/c1_v01_m/c1_v01_m_s1227.mp4` | 24.1 | 2026-12-18T02:38:52-05:00 |
| c1_v03_m | 1225 | 121 | 1280x736 | `c1_v03` | — | `assets/gen/clips/c1_v03_m/c1_v03_m_s1225.mp4` | 26.5 | 2026-12-18T02:39:19-05:00 |
| c1_v03_m | 1226 | 121 | 1280x736 | `c1_v03` | — | `assets/gen/clips/c1_v03_m/c1_v03_m_s1226.mp4` | 24.0 | 2026-12-18T02:39:43-05:00 |
| c1_v03_m | 1227 | 121 | 1280x736 | `c1_v03` | — | `assets/gen/clips/c1_v03_m/c1_v03_m_s1227.mp4` | 24.0 | 2026-12-18T02:40:07-05:00 |
| c1_v07_m | 1225 | 121 | 1280x736 | `c1_v07` | — | `assets/gen/clips/c1_v07_m/c1_v07_m_s1225.mp4` | 26.0 | 2026-12-18T02:40:33-05:00 |
| c1_v07_m | 1226 | 121 | 1280x736 | `c1_v07` | — | `assets/gen/clips/c1_v07_m/c1_v07_m_s1226.mp4` | 24.0 | 2026-12-18T02:40:57-05:00 |
| c1_v07_m | 1227 | 121 | 1280x736 | `c1_v07` | — | `assets/gen/clips/c1_v07_m/c1_v07_m_s1227.mp4` | 24.0 | 2026-12-18T02:41:21-05:00 |
| g1a_m | 1225 | 121 | 1280x736 | `tree_g1a` | — | `assets/gen/clips/g1a_m/g1a_m_s1225.mp4` | 26.0 | 2026-12-18T02:41:47-05:00 |
| g1a_m | 1226 | 121 | 1280x736 | `tree_g1a` | — | `assets/gen/clips/g1a_m/g1a_m_s1226.mp4` | 24.0 | 2026-12-18T02:42:11-05:00 |
| g1a_m | 1227 | 121 | 1280x736 | `tree_g1a` | — | `assets/gen/clips/g1a_m/g1a_m_s1227.mp4` | 23.4 | 2026-12-18T02:42:35-05:00 |
| shirt_lit_m | 1225 | 121 | 1280x736 | `shirt` | — | `assets/gen/clips/shirt_lit_m/shirt_lit_m_s1225.mp4` | 25.2 | 2026-12-18T02:43:00-05:00 |
| shirt_lit_m | 1226 | 121 | 1280x736 | `shirt` | — | `assets/gen/clips/shirt_lit_m/shirt_lit_m_s1226.mp4` | 24.0 | 2026-12-18T02:43:24-05:00 |
| shirt_lit_m | 1227 | 121 | 1280x736 | `shirt` | — | `assets/gen/clips/shirt_lit_m/shirt_lit_m_s1227.mp4` | 23.4 | 2026-12-18T02:43:48-05:00 |
| tm05_arrive_2 | 1225 | 121 | 1280x736 | `tm05_arrive_2` | — | `assets/gen/clips/tm05_arrive_2/tm05_arrive_2_s1225.mp4` | 38.6 | 2026-12-18T02:51:53-05:00 |
| tm05_arrive_2 | 1226 | 121 | 1280x736 | `tm05_arrive_2` | — | `assets/gen/clips/tm05_arrive_2/tm05_arrive_2_s1226.mp4` | 23.4 | 2026-12-18T02:52:16-05:00 |
| tm05_arrive_2 | 1227 | 121 | 1280x736 | `tm05_arrive_2` | — | `assets/gen/clips/tm05_arrive_2/tm05_arrive_2_s1227.mp4` | 24.1 | 2026-12-18T02:52:40-05:00 |
| hang_twin_hook | 1225 | 73 | 1280x736 | `hang_twin_hook` | — | `assets/gen/clips/hang_twin_hook/hang_twin_hook_s1225.mp4` | 23.1 | 2026-12-18T02:53:04-05:00 |
| hang_twin_hook | 1226 | 73 | 1280x736 | `hang_twin_hook` | — | `assets/gen/clips/hang_twin_hook/hang_twin_hook_s1226.mp4` | 13.2 | 2026-12-18T02:53:17-05:00 |
| hang_twin_hook | 1227 | 73 | 1280x736 | `hang_twin_hook` | — | `assets/gen/clips/hang_twin_hook/hang_twin_hook_s1227.mp4` | 13.2 | 2026-12-18T02:53:30-05:00 |
| hang_pilot_dark_hook | 1225 | 73 | 1280x736 | `hang_pilot_dark_hook` | — | `assets/gen/clips/hang_pilot_dark_hook/hang_pilot_dark_hook_s1225.mp4` | 15.1 | 2026-12-18T02:53:45-05:00 |
| hang_pilot_dark_hook | 1226 | 73 | 1280x736 | `hang_pilot_dark_hook` | — | `assets/gen/clips/hang_pilot_dark_hook/hang_pilot_dark_hook_s1226.mp4` | 13.1 | 2026-12-18T02:53:59-05:00 |
| hang_pilot_dark_hook | 1227 | 73 | 1280x736 | `hang_pilot_dark_hook` | — | `assets/gen/clips/hang_pilot_dark_hook/hang_pilot_dark_hook_s1227.mp4` | 13.1 | 2026-12-18T02:54:12-05:00 |
| g1e_m | 1225 | 121 | 1280x736 | `tree_g1e` | — | `assets/gen/clips/g1e_m/g1e_m_s1225.mp4` | 26.0 | 2026-12-18T02:54:38-05:00 |
| g1e_m | 1226 | 121 | 1280x736 | `tree_g1e` | — | `assets/gen/clips/g1e_m/g1e_m_s1226.mp4` | 24.0 | 2026-12-18T02:55:02-05:00 |
| g1e_m | 1227 | 121 | 1280x736 | `tree_g1e` | — | `assets/gen/clips/g1e_m/g1e_m_s1227.mp4` | 24.0 | 2026-12-18T02:55:26-05:00 |
| g1f_m | 1225 | 121 | 1280x736 | `tree_g1f_wide` | — | `assets/gen/clips/g1f_m/g1f_m_s1225.mp4` | 25.4 | 2026-12-18T02:55:52-05:00 |
| g1f_m | 1226 | 121 | 1280x736 | `tree_g1f_wide` | — | `assets/gen/clips/g1f_m/g1f_m_s1226.mp4` | 24.1 | 2026-12-18T02:56:16-05:00 |
| g1f_m | 1227 | 121 | 1280x736 | `tree_g1f_wide` | — | `assets/gen/clips/g1f_m/g1f_m_s1227.mp4` | 24.0 | 2026-12-18T02:56:40-05:00 |
