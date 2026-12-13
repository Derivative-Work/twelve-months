"""The sibilance of the lead and backing vocals, as a stem of its own (human interventions 14): Suno's bass stem has
nothing above 5 kHz (57 dB under its own level, where the vocal stems are 12 dB under), so a face driven by the bass
alone never makes an s, t or ch. This keeps only those consonants from the two vocal stems, to sum with the bass.

The two stems are summed and high-passed at 4 kHz (8th-order Butterworth, zero phase). Per 10 ms frame, the ratio of
the high band's energy to the whole sum's: vowels sit near -19 dB (median), the consonants peak at -3 to -1 dB. A
gain opens from 0 at -10 dB to 1 at -4 dB, smoothed over 5 ms, and multiplies the high band, at its natural level.
Writes audio/stems/derived/sibilance_lead_backing.wav (48 kHz mono, 24-bit, the take's length).
Usage: .venv/bin/python -I scripts/sibilance.py
"""
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy import ndimage, signal

STEMS = Path("audio/stems/suno")
OUT = Path("audio/stems/derived/sibilance_lead_backing.wav")
LOW, HIGH = -10.0, -4.0  # dB of high band over the whole, where the gain starts to open and where it is fully open


def mono(path):
    a, sr = sf.read(path, dtype="float32", always_2d=True)
    return a.mean(1), sr


def main():
    lead, sr = mono(STEMS / "0 Lead Vocals.wav")
    back, _ = mono(STEMS / "1 Backing Vocals.wav")
    v = lead + back
    high = signal.sosfiltfilt(signal.butter(8, 4000, "hp", fs=sr, output="sos"), v)
    hop = sr // 100
    n = -(-len(v) // hop)
    pad = n * hop - len(v)
    ev = (np.pad(v, (0, pad)).reshape(n, hop) ** 2).mean(1)
    eh = (np.pad(high, (0, pad)).reshape(n, hop) ** 2).mean(1)
    ratio = 10 * np.log10(eh + 1e-12) - 10 * np.log10(ev + 1e-12)
    g = np.clip((ratio - LOW) / (HIGH - LOW), 0, 1)
    g[10 * np.log10(ev + 1e-12) < -60] = 0  # no gain in the vocal stems' silences
    gain = np.repeat(g, hop)[:len(v)]
    gain = ndimage.uniform_filter1d(gain, sr // 200)  # 5 ms
    out = (high * gain).astype(np.float32)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    sf.write(OUT, out, sr, subtype="PCM_24")
    rms = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-12)
    print(f"{OUT}: {len(out) / sr:.2f} s, {rms(out):.1f} dBFS (vocals {rms(v):.1f}, their high band {rms(high):.1f}); "
          f"gain open (> 0.5) in {(g > 0.5).mean():.1%} of 10 ms frames")


if __name__ == "__main__":
    main()
