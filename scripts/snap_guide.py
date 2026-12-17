"""Snap guides (production log 41): the human's own hand, filmed snapping (human interventions 33), as the motion of a
caroler's snapping hand. Only its edges are used, moved onto his raised hand and retimed so that each snap lands on a
snap of the song, as the guide of LTX-2.3's union-control IC-LoRA (scripts/ltx_take.py, a face's "guide"), which
steers only the hand (an attention mask); his face and body come from the start frame (scripts/snap_start.py) and the
prompt. The footage stays in assets/human/<ref>/ (git-ignored: it is large). Two clips (REFS): snap_ref, the back of
the hand at the chest, whose angle was too far from a raised hand to guide one (the human's call); and snap_ref2, the
refilm, the hand raised toward the camera, as a listener sees a raised snap. The first greyed out the human's face for
SAM, which clipped the hand by the chin; the human doesn't need the face hidden (human interventions 33), so the
second gives SAM whole frames. The face itself never reaches the video: only the hand's edges and matte do.

  prep   --ref <ref>: decode the clip (540x960, its own frame times), find the face in each frame (OpenCV's YuNet),
         and write the frames from the ref's start for SAM: snap_ref without its top rows and with the face greyed
         out in an oval (--keep-hand, the second pass: nothing greyed near the first pass's hand); snap_ref2 whole
  hand   --ref <ref>: (GPU, inside scripts/comfy_batch.sh) SAM 3.1 finds the hand ("hand") -> hand_mattes.npz
  build  --config config/lipsync_verse/<id>.json --face <name>: (the face's guide names its ref) steadies the clip on
         the chalkboard behind the human, finds the snaps (the hand's fastest motion), maps them onto the clip's snaps
         (timing/snaps.json) and writes <out>/<face>_guide.mp4 (edges) and <out>/<face>_guide_mask.mp4 (where the
         guide holds), <out>/<face>_guide_first.png (the human's hand placed as in the guide's first frame, RGBA,
         for scripts/snap_start.py paste) and review/m4/snap_guide_<id>.jpg

  .venv/bin/python -I scripts/snap_guide.py prep --ref snap_ref2
  scripts/comfy_batch.sh <name> '.venv/bin/python -I scripts/snap_guide.py hand --ref snap_ref2'
  .venv/bin/python -I scripts/snap_guide.py build --config config/lipsync_verse/v08_open.json --face chatgpt_snap_g
"""
import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import cv2
import numpy as np
from PIL import Image
from scipy import ndimage
from scipy.signal import find_peaks

sys.path.insert(0, str(Path(__file__).parent))

HUMAN = Path("assets/human")
# per clip: start (s, the first frame given to SAM), below (rows above it are cut), grey (the face: "oval" or none),
# board (where the steadying looks: fixed rects y0, y1, x0, x1, or the rows above "board_rows" without the head and
# hand), ref_t (the frame the others are laid on), snap_rows (the rows whose motion finds the snaps), after (s),
# union (the hand is every object SAM found: in snap_ref2 it split the hand in two for the first second)
REFS = {
    "snap_ref": dict(clip="20261216_083855-clean.mp4", start=5.0, below=200, grey="oval",
                     board=[(0, 300, 360, 540), (0, 300, 0, 60)], ref_t=6.3, snap_rows=(300, 960), after=6.0),
    "snap_ref2": dict(clip="20261216_090807-clean.mp4", start=2.0, below=0, grey=None, board_rows=450, ref_t=4.0,
                      snap_rows=(150, 800), after=2.5, union=True),
}
W, H = 540, 960
YUNET = Path.home() / "ComfyUI/models/detection/face_detection_yunet_2023mar.onnx"  # OpenCV's face detector
KEEP = 30        # px round the first pass's hand never greyed in the second
FPS = 25


def prep(ref, keep_hand=False):
    R, SRC = REFS[ref], HUMAN / ref
    CLIP, BELOW = SRC / R["clip"], R["below"]
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(CLIP), "-vf", f"scale={W}:{H}", "-fps_mode", "passthrough",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    F = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    pts = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "frame=pts_time", "-of",
                          "csv=p=0", str(CLIP)], capture_output=True, text=True, check=True).stdout
    t = np.array([float(x.strip().rstrip(",")) for x in pts.splitlines() if x.strip()])
    assert len(t) == len(F), (len(t), len(F))
    np.save(SRC / "frames_540.npy", F)
    np.save(SRC / "pts.npy", t)
    i0 = int(np.searchsorted(t, R["start"]))
    det = cv2.FaceDetectorYN.create(str(YUNET), "", (W, H), 0.6 if R["grey"] else 0.3)
    boxes, last = [], None
    near = None
    if keep_hand:  # the second pass: nothing greyed within KEEP px of the hand SAM found in the first
        z = np.load(SRC / "hand_mattes_pass1.npz")
        hm1 = np.unpackbits(z["masks"], axis=-1, count=int(z["shape"][-1])).astype(bool).reshape(tuple(z["shape"]))
        near = hm1[int(np.argmax(hm1.sum(axis=(1, 2, 3))))]
        disk = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * KEEP + 1, 2 * KEEP + 1))
    with tempfile.TemporaryDirectory() as tmp:
        for k, i in enumerate(range(i0, len(F))):
            img = np.ascontiguousarray(F[i]).copy()
            _, fs = det.detect(cv2.cvtColor(img, cv2.COLOR_RGB2BGR))
            if fs is not None and len(fs):
                last = fs[int(np.argmax(fs[:, 2] * fs[:, 3]))][:4]
            assert last is not None, f"no face found by frame {i}"
            x, y, bw, bh = last  # the face greyed out in an oval, chin and jaw included (rows above BELOW are cut);
            # the first pass's box clipped the fingertips where the hand came up by the chin (human interventions 33)
            oval = np.zeros((H, W), np.uint8)
            if R["grey"] == "oval":
                cv2.ellipse(oval, (int(x + bw / 2), int(y + 0.55 * bh)), (int(0.62 * bw), int(0.68 * bh)), 0, 0, 360, 1, -1)
            if near is not None:
                keep = np.zeros((H, W), np.uint8)
                keep[BELOW:] = cv2.dilate(near[k].astype(np.uint8), disk)
                oval &= 1 - keep
            img[oval > 0] = 128
            boxes.append([float(v) for v in last])
            Image.fromarray(img[BELOW:]).save(f"{tmp}/{k:04d}.png")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", f"{tmp}/%04d.png", "-c:v", "libx264",
                        "-crf", "14", "-pix_fmt", "yuv420p", str(SRC / "hand_in.mp4")], check=True)
    json.dump({"ref": ref, "first": i0, "count": len(F) - i0, "below": BELOW, "face_boxes": boxes},
              open(SRC / "hand_in.json", "w"))
    print(f"{len(F)} frames, {t[-1]:.2f} s; hand_in.mp4: frames {i0}-{len(F) - 1}, rows {BELOW}-{H}")


def hand(ref):
    import comfy_client as cc
    import lipsync_faces as lf
    import lipsync_test as lt
    SRC = HUMAN / ref
    tag = ref.replace("_", "")
    video = lt.stage_input(SRC / "hand_in.mp4", f"tm_{tag}_hand_in.mp4")
    outputs, secs = cc.run(lf.prop_graph(video, f"tm/{tag}/hand", ["hand"], 2), timeout=3600)
    objs = []
    with tempfile.TemporaryDirectory() as tmp:
        for k in range(2):
            ims = outputs.get(f"s0_{k}", {}).get("images", [])
            if ims:
                m = np.stack([np.asarray(Image.open(cc.download(im, Path(tmp) / f"{k}_{i}.png")).convert("L")) > 127
                              for i, im in enumerate(ims)])
                if m.any():
                    objs.append(m)
    m = np.stack(objs)
    np.savez_compressed(SRC / "hand_mattes.npz", masks=np.packbits(m, axis=-1), shape=np.array(m.shape))
    print(f"hand mattes: {m.shape}, area per object {[int(x.sum() / m.shape[1]) for x in m]} px a frame ({secs:.1f} s)")


def steady(F, t, R, hm, i0, boxes):
    """Per frame, the similarity that lays it on the reference frame (ref_t), from features on the chalkboard
    behind the human (AKAZE, matched with a ratio test, RANSAC): fixed rects beside the head, or every row above
    board_rows but the head (its YuNet box, widened) and the hand (its matte, widened)."""
    def board(i):
        mask = np.zeros((H, W), np.uint8)
        if "board" in R:
            for y0, y1, x0, x1 in R["board"]:
                mask[y0:y1, x0:x1] = 255
            return mask
        mask[:R["board_rows"]] = 255
        k = min(max(i - i0, 0), len(boxes) - 1)
        x, y, bw, bh = boxes[k]
        mask[max(0, int(y - 0.6 * bh)):int(y + 1.5 * bh), max(0, int(x - 0.35 * bw)):int(x + 1.35 * bw)] = 0
        full = np.zeros((H, W), np.uint8)
        full[R["below"]:] = hm[k]
        mask[cv2.dilate(full, np.ones((61, 61), np.uint8)) > 0] = 0
        return mask
    ak = cv2.AKAZE_create(threshold=0.0005)
    clahe = cv2.createCLAHE(2.0, (8, 8))
    gray = lambda i: clahe.apply(cv2.cvtColor(np.ascontiguousarray(F[i]), cv2.COLOR_RGB2GRAY))
    ref = int(np.searchsorted(t, R["ref_t"]))
    kr, dr = ak.detectAndCompute(gray(ref), board(ref))
    bf = cv2.BFMatcher(cv2.NORM_HAMMING)
    A = np.tile(np.array([[1, 0, 0], [0, 1, 0]], np.float32), (len(F), 1, 1))
    good = np.zeros(len(F), int)
    for i in range(len(F)):
        k, d = ak.detectAndCompute(gray(i), board(i))
        if d is None or len(k) < 8:
            A[i] = A[i - 1] if i else A[i]
            continue
        ms = [m for m, n in (p for p in bf.knnMatch(d, dr, k=2) if len(p) == 2) if m.distance < 0.8 * n.distance]
        if len(ms) < 8:
            A[i] = A[i - 1] if i else A[i]
            continue
        src = np.float32([k[m.queryIdx].pt for m in ms])
        dst = np.float32([kr[m.trainIdx].pt for m in ms])
        M, inl = cv2.estimateAffinePartial2D(src, dst, method=cv2.RANSAC, ransacReprojThreshold=3.0)
        if M is None or inl.sum() < 8:
            A[i] = A[i - 1] if i else A[i]
            continue
        A[i], good[i] = M, int(inl.sum())
    return A, good


def snaps(F, t, i0, R):
    """The snaps: the peaks of the fastest motion round the hand (the 95th percentile of the optical flow over the
    ref's snap_rows at half size, histogram-equalised), at least 12 frames (0.4 s) apart. The flick blurs the hand, so
    its matte goes soft on exactly those frames: a signal inside the matte missed most snaps."""
    r0, r1 = R["snap_rows"]
    g = [cv2.equalizeHist(cv2.cvtColor(np.ascontiguousarray(F[i, r0:r1:2, ::2]), cv2.COLOR_RGB2GRAY))
         for i in range(len(F))]
    sig = np.zeros(len(F))
    for i in range(max(1, i0), len(F)):
        fl = cv2.calcOpticalFlowFarneback(g[i - 1], g[i], None, 0.5, 3, 15, 3, 5, 1.2, 0)
        sig[i] = np.percentile(np.linalg.norm(fl, axis=2), 95)
    pk, _ = find_peaks(sig, distance=12, prominence=3)
    return pk[t[pk] > R["after"]], sig


def wmask(m, A, below):
    """A matte of the rows below `below`, steadied by A (a whole-frame transform)."""
    full = np.zeros((H, W), np.uint8)
    full[below:] = m
    return cv2.warpAffine(full, A, (W, H), flags=cv2.INTER_NEAREST)[below:] > 0


def edges(img, mk):
    """The hand's edges and outline (white on black), from the steadied frame and its matte."""
    g = cv2.createCLAHE(3.0, (8, 8)).apply(cv2.cvtColor(img, cv2.COLOR_RGB2GRAY))
    e = cv2.Canny(cv2.GaussianBlur(g, (5, 5), 1.2), 30, 90)
    e[~ndimage.binary_dilation(mk, iterations=2)] = 0
    out = np.zeros_like(e)
    cs, _ = cv2.findContours(mk.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    cv2.drawContours(out, cs, -1, 255, 2)
    return np.maximum(e, out)


def build(config, face):
    cfg = json.load(open(config))
    f = [x for x in cfg["faces"] if x["name"] == face][0]
    g = f["guide"]
    cid = cfg["clip"]["id"]
    out = Path("assets/gen/lipsync/faces") / cfg["out"]
    out.mkdir(parents=True, exist_ok=True)  # a new plate's clip: no base made there yet
    x0, y0, x1, y1 = f["crop"]
    s = f.get("scale", 2)
    w, h = int(round((x1 - x0) * s)), int(round((y1 - y0) * s))
    n = int(round((cfg["clip"]["end"] - cfg["clip"]["start"]) * FPS))
    n = -(-(n - 1) // 8) * 8 + 1
    ref = g.get("ref", "snap_ref")
    R, SRC = REFS[ref], HUMAN / ref
    BELOW = R["below"]
    F = np.load(SRC / "frames_540.npy", mmap_mode="r")
    t = np.load(SRC / "pts.npy")
    info = json.load(open(SRC / "hand_in.json"))
    i0 = info["first"]
    z = np.load(SRC / "hand_mattes.npz")
    hm = np.unpackbits(z["masks"], axis=-1, count=int(z["shape"][-1])).astype(bool).reshape(tuple(z["shape"]))
    if R.get("union"):  # every object, but in each frame only the largest piece (the second object left scraps)
        hm = hm.any(axis=0)
        for k in range(len(hm)):
            lab, nl = ndimage.label(hm[k])
            if nl > 1:
                hm[k] = lab == 1 + int(np.argmax(ndimage.sum(hm[k], lab, range(1, nl + 1))))
    else:
        hm = hm[int(np.argmax(hm.sum(axis=(1, 2, 3))))]  # the largest object
    A, good = steady(F, t, R, hm, i0, info["face_boxes"])
    print(f"steadied on the chalkboard: inliers median {int(np.median(good[i0:]))}, fewest {int(good[i0:].min())}")
    pk, sig = snaps(F, t, i0, R)
    S = t[pk]
    print(f"snaps found: {len(S)}: " + " ".join(f"{x:.2f}" for x in S))
    hits = json.load(open("timing/snaps.json"))["clips"][cid]
    Hh = np.array(hits) - cfg["clip"]["start"]
    k0 = g.get("from_snap", 1)
    Sx = S[k0:k0 + len(Hh)]
    assert len(Sx) == len(Hh), f"{len(S)} snaps found, {len(Hh)} needed from snap {k0}"
    # the source time for each target frame: before the first snap the pose "lead" s before it, held; after the last
    # snap real time; between snaps each cycle stretched or squeezed so that every snap lands on its hit
    tau = np.arange(n) / FPS
    sig_t = np.interp(tau, Hh, Sx)
    sig_t = np.where(tau < Hh[0], Sx[0] - np.minimum(Hh[0] - tau, g.get("lead", 0.25)), sig_t)  # the pose held
    sig_t = np.where(tau > Hh[-1], Sx[-1] + (tau - Hh[-1]), sig_t)
    src = np.clip(np.searchsorted(t, sig_t), i0, len(F) - 1)
    # where the hand goes: the human's hand's centre and size over the snaps, onto the face's "hand" (crop px:
    # centre x, y and size), turned by "angle" degrees
    cen, siz = [], []
    for i in sorted(set(src.tolist())):  # every frame the guide uses, but those whose matte the flick's blur emptied
        mk = wmask(hm[i - i0], A[i], BELOW)
        if mk.sum() > 2000:
            ys, xs = np.nonzero(mk)
            cen.append((xs.mean(), ys.mean()))
            siz.append(np.sqrt(mk.sum()))
    cu, su = np.median(cen, axis=0), float(np.median(siz))
    tx, ty, ts = g["hand"]
    M = cv2.getRotationMatrix2D((float(cu[0]), float(cu[1])), g.get("angle", 0.0), ts / su)
    M[:, 2] += (tx - cu[0], ty - cu[1])
    ramp_a, ramp_b = g.get("ramp", [0, 24])
    # "hold" (frames): the hand's slow drift taken out, its snapping kept: the matte's centre per guide frame, smoothed
    # by a Gaussian of that many frames, and each frame shifted back by how far that has moved since frame 0 (so the
    # start frame's hand is where it was). The human's hand sank about 25 px over verse 8's guide; LTX-2.3, held to
    # it, pushed in on him instead (21-31% by the end), and a last frame guided back to the start (ltx_take.py "end")
    # would fight a hand that has moved.
    drift = np.zeros((n, 2))
    if g.get("hold"):
        cj = np.full((n, 2), np.nan)
        for j in range(n):
            i = int(src[j])
            mk = wmask(hm[i - i0], A[i], BELOW)
            if mk.sum() > 2000:
                ys, xs = np.nonzero(mk)
                cj[j] = xs.mean(), ys.mean()
        ok = ~np.isnan(cj[:, 0])
        cj = np.stack([np.interp(np.arange(n), np.nonzero(ok)[0], cj[ok, k]) for k in range(2)], 1)
        sm = ndimage.gaussian_filter1d(cj, g["hold"], axis=0, mode="nearest")
        drift = (sm - sm[0]) @ M[:, :2].T  # in the crop's px
        print(f"hold: the hand's slow drift taken out, at most {np.abs(drift).max(0).round(1).tolist()} px (x, y)")
    guide = np.zeros((n, h, w), np.uint8)
    gmask = np.zeros((n, h, w), np.uint8)
    for j in range(n):
        i = int(src[j])
        img = cv2.warpAffine(np.ascontiguousarray(F[i]), A[i], (W, H))[BELOW:]
        mk = wmask(hm[i - i0], A[i], BELOW)
        e = edges(img, mk)
        Mj = M.copy()
        Mj[:, 2] -= drift[j]
        guide[j] = cv2.warpAffine(e, Mj, (w, h))
        if j == 0:  # the human's hand as the guide places it, for the start frame (scripts/snap_start.py paste)
            a = cv2.warpAffine(mk.astype(np.uint8) * 255, M, (w, h), flags=cv2.INTER_LINEAR)
            Image.fromarray(np.dstack([cv2.warpAffine(img, M, (w, h), flags=cv2.INTER_AREA), a])).save(
                out / f"{face}_guide_first.png")
        m2 = cv2.warpAffine(mk.astype(np.uint8) * 255, Mj, (w, h))
        m2 = cv2.GaussianBlur(cv2.dilate(m2, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25))), (0, 0), 4)
        r = np.clip((j - ramp_a) / max(1, ramp_b - ramp_a), 0, 1)  # from the start frame's hand into the guide's
        gmask[j] = (m2 * r).astype(np.uint8)
    for name, arr in (("guide", guide), ("guide_mask", gmask)):
        dest = out / f"{face}_{name}.mp4"
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{w}x{h}",
                              "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "10", "-pix_fmt", "yuv420p",
                              str(dest)], stdin=subprocess.PIPE)
        p.communicate(arr.tobytes())
        print(f"{dest}: {n} frames {w}x{h}")
    # a sheet: the start frame with the guide over it, round the first three hits
    # (before the start frame is made from the guide's first hand, its paste, or else the plate's crop)
    st_path = f.get("start") or next((q for q in (Path("assets/gen/snap_start") / f"{face}_paste.png",
                                                  Path("assets/gen/snap_start") / f"{cid}_crop.png") if q.exists()))
    st = np.asarray(Image.open(st_path).convert("RGB").resize((w, h)), np.float32)
    hf = np.round(Hh * FPS).astype(int)
    tiles = []
    for j in [x for c in hf[:3] for x in range(c - 3, c + 4)]:
        im = st * (1 - 0.35 * gmask[j][..., None] / 255)
        im[guide[j] > 0] = (255, 255, 0)
        tiles.append(cv2.resize(im.astype(np.uint8), (w // 3, h // 3)))
    rows = [np.concatenate(tiles[k:k + 7], 1) for k in range(0, len(tiles), 7)]
    Image.fromarray(np.concatenate(rows, 0)).save(f"review/m4/snap_guide_{cid}.jpg", quality=86)
    json.dump({"snaps_found": [round(float(x), 3) for x in S], "snaps_used": [round(float(x), 3) for x in Sx],
               "ref": ref, "hits": [round(float(x), 3) for x in Hh], "source_frame": src.tolist(), "hand_centre": cu.tolist(),
               "hand_size": su, "transform": M.tolist(),
               "hold_drift_max": np.abs(drift).max(0).round(2).tolist()}, open(out / f"{face}_guide.json", "w"), indent=1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("step", choices=["prep", "hand", "build"])
    ap.add_argument("--config")
    ap.add_argument("--face")
    ap.add_argument("--ref", choices=list(REFS), default="snap_ref2")
    ap.add_argument("--keep-hand", action="store_true", help="prep: the second pass, round the first pass's hand")
    a = ap.parse_args()
    {"prep": lambda: prep(a.ref, a.keep_hand), "hand": lambda: hand(a.ref),
     "build": lambda: build(a.config, a.face)}[a.step]()


if __name__ == "__main__":
    main()
