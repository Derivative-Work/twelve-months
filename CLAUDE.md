# The Twelve Months of (GitHub) Outage

A cumulative carol, "The Twelve Days of Christmas," in which each verse is a month of 2026 and each gift a real GitHub
reliability event, while the arrangement acts out GitHub's own reliability terms (Degraded Performance doesn't count,
a Partial Outage counts 30%, the retry storm, the retry budget). The Ballmer chant replaces "five gold rings": the
choir belts "FIVE HUNDREDS!" and a shout answers "Developers!" like a client retrying. The video is one snowy night on
a cul-de-sac: four carolers at the door of the old house (GitHub's own datacenters), the new house going up across the
street, and a pear tree whose lanterns are everyone's agents. The agent does the production; the human approves at
each milestone gate (M1–M6), picks takes, and supplies what the agent can't reach (Suno, the overdubs, the real
footage, audits in other labs' apps).

**Start here:** the brief is the Claude Doc (private to the creator) https://claude.ai/artifact/GQB2eTzmScy9mzKQAoyemq
(doc `7cb55de7-c3d7-49d1-bda2-fb8d42e4125c`, one tab `cefd7c89-1e98`, body `9635cfd5-51d6`): concept, arrangement and
voices, lyrics, fact cards, video brief, shot and cut list TM01–TM85, video generation plan with the lip-sync test,
disclosure and fairness, open questions. Read it with the docs tools, not a web fetch; `docs/brief.md` is a plain-text
mirror (`scripts/mirror_brief.py`). The planning chat is captured in `docs/planning_chat/`, the Suno take in
`docs/suno/`, the milestone status and open questions in `docs/plan.md`. Then read the latest entries of
`log/production_log.md` and `log/human_interventions.md`.

- **Conflict of interest:** Claude wrote the lyrics and the brief and makes the video, and Claude is part of the load
  the song describes (Claude Code's share of public GitHub commits; Claude models' own Copilot incidents; Anthropic
  competes with Copilot: brief, Disclosure). The creator worked on Outlook and Word at Microsoft from 2014 to 2017. The
  cross-lab audit (M6) includes Microsoft Copilot; any audit finding Claude rejects goes to the human.
- **Guardrails (brief):** Ballmer never appears: no lookalike, no real footage of him, no recreation of the stage or the
  event. The sweat-darkened dress shirt hangs on its hook and is never worn (a take where anyone wears it is rejected,
  not fixed), and it is never cast as the buyer. No Microsoft, GitHub, npm, Linux Foundation, Azure, AWS, Anthropic,
  OpenAI or Google logos or marks, and none of their colours except the four carolers' accents (`docs/cast.md`;
  decisions 7); no Octocat, penguin, unicorn error page or copy of GitHub's interface. No "All Systems Operational" text
  anywhere. The four carolers are the makers' agents (`docs/cast.md`), visibly different people, never a studio a
  cappella group in a line on a plain backdrop, no beatboxer at a mic; style tags only, no group's name in any prompt.
  Secular imagery: no church interior. Reject any face that resembles a real person, Ballmer above all.
- **Words on screen come from code** (verse cards, captions, ghost text, the stacked status updates, the stopwatch,
  the banner, the calendar date, end cards, credits): prompt every sign, card and page blank.
- **Audio:** the take is `audio/song/twelve-months-suno.wav` (283.60 s; Suno v6, a cover of Suno's public-domain
  seed), with its 12 Suno Studio stems in `audio/stems/suno/`. It is a draft, straight from Suno: the human's edits
  (cuts, rests, holds, overdubs) are still to come, so the high-level timing isn't final, though individual verses
  should mostly stay as they are (human interventions 4).
- **Licence:** the series default, MIT code (`LICENSE`) and CC BY-NC-SA 4.0 video and assets (`LICENSE-media.md`),
  for the human to confirm (decisions 2).
- **Logs:** `log/production_log.md` gets one entry per generation, render or analysis step, with the command and output
  paths. Every human action goes in `log/human_interventions.md`. Anything the generator changed goes in
  `log/ai_changes.md`; deviations from the brief and open choices go in `log/decisions.md`. Every prompt and seed
  verbatim in `log/prompts/`; auditor outputs verbatim in `log/audits/`. Nothing is deleted: rejects go to `archive/`.
  One git commit per logged step. The brief asks for every take, kept or rejected, in `shots/prompts.md`; this project
  keeps them in `log/prompts/` like the rest of the series (decisions 1).
- **Seeds:** every random process reads its seed from `config/seeds.json`; main 1225.
- **Shot IDs** (TM01–TM85) never change: inserts take a letter suffix, removals retire their ID. Recurring shots keep
  the brief's IDs (C1, C2, G1a–G1f, G2–G12, D5–D12, S1, W, N, E, K).
- **Large files** (audio, generated assets, renders, the edit) stay out of git; run `scripts/manifest.sh` after adding
  any. Log the command that regenerates them. Check `df -h ~` before big renders.
- **Sibling projects** in `~/Projects` are reference only: read them for method, never modify them.
  `../chapter-one` has the latest setup, logging, ComfyUI batch and Remotion conventions.
- **Tools:** Python steps run on this repo's `.venv` (`uv sync`; torch 2.8 cu128, WhisperX 3.8.6; WhisperX needs
  `NLTK_DATA=$PWD/.venv/nltk_data`). Captures use Puppeteer (`npm ci`; Chrome from `~/.cache/puppeteer`). ComfyUI in
  `~/ComfyUI` (v0.42.1; FLUX.2 [dev], LTX-2.3, LongCat-Video-Avatar 1.6 through the community node pack
  `custom_nodes/ComfyUI-LongCat-Avatar` at `31fbd22`: decisions 3, and SAM 3.1 for mattes, Comfy-Org's repack at
  `7bb8374` in `models/checkpoints`: decisions 9) and WhisperX need the RTX 5090.

## Shared machine: memory plan

One RTX 5090 and 38 GB of RAM serve every project. Check the others are idle (`nvidia-smi`, `ps`, `uptime`;
`scripts/wait_idle.sh`) before anything heavy, and never run two heavy jobs at once. ComfyUI will fill RAM: earlier
projects saw 32–33 GB held at idle and batches stopped for low memory.

1. **Before a batch:** check `free -h`, `nvidia-smi` and `df -h ~`. Nothing else on the GPU, no training run.
2. **Start ComfyUI fresh** for the batch and record its PID (`scripts/comfy_batch.sh` does 2 to 7).
3. **One process, one job at a time.** Never point a second script at the same ComfyUI queue.
4. **One model at a time.** Free the models (`POST /free`) between stages.
5. **Sample RAM, swap and VRAM every 2 s** to `log/render_logs/`, and log the peak. **Log GPU and UPS power** every
   1 s on every heavy generation or render run (`scripts/power_lib.sh`, after Ration Your RAM: nvidia-smi, and the UPS
   through apcupsd on the VM host), with the energy and peaks per stage in `<name>_power.json`: `comfy_batch.sh` does
   it; other heavy runs go through `scripts/power_run.sh`.
6. **Make batches resumable** (skip existing takes), so a stopped batch restarts with the same command.
7. **Afterwards:** free the models and stop the server by its PID. Confirm RAM is back to its idle level.
