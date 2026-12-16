"""Where the drum and percussion stems snap (human interventions 32: "Check for snaps in the drums/percussion stems - at
least one person should be visibly snapping for these").

1. Tags: the Audio Spectrogram Transformer fine-tuned on AudioSet (MIT/ast-finetuned-audioset-10-10-0.4593 @f826b80,
   BSD-3-Clause; Hugging Face transformers) scores 2-second windows, every 0.5 s, of each stem for a few AudioSet
   classes: "Finger snapping" against the percussion it could be mistaken for. A window snaps when "Finger snapping"
   scores at least SNAP (0.08) and highest of all these classes: a 2 s window holds only a few snaps, so the tagger's
   scores stay low (verse 8's run of snaps on every beat scores 0.08-0.17, then 0.76 where it plays alone).
2. Hits: in the snapping stretches, the stem's onsets (librosa, backtracked) that sound like a snap: a click with
   almost nothing under 400 Hz (under 5%) whose envelope falls to a tenth within 12 ms, at least 36 dB below full
   scale. These are the times a caroler's fingers should meet.

Writes timing/snaps.json (the scores per window and stem, the stretches, the hits) and prints the stretches
and which verse clips (config/verse_clips.json) they fall in.
3. With --stem, from timing/snaps.json: audio/stems/derived/snaps.wav, the drum and percussion stems summed and
   heard only round each hit (20 ms before to 150 ms after, 5 ms ramps), silent elsewhere: a drive for a caroler who
   snaps (config/verse_clips.json "snaps", "bsnaps").
Usage: .venv/bin/python -I scripts/snaps.py [--device cuda] | --stem
"""
import argparse
import json
from pathlib import Path

import librosa
import numpy as np
import soundfile as sf
import torch
from transformers import ASTFeatureExtractor, ASTForAudioClassification

MODEL, REV = "MIT/ast-finetuned-audioset-10-10-0.4593", "f826b80d28226b62986cc218e5cec390b1096902"
STEMS = {"drums": "audio/stems/suno/2 Drums.wav", "percussion": "audio/stems/suno/6 Percussion.wav"}
CLASSES = ["Finger snapping", "Clapping", "Snare drum", "Hi-hat", "Drum kit", "Drum", "Rimshot", "Beatboxing",
           "Clicking", "Tick", "Tap", "Percussion", "Jingle bell"]
WIN, HOP, SR, SNAP = 2.0, 0.5, 16000, 0.08


def write_stem():
    d = json.load(open("timing/snaps.json"))
    hits = sorted({h for st in d["stems"].values() for h in st["hits"]})
    hits = [h for k, h in enumerate(hits) if k == 0 or h - hits[k - 1] > 0.05]
    x, sr = None, None
    for path in STEMS.values():
        y, sr = sf.read(path, dtype="float32", always_2d=True)
        x = y if x is None else x + y
    t = np.arange(len(x)) / sr
    g = np.zeros(len(x), np.float32)
    for h in hits:
        a0, a1 = h - 0.02, h + 0.15
        i0, i1 = max(0, int((a0 - 0.005) * sr)), min(len(x), int((a1 + 0.005) * sr))
        tt = t[i0:i1]
        g[i0:i1] = np.maximum(g[i0:i1], np.clip(np.minimum(tt - (a0 - 0.005), (a1 + 0.005) - tt) / 0.005, 0, 1))
    dest = Path("audio/stems/derived/snaps.wav")
    sf.write(dest, np.clip(x * g[:, None], -1, 1), sr, subtype="PCM_24")
    print(f"{dest}: {len(hits)} hits")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    ap.add_argument("--stem", action="store_true")
    a = ap.parse_args()
    if a.stem:
        return write_stem()
    fe = ASTFeatureExtractor.from_pretrained(MODEL, revision=REV)
    model = ASTForAudioClassification.from_pretrained(MODEL, revision=REV).to(a.device).eval()
    ids = {c: model.config.label2id[c] for c in CLASSES}
    out = {"model": f"{MODEL}@{REV[:7]}", "window s": WIN, "hop s": HOP, "snap threshold": SNAP, "stems": {}}
    for name, path in STEMS.items():
        y, sr = sf.read(path, dtype="float32")
        y = y.mean(1) if y.ndim > 1 else y
        y16 = librosa.resample(y, orig_sr=sr, target_sr=SR)
        starts = np.arange(0, len(y16) / SR - WIN + 1e-6, HOP)
        scores = []
        for k in range(0, len(starts), 16):
            batch = [y16[int(s * SR):int((s + WIN) * SR)] for s in starts[k:k + 16]]
            x = fe(batch, sampling_rate=SR, return_tensors="pt")["input_values"].to(a.device)
            with torch.no_grad():
                p = torch.sigmoid(model(x).logits).cpu().numpy()
            scores += [[float(r[ids[c]]) for c in CLASSES] for r in p]
        s = np.array(scores)
        snap = s[:, 0]
        on = (snap >= SNAP) & (snap >= s.max(1))
        stretches, i = [], 0
        while i < len(on):  # windows that snap, merged where they touch
            if on[i]:
                j = i
                while j + 1 < len(on) and on[j + 1]:
                    j += 1
                stretches.append([round(float(starts[i]), 2), round(float(starts[j] + WIN), 2),
                                  round(float(snap[i:j + 1].max()), 3)])
                i = j + 1
            else:
                i += 1
        hop = 256
        onsets = librosa.onset.onset_detect(y=y, sr=sr, hop_length=hop, backtrack=True, units="samples", delta=0.07)
        hits = []
        for s0 in onsets:
            t = s0 / sr
            if not any(a0 <= t <= a1 for a0, a1, _ in stretches):
                continue
            seg = y[s0:s0 + int(0.12 * sr)]
            pk = float(np.abs(seg).max()) if len(seg) else 0.0
            if len(seg) < 512 or pk < 10 ** (-36 / 20):
                continue
            w = seg[:int(0.05 * sr)]
            S = np.abs(np.fft.rfft(w * np.hanning(len(w)), 4096)) ** 2
            f = np.fft.rfftfreq(4096, 1 / sr)
            low = S[f < 400].sum() / (S.sum() + 1e-12)
            env = np.convolve(np.abs(seg), np.ones(64) / 64, "same")
            ipk = int(env.argmax())
            below = np.where(env[ipk:] < env[ipk] * 0.1)[0]
            decay = below[0] / sr * 1000 if len(below) else 120.0
            if low < 0.05 and decay < 12:
                hits.append(round(t + ipk / sr, 3))
        out["stems"][name] = {"classes": CLASSES, "starts": [round(float(v), 2) for v in starts],
                              "scores": np.round(s, 4).tolist(), "stretches": stretches, "hits": hits}
        print(f"{name}: {len(stretches)} snapping stretches, {len(hits)} snap hits in them")
        for a0, a1, m in stretches:
            print(f"  {a0:7.2f}-{a1:7.2f} s  peak {m:.2f}  hits {sum(a0 <= h <= a1 for h in hits)}")
    clips = json.load(open("config/verse_clips.json"))["clips"]
    out["clips"] = {}
    for c in clips:
        hs = sorted({h for st in out["stems"].values() for h in st["hits"] if c["start"] <= h <= c["end"]})
        merged = [h for k, h in enumerate(hs) if k == 0 or h - hs[k - 1] > 0.05]  # one hit heard in both stems
        if merged:
            out["clips"][c["id"]] = merged
            print(f"{c['id']} ({c['shot']}, {c['start']}-{c['end']} s): {len(merged)} snaps")
    dest = Path("timing/snaps.json")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(out) + "\n")
    print(dest)


if __name__ == "__main__":
    main()
