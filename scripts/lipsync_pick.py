"""Find the take's verse openings ("In the Nth month of outage, my true love gave to me") and measure each as a
lip-sync test line (CPU, light).

The brief's test line is verse 5's opening, for its three lip closures ("month", "my", "me"); every verse opening has
them. For each opening found in the lead stem's WhisperX words (timing/whisper_lead.json): its span, Whisper's word
scores, the onsets of the three m-words, and the levels of the lead and backing stems over the span (the lead should
carry the line alone: a C2 close-up is one singer), plus the lead stem's level in the 0.5 s before the line (a closed
mouth to start from). Writes timing/lipsync_candidates.json and prints a table.
Usage: OMP_NUM_THREADS=4 nice .venv/bin/python -I scripts/lipsync_pick.py
"""
import json
import re
from pathlib import Path

import numpy as np
import soundfile as sf

ROOT = Path(__file__).resolve().parents[1]
LEAD, BACK = ROOT / "audio/stems/suno/0 Lead Vocals.wav", ROOT / "audio/stems/suno/1 Backing Vocals.wav"
ORD = ["first", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth", "ninth", "tenth", "eleventh", "twelfth"]


def norm(w):
    return re.sub(r"[^a-z]", "", w.lower())


def level(x, sr, a, b):
    seg = x[max(0, int(a * sr)):int(b * sr)]
    return round(float(10 * np.log10((seg ** 2).mean() + 1e-12)), 1)


def main():
    words = [w for s in json.load(open(ROOT / "timing/whisper_lead.json"))["segments"] for w in s["words"]
             if w["start"] >= 0]
    lead, sr = sf.read(LEAD, dtype="float32")
    back, _ = sf.read(BACK, dtype="float32")
    lead, back = lead.mean(1), back.mean(1)
    out = []
    for i, w in enumerate(words):
        if norm(w["w"]) != "month":
            continue
        # back to "in"/"the" before the ordinal (at most 3 words), on to "me" (at most 9 words)
        j = i
        while j > 0 and i - j < 3 and norm(words[j - 1]["w"]) in ORD + ["the", "in", "a", "and"]:
            j -= 1
        k = next((k for k in range(i + 1, min(i + 10, len(words))) if norm(words[k]["w"]) == "me"), None)
        if k is None:
            continue
        span = words[j:k + 1]
        a, b = span[0]["start"], span[-1]["end"]
        ordinal = next((norm(x["w"]) for x in span if norm(x["w"]) in ORD), "?")
        mw = {norm(x["w"]): x["start"] for x in span if norm(x["w"]) in ("month", "my", "me")}
        out.append({"verse": ORD.index(ordinal) + 1 if ordinal in ORD else None, "text": " ".join(x["w"] for x in span),
                    "start": a, "end": b, "dur": round(b - a, 2),
                    "min_score": min(x["score"] for x in span), "mean_score": round(float(np.mean([x["score"] for x in span])), 3),
                    "m_onsets": mw, "lead_db": level(lead, sr, a, b), "backing_db": level(back, sr, a, b),
                    "lead_minus_backing_db": round(level(lead, sr, a, b) - level(back, sr, a, b), 1),
                    "lead_db_before": level(lead, sr, a - 0.5, a)})
    (ROOT / "timing/lipsync_candidates.json").write_text(json.dumps(out, indent=1))
    print(f"{'v':>2} {'start':>7} {'end':>7} {'dur':>5} {'minsc':>5} {'lead':>6} {'back':>6} {'L-B':>5} {'pre':>6}  text")
    for o in out:
        print(f"{o['verse'] or '?':>2} {o['start']:7.2f} {o['end']:7.2f} {o['dur']:5.2f} {o['min_score']:5.2f} {o['lead_db']:6.1f} "
              f"{o['backing_db']:6.1f} {o['lead_minus_backing_db']:5.1f} {o['lead_db_before']:6.1f}  {o['text']}")


if __name__ == "__main__":
    main()
