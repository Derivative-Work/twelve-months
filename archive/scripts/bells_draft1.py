# ARCHIVED (production log 79): scripts/bells.py as first arranged, with the bells 6 dB up (human interventions 59), the
# arrangement the human then found "*way* too fast to be playable on a carillon" (human interventions 60). This copy
# writes to a scratch folder and prints its gain (SCALE, kept as scripts/bells.py's GAIN before the next 6 dB); its
# output is in archive/audio/fx/bells_draft1/. Not run in the release.
"""A distant carillon under the end cards, made in code (production log 79; human interventions 57, 58).

The bells retell the song under the cards, as a carillonneur across the snow would play it: the melody on top, the
left hand in broken open fifths and a bass bell only where the harmony changes (the thirds high, out of the way of a
bell's own minor third), rests between the phrases. The notes are the take's (scripts/bells_test.py; production log
78: pitch-tracked from the cut's lead vocal, two octaves up), the form is the song's:

- Under the end cards (TM81): verse 1's first line and "an agent in a pear tree", F major.
- Under the credit (TM84): FIVE HUNDREDS, then the storm in F minor, the brief's five bars (quarters, eighths,
  sixteenths: "Developers!" a falling arpeggio a beat, then the left hand rising against it, then sweeps across the
  tower), the small "(Agents!)" bells joining, flat and exact, multiplying; cut dead as the credit blows away.
- Under the power card (TM84a): no bells, the wind alone.
- Under the disclosure (TM85, TM85a): verse 9 and 10's recovery: the line, FIVE HUNDREDS, the chant capped at three
  with growing rests (1, 2, 4 beats), each call lower, then "two cache stampedes and an agent in a pear tree".
- Under the fairness and series cards (TM85b to TM85d): verse 12, broader: the line, FIVE HUNDREDS, "Developers!"
  twice and "Developers?" rising, one small bell for "(agents)", the countdown slowing, and "pear-" cut dead as the
  series card blows away; the wind alone in the black.

Each section is placed by the cards' times in config/release.json, its tempo fitted between them, so the bells follow
the cards if they move. The bells and the distance are the test's (production log 78; the human: "Sound is fine, as
is distance"): a carillon bell's partials, each a beating pair with its own decay; air and snow taking the highs; a
long echo off the street; the bells rising with the wind's gusts (audio/fx/wind/wind_bed.wav, so run scripts/wind.py
first). The loudest 100 ms of the storm at -32 dB(A), 6 dB over the test's (the human: "just make it louder"). Seeded from config/seeds.json main.

Writes audio/fx/bells/bells_bed.wav (the cut's clock from 0:00, as the wind's bed; scripts/rough_cut.py mixes it
under the master with the wind) and bells_only_12db.wav (the bells alone, 12 dB up, from 284 s).

Usage: .venv/bin/python -I scripts/bells.py  (after scripts/wind.py)
"""
import json
import sys
import zlib
from pathlib import Path

import numpy as np
import scipy.signal as ss
import soundfile as sf
from scipy.ndimage import gaussian_filter1d

ROOT = Path("/home/antiai-aiclub/Projects/twelve-months")
sys.path.insert(0, str(ROOT / "scripts"))
from wind import CARDS, card_exit  # noqa: E402  (a card lands in enter_s; when it starts to blow away)

SR = 48000
MAIN = json.load(open(ROOT / "config/seeds.json"))["main"]
CUT = json.load(open(ROOT / "config/release.json"))
OUT = Path("/tmp/claude-1000/s/331102988919/scratchpad/n39/bells/draft1_out")
FROM = 284.0                     # the bells' part of the clock starts here (the song ends at 285.28 s)
LEVEL = -32.0                    # dB(A), the storm's loudest 100 ms: the test's -38 (production log 78), 6 dB up
                                 # (human interventions 59: "much better, just make it louder")
# Each section's gain over the storm's: in the bells' band (500-2,500 Hz) the test's tune sat 3.5 dB under its wind
# and the storm 4.2 dB over; the wind is stronger under the end cards and the disclosure, so the tune is lifted to
# about the test's balance there, a little short of it under TM81's gusts so that the storm stays the loudest part.
GAIN_DB = {"verse 1": 6.0, "storm": 0.0, "recovery": 5.5, "verse 12": 5.0}


def rng_for(name):
    return np.random.default_rng([MAIN, zlib.crc32(name.encode())])


NAMES = {n: i for i, n in enumerate(["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"])}


def midi(name):
    return 12 * (int(name[-1]) + 1) + NAMES[name[:-1]]


def start(tm, n=0):
    return [e["t"] for e in CUT["events"] if e["tm"] == tm and e["src"] == "slate"][n]


# --- one bell (as production log 78) -----------------------------------------------------------------------------
PARTIALS = [(0.5, .50, 1.00), (1.0, .40, .55), (1.2, .45, .42), (1.5, .10, .30), (2.0, 1.0, .32), (2.5, .28, .20),
            (2.667, .18, .17), (3.0, .16, .14), (4.0, .22, .10), (5.0, .08, .07), (5.333, .06, .06), (6.0, .05, .05),
            (8.0, .03, .035)]
CACHE = {}


def bell(m, vel):
    key = (m, round(vel, 2))
    if key in CACHE:
        return CACHE[key]
    vel = key[1]
    f = 440 * 2 ** ((m - 69) / 12)
    rng = rng_for(f"bell {m}")
    t60h = float(np.clip(14 * (262 / f) ** 0.9, 1.5, 40))
    n = int(min(t60h, 14) * SR)
    t = np.arange(n) / SR
    y = np.zeros(n)
    for r, a, k in PARTIALS:
        fr = f * r * (1 + (rng.normal(0, .0015) if r != 2.0 else 0))
        if fr > 0.45 * SR:
            continue
        bright = vel ** (0.5 + 0.6 * np.log2(r / 0.5))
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


# --- time: a section's beats on the cut's clock ------------------------------------------------------------------
class Section:
    """Beats from t0 at bpm, slowing linearly to bpm_end over [rit_from, rit_to] beats if given."""

    def __init__(self, name, t0, bpm, rit=None):
        self.name, self.t0, self.bpm, self.rit = name, t0, bpm, rit

    def dur(self, b):
        g = np.linspace(0, b, max(2, int(abs(b) * 200) + 1))
        tempo = np.full_like(g, self.bpm, dtype=float)
        if self.rit:
            b0, b1, e = self.rit
            tempo = np.where(g < b0, self.bpm, np.where(g > b1, e, self.bpm + (e - self.bpm) * (g - b0) / (b1 - b0)))
        return float(np.trapezoid(60 / tempo, g)) if b > 0 else b * 60 / self.bpm

    def at(self, b):
        return self.t0 + self.dur(b)


STRIKES = []  # (t, midi, vel, voice)
HAND = rng_for("bells hand")


def hit(sec, b, note, vel, voice="melody", exact=False):
    t = sec.at(b) + (0 if exact else HAND.normal(0, .008))
    v = vel if exact else float(np.clip(vel + HAND.normal(0, .03), .2, 1))
    STRIKES.append((t, midi(note), v, voice, sec.name))


def line(sec, b0, notes, vel=.76, accent=.08):
    for b, n in notes:
        hit(sec, b0 + b, n, vel + (accent if (b0 + b) % 2 == 0 else 0))


def rolled(sec, b, notes, vel, gap=.035, voice="chord"):
    for i, n in enumerate(notes):
        t = sec.at(b) + i * gap
        STRIKES.append((t, midi(n), float(np.clip(vel + HAND.normal(0, .03), .2, 1)), voice, sec.name))


# the chords: a bass bell and the left hand's open tones (root, fifth, octave; a third only up high)
# (below the tune's register, so the two hands never want the same bell at once; in major no third under C5, where
# it would rub against the lower bell's own minor third; in minor the third is the bell's own)
CH = {"F": ("F3", ["C4", "F4", "C5"]), "C7": ("C4", ["C4", "G4", "Bb4"]), "Bb": ("Bb3", ["Bb3", "F4", "Bb4"]),
      "Fm": ("F3", ["C4", "F4", "Ab4"]), "Db": ("Db4", ["Db4", "Ab4", "Db5"]), "Bbm": ("Bb3", ["Bb3", "F4", "Db5"]),
      "C": ("C4", ["C4", "G4", "C5"])}
ORDER = [1, 2, 1, 0]   # root, top, root, bottom: the chord broken, never the bass bell again at once


def bass_bell(sec, b, note, vel, every=6.0):
    """A bass bell; a low one (below C4) only if no other low bell rang in the last `every` beats, else an octave up
    (the same low bell again is fine: it only keeps ringing)."""
    if midi(note) < 60:
        last = getattr(sec, "low", None)
        if last and last[1] != note and b - last[0] < every:
            note = note[:-1] + str(int(note[-1]) + 1)
        else:
            sec.low = (b, note)
    hit(sec, b, note, vel, "bass")


def vamp(sec, changes, end, vel=.44, bass=.56, every=6.0):
    """The left hand: the bass bell on each change (bass=None: none), then the chord broken, a beat apart, until the
    next change."""
    for i, (b, ch) in enumerate(changes):
        nb = changes[i + 1][0] if i + 1 < len(changes) else end
        bn, tones = CH[ch]
        if bass is not None:
            bass_bell(sec, b, bn, bass, every)
        k, j = b + 1, 0
        while k < nb - 1e-6:
            hit(sec, k, tones[ORDER[j % 4]], vel, "vamp")
            k, j = k + 1, j + 1


# the tune, the take's notes two octaves up (production log 78); beats from the line's first note
L1 = [(0, "C5"), (.5, "C5"), (1, "C5"), (2, "F5"), (2.5, "F5"), (3.5, "F5"), (4, "E5"), (4.5, "F5"), (5, "G5"),
      (5.5, "A5"), (6, "Bb5"), (6.5, "G5"), (7, "A5")]                     # In the first month of outage ... to me
L1_CH = [(1, "F"), (5, "C7"), (7, "F")]
PEAR = [(-1, "A5"), (-.5, "Bb5"), (0, "D6"), (1, "Bb5"), (2, "A5"), (2.5, "F5"), (3, "G5"), (4, "F5")]  # and an a-gent ...
PEAR_CH = [(0, "Bb"), (2, "F"), (3, "C7"), (4, "F")]
COUNT = [(0, "C6"), (1, "G5"), (1.5, "A5"), (2, "Bb5")]                   # four A-pril fools / three post-mor-tems ...
FIVE = [(0, "A5"), (.5, "Bb5"), (1, "A5"), (1.5, "G5")]                    # FI-IVE HUN-DREDS
DEV = {"F": [["C6", "A5", "F5", "C5"], ["A5", "F5", "C5", "A4"], ["F5", "C5", "A4", "F4"]],   # De-ve-lo-pers, falling
       "Fm": [["C6", "Ab5", "F5", "C5"], ["Ab5", "F5", "C5", "Ab4"]], "Db": [["Db6", "Ab5", "F5", "Db5"], ["Ab5", "F5", "Db5", "Ab4"]],
       "Bbm": [["Db6", "Bb5", "F5", "Db5"], ["Bb5", "F5", "Db5", "Bb4"]], "C": [["C6", "G5", "E5", "C5"], ["G5", "E5", "C5", "G4"]]}
ASK = ["C5", "E5", "G5", "Bb5"]                                            # Developers? rising, unresolved
AGENTS = ["C7", "Bb6"]                                                     # A-gents: the small bells, flat


def developers(sec, b, notes, vel, step=.25, voice="developers"):
    for j, n in enumerate(notes):
        hit(sec, b + j * step, n, vel * (1, .8, .85, .9)[j], voice)


def agents(sec, b, vel=.5, step=.25):
    for j, n in enumerate(AGENTS):
        hit(sec, b + j * step, n, vel, "agents", exact=True)


# --- the score ----------------------------------------------------------------------------------------------------
exit_credit = card_exit(CUT, "TM84", 0)          # the storm's hard cut
exit_series = card_exit(CUT, "TM85d", 0)          # "pear-" cut
lands = CARDS["enter_s"]

# Under the end cards: verse 1 (F major, 92 bpm)
A = Section("verse 1", start("TM81") + 0.75, 92)
line(A, 0, L1)
vamp(A, L1_CH, 7.5)
line(A, 8, PEAR[1:])
vamp(A, [(8 + b, c) for b, c in PEAR_CH], 13)

# Under the credit: FIVE HUNDREDS, a beat's rest, the storm's five bars, cut on the next downbeat (the credit's exit)
t_land = start("TM84") + lands
B = Section("storm", t_land, 60 * 23 / (exit_credit - t_land))
line(B, 0, FIVE, vel=.86, accent=.06)
rolled(B, 0, ["C4", "F4", "A4", "C5"], .7)
rolled(B, 1, ["C4", "G4", "Bb4", "C5"], .66)
prog = ["Fm", "Db", "Bbm", "C"]
for bar in range(4):                              # bars 1-4: a "Developers!" a beat, falling; F minor
    for beat in range(4):
        b = 3 + bar * 4 + beat
        ch = prog[(bar % 2) * 2 + beat // 2]
        grow = .72 + .2 * (bar * 4 + beat) / 16
        developers(B, b, DEV[ch][beat % 2], grow)
        if beat % 2 == 0:
            bass_bell(B, b, CH[ch][0], .6, every=8.0)
        if bar >= 2:                              # bars 3-4: eighths, the left hand rising against it, the agents join
            hit(B, b + .5, CH[ch][1][1], grow * .7, "storm lh")
            hit(B, b + .75, CH[ch][1][2], grow * .7, "storm lh")
            for k in range(bar - 1):              # the agents a sixteenth apart: once in bar 3, twice in bar 4
                agents(B, b + .5 + k * .25, .5)
SWEEP = {"Fm": ["F4", "Ab4", "C5", "F5", "Ab5", "C6", "F6", "Ab6", "C7"],
         "C": ["C4", "E4", "G4", "C5", "E5", "G5", "C6", "E6", "G6"],
         "Bdim": ["B4", "D5", "F5", "Ab5", "B5", "D6", "F6", "Ab6", "B6"]}
for beat, (ch, up) in enumerate([("Fm", True), ("Fm", False), ("C", True), ("Bdim", True)]):   # bar 5: sweeps
    notes = SWEEP[ch] if up else SWEEP[ch][::-1]
    for j, n in enumerate(notes):
        hit(B, 19 + beat + j / len(notes), n, .8 + .1 * beat / 3, "sweep")
    for k in range(4):                            # the agents trilling on every thirty-second
        agents(B, 19 + beat + k * .25, .52, step=.125)
bass_bell(B, 19, "F3", .8, every=8.0)
bass_bell(B, 21, "C4", .8, every=8.0)

# Under the disclosure: verses 9 and 10, the recovery (F major, 92 bpm): the chant capped, backing off
D1 = Section("recovery", start("TM85") + lands + 0.3, 92)
line(D1, 0, L1)
vamp(D1, L1_CH, 8.5)
line(D1, 9, FIVE, vel=.72)
rolled(D1, 9, ["F4", "C5"], .5)
rolled(D1, 10, ["G4", "C5"], .48)
for b, notes, v in [(12, DEV["F"][0], .7), (14, DEV["F"][1], .62), (17, DEV["F"][2], .55)]:   # rests of 1, 2, 4 beats
    developers(D1, b, notes, v)
line(D1, 22, COUNT, vel=.74)                      # two cache stam-pedes
vamp(D1, [(22, "F"), (23, "C7")], 25)
line(D1, 26, PEAR, vel=.74)                       # and an a-gent in a pear tree
vamp(D1, [(26 + b, c) for b, c in PEAR_CH], 31)

# Under the fairness and series cards: verse 12, broader, "pear-" cut as the series card blows away
PEAR_AT = 36.0
rit = (28.0, PEAR_AT, 62.0)
D3 = Section("verse 12", 0.0, 80, rit)
D3.t0 = exit_series - 0.3 - D3.dur(PEAR_AT)
line(D3, 0, L1, vel=.78)
for b, ch in L1_CH:                               # maestoso: rolled chords on the changes, the vamp between
    rolled(D3, b, [CH[ch][0]] + CH[ch][1][1:], .52)
vamp(D3, L1_CH, 8.5, vel=.4, bass=None)
line(D3, 9, FIVE, vel=.78)
rolled(D3, 9, ["C4", "F4", "A4", "C5"], .58)
rolled(D3, 10, ["C4", "G4", "Bb4", "C5"], .55)
developers(D3, 12, DEV["F"][0], .7)
developers(D3, 14, DEV["F"][1], .64)
developers(D3, 17, ASK, .52, step=.3)             # Developers? (losing confidence)
agents(D3, 19, .4)                                # (agents)
for i, ln in enumerate(["four", "three", "two"]):
    line(D3, 21 + 4 * i, COUNT, vel=.76)
    vamp(D3, [(21 + 4 * i, "F"), (22 + 4 * i, "C7")], 25 + 4 * i, vel=.42)
line(D3, 33, [(b, n) for b, n in PEAR if b < 3], vel=.74)   # and an a-gent in a ...
vamp(D3, [(33, "Bb"), (35, "F")], PEAR_AT)
hit(D3, PEAR_AT, "G5", .8)                        # pear-
rolled(D3, PEAR_AT, ["C4", "G4", "Bb4"], .55)

SECTIONS = [A, B, D1, D3]
CUTS = [(exit_credit, D1.t0 - .05), (exit_series, 1e9)]   # everything cuts out (the echo too) until the next section


# --- render -------------------------------------------------------------------------------------------------------
def movavg(x, w, same=False):
    c = np.concatenate([[0], np.cumsum(x)])
    v = (c[w:] - c[:-w]) / w
    return np.pad(v, (w // 2, len(x) - len(v) - w // 2), mode="edge") if same else v


def aweight(x):
    z, p = [0] * 4, [-2 * np.pi * 20.598997] * 2 + [-2 * np.pi * 107.65265, -2 * np.pi * 737.86223] + [-2 * np.pi * 12194.217] * 2
    zd, pd, kd = ss.bilinear_zpk(z, p, (2 * np.pi * 12194.217) ** 2 * 10 ** (1.9997 / 20), SR)
    return ss.sosfilt(ss.zpk2sos(zd, pd, kd), x, axis=0)


def gated(t):
    return any(a <= t < b for a, b in CUTS)


def one_bell_at_once(strikes, within=.06):
    """A bell can't be struck twice at once: two strikes of one bell within 60 ms (the two hands, or a chord and the
    bass) are one, the harder."""
    out, last = [], {}
    for s in sorted(strikes):
        j = last.get(s[1])
        if j is not None and s[0] - out[j][0] < within:
            if s[2] > out[j][2]:
                out[j] = (out[j][0], s[1], s[2], out[j][3], out[j][4])
            continue
        last[s[1]] = len(out)
        out.append(s)
    return out


def main():
    wind, wsr = sf.read(ROOT / "audio/fx/wind/wind_bed.wav", always_2d=True)
    assert wsr == SR
    total = len(wind)
    i0 = int(FROM * SR)
    n = total - i0
    dry = np.zeros(n + 15 * SR)
    kept = [s for s in one_bell_at_once(STRIKES) if not gated(s[0])]
    for t, m, v, voice, sec in kept:
        y = bell(m, v) * 10 ** (GAIN_DB[sec] / 20)
        i = int(round((t - FROM) * SR))
        dry[i:i + len(y)] += y
    dry = dry[:n]

    rng = rng_for("bells distance")
    d = ss.sosfilt(ss.butter(2, 2200, "low", fs=SR, output="sos"), dry)
    d = ss.sosfilt(ss.butter(1, 70, "high", fs=SR, output="sos"), d)
    L = int(4.5 * SR)
    tt = np.arange(L) / SR
    irs = []
    for ch in range(2):
        z = rng.standard_normal(L)
        ir = (ss.sosfilt(ss.butter(2, 900, "low", fs=SR, output="sos"), z) * np.exp(-6.91 * tt / 3.4)
              + .5 * ss.sosfilt(ss.butter(2, [900, 3500], "band", fs=SR, output="sos"), z) * np.exp(-6.91 * tt / 1.6))
        ir *= np.clip((tt - .035) / .06, 0, 1)
        for dt, a in [(.083, .5), (.131, .38), (.197, .3), (.29, .22), (.41, .16)]:
            ir[int((dt + rng.uniform(-.012, .012)) * SR)] += a * np.sqrt(.1 * np.sum(ir ** 2))
        irs.append(ir / np.sqrt(np.sum(ir ** 2)))
    wet = np.stack([ss.fftconvolve(d, ir)[:n] for ir in irs], 1)
    bells = .6 * np.stack([d * .62, d * .45], 1) + .9 * wet

    w = wind[i0:]
    hop = SR // 50
    pw = movavg((w ** 2).mean(1), int(.4 * SR), same=True)[::hop]
    wdb = gaussian_filter1d(10 * np.log10(pw + 1e-12), 10)
    turb = gaussian_filter1d(rng.standard_normal(len(wdb) + 200), 40)[100:100 + len(wdb)]
    gdb = np.clip(.3 * (wdb - np.median(wdb)), -3, 4) + 1.2 * turb / turb.std()
    bells *= (10 ** (np.interp(np.arange(n) / hop, np.arange(len(gdb)), gdb) / 20))[:, None]

    f = int(.004 * SR)
    for a, b in CUTS:                               # everything cuts out
        ka, kb = int((a - FROM) * SR), min(n, int((b - FROM) * SR))
        if ka < n:
            bells[ka:ka + f] *= np.linspace(1, 0, f)[:, None]
            bells[ka + f:kb] = 0

    def loudest(x, a, b):
        ia, ib = int((a - FROM) * SR), int((b - FROM) * SR)
        p = movavg((aweight(x[ia:ib]) ** 2).mean(1), SR // 10)
        return 10 * np.log10(p.max() + 1e-15), a + (np.argmax(p) + SR // 20) / SR

    lb, at = loudest(bells, B.t0, exit_credit)
    bells *= 10 ** ((LEVEL - lb) / 20); print("SCALE", repr(10 ** ((LEVEL - lb) / 20)))
    OUT.mkdir(parents=True, exist_ok=True)
    bed = np.zeros((total, 2))
    bed[i0:] = bells
    sf.write(OUT / "bells_bed.wav", bed.astype(np.float32), SR, subtype="FLOAT")
    sf.write(OUT / "bells_only_12db.wav", bells * 10 ** (12 / 20), SR, subtype="PCM_24")

    print(f"{len(STRIKES)} strikes, {len(kept)} kept, {len(CACHE)} bell sounds; the storm's loudest {LEVEL:.1f} dB(A) "
          f"at {at:.2f} s; the mix's sample peak {20 * np.log10(np.abs(bed + wind).max()):.1f} dBFS")
    bA, wA = aweight(bells), aweight(w)
    rows = [(A.t0, B.t0, "verse 1 (TM81)"), (B.t0, exit_credit, "FIVE HUNDREDS, the storm (TM84)"),
            (exit_credit + .05, D1.t0, "the wind alone (TM84a)"), (D1.t0, D3.t0, "the recovery (TM85, TM85a)"),
            (D3.t0, exit_series, "verse 12 (TM85b-TM85d)"), (exit_series + .05, total / SR - 1, "the black")]
    for sec in SECTIONS:
        print(f"  {sec.name:9s} from {sec.t0:7.2f} s at {sec.bpm:5.1f} bpm")
    print(f"  the storm's cut {exit_credit:.2f} s; 'pear-' at {D3.at(PEAR_AT):.2f} s, cut {exit_series:.2f} s")
    for a, b, what in rows:
        ia, ib = int((a - FROM) * SR), int((b - FROM) * SR)
        mb = 10 * np.log10(np.mean(bA[ia:ib] ** 2) + 1e-15)
        mw = 10 * np.log10(np.mean(wA[ia:ib] ** 2) + 1e-15)
        lw = 10 * np.log10(movavg((wA[ia:ib] ** 2).mean(1), SR // 10).max() + 1e-15)
        lbb = 10 * np.log10(movavg((bA[ia:ib] ** 2).mean(1), SR // 10).max() + 1e-15)
        ns = sum(a <= s[0] < b for s in kept)
        print(f"  {a:7.2f}-{b:7.2f} {what:34s} {ns:4d} strikes, {ns / (b - a):4.1f}/s; dB(A) mean/loudest: "
              f"bells {mb:6.1f}/{lbb:6.1f}, wind {mw:6.1f}/{lw:6.1f}")
    low = sorted((s[0], s[1]) for s in kept if s[1] < 60)
    worst = max(len({m for t2, m in low if t - 3 <= t2 <= t}) for t, _ in low)
    gaps = np.diff([t for t, _ in low])
    print(f"  low bells (below C4): {len(low)} strikes; at most {worst} different ones within 3 s; "
          f"the shortest gap {gaps.min():.2f} s")


if __name__ == "__main__":
    main()
