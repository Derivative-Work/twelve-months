"""The surfaces the cut's words go on (signs, the plaque, the stopwatch's screen, the banner, the calendar, the tag;
CLAUDE.md: "Words on screen come from code"), tracked through their clips.

The method is the series' (human interventions 41 pointed to it): Effective Immediately's scripts/track_display.py
and Ever Present's scripts/screen_comp.py track_register (read, not changed): every frame is registered to one
reference frame by ECC with a full homography on the grey image (cv2.findTransformECC, MOTION_HOMOGRAPHY), over the
object round the surface (its quad grown by "grow", 1.18 by default: the sign's frame, the watch's case and the hand
holding it), warm-started from the neighbouring frame; the surface's corners go through the same homography, so they
move, turn and tilt as the object's own edges do, with no outline fit to jitter and no drift (Ever Present's KLT and
rigid trackers drifted and warped: "still warping"). A fit that fails, correlates under "min_cc" (0.6) or jumps more
than 15% of the surface's size from its neighbour is dropped and interpolated; the corners are smoothed over time
(zero-lag Gaussian, sigma 1.5 frames).

config/surfaces.json gives each surface its clip (a key of config/picks.json "clips", or a take's name), the
reference frame, the surface's four corners on it (top-left, top-right, bottom-right, bottom-left, in the cut's
1280x720 pixels: the clip's 1280x736 less 8 rows top and bottom; "raw": the clip's own pixels, for a plate the cut
pans across in code) and the clip frames to cover ("range"); "exclude"
polygons (cut pixels, on the reference frame) leave out what moves on its own (a lantern swinging past); "fixed": the
corners as given in every frame (a still under a pan in code, a camera that holds).

Writes timing/surfaces/<name>.json ({"clip", "ref", "frames": {frame: quad}, "cc": {frame: ECC correlation},
"dropped": [frames]}) and review/m5/surfaces/<name>.jpg (the quad drawn on six frames).
Usage: .venv/bin/python -I scripts/track_surfaces.py [name ...]   (all when none)
"""
import glob
import json
import sys
from pathlib import Path

import cv2
import numpy as np
from scipy.ndimage import gaussian_filter1d

ROOT = Path(__file__).resolve().parents[1]
CFG = json.load(open(ROOT / "config/surfaces.json"))
OUT, REV = ROOT / "timing/surfaces", ROOT / "review/m5/surfaces"
PICKS = json.load(open(ROOT / "config/picks.json"))


def clip_path(name):
    name = PICKS["clips"].get(name, name)
    found = glob.glob(str(ROOT / f"assets/gen/clips/**/{name}.mp4"), recursive=True)
    if not found:
        sys.exit(f"no clip {name}")
    return found[0]


def frames(path, raw=False):
    """The clip's frames as the cut sees them (1280x720), or ("raw") in its own pixels: a plate the cut pans across."""
    cap, out = cv2.VideoCapture(path), []
    while True:
        ok, f = cap.read()
        if not ok:
            break
        if not raw:
            f = (cv2.resize(f, (1280, 736)) if f.shape[:2] != (736, 1280) else f)[8:728]
        out.append(f)
    return out


def proj(H, pts):
    return cv2.perspectiveTransform(np.float32(pts).reshape(-1, 1, 2), H.astype(np.float64)).reshape(-1, 2)


def track(fr, ref, quad, f0, f1, grow=1.18, min_cc=0.6, exclude=(), sigma=1.5):
    h, w = fr[0].shape[:2]
    q0 = np.float32(quad)
    c0 = q0.mean(0)
    big = c0 + (q0 - c0) * grow
    x0, y0 = int(max(big[:, 0].min() - 4, 0)), int(max(big[:, 1].min() - 4, 0))
    x1, y1 = int(min(big[:, 0].max() + 4, w)), int(min(big[:, 1].max() + 4, h))
    gray = {t: cv2.GaussianBlur(cv2.cvtColor(fr[t], cv2.COLOR_BGR2GRAY), (0, 0), 1.0).astype(np.float32)
            for t in range(f0, f1 + 1)}
    tmpl = gray[ref][y0:y1, x0:x1].copy()
    Tq, Tbig = q0 - np.float32([x0, y0]), big - np.float32([x0, y0])
    Tex = [np.float32(ex) - [x0, y0] for ex in exclude]
    size = float(np.linalg.norm(q0 - c0, axis=1).mean())
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 100, 1e-5)

    def align(t, H0):
        # the mask is on the input frame (OpenCV's inputMask): the object's predicted region there, less "exclude"
        mask = np.zeros((h, w), np.uint8)
        cv2.fillConvexPoly(mask, np.int32(np.round(proj(H0, Tbig))), 255)
        for ex in Tex:
            cv2.fillPoly(mask, [np.int32(np.round(proj(H0, ex)))], 0)
        try:
            cc, H = cv2.findTransformECC(tmpl, gray[t], H0.astype(np.float32).copy(), cv2.MOTION_HOMOGRAPHY, crit,
                                         mask, 5)
        except cv2.error:
            return None, 0.0
        if cc < min_cc or np.abs(proj(H, Tq) - proj(H0, Tq)).max() > 0.15 * size:
            return None, float(cc)
        return H, float(cc)

    T0 = np.array([[1, 0, x0], [0, 1, y0], [0, 0, 1]], np.float32)
    Hs, ccs = {}, {}
    Hs[ref], ccs[ref] = align(ref, T0)
    if Hs[ref] is None:
        Hs[ref] = T0
    for rng in (range(ref + 1, f1 + 1), range(ref - 1, f0 - 1, -1)):
        prev = Hs[ref]
        for t in rng:
            Hs[t], ccs[t] = align(t, prev)
            if Hs[t] is not None:
                prev = Hs[t]
    idx = np.arange(f0, f1 + 1)
    ok = np.array([Hs[t] is not None for t in idx])
    Q = np.full((len(idx), 4, 2), np.nan, np.float32)
    for j, t in enumerate(idx):
        if ok[j]:
            Q[j] = proj(Hs[t], Tq)
    for k in range(4):
        for d in range(2):
            Q[:, k, d] = np.interp(idx, idx[ok], Q[ok, k, d])
    Q = gaussian_filter1d(Q, sigma, axis=0, mode="nearest")
    return {int(t): Q[j] for j, t in enumerate(idx)}, ccs, [int(t) for t in idx[~ok]]


def main():
    names = sys.argv[1:] or list(CFG["surfaces"])
    OUT.mkdir(parents=True, exist_ok=True)
    REV.mkdir(parents=True, exist_ok=True)
    for name in names:
        s = CFG["surfaces"][name]
        path = clip_path(s["clip"])
        fr = frames(path, s.get("raw", False))
        ref = s["ref"]
        f0, f1 = s.get("range", [0, len(fr) - 1])
        f1 = min(f1, len(fr) - 1)
        if s.get("fixed"):
            Q, ccs, dropped = {t: np.float32(s["quad"]) for t in range(f0, f1 + 1)}, {}, []
        else:
            Q, ccs, dropped = track(fr, ref, s["quad"], f0, f1, s.get("grow", 1.18), s.get("min_cc", 0.6),
                                    s.get("exclude", []))
        arr = np.stack([Q[t] for t in sorted(Q)])
        jerk = np.linalg.norm(np.diff(arr, n=2, axis=0), axis=2) if len(arr) > 2 else np.zeros(1)
        rec = {"clip": Path(path).stem, "ref": ref, "frames": {t: Q[t].round(2).tolist() for t in sorted(Q)},
               "cc": {t: round(c, 4) for t, c in sorted(ccs.items())}, "dropped": dropped,
               "jerk_p95_px": round(float(np.percentile(jerk, 95)), 3)}
        (OUT / f"{name}.json").write_text(json.dumps(rec) + "\n")
        tiles = []
        for k in np.linspace(f0, f1, 6).round().astype(int):
            im = fr[k].copy()
            cv2.polylines(im, [np.int32(np.round(Q[int(k)] * 16))], True, (0, 255, 255), 1, cv2.LINE_AA, 4)
            cv2.putText(im, f"{name} {k}", (8, 24), 0, 0.7, (0, 255, 255), 2)
            tiles.append(cv2.resize(im, (640, 360)))
        cv2.imwrite(str(REV / f"{name}.jpg"), np.vstack([np.hstack(tiles[j:j + 2]) for j in range(0, 6, 2)]),
                    [cv2.IMWRITE_JPEG_QUALITY, 85])
        cc = [c for c in ccs.values() if c]
        print(f"{name}: {Path(path).name} frames {f0}-{f1}, ref {ref}; ECC cc min {min(cc, default=1):.3f} "
              f"median {np.median(cc) if cc else 1:.3f}; dropped {len(dropped)}; corner jerk p95 {rec['jerk_p95_px']} px")


if __name__ == "__main__":
    main()
