"""The power card's numbers (TM84a; production log 67; human interventions 54), after Ration Your RAM's power card
(its scripts/build_facts.py and config/credits.json, same author, MIT): every logged run, grouped by what it was for,
with its count, its wall-clock time and its energy at the wall, and the total as kWh and as cubic feet of natural gas.

A batch is one log/render_logs/<name>_power.json (or its archived copy): a ComfyUI batch (scripts/comfy_batch.sh) or a
render (scripts/power_run.sh). Its energy is the UPS's (the machine at the wall), its time its window. A run, as on
Ration's card, is one generation or render command: a stage of a batch. Each stage's time and energy go to the row of
the scripts its command ran (the batch's <name>.out names them); what a batch spent outside its stages (the server's
start, between stages) goes to its largest row. By name instead: M6's tests, and the measurements and diagnostics; and
the first day's batches, whose logs don't name their scripts.

Usage: .venv/bin/python -I scripts/power_card.py   (from the repo root: prints the card's rows)
"""
import glob
import json
import os
import re
from pathlib import Path

SCRIPTS = [  # (script, row): the first one a stage's command names decides its row
    ("upscale_test.py", "upscale"), ("upscale_sources.py", "upscale"), ("face_detail.py", "upscale"),
    ("upscale_compare.py", "upscale"),
    ("rough_cut.py", "renders"), ("shorts.py", "renders"),
    ("shot_clips.py", "shots"), ("lipsync_faces.py", "verses"), ("ltx_take.py", "verses"),
    ("steady_take.py", "verses"), ("snap_guide.py", "verses"), ("breath_puffs.py", "verses"),
    ("verse_clips.py", "verses"), ("stills.py", "stills"), ("face_pass.py", "stills"), ("set_fix.py", "stills"),
]
FIRST = [(r"^m6_upscale", "upscale"), (r"^m6_", "tests"), (r"diag|measure", "checks")]  # (name pattern, row): before
# the scripts: the upscale's test, probes and batch (production log 68), M6's other tests, the checks
NAMES = [  # (name pattern, row): runs whose .out doesn't name the scripts (Dec 13)
    (r"^m1_postfilter", "audio"), (r"^m2_longcat|^m3_front_lipsync|^m4_snap_r_comp", "verses"),
    (r"^m3_", "stills"),
]


def stage_row(cmd):
    hits = [(cmd.find(s), row) for s, row in SCRIPTS if s in cmd]
    return min(hits)[1] if hits else None


def runs():
    """One dict per stage (a run), and one per batch for what it spent outside its stages (runs 0)."""
    files = sorted(glob.glob("log/render_logs/*_power.json")) + sorted(glob.glob("archive/**/*_power.json",
                                                                                 recursive=True))
    for f in files:
        d = json.loads(Path(f).read_text())
        out = f.replace("_power.json", ".out")
        cmds = re.findall(r"^=== \S+ (.*)$", Path(out).read_text(errors="replace"), re.M) if os.path.exists(out) else []
        whole = next((r for pat, r in FIRST if re.search(pat, d["name"])), None) or \
            next((r for pat, r in NAMES if re.search(pat, d["name"])), None)
        stages = d["stages"] or [d["run"]]
        if not (cmds and len(cmds) == len(stages)):
            cmds = [""] * len(stages)
        parts = []
        for st, cmd in zip(stages, cmds):
            row = next((r for pat, r in FIRST if re.search(pat, d["name"])), None) or stage_row(cmd) or whole
            if row is None:
                raise SystemExit(f"{f}: no row for run {d['name']} ({cmd})")
            parts.append({"row": row, "runs": 1, "wall_s": st["seconds"],
                          "wh": (st.get("ups") or {}).get("energy_wh") or 0.0})
        r = d["run"]
        big = max(parts, key=lambda x: x["wh"])["row"]
        rest = {"row": big, "runs": 0, "wall_s": max(0.0, r["seconds"] - sum(x["wall_s"] for x in parts)),
                "wh": max(0.0, ((r.get("ups") or {}).get("energy_wh") or 0.0) - sum(x["wh"] for x in parts))}
        for x in parts + [rest]:
            yield dict(x, name=d["name"], file=f, ups_failed=(r.get("ups") or {}).get("failed_samples") or 0
                       if x is rest else 0)


def hm(s):
    h, m = divmod(round(s / 60), 60)
    return f"{h}:{m:02d}"


def card(cfg):
    """cfg: config/closing_cards.json's "power". -> the card's text, rows and totals."""
    rows = {r["key"]: {"runs": 0, "wall_s": 0.0, "wh": 0.0, "ups_failed": 0} for r in cfg["rows"]}
    names = []
    for run in runs():
        v = rows[run["row"]]
        for k in ("runs", "wall_s", "wh", "ups_failed"):
            v[k] += run[k]
        if run["runs"] == 0:
            names.append(run["name"])
    total = {k: sum(v[k] for v in rows.values()) for k in ("runs", "wall_s", "wh", "ups_failed")}
    kwh = total["wh"] / 1000
    ft3 = kwh * cfg["btu_per_kwh"] / cfg["btu_per_ft3"]
    table = [[r["what"], str(rows[r["key"]]["runs"]), hm(rows[r["key"]]["wall_s"]),
              f"{rows[r['key']]['wh'] / 1000:.2f} kWh"] for r in cfg["rows"]]
    table.append([cfg["total_label"], str(total["runs"]), hm(total["wall_s"]), f"{kwh:.2f} kWh"])
    return {"head": cfg["head"], "columns": cfg["columns"], "table": table,
            "headline": cfg["headline"].format(kwh=f"{kwh:.1f}", ft3=f"{round(ft3):,}"), "note": cfg["note"],
            "numbers": {"rows": rows, "total": total, "kwh": round(kwh, 2), "ft3": round(ft3, 1), "runs": names}}


if __name__ == "__main__":
    c = card(json.loads(Path("config/closing_cards.json").read_text())["power"])
    for r in [c["columns"]] + c["table"]:
        print(f"{r[0][:78]:80s} {r[1]:>5s} {r[2]:>7s} {r[3]:>11s}")
    print(c["headline"])
    print(c["note"])
