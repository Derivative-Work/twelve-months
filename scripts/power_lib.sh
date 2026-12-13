# GPU and UPS power logging for heavy runs, as Ration Your RAM logs every generation run (same author, MIT): the GPU
# through nvidia-smi (utilization, memory, power) and the UPS through scripts/ups_log.py (apcupsd on the VM host,
# 192.168.122.1: the whole machine's draw), both every 1 s, from a few seconds before the work to a few after, into
# log/render_logs/<name>_gpu.csv and <name>_ups.csv; stage times into <name>_stages.tsv; the energy and peaks into
# <name>_power.json (scripts/power_summary.py). Sourced by scripts/comfy_batch.sh and scripts/power_run.sh.
# Usage: power_start <name>; power_stage_begin; ...; power_stage_end '<stage>'; power_stop <name>

POWER_LEAD_S=3

power_start() {
  local L=log/render_logs
  mkdir -p "$L"
  printf 'start\tend\tstage\n' > "$L/$1_stages.tsv"
  nvidia-smi --query-gpu=timestamp,utilization.gpu,memory.used,power.draw --format=csv -l 1 \
    >> "$L/$1_gpu.csv" 2>/dev/null &
  POWER_GPU_PID=$!
  python3 -I scripts/ups_log.py -o "$L/$1_ups.csv" 2>/dev/null &
  POWER_UPS_PID=$!
  sleep "$POWER_LEAD_S"
}

power_stage_begin() { POWER_STAGE_T0=$(date --iso-8601=seconds); }

power_stage_end() {
  printf '%s\t%s\t%s\n' "$POWER_STAGE_T0" "$(date --iso-8601=seconds)" "$1" >> "log/render_logs/${POWER_NAME}_stages.tsv"
}

power_stop() {
  sleep "$POWER_LEAD_S"
  kill "${POWER_GPU_PID:-}" "${POWER_UPS_PID:-}" 2>/dev/null
  wait "${POWER_GPU_PID:-}" "${POWER_UPS_PID:-}" 2>/dev/null
  python3 -I scripts/power_summary.py "$1"
}
