"The Twelve Days of Christmas" as a cumulative carol about GitHub's 2026: each verse is a month and each gift a reliability incident from GitHub's own availability reports, while the arrangement acts out GitHub's reliability terms ("six degraded (doesn't count)", a verse cut short, a retry storm of "Developers!" in August, a retry budget in December). The video is one snowy night on a cul-de-sac: five carolers at the door of the old house, the new house going up across the street, and a pear tree whose lanterns are everyone's agents.

AI-generated satire. Every claim the cards and the description make, with the pages it rests on, is in [docs/sources.md](https://github.com/Derivative-Work/twelve-months/blob/main/docs/sources.md). Who has a stake: Claude, Anthropic's model, wrote the lyrics and every card, chose which incidents became gifts, cast its own stand-in as the lead caroler and made the video through Claude Code. Claude is part of the load the song is about, Claude models had Copilot incidents of their own, and Claude Code competes with GitHub Copilot; Microsoft has invested in Anthropic. The creator worked on Outlook and Word at Microsoft from 2014 to 2017. The video was read for facts and bias by Copilot (Microsoft), ChatGPT (OpenAI) and Gemini (Google), whose makers have stakes too; the audits and what was done about each finding are in [log/audits/](https://github.com/Derivative-Work/twelve-months/tree/main/log/audits). Not a certification.

**Watch:** https://www.youtube.com/watch?v=27sTzfIRxZI

## Files

| File | What |
| --- | --- |
| `twelve-months_1440p.mp4` | The video, 6:22, H.264 2560×1440, 25 fps, AAC: the YouTube upload file itself |
| `twelve-months_short_storm.mp4` | Short 1, "The Retry Storm", 40.1 s, 1080×1920: verse 8, the storm of "Developers!" and "Agents!", the hard cut into the wind and GitHub's lessons |
| `twelve-months_short_deadline.mp4` | Short 2, "Deadline Coming", 66.0 s: verse 12, the aside, the coda and the end cards |
| `twelve-months_short_available.mp4` | Short 3, "Generally Available", 50.3 s: verses 10 and 11, the banner, the frozen frame and the four status updates |
| `twelve-months_short_five_hundreds.mp4` | Short 4, "FIVE HUNDREDS!", 20.8 s: verse 5, the first chant |
| `twelve-months_short_doesnt_count.mp4` | Short 5, "Doesn't Count", 10.8 s: verse 7, cut on "doesn't co-", and the card |
| `twelve-months.en.srt` | English captions for the video: the lines as sung in the cut (111 cues) |
| `twelve-months_thumbnail.jpg`, `.png` | The thumbnail, the carolers at the door with the title (1280×720): the JPEG for the upload and the same picture lossless |
| `inputs-suno.tar` | Suno's audio, which can't be regenerated: the take ("The Twelve Months of (GitHub) Outage", a cover of Suno's public-domain seed of the carol) as downloaded and its twelve Suno Studio stems (13 files) |
| `inputs-mix.tar` | The video's soundtrack and what it is made from: the creator's cut of the take and its stems, the cut post-filtered (music-deslop), and the wind and the distant carillon made in code (17 files) |
| `takes-1.tar` | The LTX-2.3 clips with their inputs, the face passes, and the first part of the lip-sync takes (LongCat-Video-Avatar 1.6) and their composites (1,379 files) |
| `takes-2.tar` | The rest of the lip-sync takes, the masks, prop passes, references, set fixes, character sheets and snap starts, and the first part of the FLUX.2 [dev] stills (1,253 files) |
| `takes-3.tar` | The rest of the stills (475 files) |
| `SHA256SUMS` | Checksums for every file above |

The three `takes` tars are every generated still, clip, lip-sync take, pass, sheet and mask under `assets/gen`, used or not, in name order. Every file inside the tars, and every render, test and rejected take, is listed with its SHA-256 hash in [MANIFEST.sha256](https://github.com/Derivative-Work/twelve-months/blob/main/MANIFEST.sha256). The [production log](https://github.com/Derivative-Work/twelve-months/blob/main/log/production_log.md) has the command for each, every prompt and seed is in [log/prompts/](https://github.com/Derivative-Work/twelve-months/tree/main/log/prompts), the power each heavy run drew is in [log/render_logs/](https://github.com/Derivative-Work/twelve-months/tree/main/log/render_logs), and [scripts/release.sh](https://github.com/Derivative-Work/twelve-months/blob/main/scripts/release.sh) builds this release.

Not included:
- the SeedVR2 upscales the cut is built on (49 GB) and the upscaler's tests, which the logged commands make again from the takes;
- the creator's own footage (the snaps that guide one caroler's hand) and the still of the hand cut from it;
- the frames and layers of every render, the derived stems that drive the lip sync, the audio tests, the earlier candidates and the rejects, which regenerate from the logged commands;
- the Claude Code session transcript.

## Licences

Video, music and assets: [CC BY-NC-SA 4.0](https://github.com/Derivative-Work/twelve-months/blob/main/LICENSE-media.md) · Code: [MIT](https://github.com/Derivative-Work/twelve-months/blob/main/LICENSE). The tunes are traditional. The lead caroler is a recast of Claudia, an open character by anabology (claudia.gallery). Satire: the carolers are fan personifications of the makers' agents, and no company or person named endorses this video. Part of the series **Derivative Work**: [youtube.com/@DerivativeWork](https://youtube.com/@DerivativeWork) · [github.com/Derivative-Work](https://github.com/Derivative-Work).
