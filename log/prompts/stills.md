# Stills: prompts and takes

Append-only: every still, kept or rejected. Picks are in `config/picks.json`; reasons in the production log.

FLUX.2 [dev]: model `flux2_dev_fp8mixed.safetensors`, text encoder `mistral_3_small_flux2_fp4_mixed.safetensors`, VAE `flux2-vae.safetensors`; 28 steps, euler, guidance 4.0; ComfyUI v0.42.1. No negative prompt (FLUX.2 [dev] is guidance-distilled). Prompts verbatim in `log/prompts/stills/<item>.txt`; seeds from `config/seeds.json`.

| Item | Seed | Size | Output | Seconds | When |
| --- | --- | --- | --- | --- | --- |
| c2_lead_test | 1225 | 1280×720 | `assets/gen/stills/c2_lead_test/c2_lead_test_s1225.png` | 36.2 | 2026-12-13T09:48:33-05:00 |
| c2_lead_test | 1226 | 1280×720 | `assets/gen/stills/c2_lead_test/c2_lead_test_s1226.png` | 26.0 | 2026-12-13T09:48:59-05:00 |
| c2_lead_test | 1227 | 1280×720 | `assets/gen/stills/c2_lead_test/c2_lead_test_s1227.png` | 27.0 | 2026-12-13T09:49:26-05:00 |
| c2_lead_test | 1228 | 1280×720 | `assets/gen/stills/c2_lead_test/c2_lead_test_s1228.png` | 27.1 | 2026-12-13T09:49:53-05:00 |
| c2_recast_test | 1225 | 1280×720 | `assets/gen/stills/c2_recast_test/c2_recast_test_s1225.png` | 31.1 | 2026-12-13T09:50:24-05:00 |
| c2_recast_test | 1226 | 1280×720 | `assets/gen/stills/c2_recast_test/c2_recast_test_s1226.png` | 27.1 | 2026-12-13T09:50:51-05:00 |
| c2_recast_test | 1227 | 1280×720 | `assets/gen/stills/c2_recast_test/c2_recast_test_s1227.png` | 28.1 | 2026-12-13T09:51:19-05:00 |
| c2_recast_test | 1228 | 1280×720 | `assets/gen/stills/c2_recast_test/c2_recast_test_s1228.png` | 27.1 | 2026-12-13T09:51:46-05:00 |
| c2_recast_v2 | 1225 | 1280×720 | `assets/gen/stills/c2_recast_v2/c2_recast_v2_s1225.png` | 35.3 | 2026-12-13T09:52:56-05:00 |
| c2_recast_v2 | 1226 | 1280×720 | `assets/gen/stills/c2_recast_v2/c2_recast_v2_s1226.png` | 27.1 | 2026-12-13T09:53:23-05:00 |
| c2_recast_v2 | 1227 | 1280×720 | `assets/gen/stills/c2_recast_v2/c2_recast_v2_s1227.png` | 27.0 | 2026-12-13T09:53:50-05:00 |
| c2_recast_v2 | 1228 | 1280×720 | `assets/gen/stills/c2_recast_v2/c2_recast_v2_s1228.png` | 27.0 | 2026-12-13T09:54:17-05:00 |
| cast_claude | 1225 | 1280×720 | `assets/gen/stills/cast_claude/cast_claude_s1225.png` | 35.1 | 2026-12-13T10:44:33-05:00 |
| cast_claude | 1226 | 1280×720 | `assets/gen/stills/cast_claude/cast_claude_s1226.png` | 27.0 | 2026-12-13T10:45:00-05:00 |
| cast_claude | 1227 | 1280×720 | `assets/gen/stills/cast_claude/cast_claude_s1227.png` | 27.0 | 2026-12-13T10:45:27-05:00 |
| cast_claude | 1228 | 1280×720 | `assets/gen/stills/cast_claude/cast_claude_s1228.png` | 27.0 | 2026-12-13T10:45:54-05:00 |
| cast_copilot | 1225 | 1280×720 | `assets/gen/stills/cast_copilot/cast_copilot_s1225.png` | 30.2 | 2026-12-13T10:46:24-05:00 |
| cast_copilot | 1226 | 1280×720 | `assets/gen/stills/cast_copilot/cast_copilot_s1226.png` | 27.0 | 2026-12-13T10:46:51-05:00 |
| cast_copilot | 1227 | 1280×720 | `assets/gen/stills/cast_copilot/cast_copilot_s1227.png` | 27.0 | 2026-12-13T10:47:19-05:00 |
| cast_copilot | 1228 | 1280×720 | `assets/gen/stills/cast_copilot/cast_copilot_s1228.png` | 27.1 | 2026-12-13T10:47:46-05:00 |
| cast_chatgpt | 1225 | 1280×720 | `assets/gen/stills/cast_chatgpt/cast_chatgpt_s1225.png` | 31.1 | 2026-12-13T10:48:17-05:00 |
| cast_chatgpt | 1226 | 1280×720 | `assets/gen/stills/cast_chatgpt/cast_chatgpt_s1226.png` | 27.0 | 2026-12-13T10:48:44-05:00 |
| cast_chatgpt | 1227 | 1280×720 | `assets/gen/stills/cast_chatgpt/cast_chatgpt_s1227.png` | 27.1 | 2026-12-13T10:49:11-05:00 |
| cast_chatgpt | 1228 | 1280×720 | `assets/gen/stills/cast_chatgpt/cast_chatgpt_s1228.png` | 27.0 | 2026-12-13T10:49:38-05:00 |
| cast_gemini | 1225 | 1280×720 | `assets/gen/stills/cast_gemini/cast_gemini_s1225.png` | 30.2 | 2026-12-13T10:50:08-05:00 |
| cast_gemini | 1226 | 1280×720 | `assets/gen/stills/cast_gemini/cast_gemini_s1226.png` | 28.1 | 2026-12-13T10:50:36-05:00 |
| cast_gemini | 1227 | 1280×720 | `assets/gen/stills/cast_gemini/cast_gemini_s1227.png` | 27.0 | 2026-12-13T10:51:03-05:00 |
| cast_gemini | 1228 | 1280×720 | `assets/gen/stills/cast_gemini/cast_gemini_s1228.png` | 27.0 | 2026-12-13T10:51:30-05:00 |
| cast_c1 | 1225 | 1280×720 | `assets/gen/stills/cast_c1/cast_c1_s1225.png` | 31.0 | 2026-12-13T10:52:01-05:00 |
| cast_c1 | 1226 | 1280×720 | `assets/gen/stills/cast_c1/cast_c1_s1226.png` | 27.0 | 2026-12-13T10:52:28-05:00 |
| cast_c1 | 1227 | 1280×720 | `assets/gen/stills/cast_c1/cast_c1_s1227.png` | 27.2 | 2026-12-13T10:52:56-05:00 |
| cast_c1 | 1228 | 1280×720 | `assets/gen/stills/cast_c1/cast_c1_s1228.png` | 27.1 | 2026-12-13T10:53:23-05:00 |
| cast_front (refs: cast_claude, cast_copilot, cast_chatgpt, cast_gemini) | 1225 | 1280×720 | `assets/gen/stills/cast_front/cast_front_s1225.png` | 170.3 | 2026-12-13T10:57:02-05:00 |
| cast_front (refs: cast_claude, cast_copilot, cast_chatgpt, cast_gemini) | 1226 | 1280×720 | `assets/gen/stills/cast_front/cast_front_s1226.png` | 162.2 | 2026-12-13T10:59:44-05:00 |
| cast_front (refs: cast_claude, cast_copilot, cast_chatgpt, cast_gemini) | 1227 | 1280×720 | `assets/gen/stills/cast_front/cast_front_s1227.png` | 162.4 | 2026-12-13T11:02:27-05:00 |
| cast_front (refs: cast_claude, cast_copilot, cast_chatgpt, cast_gemini) | 1228 | 1280×720 | `assets/gen/stills/cast_front/cast_front_s1228.png` | 162.3 | 2026-12-13T11:05:09-05:00 |
| cast_front_v2 (refs: cast_claude, cast_copilot, cast_chatgpt, cast_gemini) | 1225 | 1280×720 | `assets/gen/stills/cast_front_v2/cast_front_v2_s1225.png` | 167.3 | 2026-12-13T11:57:47-05:00 |
| cast_front_v2 (refs: cast_claude, cast_copilot, cast_chatgpt, cast_gemini) | 1226 | 1280×720 | `assets/gen/stills/cast_front_v2/cast_front_v2_s1226.png` | 162.2 | 2026-12-13T12:00:30-05:00 |
| cast_front_v2 (refs: cast_claude, cast_copilot, cast_chatgpt, cast_gemini) | 1227 | 1280×720 | `assets/gen/stills/cast_front_v2/cast_front_v2_s1227.png` | 162.2 | 2026-12-13T12:03:12-05:00 |
| cast_front_v2 (refs: cast_claude, cast_copilot, cast_chatgpt, cast_gemini) | 1228 | 1280×720 | `assets/gen/stills/cast_front_v2/cast_front_v2_s1228.png` | 162.2 | 2026-12-13T12:05:54-05:00 |
| sheet_claude_hero (refs: cast_claude) | 1225 | 896×1120 | `assets/gen/stills/sheet_claude_hero/sheet_claude_hero_s1225.png` | 60.1 | 2026-12-13T13:29:31-05:00 |
| sheet_claude_hero (refs: cast_claude) | 1226 | 896×1120 | `assets/gen/stills/sheet_claude_hero/sheet_claude_hero_s1226.png` | 54.1 | 2026-12-13T13:30:25-05:00 |
| sheet_claude_hero (refs: cast_claude) | 1227 | 896×1120 | `assets/gen/stills/sheet_claude_hero/sheet_claude_hero_s1227.png` | 55.1 | 2026-12-13T13:31:20-05:00 |
| sheet_claude_hero (refs: cast_claude) | 1228 | 896×1120 | `assets/gen/stills/sheet_claude_hero/sheet_claude_hero_s1228.png` | 55.1 | 2026-12-13T13:32:15-05:00 |
| sheet_copilot_hero (refs: cast_copilot) | 1225 | 896×1120 | `assets/gen/stills/sheet_copilot_hero/sheet_copilot_hero_s1225.png` | 57.1 | 2026-12-13T13:33:12-05:00 |
| sheet_copilot_hero (refs: cast_copilot) | 1226 | 896×1120 | `assets/gen/stills/sheet_copilot_hero/sheet_copilot_hero_s1226.png` | 55.1 | 2026-12-13T13:34:07-05:00 |
| sheet_copilot_hero (refs: cast_copilot) | 1227 | 896×1120 | `assets/gen/stills/sheet_copilot_hero/sheet_copilot_hero_s1227.png` | 55.1 | 2026-12-13T13:35:03-05:00 |
| sheet_copilot_hero (refs: cast_copilot) | 1228 | 896×1120 | `assets/gen/stills/sheet_copilot_hero/sheet_copilot_hero_s1228.png` | 55.1 | 2026-12-13T13:35:58-05:00 |
| sheet_chatgpt_hero (refs: cast_chatgpt) | 1225 | 896×1120 | `assets/gen/stills/sheet_chatgpt_hero/sheet_chatgpt_hero_s1225.png` | 57.4 | 2026-12-13T13:36:55-05:00 |
| sheet_chatgpt_hero (refs: cast_chatgpt) | 1226 | 896×1120 | `assets/gen/stills/sheet_chatgpt_hero/sheet_chatgpt_hero_s1226.png` | 55.1 | 2026-12-13T13:37:50-05:00 |
| sheet_chatgpt_hero (refs: cast_chatgpt) | 1227 | 896×1120 | `assets/gen/stills/sheet_chatgpt_hero/sheet_chatgpt_hero_s1227.png` | 55.1 | 2026-12-13T13:38:45-05:00 |
| sheet_chatgpt_hero (refs: cast_chatgpt) | 1228 | 896×1120 | `assets/gen/stills/sheet_chatgpt_hero/sheet_chatgpt_hero_s1228.png` | 55.1 | 2026-12-13T13:39:40-05:00 |
| sheet_gemini_hero (refs: cast_gemini) | 1225 | 896×1120 | `assets/gen/stills/sheet_gemini_hero/sheet_gemini_hero_s1225.png` | 58.1 | 2026-12-13T13:40:38-05:00 |
| sheet_gemini_hero (refs: cast_gemini) | 1226 | 896×1120 | `assets/gen/stills/sheet_gemini_hero/sheet_gemini_hero_s1226.png` | 55.1 | 2026-12-13T13:41:34-05:00 |
| sheet_gemini_hero (refs: cast_gemini) | 1227 | 896×1120 | `assets/gen/stills/sheet_gemini_hero/sheet_gemini_hero_s1227.png` | 55.1 | 2026-12-13T13:42:29-05:00 |
| sheet_gemini_hero (refs: cast_gemini) | 1228 | 896×1120 | `assets/gen/stills/sheet_gemini_hero/sheet_gemini_hero_s1228.png` | 55.1 | 2026-12-13T13:43:24-05:00 |
| sheet_claude_q_left (refs: sheet_claude_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_claude_q_left/sheet_claude_q_left_s1225.png` | 62.1 | 2026-12-13T13:45:16-05:00 |
| sheet_claude_q_right (refs: sheet_claude_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_claude_q_right/sheet_claude_q_right_s1225.png` | 57.3 | 2026-12-13T13:46:14-05:00 |
| sheet_claude_p_left (refs: sheet_claude_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_claude_p_left/sheet_claude_p_left_s1225.png` | 57.4 | 2026-12-13T13:47:11-05:00 |
| sheet_claude_p_right (refs: sheet_claude_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_claude_p_right/sheet_claude_p_right_s1225.png` | 58.1 | 2026-12-13T13:48:09-05:00 |
| sheet_claude_back (refs: sheet_claude_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_claude_back/sheet_claude_back_s1225.png` | 57.1 | 2026-12-13T13:49:06-05:00 |
| sheet_claude_x_smile (refs: sheet_claude_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_claude_x_smile/sheet_claude_x_smile_s1225.png` | 57.1 | 2026-12-13T13:50:03-05:00 |
| sheet_claude_x_ah (refs: sheet_claude_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_claude_x_ah/sheet_claude_x_ah_s1225.png` | 58.1 | 2026-12-13T13:51:01-05:00 |
| sheet_claude_x_oo (refs: sheet_claude_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_claude_x_oo/sheet_claude_x_oo_s1225.png` | 58.1 | 2026-12-13T13:51:59-05:00 |
| sheet_claude_x_beat (refs: sheet_claude_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_claude_x_beat/sheet_claude_x_beat_s1225.png` | 57.4 | 2026-12-13T13:52:57-05:00 |
| sheet_claude_full_front (refs: sheet_claude_hero) | 1225 | 832×1248 | `assets/gen/stills/sheet_claude_full_front/sheet_claude_full_front_s1225.png` | 59.1 | 2026-12-13T13:53:56-05:00 |
| sheet_claude_full_q (refs: sheet_claude_hero) | 1225 | 832×1248 | `assets/gen/stills/sheet_claude_full_q/sheet_claude_full_q_s1225.png` | 59.1 | 2026-12-13T13:54:55-05:00 |
| sheet_claude_full_back (refs: sheet_claude_hero) | 1225 | 832×1248 | `assets/gen/stills/sheet_claude_full_back/sheet_claude_full_back_s1225.png` | 59.1 | 2026-12-13T13:55:54-05:00 |
| sheet_copilot_q_left (refs: sheet_copilot_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_copilot_q_left/sheet_copilot_q_left_s1225.png` | 58.1 | 2026-12-13T13:56:52-05:00 |
| sheet_copilot_q_right (refs: sheet_copilot_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_copilot_q_right/sheet_copilot_q_right_s1225.png` | 57.1 | 2026-12-13T13:57:49-05:00 |
| sheet_copilot_p_left (refs: sheet_copilot_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_copilot_p_left/sheet_copilot_p_left_s1225.png` | 57.1 | 2026-12-13T13:58:46-05:00 |
| sheet_copilot_p_right (refs: sheet_copilot_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_copilot_p_right/sheet_copilot_p_right_s1225.png` | 57.2 | 2026-12-13T13:59:44-05:00 |
| sheet_copilot_back (refs: sheet_copilot_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_copilot_back/sheet_copilot_back_s1225.png` | 57.4 | 2026-12-13T14:00:41-05:00 |
| sheet_copilot_x_smile (refs: sheet_copilot_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_copilot_x_smile/sheet_copilot_x_smile_s1225.png` | 58.1 | 2026-12-13T14:01:39-05:00 |
| sheet_copilot_x_ah (refs: sheet_copilot_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_copilot_x_ah/sheet_copilot_x_ah_s1225.png` | 58.1 | 2026-12-13T14:02:37-05:00 |
| sheet_copilot_x_oo (refs: sheet_copilot_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_copilot_x_oo/sheet_copilot_x_oo_s1225.png` | 58.1 | 2026-12-13T14:03:35-05:00 |
| sheet_copilot_x_beat (refs: sheet_copilot_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_copilot_x_beat/sheet_copilot_x_beat_s1225.png` | 58.1 | 2026-12-13T14:04:33-05:00 |
| sheet_copilot_full_front (refs: sheet_copilot_hero) | 1225 | 832×1248 | `assets/gen/stills/sheet_copilot_full_front/sheet_copilot_full_front_s1225.png` | 59.1 | 2026-12-13T14:05:33-05:00 |
| sheet_copilot_full_q (refs: sheet_copilot_hero) | 1225 | 832×1248 | `assets/gen/stills/sheet_copilot_full_q/sheet_copilot_full_q_s1225.png` | 59.1 | 2026-12-13T14:06:32-05:00 |
| sheet_copilot_full_back (refs: sheet_copilot_hero) | 1225 | 832×1248 | `assets/gen/stills/sheet_copilot_full_back/sheet_copilot_full_back_s1225.png` | 59.1 | 2026-12-13T14:07:31-05:00 |
| sheet_chatgpt_q_left (refs: sheet_chatgpt_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_chatgpt_q_left/sheet_chatgpt_q_left_s1225.png` | 58.1 | 2026-12-13T14:08:29-05:00 |
| sheet_chatgpt_q_right (refs: sheet_chatgpt_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_chatgpt_q_right/sheet_chatgpt_q_right_s1225.png` | 58.1 | 2026-12-13T14:09:27-05:00 |
| sheet_chatgpt_p_left (refs: sheet_chatgpt_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_chatgpt_p_left/sheet_chatgpt_p_left_s1225.png` | 58.1 | 2026-12-13T14:10:25-05:00 |
| sheet_chatgpt_p_right (refs: sheet_chatgpt_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_chatgpt_p_right/sheet_chatgpt_p_right_s1225.png` | 57.2 | 2026-12-13T14:11:22-05:00 |
| sheet_chatgpt_back (refs: sheet_chatgpt_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_chatgpt_back/sheet_chatgpt_back_s1225.png` | 57.3 | 2026-12-13T14:12:20-05:00 |
| sheet_chatgpt_x_smile (refs: sheet_chatgpt_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_chatgpt_x_smile/sheet_chatgpt_x_smile_s1225.png` | 58.1 | 2026-12-13T14:13:18-05:00 |
| sheet_chatgpt_x_ah (refs: sheet_chatgpt_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_chatgpt_x_ah/sheet_chatgpt_x_ah_s1225.png` | 57.3 | 2026-12-13T14:14:15-05:00 |
| sheet_chatgpt_x_oo (refs: sheet_chatgpt_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_chatgpt_x_oo/sheet_chatgpt_x_oo_s1225.png` | 57.3 | 2026-12-13T14:15:12-05:00 |
| sheet_chatgpt_x_beat (refs: sheet_chatgpt_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_chatgpt_x_beat/sheet_chatgpt_x_beat_s1225.png` | 58.1 | 2026-12-13T14:16:10-05:00 |
| sheet_chatgpt_full_front (refs: sheet_chatgpt_hero) | 1225 | 832×1248 | `assets/gen/stills/sheet_chatgpt_full_front/sheet_chatgpt_full_front_s1225.png` | 59.1 | 2026-12-13T14:17:10-05:00 |
| sheet_chatgpt_full_q (refs: sheet_chatgpt_hero) | 1225 | 832×1248 | `assets/gen/stills/sheet_chatgpt_full_q/sheet_chatgpt_full_q_s1225.png` | 59.1 | 2026-12-13T14:18:09-05:00 |
| sheet_chatgpt_full_back (refs: sheet_chatgpt_hero) | 1225 | 832×1248 | `assets/gen/stills/sheet_chatgpt_full_back/sheet_chatgpt_full_back_s1225.png` | 59.1 | 2026-12-13T14:19:08-05:00 |
| sheet_gemini_q_left (refs: sheet_gemini_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_gemini_q_left/sheet_gemini_q_left_s1225.png` | 58.1 | 2026-12-13T14:20:06-05:00 |
| sheet_gemini_q_right (refs: sheet_gemini_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_gemini_q_right/sheet_gemini_q_right_s1225.png` | 58.1 | 2026-12-13T14:21:04-05:00 |
| sheet_gemini_p_left (refs: sheet_gemini_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_gemini_p_left/sheet_gemini_p_left_s1225.png` | 57.4 | 2026-12-13T14:22:01-05:00 |
| sheet_gemini_p_right (refs: sheet_gemini_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_gemini_p_right/sheet_gemini_p_right_s1225.png` | 57.4 | 2026-12-13T14:22:59-05:00 |
| sheet_gemini_back (refs: sheet_gemini_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_gemini_back/sheet_gemini_back_s1225.png` | 57.1 | 2026-12-13T14:23:56-05:00 |
| sheet_gemini_x_smile (refs: sheet_gemini_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_gemini_x_smile/sheet_gemini_x_smile_s1225.png` | 58.1 | 2026-12-13T14:24:54-05:00 |
| sheet_gemini_x_ah (refs: sheet_gemini_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_gemini_x_ah/sheet_gemini_x_ah_s1225.png` | 58.1 | 2026-12-13T14:25:52-05:00 |
| sheet_gemini_x_oo (refs: sheet_gemini_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_gemini_x_oo/sheet_gemini_x_oo_s1225.png` | 57.3 | 2026-12-13T14:26:49-05:00 |
| sheet_gemini_x_beat (refs: sheet_gemini_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_gemini_x_beat/sheet_gemini_x_beat_s1225.png` | 58.1 | 2026-12-13T14:27:48-05:00 |
| sheet_gemini_full_front (refs: sheet_gemini_hero) | 1225 | 832×1248 | `assets/gen/stills/sheet_gemini_full_front/sheet_gemini_full_front_s1225.png` | 59.1 | 2026-12-13T14:28:47-05:00 |
| sheet_gemini_full_q (refs: sheet_gemini_hero) | 1225 | 832×1248 | `assets/gen/stills/sheet_gemini_full_q/sheet_gemini_full_q_s1225.png` | 59.1 | 2026-12-13T14:29:46-05:00 |
| sheet_gemini_full_back (refs: sheet_gemini_hero) | 1225 | 832×1248 | `assets/gen/stills/sheet_gemini_full_back/sheet_gemini_full_back_s1225.png` | 58.3 | 2026-12-13T14:30:44-05:00 |
| cast_claude_v2 (refs: sheet_claude_hero) | 1225 | 1280×720 | `assets/gen/stills/cast_claude_v2/cast_claude_v2_s1225.png` | 60.1 | 2026-12-13T14:31:47-05:00 |
| cast_claude_v2 (refs: sheet_claude_hero) | 1226 | 1280×720 | `assets/gen/stills/cast_claude_v2/cast_claude_v2_s1226.png` | 52.3 | 2026-12-13T14:32:40-05:00 |
| cast_copilot_v2 (refs: sheet_copilot_hero) | 1225 | 1280×720 | `assets/gen/stills/cast_copilot_v2/cast_copilot_v2_s1225.png` | 55.2 | 2026-12-13T14:33:35-05:00 |
| cast_copilot_v2 (refs: sheet_copilot_hero) | 1226 | 1280×720 | `assets/gen/stills/cast_copilot_v2/cast_copilot_v2_s1226.png` | 52.1 | 2026-12-13T14:34:27-05:00 |
| cast_chatgpt_v2 (refs: sheet_chatgpt_hero) | 1225 | 1280×720 | `assets/gen/stills/cast_chatgpt_v2/cast_chatgpt_v2_s1225.png` | 55.2 | 2026-12-13T14:35:22-05:00 |
| cast_chatgpt_v2 (refs: sheet_chatgpt_hero) | 1226 | 1280×720 | `assets/gen/stills/cast_chatgpt_v2/cast_chatgpt_v2_s1226.png` | 52.4 | 2026-12-13T14:36:15-05:00 |
| cast_gemini_v2 (refs: sheet_gemini_hero) | 1225 | 1280×720 | `assets/gen/stills/cast_gemini_v2/cast_gemini_v2_s1225.png` | 56.1 | 2026-12-13T14:37:11-05:00 |
| cast_gemini_v2 (refs: sheet_gemini_hero) | 1226 | 1280×720 | `assets/gen/stills/cast_gemini_v2/cast_gemini_v2_s1226.png` | 53.1 | 2026-12-13T14:38:04-05:00 |
| cast_front_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero) | 1225 | 1280×720 | `assets/gen/stills/cast_front_v3/cast_front_v3_s1225.png` | 163.3 | 2026-12-13T14:40:47-05:00 |
| cast_front_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero) | 1226 | 1280×720 | `assets/gen/stills/cast_front_v3/cast_front_v3_s1226.png` | 160.2 | 2026-12-13T14:43:27-05:00 |
| cast_front_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero) | 1227 | 1280×720 | `assets/gen/stills/cast_front_v3/cast_front_v3_s1227.png` | 160.3 | 2026-12-13T14:46:08-05:00 |
| cast_front_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero) | 1228 | 1280×720 | `assets/gen/stills/cast_front_v3/cast_front_v3_s1228.png` | 160.3 | 2026-12-13T14:48:48-05:00 |
| sheet_claude_q_right_v2 (refs: sheet_claude_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_claude_q_right/sheet_claude_q_right_v2_s1225.png` | 61.3 | 2026-12-13T14:51:56-05:00 |
| sheet_claude_q_right_v2 (refs: sheet_claude_hero) | 1226 | 896×1120 | `assets/gen/stills/sheet_claude_q_right/sheet_claude_q_right_v2_s1226.png` | 54.4 | 2026-12-13T14:52:50-05:00 |
| sheet_claude_p_right_v2 (refs: sheet_claude_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_claude_p_right/sheet_claude_p_right_v2_s1225.png` | 58.1 | 2026-12-13T14:53:48-05:00 |
| sheet_claude_p_right_v2 (refs: sheet_claude_hero) | 1226 | 896×1120 | `assets/gen/stills/sheet_claude_p_right/sheet_claude_p_right_v2_s1226.png` | 55.1 | 2026-12-13T14:54:43-05:00 |
| sheet_claude_back (refs: sheet_claude_hero) | 1226 | 896×1120 | `assets/gen/stills/sheet_claude_back/sheet_claude_back_s1226.png` | 62.1 | 2026-12-13T14:55:49-05:00 |
| sheet_claude_back (refs: sheet_claude_hero) | 1227 | 896×1120 | `assets/gen/stills/sheet_claude_back/sheet_claude_back_s1227.png` | 55.1 | 2026-12-13T14:56:44-05:00 |
| sheet_chatgpt_q_right (refs: sheet_chatgpt_hero) | 1226 | 896×1120 | `assets/gen/stills/sheet_chatgpt_q_right/sheet_chatgpt_q_right_s1226.png` | 58.1 | 2026-12-13T14:57:42-05:00 |
| sheet_chatgpt_q_right (refs: sheet_chatgpt_hero) | 1227 | 896×1120 | `assets/gen/stills/sheet_chatgpt_q_right/sheet_chatgpt_q_right_s1227.png` | 55.1 | 2026-12-13T14:58:37-05:00 |
| sheet_gemini_full_back (refs: sheet_gemini_hero) | 1226 | 832×1248 | `assets/gen/stills/sheet_gemini_full_back/sheet_gemini_full_back_s1226.png` | 59.1 | 2026-12-13T14:59:36-05:00 |
| sheet_gemini_full_back (refs: sheet_gemini_hero) | 1227 | 832×1248 | `assets/gen/stills/sheet_gemini_full_back/sheet_gemini_full_back_s1227.png` | 56.2 | 2026-12-13T15:00:32-05:00 |
| sheet_claude_q_right_v3 (refs: assets/gen/stills/sheet_claude_q_right/sheet_claude_q_right_v2_s1226.png) | 1225 | 896×1120 | `assets/gen/stills/sheet_claude_q_right/sheet_claude_q_right_v3_s1225.png` | 62.1 | 2026-12-13T15:02:00-05:00 |
| sheet_claude_q_right_v3 (refs: assets/gen/stills/sheet_claude_q_right/sheet_claude_q_right_v2_s1226.png) | 1226 | 896×1120 | `assets/gen/stills/sheet_claude_q_right/sheet_claude_q_right_v3_s1226.png` | 55.1 | 2026-12-13T15:02:55-05:00 |
| sheet_claude_p_right_v3 (refs: assets/gen/stills/sheet_claude_p_right/sheet_claude_p_right_v2_s1226.png) | 1225 | 896×1120 | `assets/gen/stills/sheet_claude_p_right/sheet_claude_p_right_v3_s1225.png` | 58.1 | 2026-12-13T15:03:53-05:00 |
| sheet_claude_p_right_v3 (refs: assets/gen/stills/sheet_claude_p_right/sheet_claude_p_right_v2_s1226.png) | 1226 | 896×1120 | `assets/gen/stills/sheet_claude_p_right/sheet_claude_p_right_v3_s1226.png` | 55.1 | 2026-12-13T15:04:48-05:00 |
| fp_cast_front_v3_claude (refs: assets/gen/face_pass/cast_front_v3_s1226/claude_crop.png, sheet_claude_hero) | 1225 | 896×1104 | `assets/gen/stills/fp_cast_front_v3_claude/fp_cast_front_v3_claude_s1225.png` | 95.3 | 2026-12-13T15:06:32-05:00 |
| fp_cast_front_v3_claude (refs: assets/gen/face_pass/cast_front_v3_s1226/claude_crop.png, sheet_claude_hero) | 1226 | 896×1104 | `assets/gen/stills/fp_cast_front_v3_claude/fp_cast_front_v3_claude_s1226.png` | 89.1 | 2026-12-13T15:08:01-05:00 |
| fp_cast_front_v3_copilot (refs: assets/gen/face_pass/cast_front_v3_s1226/copilot_crop.png, sheet_copilot_hero) | 1225 | 912×1104 | `assets/gen/stills/fp_cast_front_v3_copilot/fp_cast_front_v3_copilot_s1225.png` | 88.2 | 2026-12-13T15:09:29-05:00 |
| fp_cast_front_v3_copilot (refs: assets/gen/face_pass/cast_front_v3_s1226/copilot_crop.png, sheet_copilot_hero) | 1226 | 912×1104 | `assets/gen/stills/fp_cast_front_v3_copilot/fp_cast_front_v3_copilot_s1226.png` | 85.1 | 2026-12-13T15:10:54-05:00 |
| fp_cast_front_v3_chatgpt (refs: assets/gen/face_pass/cast_front_v3_s1226/chatgpt_crop.png, sheet_chatgpt_hero) | 1225 | 912×1104 | `assets/gen/stills/fp_cast_front_v3_chatgpt/fp_cast_front_v3_chatgpt_s1225.png` | 88.1 | 2026-12-13T15:12:22-05:00 |
| fp_cast_front_v3_chatgpt (refs: assets/gen/face_pass/cast_front_v3_s1226/chatgpt_crop.png, sheet_chatgpt_hero) | 1226 | 912×1104 | `assets/gen/stills/fp_cast_front_v3_chatgpt/fp_cast_front_v3_chatgpt_s1226.png` | 85.1 | 2026-12-13T15:13:48-05:00 |
| fp_cast_front_v3_gemini (refs: assets/gen/face_pass/cast_front_v3_s1226/gemini_crop.png, sheet_gemini_hero) | 1225 | 928×1072 | `assets/gen/stills/fp_cast_front_v3_gemini/fp_cast_front_v3_gemini_s1225.png` | 92.1 | 2026-12-13T15:15:20-05:00 |
| fp_cast_front_v3_gemini (refs: assets/gen/face_pass/cast_front_v3_s1226/gemini_crop.png, sheet_gemini_hero) | 1226 | 928×1072 | `assets/gen/stills/fp_cast_front_v3_gemini/fp_cast_front_v3_gemini_s1226.png` | 89.1 | 2026-12-13T15:16:49-05:00 |
| sheet_chatgpt_q_right_v2 (refs: sheet_chatgpt_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_chatgpt_q_right/sheet_chatgpt_q_right_v2_s1225.png` | 61.1 | 2026-12-13T15:20:09-05:00 |
| sheet_chatgpt_q_right_v2 (refs: sheet_chatgpt_hero) | 1226 | 896×1120 | `assets/gen/stills/sheet_chatgpt_q_right/sheet_chatgpt_q_right_v2_s1226.png` | 55.1 | 2026-12-13T15:21:04-05:00 |
| fp_cast_front_v3_claude_d60 (refs: sheet_claude_hero) (from assets/gen/face_pass/cast_front_v3_s1226/claude_crop.png, denoise 0.6) | 1225 | 896×1104 | `assets/gen/stills/fp_cast_front_v3_claude_d60/fp_cast_front_v3_claude_d60_s1225.png` | 42.2 | 2026-12-13T15:21:49-05:00 |
| fp_cast_front_v3_claude_d75 (refs: sheet_claude_hero) (from assets/gen/face_pass/cast_front_v3_s1226/claude_crop.png, denoise 0.75) | 1225 | 896×1104 | `assets/gen/stills/fp_cast_front_v3_claude_d75/fp_cast_front_v3_claude_d75_s1225.png` | 43.1 | 2026-12-13T15:22:32-05:00 |
| fp_cast_front_v3_copilot_d60 (refs: sheet_copilot_hero) (from assets/gen/face_pass/cast_front_v3_s1226/copilot_crop.png, denoise 0.6) | 1225 | 912×1104 | `assets/gen/stills/fp_cast_front_v3_copilot_d60/fp_cast_front_v3_copilot_d60_s1225.png` | 37.1 | 2026-12-13T15:23:09-05:00 |
| fp_cast_front_v3_copilot_d75 (refs: sheet_copilot_hero) (from assets/gen/face_pass/cast_front_v3_s1226/copilot_crop.png, denoise 0.75) | 1225 | 912×1104 | `assets/gen/stills/fp_cast_front_v3_copilot_d75/fp_cast_front_v3_copilot_d75_s1225.png` | 41.1 | 2026-12-13T15:23:50-05:00 |
| fp_cast_front_v3_chatgpt_d60 (refs: sheet_chatgpt_hero) (from assets/gen/face_pass/cast_front_v3_s1226/chatgpt_crop.png, denoise 0.6) | 1225 | 912×1104 | `assets/gen/stills/fp_cast_front_v3_chatgpt_d60/fp_cast_front_v3_chatgpt_d60_s1225.png` | 37.1 | 2026-12-13T15:24:27-05:00 |
| fp_cast_front_v3_chatgpt_d75 (refs: sheet_chatgpt_hero) (from assets/gen/face_pass/cast_front_v3_s1226/chatgpt_crop.png, denoise 0.75) | 1225 | 912×1104 | `assets/gen/stills/fp_cast_front_v3_chatgpt_d75/fp_cast_front_v3_chatgpt_d75_s1225.png` | 41.3 | 2026-12-13T15:25:09-05:00 |
| fp_cast_front_v3_gemini_d60 (refs: sheet_gemini_hero) (from assets/gen/face_pass/cast_front_v3_s1226/gemini_crop.png, denoise 0.6) | 1225 | 928×1072 | `assets/gen/stills/fp_cast_front_v3_gemini_d60/fp_cast_front_v3_gemini_d60_s1225.png` | 38.1 | 2026-12-13T15:25:47-05:00 |
| fp_cast_front_v3_gemini_d75 (refs: sheet_gemini_hero) (from assets/gen/face_pass/cast_front_v3_s1226/gemini_crop.png, denoise 0.75) | 1225 | 928×1072 | `assets/gen/stills/fp_cast_front_v3_gemini_d75/fp_cast_front_v3_gemini_d75_s1225.png` | 43.1 | 2026-12-13T15:26:30-05:00 |
| fp_cast_front_v3_claude_d60_v2 (refs: sheet_claude_hero) (from assets/gen/face_pass/cast_front_v3_s1226/claude_crop.png, denoise 0.6) | 1225 | 896×1104 | `assets/gen/stills/fp_cast_front_v3_claude_d60/fp_cast_front_v3_claude_d60_v2_s1225.png` | 43.1 | 2026-12-13T15:28:13-05:00 |
| fp_cast_front_v3_claude_d75_v2 (refs: sheet_claude_hero) (from assets/gen/face_pass/cast_front_v3_s1226/claude_crop.png, denoise 0.75) | 1225 | 896×1104 | `assets/gen/stills/fp_cast_front_v3_claude_d75/fp_cast_front_v3_claude_d75_v2_s1225.png` | 43.1 | 2026-12-13T15:28:56-05:00 |
| fp_cast_front_v3_copilot_d60_v2 (refs: sheet_copilot_hero) (from assets/gen/face_pass/cast_front_v3_s1226/copilot_crop.png, denoise 0.6) | 1225 | 912×1104 | `assets/gen/stills/fp_cast_front_v3_copilot_d60/fp_cast_front_v3_copilot_d60_v2_s1225.png` | 36.2 | 2026-12-13T15:29:32-05:00 |
| fp_cast_front_v3_copilot_d75_v2 (refs: sheet_copilot_hero) (from assets/gen/face_pass/cast_front_v3_s1226/copilot_crop.png, denoise 0.75) | 1225 | 912×1104 | `assets/gen/stills/fp_cast_front_v3_copilot_d75/fp_cast_front_v3_copilot_d75_v2_s1225.png` | 41.3 | 2026-12-13T15:30:13-05:00 |
| fp_cast_front_v3_chatgpt_d60_v2 (refs: sheet_chatgpt_hero) (from assets/gen/face_pass/cast_front_v3_s1226/chatgpt_crop.png, denoise 0.6) | 1225 | 912×1104 | `assets/gen/stills/fp_cast_front_v3_chatgpt_d60/fp_cast_front_v3_chatgpt_d60_v2_s1225.png` | 37.1 | 2026-12-13T15:30:50-05:00 |
| fp_cast_front_v3_chatgpt_d75_v2 (refs: sheet_chatgpt_hero) (from assets/gen/face_pass/cast_front_v3_s1226/chatgpt_crop.png, denoise 0.75) | 1225 | 912×1104 | `assets/gen/stills/fp_cast_front_v3_chatgpt_d75/fp_cast_front_v3_chatgpt_d75_v2_s1225.png` | 41.4 | 2026-12-13T15:31:32-05:00 |
| fp_cast_front_v3_gemini_d60_v2 (refs: sheet_gemini_hero) (from assets/gen/face_pass/cast_front_v3_s1226/gemini_crop.png, denoise 0.6) | 1225 | 928×1072 | `assets/gen/stills/fp_cast_front_v3_gemini_d60/fp_cast_front_v3_gemini_d60_v2_s1225.png` | 38.1 | 2026-12-13T15:32:10-05:00 |
| fp_cast_front_v3_gemini_d75_v2 (refs: sheet_gemini_hero) (from assets/gen/face_pass/cast_front_v3_s1226/gemini_crop.png, denoise 0.75) | 1225 | 928×1072 | `assets/gen/stills/fp_cast_front_v3_gemini_d75/fp_cast_front_v3_gemini_d75_v2_s1225.png` | 43.2 | 2026-12-13T15:32:53-05:00 |
| verse_04 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero) | 1225 | 1280×720 | `assets/gen/stills/verse_04/verse_04_s1225.png` | 165.4 | 2026-12-13T16:11:35-05:00 |
| verse_04 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero) | 1226 | 1280×720 | `assets/gen/stills/verse_04/verse_04_s1226.png` | 160.2 | 2026-12-13T16:14:15-05:00 |
| verse_04 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero) | 1227 | 1280×720 | `assets/gen/stills/verse_04/verse_04_s1227.png` | 160.2 | 2026-12-13T16:16:55-05:00 |
| verse_04 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero) | 1228 | 1280×720 | `assets/gen/stills/verse_04/verse_04_s1228.png` | 160.2 | 2026-12-13T16:19:35-05:00 |
| verse_05 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero) | 1225 | 1280×720 | `assets/gen/stills/verse_05/verse_05_s1225.png` | 163.2 | 2026-12-13T16:22:19-05:00 |
| verse_05 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero) | 1226 | 1280×720 | `assets/gen/stills/verse_05/verse_05_s1226.png` | 160.2 | 2026-12-13T16:24:59-05:00 |
| verse_05 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero) | 1227 | 1280×720 | `assets/gen/stills/verse_05/verse_05_s1227.png` | 160.2 | 2026-12-13T16:27:39-05:00 |
| cast_oss | 1225 | 1280×720 | `assets/gen/stills/cast_oss/cast_oss_s1225.png` | 35.1 | 2026-12-13T16:29:22-05:00 |
| cast_oss | 1226 | 1280×720 | `assets/gen/stills/cast_oss/cast_oss_s1226.png` | 27.0 | 2026-12-13T16:29:49-05:00 |
| cast_oss | 1227 | 1280×720 | `assets/gen/stills/cast_oss/cast_oss_s1227.png` | 27.0 | 2026-12-13T16:30:16-05:00 |
| cast_oss | 1228 | 1280×720 | `assets/gen/stills/cast_oss/cast_oss_s1228.png` | 27.1 | 2026-12-13T16:30:43-05:00 |
| cast_oss_lock_v2 | 1225 | 1280×720 | `assets/gen/stills/cast_oss_lock/cast_oss_lock_v2_s1225.png` | 34.3 | 2026-12-13T16:32:05-05:00 |
| cast_oss_lock_v2 | 1226 | 1280×720 | `assets/gen/stills/cast_oss_lock/cast_oss_lock_v2_s1226.png` | 27.0 | 2026-12-13T16:32:32-05:00 |
| cast_oss_lock_v2 | 1227 | 1280×720 | `assets/gen/stills/cast_oss_lock/cast_oss_lock_v2_s1227.png` | 27.1 | 2026-12-13T16:32:59-05:00 |
| cast_oss_lock_v2 | 1228 | 1280×720 | `assets/gen/stills/cast_oss_lock/cast_oss_lock_v2_s1228.png` | 27.0 | 2026-12-13T16:33:26-05:00 |
| cast_oss_pin_v3 | 1225 | 1280×720 | `assets/gen/stills/cast_oss_pin/cast_oss_pin_v3_s1225.png` | 30.1 | 2026-12-13T16:33:56-05:00 |
| cast_oss_pin_v3 | 1226 | 1280×720 | `assets/gen/stills/cast_oss_pin/cast_oss_pin_v3_s1226.png` | 27.1 | 2026-12-13T16:34:23-05:00 |
| cast_oss_pin_v3 | 1227 | 1280×720 | `assets/gen/stills/cast_oss_pin/cast_oss_pin_v3_s1227.png` | 27.0 | 2026-12-13T16:34:50-05:00 |
| cast_oss_pin_v3 | 1228 | 1280×720 | `assets/gen/stills/cast_oss_pin/cast_oss_pin_v3_s1228.png` | 27.2 | 2026-12-13T16:35:18-05:00 |
| sheet_oss_hero (refs: cast_oss_pin) | 1225 | 896×1120 | `assets/gen/stills/sheet_oss_hero/sheet_oss_hero_s1225.png` | 64.1 | 2026-12-13T17:05:58-05:00 |
| sheet_oss_hero (refs: cast_oss_pin) | 1226 | 896×1120 | `assets/gen/stills/sheet_oss_hero/sheet_oss_hero_s1226.png` | 55.1 | 2026-12-13T17:06:54-05:00 |
| sheet_oss_hero (refs: cast_oss_pin) | 1227 | 896×1120 | `assets/gen/stills/sheet_oss_hero/sheet_oss_hero_s1227.png` | 55.1 | 2026-12-13T17:07:49-05:00 |
| sheet_oss_hero (refs: cast_oss_pin) | 1228 | 896×1120 | `assets/gen/stills/sheet_oss_hero/sheet_oss_hero_s1228.png` | 55.1 | 2026-12-13T17:08:44-05:00 |
| sheet_oss_q_left (refs: sheet_oss_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_oss_q_left/sheet_oss_q_left_s1225.png` | 71.0 | 2026-12-13T17:10:45-05:00 |
| sheet_oss_q_right (refs: sheet_oss_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_oss_q_right/sheet_oss_q_right_s1225.png` | 62.2 | 2026-12-13T17:11:47-05:00 |
| sheet_oss_p_left (refs: sheet_oss_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_oss_p_left/sheet_oss_p_left_s1225.png` | 58.2 | 2026-12-13T17:12:45-05:00 |
| sheet_oss_p_right (refs: sheet_oss_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_oss_p_right/sheet_oss_p_right_s1225.png` | 58.1 | 2026-12-13T17:13:43-05:00 |
| sheet_oss_back (refs: sheet_oss_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_oss_back/sheet_oss_back_s1225.png` | 58.1 | 2026-12-13T17:14:41-05:00 |
| sheet_oss_x_smile (refs: sheet_oss_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_oss_x_smile/sheet_oss_x_smile_s1225.png` | 58.1 | 2026-12-13T17:15:39-05:00 |
| sheet_oss_x_ah (refs: sheet_oss_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_oss_x_ah/sheet_oss_x_ah_s1225.png` | 58.1 | 2026-12-13T17:16:38-05:00 |
| sheet_oss_x_oo (refs: sheet_oss_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_oss_x_oo/sheet_oss_x_oo_s1225.png` | 58.1 | 2026-12-13T17:17:36-05:00 |
| sheet_oss_x_beat (refs: sheet_oss_hero) | 1225 | 896×1120 | `assets/gen/stills/sheet_oss_x_beat/sheet_oss_x_beat_s1225.png` | 58.1 | 2026-12-13T17:18:34-05:00 |
| sheet_oss_full_front (refs: sheet_oss_hero) | 1225 | 832×1248 | `assets/gen/stills/sheet_oss_full_front/sheet_oss_full_front_s1225.png` | 59.1 | 2026-12-13T17:19:33-05:00 |
| sheet_oss_full_q (refs: sheet_oss_hero) | 1225 | 832×1248 | `assets/gen/stills/sheet_oss_full_q/sheet_oss_full_q_s1225.png` | 59.1 | 2026-12-13T17:20:32-05:00 |
| sheet_oss_full_back (refs: sheet_oss_hero) | 1225 | 832×1248 | `assets/gen/stills/sheet_oss_full_back/sheet_oss_full_back_s1225.png` | 59.1 | 2026-12-13T17:21:31-05:00 |
| cast_oss_v2 (refs: sheet_oss_hero) | 1225 | 1280×720 | `assets/gen/stills/cast_oss_v2/cast_oss_v2_s1225.png` | 56.1 | 2026-12-13T17:22:27-05:00 |
| cast_oss_v2 (refs: sheet_oss_hero) | 1226 | 1280×720 | `assets/gen/stills/cast_oss_v2/cast_oss_v2_s1226.png` | 53.1 | 2026-12-13T17:23:20-05:00 |
| verse_02 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1225 | 1280×720 | `assets/gen/stills/verse_02/verse_02_s1225.png` | 218.3 | 2026-12-13T17:34:43-05:00 |
| verse_02 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1226 | 1280×720 | `assets/gen/stills/verse_02/verse_02_s1226.png` | 209.5 | 2026-12-13T17:38:13-05:00 |
| verse_02 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1227 | 1280×720 | `assets/gen/stills/verse_02/verse_02_s1227.png` | 208.4 | 2026-12-13T17:41:41-05:00 |
| verse_02 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1228 | 1280×720 | `assets/gen/stills/verse_02/verse_02_s1228.png` | 213.6 | 2026-12-13T17:45:15-05:00 |
| verse_04_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1225 | 1280×720 | `assets/gen/stills/verse_04/verse_04_v2_s1225.png` | 215.7 | 2026-12-13T17:48:51-05:00 |
| verse_04_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1226 | 1280×720 | `assets/gen/stills/verse_04/verse_04_v2_s1226.png` | 209.4 | 2026-12-13T17:52:20-05:00 |
| verse_04_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1227 | 1280×720 | `assets/gen/stills/verse_04/verse_04_v2_s1227.png` | 210.3 | 2026-12-13T17:55:50-05:00 |
| verse_04_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1228 | 1280×720 | `assets/gen/stills/verse_04/verse_04_v2_s1228.png` | 209.6 | 2026-12-13T17:59:20-05:00 |
| verse_05_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1225 | 1280×720 | `assets/gen/stills/verse_05/verse_05_v2_s1225.png` | 212.4 | 2026-12-13T18:02:52-05:00 |
| verse_05_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1226 | 1280×720 | `assets/gen/stills/verse_05/verse_05_v2_s1226.png` | 209.7 | 2026-12-13T18:06:22-05:00 |
| verse_05_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1227 | 1280×720 | `assets/gen/stills/verse_05/verse_05_v2_s1227.png` | 209.3 | 2026-12-13T18:09:51-05:00 |
| verse_05_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1228 | 1280×720 | `assets/gen/stills/verse_05/verse_05_v2_s1228.png` | 209.3 | 2026-12-13T18:13:21-05:00 |
| verse_06_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1225 | 1280×720 | `assets/gen/stills/verse_06/verse_06_v2_s1225.png` | 211.4 | 2026-12-13T18:16:52-05:00 |
| verse_06_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1226 | 1280×720 | `assets/gen/stills/verse_06/verse_06_v2_s1226.png` | 210.4 | 2026-12-13T18:20:23-05:00 |
| verse_06_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1227 | 1280×720 | `assets/gen/stills/verse_06/verse_06_v2_s1227.png` | 209.4 | 2026-12-13T18:23:52-05:00 |
| verse_06_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1228 | 1280×720 | `assets/gen/stills/verse_06/verse_06_v2_s1228.png` | 209.4 | 2026-12-13T18:27:21-05:00 |
| verse_08_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1225 | 1280×720 | `assets/gen/stills/verse_08/verse_08_v2_s1225.png` | 211.3 | 2026-12-13T18:30:53-05:00 |
| verse_08_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1226 | 1280×720 | `assets/gen/stills/verse_08/verse_08_v2_s1226.png` | 209.3 | 2026-12-13T18:34:22-05:00 |
| verse_08_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1227 | 1280×720 | `assets/gen/stills/verse_08/verse_08_v2_s1227.png` | 208.4 | 2026-12-13T18:37:50-05:00 |
| verse_08_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1228 | 1280×720 | `assets/gen/stills/verse_08/verse_08_v2_s1228.png` | 209.4 | 2026-12-13T18:41:20-05:00 |
| verse_09_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1225 | 1280×720 | `assets/gen/stills/verse_09/verse_09_v2_s1225.png` | 212.3 | 2026-12-13T18:44:52-05:00 |
| verse_09_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1226 | 1280×720 | `assets/gen/stills/verse_09/verse_09_v2_s1226.png` | 210.3 | 2026-12-13T18:48:22-05:00 |
| verse_09_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1227 | 1280×720 | `assets/gen/stills/verse_09/verse_09_v2_s1227.png` | 209.5 | 2026-12-13T18:51:52-05:00 |
| verse_09_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1228 | 1280×720 | `assets/gen/stills/verse_09/verse_09_v2_s1228.png` | 209.3 | 2026-12-13T18:55:21-05:00 |
| verse_10_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1225 | 1280×720 | `assets/gen/stills/verse_10/verse_10_v2_s1225.png` | 211.4 | 2026-12-13T18:58:53-05:00 |
| verse_10_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1226 | 1280×720 | `assets/gen/stills/verse_10/verse_10_v2_s1226.png` | 209.4 | 2026-12-13T19:02:22-05:00 |
| verse_10_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1227 | 1280×720 | `assets/gen/stills/verse_10/verse_10_v2_s1227.png` | 210.3 | 2026-12-13T19:05:53-05:00 |
| verse_10_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1228 | 1280×720 | `assets/gen/stills/verse_10/verse_10_v2_s1228.png` | 209.3 | 2026-12-13T19:09:22-05:00 |
| verse_11_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1225 | 1280×720 | `assets/gen/stills/verse_11/verse_11_v2_s1225.png` | 210.6 | 2026-12-13T19:12:52-05:00 |
| verse_11_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1226 | 1280×720 | `assets/gen/stills/verse_11/verse_11_v2_s1226.png` | 209.3 | 2026-12-13T19:16:22-05:00 |
| verse_11_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1227 | 1280×720 | `assets/gen/stills/verse_11/verse_11_v2_s1227.png` | 208.3 | 2026-12-13T19:19:50-05:00 |
| verse_11_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1228 | 1280×720 | `assets/gen/stills/verse_11/verse_11_v2_s1228.png` | 209.3 | 2026-12-13T19:23:19-05:00 |
| verse_12_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1225 | 1280×720 | `assets/gen/stills/verse_12/verse_12_v2_s1225.png` | 211.6 | 2026-12-13T19:26:51-05:00 |
| verse_12_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1226 | 1280×720 | `assets/gen/stills/verse_12/verse_12_v2_s1226.png` | 210.3 | 2026-12-13T19:30:21-05:00 |
| verse_12_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1227 | 1280×720 | `assets/gen/stills/verse_12/verse_12_v2_s1227.png` | 210.4 | 2026-12-13T19:33:52-05:00 |
| verse_12_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero) | 1228 | 1280×720 | `assets/gen/stills/verse_12/verse_12_v2_s1228.png` | 210.3 | 2026-12-13T19:37:22-05:00 |
| sheet_oss_p_right_v2 (refs: assets/gen/stills/sheet_oss_p_right/sheet_oss_p_right_s1225.png) | 1226 | 896×1120 | `assets/gen/stills/sheet_oss_p_right/sheet_oss_p_right_v2_s1226.png` | 62.1 | 2026-12-13T19:38:56-05:00 |
| sheet_oss_p_right_v2 (refs: assets/gen/stills/sheet_oss_p_right/sheet_oss_p_right_s1225.png) | 1227 | 896×1120 | `assets/gen/stills/sheet_oss_p_right/sheet_oss_p_right_v2_s1227.png` | 55.1 | 2026-12-13T19:39:51-05:00 |
| sheet_oss_back_v2 (refs: assets/gen/stills/sheet_oss_back/sheet_oss_back_s1225.png) | 1226 | 896×1120 | `assets/gen/stills/sheet_oss_back/sheet_oss_back_v2_s1226.png` | 57.4 | 2026-12-13T19:40:48-05:00 |
| sheet_oss_back_v2 (refs: assets/gen/stills/sheet_oss_back/sheet_oss_back_s1225.png) | 1227 | 896×1120 | `assets/gen/stills/sheet_oss_back/sheet_oss_back_v2_s1227.png` | 55.1 | 2026-12-13T19:41:43-05:00 |
| sheet_oss_full_back_v2 (refs: sheet_oss_hero) | 1226 | 832×1248 | `assets/gen/stills/sheet_oss_full_back/sheet_oss_full_back_v2_s1226.png` | 59.1 | 2026-12-13T19:42:43-05:00 |
| sheet_oss_full_back_v2 (refs: sheet_oss_hero) | 1227 | 832×1248 | `assets/gen/stills/sheet_oss_full_back/sheet_oss_full_back_v2_s1227.png` | 57.1 | 2026-12-13T19:43:40-05:00 |
| fp_verse_02_claude_d60 (refs: sheet_claude_hero) (from assets/gen/face_pass/verse_02_s1227/claude_crop.png, denoise 0.6) | 1225 | 1152×864 | `assets/gen/stills/fp_verse_02_claude_d60/fp_verse_02_claude_d60_s1225.png` | 42.1 | 2026-12-13T19:49:31-05:00 |
| fp_verse_02_oss_d60 (refs: sheet_oss_hero) (from assets/gen/face_pass/verse_02_s1227/oss_crop.png, denoise 0.6) | 1225 | 928×1088 | `assets/gen/stills/fp_verse_02_oss_d60/fp_verse_02_oss_d60_s1225.png` | 36.1 | 2026-12-13T19:50:08-05:00 |
| fp_verse_02_oss_d75 (refs: sheet_oss_hero) (from assets/gen/face_pass/verse_02_s1227/oss_crop.png, denoise 0.75) | 1225 | 928×1088 | `assets/gen/stills/fp_verse_02_oss_d75/fp_verse_02_oss_d75_s1225.png` | 41.2 | 2026-12-13T19:50:49-05:00 |
| fp_verse_02_copilot_d75 (refs: sheet_copilot_hero) (from assets/gen/face_pass/verse_02_s1227/copilot_crop.png, denoise 0.75) | 1225 | 896×1104 | `assets/gen/stills/fp_verse_02_copilot_d75/fp_verse_02_copilot_d75_s1225.png` | 46.1 | 2026-12-13T19:51:35-05:00 |
| fp_verse_02_chatgpt_d60 (refs: sheet_chatgpt_hero) (from assets/gen/face_pass/verse_02_s1227/chatgpt_crop.png, denoise 0.6) | 1225 | 944×1072 | `assets/gen/stills/fp_verse_02_chatgpt_d60/fp_verse_02_chatgpt_d60_s1225.png` | 37.1 | 2026-12-13T19:52:12-05:00 |
| fp_verse_02_gemini_d75 (refs: sheet_gemini_hero) (from assets/gen/face_pass/verse_02_s1227/gemini_crop.png, denoise 0.75) | 1225 | 944×1056 | `assets/gen/stills/fp_verse_02_gemini_d75/fp_verse_02_gemini_d75_s1225.png` | 44.1 | 2026-12-13T19:52:56-05:00 |
| sheet_oss_back_v3 (refs: sheet_oss_hero) | 1226 | 896×1120 | `assets/gen/stills/sheet_oss_back/sheet_oss_back_v3_s1226.png` | 61.3 | 2026-12-13T19:54:00-05:00 |
| sheet_oss_back_v3 (refs: sheet_oss_hero) | 1227 | 896×1120 | `assets/gen/stills/sheet_oss_back/sheet_oss_back_v3_s1227.png` | 55.1 | 2026-12-13T19:54:56-05:00 |
| fp_verse_04_gemini_d75 (refs: sheet_gemini_hero) (from assets/gen/face_pass/verse_04_v2_s1226/gemini_crop.png, denoise 0.75) | 1225 | 928×1072 | `assets/gen/stills/fp_verse_04_gemini_d75/fp_verse_04_gemini_d75_s1225.png` | 54.1 | 2026-12-13T20:32:11-05:00 |
| fp_verse_04_copilot_d75 (refs: sheet_copilot_hero) (from assets/gen/face_pass/verse_04_v2_s1226/copilot_crop.png, denoise 0.75) | 1225 | 880×1136 | `assets/gen/stills/fp_verse_04_copilot_d75/fp_verse_04_copilot_d75_s1225.png` | 47.1 | 2026-12-13T20:32:58-05:00 |
| fp_verse_04_claude_d60 (refs: sheet_claude_hero) (from assets/gen/face_pass/verse_04_v2_s1226/claude_crop.png, denoise 0.6) | 1225 | 1120×896 | `assets/gen/stills/fp_verse_04_claude_d60/fp_verse_04_claude_d60_s1225.png` | 37.1 | 2026-12-13T20:33:35-05:00 |
| fp_verse_04_chatgpt_d60 (refs: sheet_chatgpt_hero) (from assets/gen/face_pass/verse_04_v2_s1226/chatgpt_crop.png, denoise 0.6) | 1225 | 944×1056 | `assets/gen/stills/fp_verse_04_chatgpt_d60/fp_verse_04_chatgpt_d60_s1225.png` | 36.1 | 2026-12-13T20:34:11-05:00 |
| fp_verse_04_oss_d60 (refs: sheet_oss_hero) (from assets/gen/face_pass/verse_04_v2_s1226/oss_crop.png, denoise 0.6) | 1225 | 960×1056 | `assets/gen/stills/fp_verse_04_oss_d60/fp_verse_04_oss_d60_s1225.png` | 38.3 | 2026-12-13T20:34:50-05:00 |
| fp_verse_04_oss_d75 (refs: sheet_oss_hero) (from assets/gen/face_pass/verse_04_v2_s1226/oss_crop.png, denoise 0.75) | 1225 | 960×1056 | `assets/gen/stills/fp_verse_04_oss_d75/fp_verse_04_oss_d75_s1225.png` | 42.1 | 2026-12-13T20:35:32-05:00 |
| fp_verse_05_gemini_d75 (refs: sheet_gemini_hero) (from assets/gen/face_pass/verse_05_v2_s1226/gemini_crop.png, denoise 0.75) | 1225 | 928×1072 | `assets/gen/stills/fp_verse_05_gemini_d75/fp_verse_05_gemini_d75_s1225.png` | 54.1 | 2026-12-13T20:36:26-05:00 |
| fp_verse_05_copilot_d75 (refs: sheet_copilot_hero) (from assets/gen/face_pass/verse_05_v2_s1226/copilot_crop.png, denoise 0.75) | 1225 | 896×1104 | `assets/gen/stills/fp_verse_05_copilot_d75/fp_verse_05_copilot_d75_s1225.png` | 50.2 | 2026-12-13T20:37:16-05:00 |
| fp_verse_05_oss_d60 (refs: sheet_oss_hero) (from assets/gen/face_pass/verse_05_v2_s1226/oss_crop.png, denoise 0.6) | 1225 | 896×1120 | `assets/gen/stills/fp_verse_05_oss_d60/fp_verse_05_oss_d60_s1225.png` | 36.1 | 2026-12-13T20:37:52-05:00 |
| fp_verse_05_oss_d75 (refs: sheet_oss_hero) (from assets/gen/face_pass/verse_05_v2_s1226/oss_crop.png, denoise 0.75) | 1225 | 896×1120 | `assets/gen/stills/fp_verse_05_oss_d75/fp_verse_05_oss_d75_s1225.png` | 42.1 | 2026-12-13T20:38:34-05:00 |
| fp_verse_05_chatgpt_d60 (refs: sheet_chatgpt_hero) (from assets/gen/face_pass/verse_05_v2_s1226/chatgpt_crop.png, denoise 0.6) | 1225 | 928×1072 | `assets/gen/stills/fp_verse_05_chatgpt_d60/fp_verse_05_chatgpt_d60_s1225.png` | 37.3 | 2026-12-13T20:39:12-05:00 |
| fp_verse_05_claude_d60 (refs: sheet_claude_hero) (from assets/gen/face_pass/verse_05_v2_s1226/claude_crop.png, denoise 0.6) | 1225 | 1104×896 | `assets/gen/stills/fp_verse_05_claude_d60/fp_verse_05_claude_d60_s1225.png` | 38.1 | 2026-12-13T20:39:50-05:00 |
| fp_verse_06_claude_d60 (refs: sheet_claude_hero) (from assets/gen/face_pass/verse_06_v2_s1225/claude_crop.png, denoise 0.6) | 1225 | 1040×960 | `assets/gen/stills/fp_verse_06_claude_d60/fp_verse_06_claude_d60_s1225.png` | 34.1 | 2026-12-13T20:40:24-05:00 |
| fp_verse_06_oss_d60 (refs: sheet_oss_hero) (from assets/gen/face_pass/verse_06_v2_s1225/oss_crop.png, denoise 0.6) | 1225 | 848×1184 | `assets/gen/stills/fp_verse_06_oss_d60/fp_verse_06_oss_d60_s1225.png` | 38.1 | 2026-12-13T20:41:02-05:00 |
| fp_verse_06_oss_d75 (refs: sheet_oss_hero) (from assets/gen/face_pass/verse_06_v2_s1225/oss_crop.png, denoise 0.75) | 1225 | 848×1184 | `assets/gen/stills/fp_verse_06_oss_d75/fp_verse_06_oss_d75_s1225.png` | 43.5 | 2026-12-13T20:41:45-05:00 |
| fp_verse_06_gemini_d75 (refs: sheet_gemini_hero) (from assets/gen/face_pass/verse_06_v2_s1225/gemini_crop.png, denoise 0.75) | 1225 | 1008×992 | `assets/gen/stills/fp_verse_06_gemini_d75/fp_verse_06_gemini_d75_s1225.png` | 48.1 | 2026-12-13T20:42:33-05:00 |
| fp_verse_06_chatgpt_d60 (refs: sheet_chatgpt_hero) (from assets/gen/face_pass/verse_06_v2_s1225/chatgpt_crop.png, denoise 0.6) | 1225 | 912×1088 | `assets/gen/stills/fp_verse_06_chatgpt_d60/fp_verse_06_chatgpt_d60_s1225.png` | 41.1 | 2026-12-13T20:43:15-05:00 |
| fp_verse_06_copilot_d75 (refs: sheet_copilot_hero) (from assets/gen/face_pass/verse_06_v2_s1225/copilot_crop.png, denoise 0.75) | 1225 | 880×1136 | `assets/gen/stills/fp_verse_06_copilot_d75/fp_verse_06_copilot_d75_s1225.png` | 46.3 | 2026-12-13T20:44:01-05:00 |
| fp_verse_08_gemini_d75 (refs: sheet_gemini_hero) (from assets/gen/face_pass/verse_08_v2_s1226/gemini_crop.png, denoise 0.75) | 1225 | 896×1120 | `assets/gen/stills/fp_verse_08_gemini_d75/fp_verse_08_gemini_d75_s1225.png` | 47.1 | 2026-12-13T20:44:48-05:00 |
| fp_verse_08_chatgpt_d60 (refs: sheet_chatgpt_hero) (from assets/gen/face_pass/verse_08_v2_s1226/chatgpt_crop.png, denoise 0.6) | 1225 | 896×1104 | `assets/gen/stills/fp_verse_08_chatgpt_d60/fp_verse_08_chatgpt_d60_s1225.png` | 40.1 | 2026-12-13T20:45:28-05:00 |
| fp_verse_08_claude_d60 (refs: sheet_claude_hero) (from assets/gen/face_pass/verse_08_v2_s1226/claude_crop.png, denoise 0.6) | 1225 | 1056×944 | `assets/gen/stills/fp_verse_08_claude_d60/fp_verse_08_claude_d60_s1225.png` | 39.1 | 2026-12-13T20:46:07-05:00 |
| fp_verse_08_copilot_d75 (refs: sheet_copilot_hero) (from assets/gen/face_pass/verse_08_v2_s1226/copilot_crop.png, denoise 0.75) | 1225 | 864×1152 | `assets/gen/stills/fp_verse_08_copilot_d75/fp_verse_08_copilot_d75_s1225.png` | 49.1 | 2026-12-13T20:46:56-05:00 |
| fp_verse_08_oss_d60 (refs: sheet_oss_hero) (from assets/gen/face_pass/verse_08_v2_s1226/oss_crop.png, denoise 0.6) | 1225 | 896×1120 | `assets/gen/stills/fp_verse_08_oss_d60/fp_verse_08_oss_d60_s1225.png` | 39.1 | 2026-12-13T20:47:36-05:00 |
| fp_verse_08_oss_d75 (refs: sheet_oss_hero) (from assets/gen/face_pass/verse_08_v2_s1226/oss_crop.png, denoise 0.75) | 1225 | 896×1120 | `assets/gen/stills/fp_verse_08_oss_d75/fp_verse_08_oss_d75_s1225.png` | 43.1 | 2026-12-13T20:48:19-05:00 |
| fp_verse_09_copilot_d75 (refs: sheet_copilot_hero) (from assets/gen/face_pass/verse_09_v2_s1226/copilot_crop.png, denoise 0.75) | 1225 | 896×1120 | `assets/gen/stills/fp_verse_09_copilot_d75/fp_verse_09_copilot_d75_s1225.png` | 48.1 | 2026-12-13T20:49:07-05:00 |
| fp_verse_09_claude_d60 (refs: sheet_claude_hero) (from assets/gen/face_pass/verse_09_v2_s1226/claude_crop.png, denoise 0.6) | 1225 | 1024×976 | `assets/gen/stills/fp_verse_09_claude_d60/fp_verse_09_claude_d60_s1225.png` | 39.1 | 2026-12-13T20:49:46-05:00 |
| fp_verse_09_oss_d60 (refs: sheet_oss_hero) (from assets/gen/face_pass/verse_09_v2_s1226/oss_crop.png, denoise 0.6) | 1225 | 864×1168 | `assets/gen/stills/fp_verse_09_oss_d60/fp_verse_09_oss_d60_s1225.png` | 39.1 | 2026-12-13T20:50:25-05:00 |
| fp_verse_09_oss_d75 (refs: sheet_oss_hero) (from assets/gen/face_pass/verse_09_v2_s1226/oss_crop.png, denoise 0.75) | 1225 | 864×1168 | `assets/gen/stills/fp_verse_09_oss_d75/fp_verse_09_oss_d75_s1225.png` | 43.1 | 2026-12-13T20:51:08-05:00 |
| fp_verse_09_gemini_d75 (refs: sheet_gemini_hero) (from assets/gen/face_pass/verse_09_v2_s1226/gemini_crop.png, denoise 0.75) | 1225 | 912×1088 | `assets/gen/stills/fp_verse_09_gemini_d75/fp_verse_09_gemini_d75_s1225.png` | 49.2 | 2026-12-13T20:51:57-05:00 |
| fp_verse_09_chatgpt_d60 (refs: sheet_chatgpt_hero) (from assets/gen/face_pass/verse_09_v2_s1226/chatgpt_crop.png, denoise 0.6) | 1225 | 976×1024 | `assets/gen/stills/fp_verse_09_chatgpt_d60/fp_verse_09_chatgpt_d60_s1225.png` | 39.1 | 2026-12-13T20:52:36-05:00 |
| fp_verse_10_chatgpt_d60 (refs: sheet_chatgpt_hero) (from assets/gen/face_pass/verse_10_v2_s1227/chatgpt_crop.png, denoise 0.6) | 1225 | 976×1024 | `assets/gen/stills/fp_verse_10_chatgpt_d60/fp_verse_10_chatgpt_d60_s1225.png` | 35.1 | 2026-12-13T20:53:12-05:00 |
| fp_verse_10_gemini_d75 (refs: sheet_gemini_hero) (from assets/gen/face_pass/verse_10_v2_s1227/gemini_crop.png, denoise 0.75) | 1225 | 912×1088 | `assets/gen/stills/fp_verse_10_gemini_d75/fp_verse_10_gemini_d75_s1225.png` | 48.3 | 2026-12-13T20:54:00-05:00 |
| fp_verse_10_oss_d60 (refs: sheet_oss_hero) (from assets/gen/face_pass/verse_10_v2_s1227/oss_crop.png, denoise 0.6) | 1225 | 832×1216 | `assets/gen/stills/fp_verse_10_oss_d60/fp_verse_10_oss_d60_s1225.png` | 39.1 | 2026-12-13T20:54:39-05:00 |
| fp_verse_10_oss_d75 (refs: sheet_oss_hero) (from assets/gen/face_pass/verse_10_v2_s1227/oss_crop.png, denoise 0.75) | 1225 | 832×1216 | `assets/gen/stills/fp_verse_10_oss_d75/fp_verse_10_oss_d75_s1225.png` | 43.1 | 2026-12-13T20:55:22-05:00 |
| fp_verse_10_copilot_d75 (refs: sheet_copilot_hero) (from assets/gen/face_pass/verse_10_v2_s1227/copilot_crop.png, denoise 0.75) | 1225 | 848×1184 | `assets/gen/stills/fp_verse_10_copilot_d75/fp_verse_10_copilot_d75_s1225.png` | 46.2 | 2026-12-13T20:56:08-05:00 |
| fp_verse_10_claude_d60 (refs: sheet_claude_hero) (from assets/gen/face_pass/verse_10_v2_s1227/claude_crop.png, denoise 0.6) | 1225 | 944×1056 | `assets/gen/stills/fp_verse_10_claude_d60/fp_verse_10_claude_d60_s1225.png` | 39.1 | 2026-12-13T20:56:47-05:00 |
| fp_verse_11_claude_d60 (refs: sheet_claude_hero) (from assets/gen/face_pass/verse_11_v2_s1226/claude_crop.png, denoise 0.6) | 1225 | 1056×944 | `assets/gen/stills/fp_verse_11_claude_d60/fp_verse_11_claude_d60_s1225.png` | 35.1 | 2026-12-13T20:57:23-05:00 |
| fp_verse_11_gemini_d75 (refs: sheet_gemini_hero) (from assets/gen/face_pass/verse_11_v2_s1226/gemini_crop.png, denoise 0.75) | 1225 | 944×1056 | `assets/gen/stills/fp_verse_11_gemini_d75/fp_verse_11_gemini_d75_s1225.png` | 53.5 | 2026-12-13T20:58:16-05:00 |
| fp_verse_11_oss_d60 (refs: sheet_oss_hero) (from assets/gen/face_pass/verse_11_v2_s1226/oss_crop.png, denoise 0.6) | 1225 | 944×1056 | `assets/gen/stills/fp_verse_11_oss_d60/fp_verse_11_oss_d60_s1225.png` | 41.1 | 2026-12-13T20:58:57-05:00 |
| fp_verse_11_oss_d75 (refs: sheet_oss_hero) (from assets/gen/face_pass/verse_11_v2_s1226/oss_crop.png, denoise 0.75) | 1225 | 944×1056 | `assets/gen/stills/fp_verse_11_oss_d75/fp_verse_11_oss_d75_s1225.png` | 43.1 | 2026-12-13T20:59:40-05:00 |
| fp_verse_11_chatgpt_d60 (refs: sheet_chatgpt_hero) (from assets/gen/face_pass/verse_11_v2_s1226/chatgpt_crop.png, denoise 0.6) | 1225 | 928×1072 | `assets/gen/stills/fp_verse_11_chatgpt_d60/fp_verse_11_chatgpt_d60_s1225.png` | 40.4 | 2026-12-13T21:00:21-05:00 |
| fp_verse_11_copilot_d75 (refs: sheet_copilot_hero) (from assets/gen/face_pass/verse_11_v2_s1226/copilot_crop.png, denoise 0.75) | 1225 | 912×1104 | `assets/gen/stills/fp_verse_11_copilot_d75/fp_verse_11_copilot_d75_s1225.png` | 47.1 | 2026-12-13T21:01:08-05:00 |
| fp_verse_12_claude_d60 (refs: sheet_claude_hero) (from assets/gen/face_pass/verse_12_v2_s1225/claude_crop.png, denoise 0.6) | 1225 | 1072×928 | `assets/gen/stills/fp_verse_12_claude_d60/fp_verse_12_claude_d60_s1225.png` | 39.1 | 2026-12-13T21:01:47-05:00 |
| fp_verse_12_copilot_d75 (refs: sheet_copilot_hero) (from assets/gen/face_pass/verse_12_v2_s1225/copilot_crop.png, denoise 0.75) | 1225 | 944×1056 | `assets/gen/stills/fp_verse_12_copilot_d75/fp_verse_12_copilot_d75_s1225.png` | 46.1 | 2026-12-13T21:02:33-05:00 |
| fp_verse_12_gemini_d75 (refs: sheet_gemini_hero) (from assets/gen/face_pass/verse_12_v2_s1225/gemini_crop.png, denoise 0.75) | 1225 | 912×1088 | `assets/gen/stills/fp_verse_12_gemini_d75/fp_verse_12_gemini_d75_s1225.png` | 49.1 | 2026-12-13T21:03:22-05:00 |
| fp_verse_12_chatgpt_d60 (refs: sheet_chatgpt_hero) (from assets/gen/face_pass/verse_12_v2_s1225/chatgpt_crop.png, denoise 0.6) | 1225 | 944×1056 | `assets/gen/stills/fp_verse_12_chatgpt_d60/fp_verse_12_chatgpt_d60_s1225.png` | 39.4 | 2026-12-13T21:04:02-05:00 |
| fp_verse_12_oss_d60 (refs: sheet_oss_hero) (from assets/gen/face_pass/verse_12_v2_s1225/oss_crop.png, denoise 0.6) | 1225 | 912×1104 | `assets/gen/stills/fp_verse_12_oss_d60/fp_verse_12_oss_d60_s1225.png` | 39.4 | 2026-12-13T21:04:41-05:00 |
| fp_verse_12_oss_d75 (refs: sheet_oss_hero) (from assets/gen/face_pass/verse_12_v2_s1225/oss_crop.png, denoise 0.75) | 1225 | 912×1104 | `assets/gen/stills/fp_verse_12_oss_d75/fp_verse_12_oss_d75_s1225.png` | 44.1 | 2026-12-13T21:05:25-05:00 |
| prop_lantern | 1225 | 1024×1024 | `assets/gen/stills/prop_lantern/prop_lantern_s1225.png` | 38.1 | 2026-12-14T07:58:14-05:00 |
| prop_lantern | 1226 | 1024×1024 | `assets/gen/stills/prop_lantern/prop_lantern_s1226.png` | 29.0 | 2026-12-14T07:58:43-05:00 |
| prop_lantern | 1227 | 1024×1024 | `assets/gen/stills/prop_lantern/prop_lantern_s1227.png` | 29.1 | 2026-12-14T07:59:12-05:00 |
| prop_lantern | 1228 | 1024×1024 | `assets/gen/stills/prop_lantern/prop_lantern_s1228.png` | 29.0 | 2026-12-14T07:59:41-05:00 |
| prop_bells | 1225 | 1024×1024 | `assets/gen/stills/prop_bells/prop_bells_s1225.png` | 33.1 | 2026-12-14T08:00:14-05:00 |
| prop_bells | 1226 | 1024×1024 | `assets/gen/stills/prop_bells/prop_bells_s1226.png` | 29.2 | 2026-12-14T08:00:44-05:00 |
| prop_bells | 1227 | 1024×1024 | `assets/gen/stills/prop_bells/prop_bells_s1227.png` | 30.1 | 2026-12-14T08:01:14-05:00 |
| prop_bells | 1228 | 1024×1024 | `assets/gen/stills/prop_bells/prop_bells_s1228.png` | 30.0 | 2026-12-14T08:01:44-05:00 |
| verse_02_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1225 | 1280×720 | `assets/gen/stills/verse_02/verse_02_v2_s1225.png` | 340.5 | 2026-12-14T08:08:09-05:00 |
| verse_02_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1226 | 1280×720 | `assets/gen/stills/verse_02/verse_02_v2_s1226.png` | 332.5 | 2026-12-14T08:13:42-05:00 |
| verse_02_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1227 | 1280×720 | `assets/gen/stills/verse_02/verse_02_v2_s1227.png` | 332.4 | 2026-12-14T08:19:14-05:00 |
| verse_02_v2 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1228 | 1280×720 | `assets/gen/stills/verse_02/verse_02_v2_s1228.png` | 332.4 | 2026-12-14T08:24:47-05:00 |
| verse_04_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1225 | 1280×720 | `assets/gen/stills/verse_04/verse_04_v3_s1225.png` | 336.5 | 2026-12-14T08:30:23-05:00 |
| verse_04_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1226 | 1280×720 | `assets/gen/stills/verse_04/verse_04_v3_s1226.png` | 333.6 | 2026-12-14T08:35:57-05:00 |
| verse_04_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1227 | 1280×720 | `assets/gen/stills/verse_04/verse_04_v3_s1227.png` | 333.4 | 2026-12-14T08:41:30-05:00 |
| verse_04_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1228 | 1280×720 | `assets/gen/stills/verse_04/verse_04_v3_s1228.png` | 332.6 | 2026-12-14T08:47:03-05:00 |
| verse_05_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1225 | 1280×720 | `assets/gen/stills/verse_05/verse_05_v3_s1225.png` | 340.9 | 2026-12-14T08:52:44-05:00 |
| verse_05_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1226 | 1280×720 | `assets/gen/stills/verse_05/verse_05_v3_s1226.png` | 333.6 | 2026-12-14T08:58:18-05:00 |
| verse_05_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1227 | 1280×720 | `assets/gen/stills/verse_05/verse_05_v3_s1227.png` | 333.8 | 2026-12-14T09:03:51-05:00 |
| verse_05_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1228 | 1280×720 | `assets/gen/stills/verse_05/verse_05_v3_s1228.png` | 333.7 | 2026-12-14T09:09:25-05:00 |
| verse_06_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1225 | 1280×720 | `assets/gen/stills/verse_06/verse_06_v3_s1225.png` | 336.8 | 2026-12-14T09:15:02-05:00 |
| verse_06_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1226 | 1280×720 | `assets/gen/stills/verse_06/verse_06_v3_s1226.png` | 334.9 | 2026-12-14T09:20:37-05:00 |
| verse_06_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1227 | 1280×720 | `assets/gen/stills/verse_06/verse_06_v3_s1227.png` | 333.6 | 2026-12-14T09:26:10-05:00 |
| verse_06_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1228 | 1280×720 | `assets/gen/stills/verse_06/verse_06_v3_s1228.png` | 333.7 | 2026-12-14T09:31:44-05:00 |
| verse_08_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1225 | 1280×720 | `assets/gen/stills/verse_08/verse_08_v3_s1225.png` | 334.8 | 2026-12-14T09:37:19-05:00 |
| verse_08_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1226 | 1280×720 | `assets/gen/stills/verse_08/verse_08_v3_s1226.png` | 332.9 | 2026-12-14T09:42:52-05:00 |
| verse_08_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1227 | 1280×720 | `assets/gen/stills/verse_08/verse_08_v3_s1227.png` | 333.7 | 2026-12-14T09:48:26-05:00 |
| verse_08_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1228 | 1280×720 | `assets/gen/stills/verse_08/verse_08_v3_s1228.png` | 333.8 | 2026-12-14T09:54:00-05:00 |
| verse_09_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1225 | 1280×720 | `assets/gen/stills/verse_09/verse_09_v3_s1225.png` | 334.8 | 2026-12-14T09:59:34-05:00 |
| verse_09_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1226 | 1280×720 | `assets/gen/stills/verse_09/verse_09_v3_s1226.png` | 333.6 | 2026-12-14T10:05:08-05:00 |
| verse_09_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1227 | 1280×720 | `assets/gen/stills/verse_09/verse_09_v3_s1227.png` | 333.7 | 2026-12-14T10:10:42-05:00 |
| verse_09_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1228 | 1280×720 | `assets/gen/stills/verse_09/verse_09_v3_s1228.png` | 333.8 | 2026-12-14T10:16:16-05:00 |
| verse_10_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1225 | 1280×720 | `assets/gen/stills/verse_10/verse_10_v3_s1225.png` | 335.8 | 2026-12-14T10:21:51-05:00 |
| verse_10_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1226 | 1280×720 | `assets/gen/stills/verse_10/verse_10_v3_s1226.png` | 334.7 | 2026-12-14T10:27:26-05:00 |
| verse_10_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1227 | 1280×720 | `assets/gen/stills/verse_10/verse_10_v3_s1227.png` | 333.7 | 2026-12-14T10:33:00-05:00 |
| verse_10_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1228 | 1280×720 | `assets/gen/stills/verse_10/verse_10_v3_s1228.png` | 333.0 | 2026-12-14T10:38:33-05:00 |
| verse_11_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1225 | 1280×720 | `assets/gen/stills/verse_11/verse_11_v3_s1225.png` | 337.0 | 2026-12-14T10:44:10-05:00 |
| verse_11_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1226 | 1280×720 | `assets/gen/stills/verse_11/verse_11_v3_s1226.png` | 335.7 | 2026-12-14T10:49:46-05:00 |
| verse_11_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1227 | 1280×720 | `assets/gen/stills/verse_11/verse_11_v3_s1227.png` | 335.6 | 2026-12-14T10:55:21-05:00 |
| verse_11_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1228 | 1280×720 | `assets/gen/stills/verse_11/verse_11_v3_s1228.png` | 336.7 | 2026-12-14T11:00:58-05:00 |
| verse_12_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1225 | 1280×720 | `assets/gen/stills/verse_12/verse_12_v3_s1225.png` | 335.8 | 2026-12-14T11:06:34-05:00 |
| verse_12_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1226 | 1280×720 | `assets/gen/stills/verse_12/verse_12_v3_s1226.png` | 333.6 | 2026-12-14T11:12:07-05:00 |
| verse_12_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1227 | 1280×720 | `assets/gen/stills/verse_12/verse_12_v3_s1227.png` | 333.8 | 2026-12-14T11:17:41-05:00 |
| verse_12_v3 (refs: sheet_claude_hero, sheet_copilot_hero, sheet_chatgpt_hero, sheet_gemini_hero, sheet_oss_hero, prop_lantern, prop_bells) | 1228 | 1280×720 | `assets/gen/stills/verse_12/verse_12_v3_s1228.png` | 334.7 | 2026-12-14T11:23:16-05:00 |
