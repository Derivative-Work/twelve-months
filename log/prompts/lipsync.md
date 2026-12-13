# Lip-sync test: prompts and takes

Append-only: every take, kept or rejected. LongCat-Video-Avatar 1.6 through the ComfyUI node pack ComfyUI-LongCat-Avatar (decisions 3): transformer `longcat-video-avatar/longcat_video_avatar_1.6_int8_convrot.safetensors`, LoRAs `longcat-video-avatar/longcat_video_avatar_1.6_dmd_lora_bf16.safetensors` and `longcat-video-avatar/longcat_video_avatar_1.6_opsd_lora_bf16.safetensors`, text encoder `umt5_xxl_fp16.safetensors`, VAE `wan_2.1_vae.safetensors`, audio encoder `whisper_large_v3_encoder_fp16.safetensors`; the distilled node: 8 steps, euler, cfg 1, mix_steps 4, mix_alpha 1.0, ref_img_index 10; 25 fps, 93-frame segments continuing from 13. Prompts verbatim in `log/prompts/lipsync/<clip>.txt`; seeds from `config/seeds.json`.

| Take | Clip (song s) | Seed | Size | Still | Output | Seconds | When |
| --- | --- | --- | --- | --- | --- | --- | --- |
| v10_open_480p_s1225 | 182.50–188.20 | 1225 | 832×480 | `assets/gen/stills/c2_recast_v2/c2_recast_v2_s1227.png` | `assets/gen/lipsync/longcat/v10_open_480p_s1225.mp4` | 131.0 | 2026-12-13T09:56:56-05:00 |
| v10_open_480p_s1226 | 182.50–188.20 | 1226 | 832×480 | `assets/gen/stills/c2_recast_v2/c2_recast_v2_s1227.png` | `assets/gen/lipsync/longcat/v10_open_480p_s1226.mp4` | 127.3 | 2026-12-13T09:59:04-05:00 |
| v10_open_480p_s1227 | 182.50–188.20 | 1227 | 832×480 | `assets/gen/stills/c2_recast_v2/c2_recast_v2_s1227.png` | `assets/gen/lipsync/longcat/v10_open_480p_s1227.mp4` | 127.5 | 2026-12-13T10:01:11-05:00 |
| v10_open_720p_s1225 | 182.50–188.20 | 1225 | 1280×720 | `assets/gen/stills/c2_recast_v2/c2_recast_v2_s1227.png` | `assets/gen/lipsync/longcat/v10_open_720p_s1225.mp4` | 512.0 | 2026-12-13T10:09:46-05:00 |
| v10_open_480p_gated_s1225 | 182.50–188.20 (gated) | 1225 | 832×480 | `assets/gen/stills/c2_recast_v2/c2_recast_v2_s1227.png` | `assets/gen/lipsync/longcat/v10_open_480p_gated_s1225.mp4` | 130.6 | 2026-12-13T10:12:39-05:00 |
| v10_open_480p_gated_s1226 | 182.50–188.20 (gated) | 1226 | 832×480 | `assets/gen/stills/c2_recast_v2/c2_recast_v2_s1227.png` | `assets/gen/lipsync/longcat/v10_open_480p_gated_s1226.mp4` | 127.5 | 2026-12-13T10:14:46-05:00 |
| v10_open_480p_gated_s1227 | 182.50–188.20 (gated) | 1227 | 832×480 | `assets/gen/stills/c2_recast_v2/c2_recast_v2_s1227.png` | `assets/gen/lipsync/longcat/v10_open_480p_gated_s1227.mp4` | 127.4 | 2026-12-13T10:16:54-05:00 |
| v10_open_720p_gated_s1225 | 182.50–188.20 (gated) | 1225 | 1280×720 | `assets/gen/stills/c2_recast_v2/c2_recast_v2_s1227.png` | `assets/gen/lipsync/longcat/v10_open_720p_gated_s1225.mp4` | 511.6 | 2026-12-13T10:25:48-05:00 |
| front_apr_720p_s1225 | 206.30–211.50 | 1225 | 1280×720 | `assets/gen/stills/cast_front/cast_front_s1228.png` | `assets/gen/lipsync/longcat/front_apr_720p_s1225.mp4` | 520.1 | 2026-12-13T11:14:19-05:00 |
| faces_v11_base_s1225 (base) | 217.40–223.60 | 1225 | 1280×720 | `assets/gen/stills/cast_front_v2/cast_front_v2_s1228.png` | `assets/gen/lipsync/faces/faces_v11/base_s1225.mp4` | 514.6 | 2026-12-13T12:15:22-05:00 |
| faces_v11_claude_s1225 (claude) | 217.40–223.60 | 1225 | 640×704 | `assets/gen/lipsync/faces/faces_v11/claude_crop.png` | `assets/gen/lipsync/faces/faces_v11/claude_s1225.mp4` | 155.4 | 2026-12-13T12:17:58-05:00 |
| faces_v11b_base_s1225 (base) | 217.40–223.60 | 1225 | 1280×720 | `assets/gen/stills/cast_front_v3/cast_front_v3_s1226_fp.png` | `assets/gen/lipsync/faces/faces_v11b/base_s1225.mp4` | 518.4 | 2026-12-13T15:45:21-05:00 |
| faces_v11b_claude_s1225 (claude) | 217.40–223.60 | 1225 | 672×864 | `assets/gen/lipsync/faces/faces_v11b/claude_crop.png` | `assets/gen/lipsync/faces/faces_v11b/claude_s1225.mp4` | 232.4 | 2026-12-13T15:49:14-05:00 |
