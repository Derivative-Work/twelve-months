#!/usr/bin/env bash
# Wait until the other projects are idle before heavy work (CLAUDE.md, memory plan): exits once no process has its cwd
# in another ~/Projects/<project> (other than shells, Claude sessions, pagers and archive copies such as tar and zstd)
# for 10 consecutive minutes and the GPU is free (< 1500 MiB used, < 10% util); Claude Code's own tool processes don't
# count. Prints what it waits on when that changes. Gives up after 12 hours.
# From Chapter One's (after Press Create's; same author, MIT). Usage: scripts/wait_idle.sh
P=/home/antiai-aiclub/Projects
SELF=$P/twelve-months
need=10; quiet=0; start=$(date +%s)
while true; do
  jobs=0; who=""
  for p in /proc/[0-9]*; do
    cwd=$(readlink "$p/cwd" 2>/dev/null) || continue
    case "$cwd" in "$SELF"|"$SELF"/*) continue ;; "$P"/*) ;; *) continue ;; esac
    comm=$(cat "$p/comm" 2>/dev/null)
    case "$comm" in claude|bash|sh|zsh|htop|less|tail|sleep|git|cat|tar|zstd|rsync) continue ;; esac
    # Claude Code's own tools (its bundled ugrep and the like) run as the claude binary under another name: a search
    # left sleeping by another session is not a job (one kept this wait from ever ending: production log 21)
    case "$(readlink "$p/exe" 2>/dev/null)" in "$HOME"/.local/share/claude/versions/*) continue ;; esac
    jobs=$((jobs + 1)); who="$who ${cwd#$P/}:$comm"
  done
  read -r mem util < <(nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader,nounits | tr -d ',')
  if [ "$jobs" -eq 0 ] && [ "${mem:-99999}" -lt 1500 ] && [ "${util:-100}" -lt 10 ]; then
    quiet=$((quiet + 1))
  else
    quiet=0
  fi
  # say what it is waiting on whenever that changes
  now="${who:- none}|$([ "${mem:-99999}" -lt 1500 ] && [ "${util:-100}" -lt 10 ] && echo free || echo busy)"
  if [ "$now" != "${last:-}" ]; then
    echo "$(date '+%F %T') waiting: jobs:${who:- none}; GPU ${mem} MiB, ${util}%"; last=$now
  fi
  if [ "$quiet" -ge "$need" ]; then
    echo "IDLE $(date '+%F %T'): no other project's jobs for ${need} min; GPU ${mem} MiB, ${util}%; $(uptime | sed 's/.*load/load/')"
    exit 0
  fi
  if [ $(( $(date +%s) - start )) -gt 43200 ]; then
    echo "GAVE UP $(date '+%F %T'): still busy after 12 h (jobs:${who:- none}; GPU ${mem} MiB, ${util}%)"
    exit 1
  fi
  sleep 60
done
