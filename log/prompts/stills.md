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
