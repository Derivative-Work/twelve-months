"""Wind, made in code, for the cut's largest inserted gaps and under the end cards (production log 58; human
interventions 45; decisions 28; config/wind.json). From production log 77 (human interventions 56) it reads the
release's cut and runs on under every closing card to the end; a gust can follow any card that blows away, and a
passage's breeze can rise and fall ("breeze_at").

Each passage is noise shaped frame by frame in the frequency domain (STFT 4096, hop 512, 48 kHz), from a gust envelope:
- the rush: pinkish noise under a low-pass that opens with the gusts (250 Hz in a lull, near 3 kHz at a gust's peak);
- the howl: three wandering resonances (about 420, 700 and 1200 Hz, Q 9 to 14) that rise in pitch and swell with
  the gusts;
- a faint whistle (a narrow band near 1650 Hz) above about half strength, and a little air above 4 kHz.
Left and right are partly decorrelated noise (a wide image), and each gust pans from left to right, downwind, as the
snow drifts and the cards blow away. The envelope: a breeze that wanders (smoothed noise), the gusts of the config
(a raised-cosine rise, an exponential fall) with a quicker flutter on top, and raised-cosine fades to exact zero.
Each passage starts under the outgoing music and runs on under the returning song (human interventions 46), and it
ducks under the post-filtered master throughout (config "duck"): it backs off under the singing and the spoken lines
and opens in their pauses and in the silences, so it is revealed at a hard cut and recedes as the song comes back.
The wind is not post-filtered: it is mixed after the filter (human interventions 46; decisions 28).

Outputs (48 kHz, 24-bit WAV): audio/fx/wind/wind_<name>.wav, each passage from its start; and
audio/fx/wind/wind_bed.wav, all of them on the cut's clock from 0:00 (silent elsewhere), to drop into the edit at
its start or for scripts/rough_cut.py (the cut's "wind") to mix under the master.
Usage: .venv/bin/python -I scripts/wind.py
"""
import json
import math
import zlib
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.ndimage import gaussian_filter1d
from scipy.signal import istft

ROOT = Path(__file__).resolve().parents[1]
CFG = json.load(open(ROOT / "config/wind.json"))
SEED = json.load(open(ROOT / "config/seeds.json"))["main"]
CARDS = json.load(open(ROOT / "config/cards.json"))
SR = CFG["sr"]
NFFT, HOP = 4096, 512
FPS = 25


def card_exit(cut, tm, n):
    """When the n-th card slate of shot tm starts to blow away (scripts/rough_cut.py carol_cards: a slate of 2 s or
    more keeps its card to exit_s before its end; a shorter one to the cut)."""
    evs = cut["events"]
    idx = [i for i, e in enumerate(evs) if e["tm"] == tm and e["src"] == "slate"
           and e["slate"].get("style") in ("card", "closing", "power", "series")]  # the closing cards too (log 77)
    i = idx[n]
    a, b = round(evs[i]["t"] * FPS), round(evs[i + 1]["t"] * FPS)
    ex = round(CARDS["exit_s"] * FPS)
    return (b - ex if b - a >= 2 * FPS else b) / FPS


def smooth_noise(rng, n, dt, sigma_s):
    """Unit-variance noise smoothed over sigma_s seconds, sampled every dt."""
    x = gaussian_filter1d(rng.standard_normal(n + 400), sigma_s / dt, mode="reflect")[200:200 + n]
    return x / (x.std() + 1e-9)


def passage(p, cut):
    rng = np.random.default_rng(SEED + zlib.crc32(p["name"].encode()) % 100000)
    dur = p["end"] - p["start"]
    pad = NFFT / SR * 2
    n_out = int(round(dur * SR))
    n_frames = int(math.ceil((dur + 2 * pad) * SR / HOP)) + 1
    dt = HOP / SR
    t = np.arange(n_frames) * dt - pad  # frame times from the passage's start
    # the gusts
    gusts = []
    for g in p["gusts"]:
        tk = (card_exit(cut, g["card"], g["n"]) + g["lead"] if "card" in g else g["t"]) - p["start"]
        gusts.append((tk, g["strength"], g["rise"], g["fall"]))
    def bump(tt, tk, rise, fall):
        u = np.clip((tt - (tk - rise)) / rise, 0, 1)
        up = 0.5 - 0.5 * np.cos(np.pi * u)
        return np.where(tt < tk, up, np.exp(-2.3 * (tt - tk) / fall))
    def breeze(tt):  # the breeze, steady or (production log 77) rising and falling between the cut's times given
        if "breeze_at" not in p:
            return np.full(np.shape(tt), p["breeze"])
        k, v = zip(*p["breeze_at"])
        return np.interp(np.asarray(tt) + p["start"], k, v)
    base = breeze(t) * (1 + 0.3 * smooth_noise(rng, n_frames, dt, 0.4))
    gs = sum(s * bump(t, tk, r, f) for tk, s, r, f in gusts)
    g = np.clip(base + gs, 0, 1.25)
    g = g * (1 + 0.12 * smooth_noise(rng, n_frames, dt, 0.06))  # flutter
    g = np.clip(g, 0, 1.3)  # the fades are the sound's alone (below): applied here too, they compounded (production log 59)
    # the spectrum, frame by frame
    f = np.fft.rfftfreq(NFFT, 1 / SR)[:, None]
    G = g[None, :]
    hp = 1 / np.sqrt(1 + (60 / np.maximum(f, 1)) ** 4)
    fc = 250 + 2600 * G ** 1.4
    rush = G ** 1.3 * hp * np.minimum(1, (np.maximum(f, 1) / 200) ** -0.6) / np.sqrt(1 + (f / fc) ** 4)
    howl = 0
    for base_f, q, c, k in ((420, 9, 1.3, 0), (700, 11, 0.8, 1), (1200, 14, 0.45, 2)):
        fk = base_f * (1 + 0.45 * (G - 0.3)) * (1 + 0.04 * smooth_noise(rng, n_frames, dt, 0.5)[None, :])
        howl = howl + c * G ** 2.2 * np.exp(-0.5 * ((f - fk) / (fk / q)) ** 2)
    fw = 1650 * (1 + 0.2 * (G - 0.5)) * (1 + 0.02 * smooth_noise(rng, n_frames, dt, 0.3)[None, :])
    whistle = 1.5 * np.clip(G - 0.55, 0, None) ** 1.5 * np.exp(-0.5 * ((f - fw) / 10) ** 2)
    air = 0.05 * G * np.minimum(1, (np.maximum(f, 1) / 4000) ** 4) * (np.maximum(f, 4000) / 4000) ** -0.3
    H = rush + howl + whistle + air
    # left and right: partly shared noise; each gust pans from left to right
    def cnoise():
        return (rng.standard_normal(H.shape) + 1j * rng.standard_normal(H.shape)) / np.sqrt(2)
    common, rho = cnoise(), 0.35
    chans = []
    for _ in range(2):
        Z = np.sqrt(rho) * common + np.sqrt(1 - rho) * cnoise()
        _, x = istft(Z * H, fs=SR, window="hann", nperseg=NFFT, noverlap=NFFT - HOP, input_onesided=True)
        chans.append(x)
    n0 = int(round(pad * SR))
    x = np.stack([c[n0:n0 + n_out] for c in chans], 1)
    ts = np.arange(n_out) / SR
    w = breeze(ts) * 0.5
    pan = w * -0.15
    for tk, s, r, fl in gusts:
        b = s * bump(ts, tk, r, fl)
        sweep = np.interp(ts, [tk - r, tk + fl], [-0.6, 0.65])
        pan, w = pan + b * sweep, w + b
    pan = pan / w
    th = (pan + 1) * np.pi / 4
    x *= np.stack([np.cos(th), np.sin(th)], 1) * np.sqrt(2)
    edge = np.clip(np.minimum(ts / p["fade_in"], (dur - ts) / p["fade_out"]), 0, 1)
    x *= (0.5 - 0.5 * np.cos(np.pi * edge))[:, None]  # exact zero at both ends
    # the level: the loudest 100 ms at peak_dbfs
    win = int(0.1 * SR)
    ms = np.convolve((x ** 2).mean(1), np.ones(win) / win, "valid")
    x *= 10 ** (p["peak_dbfs"] / 20) / np.sqrt(ms.max())
    return x, [p["start"] + tk for tk, *_ in gusts]


def duck(master, start, n):
    """The wind's gain under the master from start for n samples, as a compressor's sidechain: the master's level over
    20 ms, read look-ahead early; above the threshold the wind gives way by (1 - 1/ratio) dB a dB, to at most max_db;
    the give smoothed in dB with the attack and release. (A follower on the power itself let go too slowly: from the
    storm's -14 dBFS its release took some 2.5 s to clear the threshold and held the first gust 8 dB down.)"""
    d = CFG["duck"]
    blk = SR // 1000
    i0 = int(round(start * SR))
    look = int(round(d["lookahead_s"] * 1000))
    nb = n // blk + 2 + look
    seg = np.zeros(nb * blk, np.float32)
    part = master[i0:i0 + nb * blk]
    seg[:len(part)] = part
    pw = (seg.reshape(nb, blk) ** 2).mean(1)
    lev = 10 * np.log10(np.convolve(pw, np.ones(20) / 20, "same") + 1e-12)
    want = np.clip((lev - d["threshold_dbfs"]) * (1 - 1 / d["ratio"]), 0, d["max_db"])[look:]
    aa, ar = 1 - math.exp(-1e-3 / d["attack_s"]), 1 - math.exp(-1e-3 / d["release_s"])
    gr = np.empty(len(want))
    e = want[0]
    for i, v in enumerate(want):
        e += (v - e) * (aa if v > e else ar)
        gr[i] = e
    gain = 10 ** (-gr / 20)
    return np.interp(np.arange(n), np.arange(len(gain)) * blk + blk / 2, gain), gr


def main():
    cut = json.load(open(ROOT / CFG["cut"]))
    master, msr = sf.read(ROOT / cut["song"], dtype="float32")
    assert msr == SR and cut.get("song_at", 0) == 0
    master = master.mean(1)
    out = ROOT / CFG["out"]
    out.mkdir(parents=True, exist_ok=True)
    end = max(p["end"] for p in CFG["passages"])
    bed = np.zeros((int(math.ceil(end * SR)) + SR, 2), np.float32)
    for p in CFG["passages"]:
        x, peaks = passage(p, cut)
        g, gr = duck(master, p["start"], len(x))
        x = x * g[:, None]
        k0 = int(round((min(p["end"], len(master) / SR) - p["start"]) * 1000))
        print(f"{'':10s} ducking: {gr.max():.1f} dB at most, a mean of {gr.mean():.1f} dB; under the music before the "
              f"gap {gr[:int(p['fade_in'] * 1000)].mean():.1f} dB, after the song returns "
              + (f"{gr[int((p['end'] - p['fade_out'] - p['start']) * 1000):k0].mean():.1f} dB"
                 if k0 > int((p['end'] - p['fade_out'] - p['start']) * 1000) else "(the master has ended)"))
        sf.write(out / f"wind_{p['name']}.wav", x.astype(np.float32), SR, subtype="PCM_24")
        i0 = int(round(p["start"] * SR))
        bed[i0:i0 + len(x)] += x
        win = int(0.1 * SR)
        ms = np.convolve((x ** 2).mean(1), np.ones(win) / win, "valid")
        lull = 10 * np.log10(np.percentile(ms[ms > 0], 20))
        print(f"{p['name']:10s} {p['start']:7.2f}-{p['end']:7.2f} s: gusts at " +
              ", ".join(f"{t:.2f}" for t in peaks) + f"; loudest 100 ms {10 * np.log10(ms.max()):.1f} dBFS, "
              f"quietest fifth {lull:.1f} dBFS, sample peak {20 * np.log10(np.abs(x).max()):.1f} dBFS")
    sf.write(out / "wind_bed.wav", bed, SR, subtype="PCM_24")
    print(f"{out / 'wind_bed.wav'}: {len(bed) / SR:.2f} s, on the cut's clock from 0:00")


if __name__ == "__main__":
    main()
