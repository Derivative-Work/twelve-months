#!/usr/bin/env python3
"""Energy and peaks of a logged run, from its GPU and UPS logs (scripts/power_lib.sh writes them).

Reads log/render_logs/<name>_gpu.csv (nvidia-smi: timestamp, utilization, memory, power, every 1 s),
<name>_ups.csv (scripts/ups_log.py, every 1 s) and, if there, <name>_stages.tsv (start, end, stage: ISO times), and
writes <name>_power.json: for the whole run and for each stage, the GPU's energy (Wh), peak power, peak memory and
peak utilization, and the UPS's energy (Wh: the whole machine and whatever else is on the UPS), peak power, statuses
and failed samples. Prints one line for the run and one per stage.
From Ration Your RAM's gen.py (same author, MIT): the trapezoid energy and the log readers.
Usage: python3 -I scripts/power_summary.py <name>
"""
import csv
import datetime as dt
import json
import sys
from pathlib import Path

LOGS = Path(__file__).resolve().parents[1] / "log/render_logs"


def gpu_rows(path):
    rows = []
    try:
        with open(path, newline="") as f:
            for r in csv.reader(f):
                if len(r) < 4 or r[0].startswith("timestamp"):
                    continue
                try:
                    t = dt.datetime.strptime(r[0].strip(), "%Y/%m/%d %H:%M:%S.%f").astimezone()
                    rows.append((t, float(r[1].split()[0]), float(r[2].split()[0]), float(r[3].split()[0])))
                except (ValueError, IndexError):
                    continue
    except FileNotFoundError:
        pass
    return rows  # (time, util %, mem MiB, power W)


def ups_rows(path):
    rows, failed = [], []
    try:
        with open(path, newline="") as f:
            for r in csv.DictReader(f):
                t = dt.datetime.fromisoformat(r["timestamp"])
                if r.get("error") or not r.get("power_w"):
                    failed.append(t)
                    continue
                rows.append((t, float(r["power_w"]), r["status"]))
    except FileNotFoundError:
        pass
    return rows, failed  # (time, power W, status)


def wh(samples, t0, t1):
    """Trapezoid energy in Wh of (time, watts) samples within [t0, t1]."""
    pts = [(t, w) for t, w in samples if t0 <= t <= t1]
    e = sum((b[0] - a[0]).total_seconds() * (a[1] + b[1]) / 2 for a, b in zip(pts, pts[1:]))
    return round(e / 3600, 3), len(pts)


def window(gpu, ups, failed, t0, t1):
    g = [r for r in gpu if t0 <= r[0] <= t1]
    u = [r for r in ups if t0 <= r[0] <= t1]
    ge, gn = wh([(r[0], r[3]) for r in gpu], t0, t1)
    ue, un = wh([(r[0], r[1]) for r in ups], t0, t1)
    return {"window": [t0.isoformat(timespec="seconds"), t1.isoformat(timespec="seconds")],
            "seconds": round((t1 - t0).total_seconds(), 1),
            "gpu": {"energy_wh": ge, "samples": gn, "peak_power_w": max((r[3] for r in g), default=None),
                    "mean_power_w": round(sum(r[3] for r in g) / len(g), 1) if g else None,
                    "peak_mem_mib": max((r[2] for r in g), default=None),
                    "peak_util_pct": max((r[1] for r in g), default=None)},
            "ups": {"energy_wh": ue, "samples": un, "failed_samples": sum(t0 <= t <= t1 for t in failed),
                    "peak_power_w": max((r[1] for r in u), default=None),
                    "mean_power_w": round(sum(r[1] for r in u) / len(u), 1) if u else None,
                    "statuses": sorted({r[2] for r in u})}}


def line(label, w):
    g, u = w["gpu"], w["ups"]
    return (f"{label}: {w['seconds']:.0f} s; GPU {g['energy_wh']} Wh, mean {g['mean_power_w']} W, peak {g['peak_power_w']} W, "
            f"peak {g['peak_mem_mib']} MiB; UPS {u['energy_wh']} Wh, mean {u['mean_power_w']} W, peak {u['peak_power_w']} W, "
            f"{'/'.join(u['statuses']) or 'no readings'}" + (f", {u['failed_samples']} failed" if u["failed_samples"] else ""))


def main():
    name = sys.argv[1]
    gpu = gpu_rows(LOGS / f"{name}_gpu.csv")
    ups, failed = ups_rows(LOGS / f"{name}_ups.csv")
    times = [r[0] for r in gpu] + [r[0] for r in ups]
    if not times:
        print(f"{name}: no GPU or UPS readings")
        return
    out = {"name": name, "run": window(gpu, ups, failed, min(times), max(times)), "stages": []}
    print(line("Power, whole run", out["run"]))
    stages = LOGS / f"{name}_stages.tsv"
    if stages.exists():
        for row in csv.reader(open(stages), delimiter="\t"):
            if len(row) < 3 or row[0] == "start":
                continue
            w = window(gpu, ups, failed, dt.datetime.fromisoformat(row[0]), dt.datetime.fromisoformat(row[1]))
            w["stage"] = row[2]
            out["stages"].append(w)
            print(line(f"  stage {len(out['stages'])}", w))
    (LOGS / f"{name}_power.json").write_text(json.dumps(out, indent=2) + "\n")


if __name__ == "__main__":
    main()
