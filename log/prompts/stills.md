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
