#!/usr/bin/env bash
# A heavy run outside ComfyUI (WhisperX, a Remotion render, a post-filter pass) with the same GPU and UPS power logging
# as scripts/comfy_batch.sh (scripts/power_lib.sh), and RAM, swap and VRAM every 2 s into <name>_mem.log.
# Usage: scripts/power_run.sh <name> '<command>' ['<command>' ...]
set -uo pipefail
cd "$(git rev-parse --show-toplevel)"
name=$1; shift
POWER_NAME=$name
. scripts/power_lib.sh
MEM="log/render_logs/${name}_mem.log"; DONE="log/render_logs/.${name}.done"; rm -f "$DONE"
power_start "$name"
(
  echo "time avail_mb swap_used_mb vram_mb" > "$MEM"
  while [ ! -e "$DONE" ]; do
    echo "$(date +%T) $(awk '/MemAvailable/ {a=int($2/1024)} /SwapTotal/ {t=$2} /SwapFree/ {f=$2} END {print a, int((t-f)/1024)}' /proc/meminfo) $(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits)" >> "$MEM"
    sleep 2
  done
) &
SAMPLER=$!
status=0
for stage in "$@"; do
  echo "=== $(date +%T) $stage"
  power_stage_begin
  bash -c "$stage"; status=$?
  power_stage_end "$stage"
  [ "$status" -ne 0 ] && { echo "Stopped at this stage (exit $status)"; break; }
done
touch "$DONE"; wait "$SAMPLER" 2>/dev/null; rm -f "$DONE"
awk 'NR>1 { if (min=="" || $2<min) min=$2; if ($3>swap) swap=$3; if ($4>vram) vram=$4 }
     END { printf "Memory: lowest available %.1f GB, peak swap %.1f GB, peak VRAM %.1f GB\n", min/1024, swap/1024, vram/1024 }' "$MEM"
power_stop "$name"
exit "$status"
