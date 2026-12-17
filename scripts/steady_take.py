"""Hold an LTX-2.3 face take to its first frame's framing (production log 41). LTX pushed in on the guided snapper by
21-31% over verse 8's 7 s (snap_i, snap_j4); with its last frame guided back to the first (ltx_take.py "end") the
push-in stopped, but the take still settled about 4.5% wider and 22 px lower within its first 9 frames and jumped
back over its last 6. The composite lines a take up with the base by a shift only (lipsync_faces.align_take), so a
take that changes scale makes him grow or shrink against the plate. The first frame is the start still, made on the
plate's crop, so its framing is the plate's.

Per frame, a similarity (scale, turn, shift) from the first frame, from AKAZE matches (ratio 0.8) outside the guide's
hand mask, dilated (the snapping hand moves on its own), fitted by RANSAC (OpenCV estimateAffinePartial2D, 3 px);
a running median over 3 frames; each frame warped back by its inverse (Lanczos, edges replicated: the take only
widened, so little edge is pulled in). The take's mattes and props (lipsync_faces.py --takes-only) are warped the
same way (nearest).

Keeps the raw take and its mattes beside them (<face>_s<seed>_raw.mp4, _raw_mattes.npz, _raw_props.npz) and writes
the held take in their place, with the raw take's sound; prints the scale and shift taken out. Resumable: a take whose
_raw file exists is held again from the _raw file.
Usage: .venv/bin/python -I scripts/steady_take.py --config config/lipsync_verse/<id>.json --face <name> [--seed 1225]
"""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
from scipy import ndimage

sys.path.insert(0, str(Path(__file__).parent))
import lipsync_faces as lf  # noqa: E402


def similarity(g0, k0, d0, g, keep):
    ak = cv2.AKAZE_create()
    k1, d1 = ak.detectAndCompute(g, keep)
    m = [a for a, b in cv2.BFMatcher(cv2.NORM_HAMMING).knnMatch(d0, d1, k=2) if a.distance < 0.8 * b.distance]
    if len(m) < 12:
        return None, 0
    A, inl = cv2.estimateAffinePartial2D(np.float32([k0[x.queryIdx].pt for x in m]),
                                         np.float32([k1[x.trainIdx].pt for x in m]), method=cv2.RANSAC,
                                         ransacReprojThreshold=3)
    return A, int(inl.sum()) if inl is not None else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--face", required=True)
    ap.add_argument("--seed", type=int, default=json.load(open("config/seeds.json"))["main"])
    a = ap.parse_args()
    cfg = json.load(open(a.config))
    out_dir = lf.FACES / cfg["out"]
    face = next(f for f in cfg["faces"] if f["name"] == a.face)
    stem = f"{a.face}_s{face.get('seed', a.seed)}"  # the face's own seed if it has one (scripts/lipsync_faces.py)
    take, raw = out_dir / f"{stem}.mp4", out_dir / f"{stem}_raw.mp4"
    if not raw.exists():
        shutil.move(take, raw)
        for k in ("mattes", "props"):
            if (out_dir / f"{stem}_{k}.npz").exists():
                shutil.move(out_dir / f"{stem}_{k}.npz", out_dir / f"{stem}_raw_{k}.npz")
    F = lf.frames(raw)
    n, h, w, _ = F.shape
    gm = out_dir / f"{a.face}_guide_mask.mp4"
    hand = lf.frames(gm)[..., 0] > 20 if gm.exists() else np.zeros((n, h, w), bool)
    grey = [cv2.cvtColor(f, cv2.COLOR_RGB2GRAY) for f in F]
    ak = cv2.AKAZE_create()

    def keep(i):
        k = np.full((h, w), 255, np.uint8)
        if i < len(hand):
            k[ndimage.binary_dilation(hand[i], iterations=24)] = 0
        return k

    k0, d0 = ak.detectAndCompute(grey[0], keep(0))
    P = np.zeros((n, 4))  # scale, angle (rad), tx, ty: frame 0 -> frame i
    P[0] = 1, 0, 0, 0
    inl = [0] * n
    for i in range(1, n):
        A, inl[i] = similarity(grey[0], k0, d0, grey[i], keep(i))
        P[i] = (np.hypot(A[0, 0], A[1, 0]), np.arctan2(A[1, 0], A[0, 0]), A[0, 2], A[1, 2]) if A is not None else P[i - 1]
    P[1:] = ndimage.median_filter(P[1:], size=(3, 1), mode="nearest")
    out = np.empty_like(F)
    for i in range(n):
        s, t, tx, ty = P[i]
        A = np.float32([[s * np.cos(t), -s * np.sin(t), tx], [s * np.sin(t), s * np.cos(t), ty]])
        out[i] = cv2.warpAffine(F[i], cv2.invertAffineTransform(A), (w, h), flags=cv2.INTER_LANCZOS4,
                                borderMode=cv2.BORDER_REPLICATE)
        P[i, 1] = np.degrees(t)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r",
                          str(lf.FPS), "-i", "-", "-i", str(raw), "-map", "0:v", "-map", "1:a?", "-c:v", "libx264",
                          "-crf", "12", "-pix_fmt", "yuv420p", "-c:a", "copy", str(take)], stdin=subprocess.PIPE)
    p.communicate(out.tobytes())
    for k in ("mattes", "props"):
        src = out_dir / f"{stem}_raw_{k}.npz"
        if not src.exists():
            continue
        m = lf.load_mattes(src)
        for i in range(min(n, m.shape[1])):
            s, t, tx, ty = P[i, 0], np.radians(P[i, 1]), P[i, 2], P[i, 3]
            A = np.float32([[s * np.cos(t), -s * np.sin(t), tx], [s * np.sin(t), s * np.cos(t), ty]])
            Ai = cv2.invertAffineTransform(A)
            for o in range(m.shape[0]):
                m[o, i] = cv2.warpAffine(m[o, i].astype(np.uint8), Ai, (w, h), flags=cv2.INTER_NEAREST) > 0
        np.savez_compressed(out_dir / f"{stem}_{k}.npz", masks=np.packbits(m, axis=-1), shape=np.array(m.shape))
    json.dump({"scale": P[:, 0].round(4).tolist(), "angle_deg": P[:, 1].round(3).tolist(), "tx": P[:, 2].round(2).tolist(),
               "ty": P[:, 3].round(2).tolist(), "inliers": inl}, open(out_dir / f"{stem}_steady.json", "w"))
    print(f"{take}: held to frame 0; scale taken out {P[:, 0].min():.3f}-{P[:, 0].max():.3f}, shift x "
          f"{P[:, 2].min():.1f}-{P[:, 2].max():.1f}, y {P[:, 3].min():.1f}-{P[:, 3].max():.1f} px; inliers fewest "
          f"{min(inl[1:])}, median {int(np.median(inl[1:]))}")


if __name__ == "__main__":
    main()
