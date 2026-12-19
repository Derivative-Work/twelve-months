"""A 25-second test of a distant carillon under the end cards' wind (human interventions 57).

Placed on the release's clock under the credit (TM84, 295.777 s): one low bell, the tune's first line in the take's
rhythm (verse 1, F major: the take's own pitches an octave and a fifth up), then FIVE HUNDREDS and the storm on the
take's own word times (verse 8, the cut's clock, Suno's turn to F minor), cut dead as the credit starts to blow away
(319.76 s), with the wind going on alone. The bells are additive: a carillon bell's partials (hum, prime, minor-third
tierce, quint, nominal and up), each in a beating pair, each with its own decay; then the distance (air and snow
take the highs; a long echo off the street; mostly reverberant), riding the wind's gusts. Levels are set A-weighted: the loudest 100 ms of the bells at -38 dB(A), under the
loudest of the wind's gusts here (-26.6 dB(A), the one that takes the credit). Production log 78.

Writes audio/fx/bells/test/bells_test_in_wind.wav (the wind bed's same 26.5 s with the bells over it, as the release
would mix them) and bells_test_bells_only.wav (the bells alone, 12 dB up, to hear the bells themselves).

Usage: .venv/bin/python -I scripts/bells_test.py
"""
import json, zlib
from pathlib import Path
import numpy as np, soundfile as sf, scipy.signal as ss
from scipy.ndimage import gaussian_filter1d

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audio/fx/bells/test"
SR = 48000
MAIN = json.load(open(ROOT / "config/seeds.json"))["main"]
rng_for = lambda name: np.random.default_rng([MAIN, zlib.crc32(name.encode())])

WIN = (295.777, 322.3)          # the credit lands .. the power card is in
T_CUT = 320.56 - 0.8            # TM84 starts to blow away (frames: 8014 - 20) / 25
SIXTEENTH = 60 / 103 / 4

NOTES = {n: i for i, n in enumerate(["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"])}
def midi(name): return 12 * (int(name[-1]) + 1) + NOTES[name[:-1]]

# --- one bell ----------------------------------------------------------------------------------------------------
# ratio to the strike note, amplitude, decay as a share of the hum's
PARTIALS = [(0.5, .50, 1.00), (1.0, .40, .55), (1.2, .45, .42), (1.5, .10, .30), (2.0, 1.0, .32), (2.5, .28, .20),
            (2.667, .18, .17), (3.0, .16, .14), (4.0, .22, .10), (5.0, .08, .07), (5.333, .06, .06), (6.0, .05, .05),
            (8.0, .03, .035)]
CACHE = {}
def bell(m, vel):
    key = (m, round(vel, 2))
    if key in CACHE: return CACHE[key]
    f = 440 * 2 ** ((m - 69) / 12)
    rng = rng_for(f"bell {m}")                      # a bell is the same bell every strike
    t60h = float(np.clip(14 * (262 / f) ** 0.9, 1.5, 40))
    n = int(min(t60h, 14) * SR); t = np.arange(n) / SR
    y = np.zeros(n)
    for r, a, k in PARTIALS:
        fr = f * r * (1 + (rng.normal(0, .0015) if r != 2.0 else 0))
        if fr > 0.45 * SR: continue
        bright = vel ** (0.5 + 0.6 * np.log2(r / 0.5))  # a soft strike is a dark one
        beat, w = rng.uniform(.2, 2.5), rng.uniform(.3, .9)
        env = np.exp(-6.91 * t / (t60h * k)) * a * bright / (1 + w)
        y += env * (np.sin(2 * np.pi * (fr - beat / 2) * t) + w * np.sin(2 * np.pi * (fr + beat / 2) * t))
    y *= np.minimum(1, t / 0.002)
    clap = rng.standard_normal(int(.012 * SR)) * np.exp(-np.arange(int(.012 * SR)) / (.003 * SR))
    clap = ss.sosfilt(ss.butter(2, [1500, 5000], "band", fs=SR, output="sos"), clap)
    y[:len(clap)] += .15 * vel * clap / (np.abs(clap).max() + 1e-9)
    y[-int(.4 * SR):] *= np.linspace(1, 0, int(.4 * SR))
    CACHE[key] = y * vel
    return CACHE[key]

# --- the score (the release's clock) ------------------------------------------------------------------------------
strikes = []  # (t, midi, vel)
def hit(t, note, vel): strikes.append((t, midi(note), vel))

hit(296.3, "F3", .85)                                   # one bell, alone

P = 298.0 - 10.29                                      # verse 1's first line, the take's word times (whisper_lead)
line = [(10.29, "C5", .72), (10.53, "C5", .65), (10.79, "C5", .76), (11.39, "F5", .8), (11.78, "F5", .65),
        (12.34, "F5", .74), (12.58, "E5", .65), (12.88, "F5", .7), (13.12, "G5", .76), (13.46, "A5", .76),
        (13.74, "Bb5", .74), (14.02, "G5", .66), (14.32, "A5", .8)]
for t, n, v in line: hit(t + P, n, v)
for t, n in [(11.39, "F3"), (13.74, "C4"), (14.32, "F3")]: hit(t + P, n, .66)

S = T_CUT - 144.75                                     # verse 8 on the cut's clock, its hard cut on the card's exit
for dt, notes, v in [(0, ["A5", "F4", "C4", "F3"], .95), (.15, ["Bb5"], .85), (.30, ["F5", "A4"], .9),
                     (.45, ["C5", "F3"], .95)]:        # FIVE HUN-DREDS, the choir's belt as a full chord
    for n in notes: hit(129.02 + S + dt, n, v)
dev = [(129.60, 130.36), (130.38, 130.96), (130.98, 131.38), (131.54, 132.12), (132.16, 132.71), (132.72, 133.04),
       (133.88, 134.50), (136.18, 136.88), (138.52, 139.20)]
agents = [134.68, 135.44, 135.88, 136.98, 137.64, 138.20, 139.32, 139.60, 140.46, 140.78, 141.66, 142.12, 142.82,
          143.10, 143.51, 144.03, 144.47]
hr = rng_for("bells test developers")
for i, (a, b) in enumerate(dev):                       # "Developers!": four bells falling, by a person's hand
    step = min((b - a) / 4, .16); grow = .85 + .15 * i / (len(dev) - 1)
    for j, (n, acc) in enumerate(zip(["Ab4", "F4", "C4", "F3" if i % 2 == 0 else "C3"], [1, .8, .85, .9])):
        hit(a + S + j * step + hr.normal(0, .012), n, float(np.clip(grow * acc * (.82 + hr.normal(0, .05)), .3, 1)))
g0 = dev[0][0]
for a in agents:                                       # "(Agents!)": one small bell, on the grid, never tired
    q = g0 + round((a - g0) / SIXTEENTH) * SIXTEENTH
    echoes = 1 + round(5 * (a - agents[0]) / (agents[-1] - agents[0]))
    for k in range(echoes + 1):
        for s in (0, 1):
            hit(q + S + (2 * k + s) * SIXTEENTH, "C6", .6)

def movavg(x, w, same=False):
    """A moving average over w samples by running sums ('valid', or centred to x's length)."""
    c = np.concatenate([[0], np.cumsum(x)]); v = (c[w:] - c[:-w]) / w
    return np.pad(v, (w // 2, len(x) - len(v) - w // 2), mode="edge") if same else v


# --- render -------------------------------------------------------------------------------------------------------
t0, t1 = WIN; n = int((t1 - t0) * SR)
dry = np.zeros(n + 15 * SR)
for t, m, v in strikes:
    if t >= T_CUT: continue
    y = bell(m, v); i = int(round((t - t0) * SR)); dry[i:i + len(y)] += y
dry = dry[:n]

rng = rng_for("bells test distance")
d = ss.sosfilt(ss.butter(2, 2200, "low", fs=SR, output="sos"), dry)       # air and snow take the highs
d = ss.sosfilt(ss.butter(1, 70, "high", fs=SR, output="sos"), d)
L = int(4.5 * SR); tt = np.arange(L) / SR; irs = []
for ch in range(2):                                    # a long echo off the street, wide
    z = rng.standard_normal(L)
    ir = (ss.sosfilt(ss.butter(2, 900, "low", fs=SR, output="sos"), z) * np.exp(-6.91 * tt / 3.4)
          + .5 * ss.sosfilt(ss.butter(2, [900, 3500], "band", fs=SR, output="sos"), z) * np.exp(-6.91 * tt / 1.6))
    ir *= np.clip((tt - .035) / .06, 0, 1)
    for dt, a in [(.083, .5), (.131, .38), (.197, .3), (.29, .22), (.41, .16)]:
        ir[int((dt + rng.uniform(-.012, .012)) * SR)] += a * np.sqrt(.1 * np.sum(ir ** 2))
    irs.append(ir / np.sqrt(np.sum(ir ** 2)))
wet = np.stack([ss.fftconvolve(d, ir)[:n] for ir in irs], 1)
bells = .6 * np.stack([d * .62, d * .45], 1) + .9 * wet  # the tower a little to the left; mostly echo

wind, _ = sf.read(ROOT / "audio/fx/wind/wind_bed.wav", start=int(t0 * SR), stop=int(t0 * SR) + n, always_2d=True)
hop = SR // 50                                         # the bells ride the wind: up to +4 dB in a gust
pw = movavg((wind ** 2).mean(1), int(.4 * SR), same=True)[::hop]
wdb = gaussian_filter1d(10 * np.log10(pw + 1e-12), 10)
turb = gaussian_filter1d(rng.standard_normal(len(wdb) + 200), 40)[100:100 + len(wdb)]
gdb = np.clip(.3 * (wdb - np.median(wdb)), -3, 4) + 1.2 * turb / turb.std()
g = 10 ** (np.interp(np.arange(n) / hop, np.arange(len(gdb)), gdb) / 20)
bells *= g[:, None]
k = int((T_CUT - t0) * SR); f = int(.004 * SR)       # everything cuts out
bells[k:k + f] *= np.linspace(1, 0, f)[:, None]; bells[k + f:] = 0

def aweight(x):
    z, p = [0] * 4, [-2 * np.pi * 20.598997] * 2 + [-2 * np.pi * 107.65265, -2 * np.pi * 737.86223] + [-2 * np.pi * 12194.217] * 2
    zd, pd, kd = ss.bilinear_zpk(z, p, (2 * np.pi * 12194.217) ** 2 * 10 ** (1.9997 / 20), SR)
    return ss.sosfilt(ss.zpk2sos(zd, pd, kd), x, axis=0)
def loudest(x):  # the loudest 100 ms, A-weighted: at this level the big bells' hums barely count to the ear
    p = movavg((aweight(x) ** 2).mean(1), SR // 10)
    return 10 * np.log10(p.max() + 1e-12), (np.argmax(p) + SR // 20) / SR + t0
target = -38.0
lb, at = loudest(bells); bells *= 10 ** ((target - lb) / 20)
mix = wind + bells
OUT.mkdir(parents=True, exist_ok=True)
sf.write(OUT / "bells_test_in_wind.wav", mix, SR, subtype="PCM_24")
sf.write(OUT / "bells_test_bells_only.wav", bells * 10 ** (12 / 20), SR, subtype="PCM_24")
lw, aw = loudest(wind)
print(f"{len(strikes)} strikes, {sum(s[0] < T_CUT for s in strikes)} before the cut, {len(CACHE)} bell sounds")
print(f"bells loudest 100 ms {target:.1f} dB(A) at {at:.2f} s; wind loudest {lw:.1f} dB(A) at {aw:.2f} s; "
      f"mix sample peak {20 * np.log10(np.abs(mix).max()):.1f} dBFS")
for a, b, what in [(296.0, 298.0, "one bell"), (298.0, 303.9, "the line"), (304.0, 309.0, "500 + developers"),
                   (309.0, 314.0, "developers + agents"), (314.0, T_CUT, "agents multiplying"),
                   (T_CUT + .05, WIN[1], "after the cut")]:
    i, j = int((a - t0) * SR), int((b - t0) * SR)
    rb = 10 * np.log10(np.mean(bells[i:j] ** 2) + 1e-12); rw = 10 * np.log10(np.mean(wind[i:j] ** 2) + 1e-12)
    print(f"  {a:7.2f}-{b:7.2f} {what:22s} bells {rb:6.1f} dB  wind {rw:6.1f} dB (mean power)")
