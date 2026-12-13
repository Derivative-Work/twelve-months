"""Drives LongCat can hear, for the parts it ignores (human interventions 14; production log 16): driven by Suno's bass
stem, the pilot kept his lips shut through every note (F2 to C3), and driven by the drums and percussion stems, the
twin kept hers shut through nearly every hit. LongCat moves the mouth for a voice, so each drive here is a voice that
keeps its part's timing.

bass_8va.wav    the bass stem an octave up (librosa's pitch shift: a phase vocoder, then a resample), into the range
                where LongCat reads singing; the notes, their onsets and their lengths are the bass's own.
perc_voice.wav  a beatbox voice made from the drums and percussion stems, summed: three bands of the sum (kick, 40-160
                Hz; snare and toms, 160-2000 Hz; hats and shakers, above 5 kHz), each band's envelope (5 ms RMS,
                scaled to its 99th percentile, raised to the power 1.5 so the mouth closes between hits) shaping a
                sound a mouth makes for it: a 140 Hz buzz through the formants of "oo" (300 and 870 Hz) for the kick,
                through those of "ah" (750 and 1200 Hz) for the snare, and noise above 5 kHz ("ts") for the hats.
Writes audio/stems/derived/<name>.wav (48 kHz mono, 24-bit, the take's length). Seeded noise (config/seeds.json main).
Usage: .venv/bin/python -I scripts/proxy_drives.py
"""
import json
from pathlib import Path

import librosa
import numpy as np
import soundfile as sf
from scipy import signal

STEMS, OUT = Path("audio/stems/suno"), Path("audio/stems/derived")
SEED = json.load(open("config/seeds.json"))["main"]


def mono(path):
    a, sr = sf.read(path, dtype="float32", always_2d=True)
    return a.mean(1), sr


def band(x, sr, lo, hi):
    if lo and hi:
        sos = signal.butter(4, [lo, hi], "bandpass", fs=sr, output="sos")
    elif lo:
        sos = signal.butter(6, lo, "highpass", fs=sr, output="sos")
    else:
        sos = signal.butter(6, hi, "lowpass", fs=sr, output="sos")
    return signal.sosfiltfilt(sos, x)


def envelope(x, sr):
    hop = sr // 200  # 5 ms
    n = -(-len(x) // hop)
    e = np.sqrt((np.pad(x, (0, n * hop - len(x))).reshape(n, hop) ** 2).mean(1))
    e = np.clip(e / (np.percentile(e, 99) + 1e-9), 0, 1) ** 1.5
    return np.interp(np.arange(len(x)), np.arange(n) * hop + hop / 2, e)


def formant(src, sr, freqs):
    return sum(band(src, sr, f * 0.8, f * 1.2) for f in freqs)


def rms_db(x):
    return 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-12)


def save(name, y, sr, target=-20.0):
    act = np.abs(y) > 1e-4
    y = y * 10 ** ((target - rms_db(y[act])) / 20) if act.any() else y
    y = np.clip(y, -1, 1).astype(np.float32)
    OUT.mkdir(parents=True, exist_ok=True)
    sf.write(OUT / f"{name}.wav", y, sr, subtype="PCM_24")
    print(f"{OUT / name}.wav: {len(y) / sr:.2f} s, {rms_db(y):.1f} dBFS overall")


def main():
    bass, sr = mono(STEMS / "3 Bass.wav")
    save("bass_8va", librosa.effects.pitch_shift(bass, sr=sr, n_steps=12), sr, target=rms_db(bass[np.abs(bass) > 1e-4]))
    drums, _ = mono(STEMS / "2 Drums.wav")
    perc, _ = mono(STEMS / "6 Percussion.wav")
    x = drums + perc
    t = np.arange(len(x)) / sr
    buzz = signal.sawtooth(2 * np.pi * 140 * t).astype(np.float32)
    noise = np.random.default_rng(SEED).standard_normal(len(x)).astype(np.float32)
    kick, snare, hats = (envelope(band(x, sr, lo, hi), sr) for lo, hi in ((40, 160), (160, 2000), (5000, None)))
    y = kick * formant(buzz, sr, (300, 870)) + snare * formant(buzz, sr, (750, 1200)) + 0.3 * hats * band(noise, sr, 5000, None)
    save("perc_voice", y, sr)


if __name__ == "__main__":
    main()
