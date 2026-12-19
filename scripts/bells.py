"""A distant carillon under the end cards, made in code (production log 79; human interventions 57 to 60).

The bells retell the song under the cards, as one carillonneur across the snow could play it: the tune in the right
hand; the left hand breaking the chord, open fifths and octaves, a beat or an eighth apart; the feet on the bass bells
where the harmony changes (a low bell only if no other low bell rang lately, so they don't blur); the thirds high,
out of the way of a bell's own minor third; rests between the phrases. Nothing faster than a player's hands: each hand
at most about one bell every 0.29 s (eighth notes at about 100 bpm; the two hands alternating make sixteenths), the
feet slower, at most four bells at once (two hands, two feet); checked by limb below (human interventions 60: the first
arrangement's arpeggios were "*way* too fast to be playable on a carillon"). The small "(Agents!)" bells are the
tower's automatic play, the machine: exact, always the same strike, each bell at most once a beat. Bells can't be
damped, so nothing is cut: where the song cuts out the player stops and the bells ring on into the wind, which takes
them over a few seconds (human interventions 60: "don't cut it out immediately for the wind storm").

The notes are the take's (production log 78: pitch-tracked from the cut's lead vocal, two octaves up), the form the
song's:

- Under the end cards (TM81): verse 1's first line and "an agent in a pear tree", F major.
- Under the credit (TM84): FIVE HUNDREDS, a beat's rest, then the storm in F minor, four bars that quicken by adding
  hands, not speed (the right hand's "Developers!" falling through the chord in eighths, the left hand answering on
  the beats, then rising against it between them, then both hands climbing the dominant in alternation; the machine's
  small bells joining and multiplying), a last crash, and the player stops as the credit blows away; the bells ring
  out under the gust that takes it and the power card's wind.
- Under the power card (TM84a): the storm's ringing dying in the wind, then the wind alone.
- Under the disclosure (TM85, TM85a): verse 9 and 10's recovery: the line, FIVE HUNDREDS, the chant capped at three
  with growing rests (1, 2, 4 beats), each call lower and softer, then "and an agent in a pear tree".
- Under the fairness and series cards (TM85b to TM85d): verse 12, broader: the line, FIVE HUNDREDS, "Developers!"
  twice and "Developers?" rising, the machine's two small bells for "(agents)", the countdown slowing, and "pear-"
  struck as the series card blows away and left unanswered, ringing into the black as the wind dies.

Each section is placed by the cards' times in config/release.json, its tempo fitted between them, so the bells follow
the cards if they move. The bells and the distance are the test's (production log 78; the human: "Sound is fine, as
is distance"): a carillon bell's partials, each a beating pair with its own decay; air and snow taking the highs; a
long echo off the street; the bells rising with the wind's gusts (audio/fx/wind/wind_bed.wav, so run scripts/wind.py
first). The level is a fixed gain: the one the human heard and asked to raise, twice ("just make it louder", "also
make the bells even louder"), 12 dB over the test's. Seeded from config/seeds.json main.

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

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from wind import CARDS, card_exit  # noqa: E402  (a card lands in enter_s; when it starts to blow away)

SR = 48000
MAIN = json.load(open(ROOT / "config/seeds.json"))["main"]
CUT = json.load(open(ROOT / "config/release.json"))
OUT = ROOT / "audio/fx/bells"
FROM = 284.0                     # the bells' part of the clock starts here (the song ends at 285.28 s)
# The gain on the bells after the distance: the first arrangement's, set then so the storm's loudest 100 ms was
# -32 dB(A) (6 dB over the test's -38, human interventions 59), and 6 dB more (human interventions 60).
GAIN = 0.010365641118415557 * 10 ** (6 / 20)
# Each section over the storm's strikes: the tune lifted to about the test's balance with the wind in the bells' band
# (500-2,500 Hz), where the wind is stronger (under TM81's gusts and the disclosure) (production log 79).
# The storm made playable (human interventions 60) is sparser, 3 dB quieter at the same gain: it gets the 3 dB back,
# so it stays the loudest part (its loudest 100 ms about -26 dB(A)).
GAIN_DB = {"verse 1": 6.0, "storm": 3.0, "recovery": 5.5, "verse 12": 5.0}
RING_OUT = 8.0                   # s: after the storm the wind takes the bells' ringing over this long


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


STRIKES = []  # (t, midi, vel, limb, section): limb "rh", "lh", "feet" (the player) or "machine" (the automatic play)
HAND = rng_for("bells hand")


def hit(sec, b, note, vel, limb, exact=False, dt=0.0):
    t = sec.at(b) + dt + (0 if exact else HAND.normal(0, .008))
    v = vel if exact else float(np.clip(vel + HAND.normal(0, .03), .2, 1))
    STRIKES.append((t, midi(note), v, limb, sec.name))


def line(sec, b0, notes, vel=.76, accent=.08):
    """The tune, right hand."""
    for b, n in notes:
        hit(sec, b0 + b, n, vel + (accent if (b0 + b) % 2 == 0 else 0), "rh")


# the chords: the feet's bass bell and the left hand's open tones (root, fifth, octave; a third only up high, or in
# minor, where it is the bell's own)
CH = {"F": ("F3", ["C4", "F4", "C5"]), "C7": ("C4", ["C4", "G4", "Bb4"]), "Bb": ("Bb3", ["Bb3", "F4", "Bb4"]),
      "Fm": ("F3", ["C4", "F4", "Ab4"]), "Db": ("Db4", ["Db4", "Ab4", "Db5"]), "Bbm": ("Bb3", ["Bb3", "F4", "Db5"]),
      "C": ("C4", ["C4", "G4", "C5"])}
ORDER = [1, 2, 1, 0]   # root, top, root, bottom: the chord broken, never the feet's bell again at once


def up8(note):
    return note[:-1] + str(int(note[-1]) + 1)


def feet(sec, b, note, vel, every=6.0, dt=0.0):
    """A bass bell, the feet; a low one (below C4) only if no other low bell rang in the last `every` beats, else an
    octave up (the same low bell again is fine: it only keeps ringing)."""
    if midi(note) < 60:
        last = getattr(sec, "low", None)
        if last and last[1] != note and b - last[0] < every:
            note = up8(note)
        else:
            sec.low = (b, note)
    hit(sec, b, note, vel, "feet", dt=dt)


def vamp(sec, changes, end, vel=.44, bass=.56, every=6.0):
    """The left hand breaking the chord a beat apart, the feet on each change (bass=None: none)."""
    for i, (b, ch) in enumerate(changes):
        nb = changes[i + 1][0] if i + 1 < len(changes) else end
        bn, tones = CH[ch]
        if bass is not None:
            feet(sec, b, bn, bass, every)
        k, j = b + 1, 0
        while k < nb - 1e-6:
            hit(sec, k, tones[ORDER[j % 4]], vel, "lh")
            k, j = k + 1, j + 1


def chord(sec, b, low, lh, vel, every=6.0):
    """A chord under the tune: the feet's bell, then the left hand's, rolled a little (the right hand has the tune)."""
    feet(sec, b, low, vel, every)
    hit(sec, b, lh, vel * .9, "lh", dt=.045)


def call(sec, b, notes, vel, step=.5, limb="rh"):
    """ "Developers!": four bells falling through the chord in eighths, one hand, the first the strongest."""
    for j, n in enumerate(notes):
        hit(sec, b + j * step, n, vel * (1, .8, .85, .9)[j], limb)


def machine(sec, b, note, vel=.5):
    """The automatic play: the same strike every time, exactly on the grid."""
    hit(sec, b, note, vel, "machine", exact=True)


# the tune, the take's notes two octaves up (production log 78); beats from the line's first note
L1 = [(0, "C5"), (.5, "C5"), (1, "C5"), (2, "F5"), (2.5, "F5"), (3.5, "F5"), (4, "E5"), (4.5, "F5"), (5, "G5"),
      (5.5, "A5"), (6, "Bb5"), (6.5, "G5"), (7, "A5")]                     # In the first month of outage ... to me
L1_CH = [(1, "F"), (5, "C7"), (7, "F")]
PEAR = [(-1, "A5"), (-.5, "Bb5"), (0, "D6"), (1, "Bb5"), (2, "A5"), (2.5, "F5"), (3, "G5"), (4, "F5")]  # and an a-gent ...
PEAR_CH = [(0, "Bb"), (2, "F"), (3, "C7"), (4, "F")]
COUNT = [(0, "C6"), (1, "G5"), (1.5, "A5"), (2, "Bb5")]                   # four A-pril fools / three post-mor-tems ...
FIVE = [(0, "A5"), (.5, "Bb5"), (1, "A5"), (1.5, "G5")]                    # FI-IVE HUN-DREDS
DEV = {"F": [["C6", "A5", "F5", "C5"], ["A5", "F5", "C5", "A4"], ["F5", "C5", "A4", "F4"]],   # De-ve-lo-pers, falling
       "Fm": ["C6", "Ab5", "F5", "C5"], "Db": ["Db6", "Ab5", "F5", "Db5"], "Bbm": ["Db6", "Bb5", "F5", "Db5"],
       "C": ["C6", "G5", "E5", "C5"]}
ASK = ["C5", "E5", "G5", "Bb5"]                                            # Developers? rising, unresolved
AGENTS = ["C7", "Bb6", "G6"]                                               # the machine's small bells

# --- the score ----------------------------------------------------------------------------------------------------
exit_credit = card_exit(CUT, "TM84", 0)          # the storm stops as the credit starts to blow away
exit_series = card_exit(CUT, "TM85d", 0)          # "pear-"
lands = CARDS["enter_s"]
END = CUT["end"]

# Under the end cards: verse 1 (F major, 92 bpm)
A = Section("verse 1", start("TM81") + 0.75, 92)
line(A, 0, L1)
vamp(A, L1_CH, 7.5)
line(A, 8, PEAR[1:])
vamp(A, [(8 + b, c) for b, c in PEAR_CH], 13)

# Under the credit: FIVE HUNDREDS (beats 0-2), a beat's rest, four bars of storm (3-18), the player stops at 19, as
# the credit starts to blow away; the tempo is what fits (about 100 bpm, so a hand's eighths are about 0.3 s apart)
t_land = start("TM84") + lands
B = Section("storm", t_land, 60 * 19 / (exit_credit - t_land))
line(B, 0, FIVE, vel=.86, accent=.06)
chord(B, 0, "F3", "C5", .72, every=8)
chord(B, 1, "C4", "Bb4", .68, every=8)
HALF = [(3, "Fm"), (5, "Db"), (7, "Bbm"), (9, "C"), (11, "Fm"), (13, "Db")]
for i, (b, ch) in enumerate(HALF):                # bars 1-3: "Developers!" falling through the chord, F minor
    grow = .72 + .16 * i / (len(HALF) - 1)
    call(B, b, DEV[ch], grow)
    feet(B, b, CH[ch][0], .62, every=8)
    tones = CH[ch][1]
    if b < 7:                                     # bar 1: the left hand on the beats (the shouts on quarters)
        hit(B, b, tones[1], grow * .75, "lh", dt=.04)
        hit(B, b + 1, tones[2], grow * .7, "lh")
    else:                                         # bars 2-3: rising against the right hand, between its notes
        for j, k in enumerate([0, 1, 2, 1]):      # (from C4 up: the low bells are the feet's)
            n = tones[k] if midi(tones[k]) >= 60 else up8(tones[k])
            hit(B, b + .25 + j * .5, n, grow * .68, "lh")
for b in range(7, 15):                            # the machine joins in bar 2 and multiplies: one bell a beat,
    for k in range(1 + (b >= 11) + (b >= 13)):    # then two, then three
        machine(B, b + .75 - k * .25, AGENTS[k], .5)
CLIMB = [("G4", "E5"), ("C5", "G5"), ("E5", "C6"), ("G5", "E6"), ("Bb5", "G6")]  # bar 4: the dominant, climbing,
for i, (l, r) in enumerate(CLIMB):                # the hands alternating in sixteenths (each in eighths), the right first
    hit(B, 15 + i * .5, r, .82 + .1 * i / 4, "rh")
    hit(B, 15.25 + i * .5, l, .82 + .1 * i / 4, "lh")
    for k in range(3):
        if i % 2 == 0:
            machine(B, 15 + i * .5 + .75 - k * .25, AGENTS[k], .52)
feet(B, 15, "C4", .75, every=8)
feet(B, 17, "G3", .75, every=8)
feet(B, 18, "C4", .9, every=8)                    # the crash, and the player stops
hit(B, 18, "Bb4", .9, "lh", dt=.03)
hit(B, 18, "Db6", .92, "rh", dt=.06)

# Under the disclosure: verses 9 and 10, the recovery (F major, 96 bpm): the chant capped at three, backing off
D1 = Section("recovery", start("TM85") + lands + 0.3, 96)
line(D1, 0, L1)
vamp(D1, L1_CH, 8.5)
line(D1, 9, FIVE, vel=.72)
chord(D1, 9, "F3", "C5", .5)
chord(D1, 10, "C4", "Bb4", .48)
for b, notes, v in [(12, DEV["F"][0], .7), (15, DEV["F"][1], .62), (19, DEV["F"][2], .55)]:   # rests 1, 2, 4 beats
    call(D1, b, notes, v)
line(D1, 26, PEAR, vel=.74)                       # and an a-gent in a pear tree
vamp(D1, [(26 + b, c) for b, c in PEAR_CH], 31)

# Under the fairness and series cards: verse 12, broader (84 bpm, slowing to 62 into "pear-")
PEAR_AT = 39.0
D3 = Section("verse 12", 0.0, 84, (31.0, PEAR_AT, 62.0))
D3.t0 = exit_series - D3.dur(PEAR_AT)
line(D3, 0, L1, vel=.78)
for b, ch in L1_CH:                               # maestoso: the feet and the left hand on the changes
    chord(D3, b, CH[ch][0], CH[ch][1][1], .52)
vamp(D3, L1_CH, 8.5, vel=.4, bass=None)
line(D3, 9, FIVE, vel=.78)
chord(D3, 9, "F3", "C5", .58)
chord(D3, 10, "C4", "Bb4", .55)
call(D3, 12, DEV["F"][0], .7)
call(D3, 15, DEV["F"][1], .64)
call(D3, 19, ASK, .52, step=.6)                   # Developers? (losing confidence)
machine(D3, 22.5, "C7", .4)                       # (agents)
machine(D3, 23, "Bb6", .4)
for i in range(3):                                # four April fools, three post-mortems, two cache stampedes
    line(D3, 24 + 4 * i, COUNT, vel=.76)
    vamp(D3, [(24 + 4 * i, "F"), (25 + 4 * i, "C7")], 28 + 4 * i, vel=.42)
line(D3, 36, [(b, n) for b, n in PEAR if b < 3], vel=.74)   # and an a-gent in a ...
vamp(D3, [(36, "Bb"), (38, "F")], PEAR_AT)
hit(D3, PEAR_AT, "G5", .8, "rh")                  # pear-, and no "tree"
chord(D3, PEAR_AT, "C4", "Bb4", .55)

SECTIONS = [A, B, D1, D3]
# The wind takes the bells: after the storm over RING_OUT s, and at the end with the wind's own fade (config/wind.json)
FADES = [(exit_credit, exit_credit + RING_OUT, D1.t0 - .05),
         (END - next(p["fade_out"] for p in json.load(open(ROOT / "config/wind.json"))["passages"]
                     if p["name"] == "end_cards"), END, 1e9)]


# --- the player's hands and feet ------------------------------------------------------------------------------------
def playable(strikes):
    """How fast each limb goes: the shortest time between two of its strikes (a foot pair, struck within 0.1 s, is two
    feet), the most strikes in any second, and the most bells at once (within 0.1 s) by the player."""
    rows, worst = {}, {}
    for limb in ("rh", "lh", "feet", "machine"):
        ts = sorted(s[0] for s in strikes if s[3] == limb)
        if limb == "feet":
            ts = [t for i, t in enumerate(ts) if i == 0 or t - ts[i - 1] > .1]  # two feet at once
        gaps = np.diff(ts) if len(ts) > 1 else np.array([np.inf])
        per_s = max(sum(1 for u in ts if t <= u < t + 1) for t in ts) if ts else 0
        rows[limb] = (len(ts), gaps.min(), per_s)
    if any(s[3] == "machine" for s in strikes):
        by_bell = {}
        for s in strikes:
            if s[3] == "machine":
                by_bell.setdefault(s[1], []).append(s[0])
        worst["machine, one bell"] = min((np.diff(sorted(v)).min() for v in by_bell.values() if len(v) > 1),
                                         default=np.inf)
    player = sorted(s[0] for s in strikes if s[3] != "machine")
    worst["player, bells at once"] = max(sum(1 for u in player if t <= u < t + .1) for t in player)
    return rows, worst


# --- render -------------------------------------------------------------------------------------------------------
def movavg(x, w, same=False):
    c = np.concatenate([[0], np.cumsum(x)])
    v = (c[w:] - c[:-w]) / w
    return np.pad(v, (w // 2, len(x) - len(v) - w // 2), mode="edge") if same else v


def aweight(x):
    z, p = [0] * 4, [-2 * np.pi * 20.598997] * 2 + [-2 * np.pi * 107.65265, -2 * np.pi * 737.86223] + [-2 * np.pi * 12194.217] * 2
    zd, pd, kd = ss.bilinear_zpk(z, p, (2 * np.pi * 12194.217) ** 2 * 10 ** (1.9997 / 20), SR)
    return ss.sosfilt(ss.zpk2sos(zd, pd, kd), x, axis=0)


def one_bell_at_once(strikes, within=.06):
    """A bell can't be struck twice at once: two strikes of one bell within 60 ms are one, the harder."""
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
    kept = one_bell_at_once(STRIKES)
    for t, m, v, limb, sec in kept:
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
    bells *= GAIN

    tn = FROM + np.arange(n) / SR                   # the wind takes them: a raised-cosine fade, then nothing
    for a, b, until in FADES:
        k = (tn >= a) & (tn < b)
        bells[k] *= (0.5 + 0.5 * np.cos(np.pi * (tn[k] - a) / (b - a)))[:, None]
        bells[(tn >= b) & (tn < until)] = 0

    OUT.mkdir(parents=True, exist_ok=True)
    bed = np.zeros((total, 2))
    bed[i0:] = bells
    sf.write(OUT / "bells_bed.wav", bed.astype(np.float32), SR, subtype="FLOAT")
    sf.write(OUT / "bells_only_12db.wav", bells * 10 ** (12 / 20), SR, subtype="PCM_24")

    bA, wA = aweight(bells), aweight(w)
    lb = 10 * np.log10(movavg((bA ** 2).mean(1), SR // 10).max() + 1e-15)
    print(f"{len(STRIKES)} strikes, {len(kept)} kept, {len(CACHE)} bell sounds; the bells' loudest 100 ms {lb:.1f} "
          f"dB(A); their sample peak {20 * np.log10(np.abs(bells).max()):.1f} dBFS, the mix's (with the wind) "
          f"{20 * np.log10(np.abs(bed + wind).max()):.1f} dBFS")
    for sec in SECTIONS:
        print(f"  {sec.name:9s} from {sec.t0:7.2f} s at {sec.bpm:5.1f} bpm")
    print(f"  the storm's last strike {max(s[0] for s in kept if s[4] == 'storm'):.2f} s, the credit's exit "
          f"{exit_credit:.2f} s, the ringing gone by {exit_credit + RING_OUT:.2f} s; 'pear-' at {D3.at(PEAR_AT):.2f} s "
          f"(the series card's exit {exit_series:.2f} s), the end {END:.2f} s")
    rows = [(A.t0, B.t0, "verse 1 (TM81)"), (B.t0, exit_credit, "FIVE HUNDREDS, the storm (TM84)"),
            (exit_credit, exit_credit + RING_OUT, "the storm ringing out (TM84a)"),
            (exit_credit + RING_OUT, D1.t0, "the wind alone (TM84a)"), (D1.t0, D3.t0, "the recovery (TM85, TM85a)"),
            (D3.t0, exit_series, "verse 12 (TM85b-TM85d)"), (exit_series, END, "'pear-' ringing, the black")]
    for a, b, what in rows:
        ia, ib = int((a - FROM) * SR), int((b - FROM) * SR)
        mb = 10 * np.log10(np.mean(bA[ia:ib] ** 2) + 1e-15)
        mw = 10 * np.log10(np.mean(wA[ia:ib] ** 2) + 1e-15)
        lw = 10 * np.log10(movavg((wA[ia:ib] ** 2).mean(1), SR // 10).max() + 1e-15)
        lbb = 10 * np.log10(movavg((bA[ia:ib] ** 2).mean(1), SR // 10).max() + 1e-15)
        ns = sum(a <= s[0] < b for s in kept)
        print(f"  {a:7.2f}-{b:7.2f} {what:34s} {ns:4d} strikes, {ns / (b - a):4.1f}/s; dB(A) mean/loudest: "
              f"bells {mb:6.1f}/{lbb:6.1f}, wind {mw:6.1f}/{lw:6.1f}")
    for sec in SECTIONS:
        limbs, worst = playable([s for s in kept if s[4] == sec.name])
        print(f"  {sec.name:9s} " + "; ".join(f"{k} {c} strikes, closest {g:.2f} s, at most {p}/s"
                                                for k, (c, g, p) in limbs.items() if c)
              + "; " + "; ".join(f"{k} {v:.2f} s" if isinstance(v, float) else f"{k} {v}" for k, v in worst.items()))
    low = sorted((s[0], s[1]) for s in kept if s[1] < 60)
    most = max(len({m for t2, m in low if t - 3 <= t2 <= t}) for t, _ in low)
    print(f"  low bells (below C4): {len(low)} strikes; at most {most} different ones within 3 s; "
          f"the closest two {np.diff([t for t, _ in low]).min():.2f} s apart")


if __name__ == "__main__":
    main()
