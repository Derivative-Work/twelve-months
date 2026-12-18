"""The human's audio cut against the Suno take: which stretch of the take each stretch of the cut plays (M1).

The cut's stems (audio/cut/stems, Logic's export of the edit) are matched to the take's Suno stems (audio/stems/suno),
the same eight stems summed to mono at 8 kHz, window by window (1 s windows every 0.25 s): each window's offset into the
take is the lag with the highest normalized correlation, tried first at the window before's offset and searched over
the whole take only when that fails. Runs of windows with one offset are the cut's segments; a window matching nothing
(a reverb throw, a held tail, silence) belongs to no segment, unless the vocal stems alone (lead and backing) match the
take at a neighbouring window's offset: the human muted the instruments there. Each boundary is then placed to 5 ms
where one segment's fit gives way to the next's, the fit taken on the whole mix or on the vocals, whichever is closer. Also measured: the master's lag behind its stems (audio/cut/twelve-months-cut.wav) and the
take's behind the Suno stems.

Usage: .venv/bin/python -I scripts/edit_map.py   -> timing/edit_map.json
"""
import json
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import resample_poly

ROOT = Path(__file__).resolve().parents[1]
SR, DS = 48000, 6          # 48 kHz to 8 kHz
FS = SR // DS
STEMS = ["0 Lead Vocals", "1 Backing Vocals", "2 Drums", "3 Bass", "4 Guitar", "5 Keyboard", "6 Percussion", "8 Synth"]
WIN, HOP = 1.0, 0.25
GOOD = 0.9                 # a window this well matched at the running offset is taken as is
MATCH = 0.6                # below this nowhere in the take, a window is new material


def mono(path):
    x, sr = sf.read(path, always_2d=True, dtype="float32")
    assert sr == SR, (path, sr)
    return x.mean(1)


def mix(paths):
    xs = [mono(p) for p in paths]
    n = max(len(x) for x in xs)
    out = np.zeros(n, np.float32)
    for x in xs:
        out[:len(x)] += x
    return out


def down(x):
    return resample_poly(x, 1, DS).astype(np.float32)


class Take:
    """The take (downsampled), with its FFT and running energy for a whole-take search."""

    def __init__(self, x):
        self.x = x
        self.c2 = np.concatenate([[0.0], np.cumsum(x.astype(np.float64) ** 2)])
        self.nfft = 1 << int(np.ceil(np.log2(len(x) + int(WIN * FS))))
        self.X = np.fft.rfft(x, self.nfft)

    def ncc_at(self, w, lag):
        if lag < 0 or lag + len(w) > len(self.x):
            return -1.0
        s = self.x[lag:lag + len(w)]
        d = np.sqrt(float(np.dot(w, w)) * float(np.dot(s, s)))
        return float(np.dot(w, s)) / d if d > 0 else -1.0

    def search(self, w):
        n = len(w)
        cc = np.fft.irfft(self.X * np.conj(np.fft.rfft(w, self.nfft)), self.nfft)[:len(self.x) - n + 1]
        e = self.c2[n:len(self.x) + 1] - self.c2[:len(self.x) - n + 1]
        ncc = cc / np.sqrt(np.maximum(e, 1e-12) * float(np.dot(w, w)))
        ncc[e < 1e-9 * n] = -1
        k = int(np.argmax(ncc))
        return k, float(ncc[k])


def lag_of(a, b, at, span, maxlag):
    """The lag (samples at 48 kHz) of b behind a, from span seconds starting at `at`."""
    i0, n = int(at * SR), int(span * SR)
    x, y = a[i0:i0 + n], b[i0:i0 + n + maxlag]
    best = max(range(-maxlag, maxlag + 1),
               key=lambda L: float(np.dot(x, b[i0 + L:i0 + L + n])) if i0 + L >= 0 else -1e9)
    del y
    return best


def main():
    new = mix([ROOT / f"audio/cut/stems/{s}.aif" for s in STEMS])
    old = mix([ROOT / f"audio/stems/suno/{s}.wav" for s in STEMS])
    master = mono(ROOT / "audio/cut/twelve-months-cut.wav")
    take = mono(ROOT / "audio/song/twelve-months-suno.wav")
    lag_master = lag_of(new, master, 30.0, 4.0, 400)
    lag_take = lag_of(old, take, 30.0, 4.0, 400)

    vnew = mix([ROOT / f"audio/cut/stems/{s}.aif" for s in STEMS[:2]])
    vold = mix([ROOT / f"audio/stems/suno/{s}.wav" for s in STEMS[:2]])
    nd, od = down(new), down(old)
    vnd, vod = down(vnew), down(vold)
    T = Take(od)
    wn, hn = int(WIN * FS), int(HOP * FS)
    rows, off = [], None
    for i0 in range(0, len(nd) - wn + 1, hn):
        w = nd[i0:i0 + wn]
        if float(np.sqrt(np.mean(w ** 2))) < 1e-4:
            rows.append((i0, None, 0.0))
            continue
        if off is not None:
            r = T.ncc_at(w, i0 + off)
            if r >= GOOD:
                rows.append((i0, off, r))
                continue
        k, r = T.search(w)
        if r >= MATCH:
            off = k - i0
            rows.append((i0, off, r))
        else:
            rows.append((i0, None, r))

    # a jump to another offset counts only if it holds for MIN_RUN windows: shorter runs (a quiet tail or a throw
    # matching some other place by chance) are unmatched
    MIN_RUN = 4
    k = 0
    while k < len(rows):
        o = rows[k][1]
        m = k
        while m < len(rows) and rows[m][1] is not None and o is not None and abs(rows[m][1] - o) <= 2:
            m += 1
        if o is not None and m - k < MIN_RUN:
            for q in range(k, m):
                rows[q] = (rows[q][0], None, rows[q][2])
        k = max(m, k + 1)

    # unmatched windows: the vocals alone, at the offset of the matched window before or after
    offs = [o for _, o, _ in rows]
    for n_, (i0, o, r) in enumerate(rows):
        if o is not None:
            continue
        w = vnd[i0:i0 + wn]
        if float(np.sqrt(np.mean(w ** 2))) < 1e-3:
            continue
        cands = [next((x for x in reversed(offs[:n_]) if x is not None), None),
                 next((x for x in offs[n_ + 1:] if x is not None), None)]
        best = None
        for c in cands:
            if c is None or i0 + c < 0 or i0 + c + wn > len(vod):
                continue
            s_ = vod[i0 + c:i0 + c + wn]
            d = np.sqrt(float(np.dot(w, w)) * float(np.dot(s_, s_)))
            rr = float(np.dot(w, s_)) / d if d > 0 else -1
            if rr >= 0.8 and (best is None or rr > best[1]):
                best = (c, rr)
        if best:
            rows[n_] = (i0, best[0], best[1])
            offs[n_] = best[0]

    # runs of one offset (within 2 samples at 8 kHz)
    segs = []
    for i0, o, r in rows:
        if o is not None and segs and segs[-1]["off"] is not None and abs(segs[-1]["off"] - o) <= 2 \
                and segs[-1]["end"] >= i0:
            segs[-1]["end"] = i0 + wn
            segs[-1]["r"].append(r)
        else:
            segs.append({"off": o, "start": i0, "end": i0 + wn, "r": [r]})
    # merge the unmatched runs
    clean = []
    for s in segs:
        if clean and clean[-1]["off"] == s["off"] is None:
            clean[-1]["end"] = s["end"]
            continue
        clean.append(s)

    # refine each boundary between matched segments to 5 ms on the 48 kHz signals
    blk = int(0.005 * SR)

    def fit_err(t0, t1, off48):
        out = []
        for a in range(t0, t1, blk):
            j = a + off48
            if j < 0 or j + blk > len(old):
                out.append(1e9)
                continue
            e = []
            for nn, oo in ((new, old), (vnew, vold)):
                x, y = nn[a:a + blk], oo[j:j + blk]
                if float(np.sum(x ** 2)) > 1e-7:
                    e.append(float(np.sum((x - y) ** 2)) / float(np.sum(x ** 2)))
            out.append(min(e) if e else 1e9)
        return np.array(out)

    matched = [s for s in clean if s["off"] is not None]
    for s in matched:
        s["off48"] = s["off"] * DS
        # sample-exact offset from a cross-correlation around the segment's middle
        mid = (s["start"] + s["end"]) // 2 * DS
        n = min(int(0.5 * SR), (s["end"] - s["start"]) * DS // 2)
        x = new[mid - n // 2:mid + n // 2]
        best, bv = s["off48"], -1e18
        for L in range(s["off48"] - 8, s["off48"] + 9):
            j = mid - n // 2 + L
            if j < 0 or j + len(x) > len(old):
                continue
            v = float(np.dot(x, old[j:j + len(x)]))
            if v > bv:
                best, bv = L, v
        s["off48"] = best
        s["a"], s["b"] = s["start"] * DS, s["end"] * DS
    for p, q in zip(matched, matched[1:]):
        lo = max(p["a"], q["a"] - int(WIN * SR))
        hi = min(q["b"], p["b"] + int(WIN * SR))
        if hi <= lo:
            continue
        ep, eq = fit_err(lo, hi, p["off48"]), fit_err(lo, hi, q["off48"])
        # the split that keeps the most error-free blocks on each side
        cost = [np.sum(np.minimum(ep[:k], 4)) + np.sum(np.minimum(eq[k:], 4)) for k in range(len(ep) + 1)]
        k = int(np.argmin(cost))
        cut = lo + k * blk
        p["b"], q["a"] = min(p["b"], cut), max(q["a"], cut)
    # each matched segment's own ends: trim to where it still fits (a tail into a throw, a head out of one)
    for s in matched:
        e = fit_err(s["a"], s["b"], s["off48"])
        ok = np.nonzero(e < 0.25)[0]
        if len(ok):
            s["a"], s["b"] = s["a"] + ok[0] * blk, s["a"] + (ok[-1] + 1) * blk

    env = np.sqrt(np.convolve(new.astype(np.float64) ** 2, np.ones(blk) / blk, "same"))

    def gap(a, b):
        """An unmatched span, with the stretch inside it where the stems are silent (below -80 dBFS)."""
        q = np.nonzero(env[a:b] < 1e-4)[0]
        g = {"cut": [round(a / SR, 3), round(b / SR, 3)], "take": None}
        if len(q):
            g["stems_silent"] = [round((a + q[0]) / SR, 3), round((a + q[-1]) / SR, 3)]
        return g

    out, prev_end = [], 0
    for s in matched:
        if s["a"] > prev_end + blk:
            out.append(gap(prev_end, s["a"]))
        out.append({"cut": [round(s["a"] / SR, 3), round(s["b"] / SR, 3)],
                    "take": [round((s["a"] + s["off48"]) / SR, 3), round((s["b"] + s["off48"]) / SR, 3)],
                    "shift": round(-s["off48"] / SR, 4), "ncc_min": round(min(s["r"]), 3)})
        prev_end = s["b"]
    if prev_end < len(new) - blk:
        out.append(gap(prev_end, len(new)))

    res = {
        "_doc": "The human's cut (audio/cut, human interventions 39) against the Suno take, by scripts/edit_map.py. "
                "Each segment plays the take's [take] span at the cut's [cut] span (seconds; the stems' clock); "
                "shift = cut time minus take time. take null: no part of the take (a reverb throw, a tail, silence), stems_silent where its stems are silent. "
                "The cut's master plays lag_master_s behind its stems; the take lag_take_s behind the Suno stems.",
        "lag_master_s": round(lag_master / SR, 5), "lag_take_s": round(lag_take / SR, 5),
        "cut_stems_s": round(len(new) / SR, 3), "take_stems_s": round(len(old) / SR, 3),
        "master_s": round(len(master) / SR, 3), "take_s": round(len(take) / SR, 3),
        "segments": out}
    p = ROOT / "timing/edit_map.json"
    p.write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps({k: v for k, v in res.items() if k != "segments"}))
    for s in out:
        print(s)
    return 0


if __name__ == "__main__":
    sys.exit(main())
