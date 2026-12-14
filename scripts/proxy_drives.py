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
perc_syll.wav   (round 3: neither drive above moved a mouth, so LongCat seems to need speech) a beatbox made of real
                speech: the first 125 ms of sung words from the lead stem (WhisperX's onsets, score over 0.6), a "p" word
                (pear, post-mortems, percent...) on each kick, a "k" or "t" word (cash, count, two, true...) on each
                snare and the first 70 ms of an "s" word (six, seven, still...) on each hat, taken in turn. Hits are
                librosa's onsets of each band's envelope (as perc_voice's), at least 120 ms apart, each syllable
                scaled by the hit's strength.
Writes audio/stems/derived/<name>.wav (48 kHz mono, 24-bit, the take's length). Seeded noise (config/seeds.json main).
Usage: .venv/bin/python -I scripts/proxy_drives.py [bass_8va perc_voice perc_syll]   (default: all three)
"""
import sys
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


CLASSES = {"kick": ("p", "b"), "snare": ("k", "c", "t"), "hats": ("s",)}


def syllables(lead, sr):
    """Per class, the lead stem's sung word onsets whose first letter fits it."""
    d = json.load(open("timing/whisper_lead.json"))
    segs = d.get("segments", d) if isinstance(d, dict) else d
    out = {k: [] for k in CLASSES}
    for w in (w for s in segs for w in s.get("words", []) if "start" in w and w.get("score", 0) > 0.6):
        word = w.get("w", w.get("word")).strip('.,!?"()').lower()
        for k, letters in CLASSES.items():
            if word[:1] in letters and not word.startswith(("th", "ch")):
                n = round((0.07 if k == "hats" else 0.125) * sr)
                a = max(0, round((w["start"] - 0.015) * sr))
                seg = lead[a:a + n].copy()
                fade = np.ones(n, np.float32)
                fade[:round(0.005 * sr)] = np.linspace(0, 1, round(0.005 * sr))
                fade[-round(0.03 * sr):] = np.linspace(1, 0, round(0.03 * sr))
                out[k].append(seg * fade[:len(seg)])
    return out


def perc_syll(x, sr):
    lead, _ = mono(STEMS / "0 Lead Vocals.wav")
    syl = syllables(lead, sr)
    y = np.zeros(len(x), np.float32)
    hop = 240  # 5 ms at 48 kHz
    for k, (lo, hi) in zip(CLASSES, ((40, 160), (160, 2000), (5000, None))):
        env = envelope(band(x, sr, lo, hi), sr)[::hop]
        hits = librosa.onset.onset_detect(onset_envelope=np.maximum(0, np.diff(env, prepend=env[0])), sr=sr,
                                          hop_length=hop, units="samples", wait=24, backtrack=False)
        for i, h in enumerate(hits):
            s = syl[k][i % len(syl[k])]
            g = float(env[min(len(env) - 1, h // hop + 4)])
            if g < 0.08:
                continue
            seg = s * (g / (np.abs(s).max() + 1e-9))
            y[h:h + len(seg)] += seg[:len(y) - h]
        print(f"perc_syll {k}: {len(hits)} hits, {len(syl[k])} syllables to take in turn")
    return y


def main():
    names = sys.argv[1:] or ["bass_8va", "perc_voice", "perc_syll"]
    bass, sr = mono(STEMS / "3 Bass.wav")
    if "bass_8va" in names:
        save("bass_8va", librosa.effects.pitch_shift(bass, sr=sr, n_steps=12), sr, target=rms_db(bass[np.abs(bass) > 1e-4]))
    drums, _ = mono(STEMS / "2 Drums.wav")
    perc, _ = mono(STEMS / "6 Percussion.wav")
    x = drums + perc
    if "perc_syll" in names:
        save("perc_syll", perc_syll(x, sr), sr)
    if "perc_voice" not in names:
        return
    t = np.arange(len(x)) / sr
    buzz = signal.sawtooth(2 * np.pi * 140 * t).astype(np.float32)
    noise = np.random.default_rng(SEED).standard_normal(len(x)).astype(np.float32)
    kick, snare, hats = (envelope(band(x, sr, lo, hi), sr) for lo, hi in ((40, 160), (160, 2000), (5000, None)))
    y = kick * formant(buzz, sr, (300, 870)) + snare * formant(buzz, sr, (750, 1200)) + 0.3 * hats * band(noise, sr, 5000, None)
    save("perc_voice", y, sr)


if __name__ == "__main__":
    main()
