"""The verses' faces at their own resolution in the upscaled composites (production log 69; human interventions 55;
decisions 35): LongCat made each face take at 1.25 to 2.4 times its crop (config/lipsync_verse/*.json "scale"), and
the composite (scripts/lipsync_faces.py) shrank it into the crop; the composite upscaled x2 (scripts/upscale_sources.py,
SeedVR2 7B sharp) is drawn from that shrunk copy. Here each face take is laid again over the upscaled composite at x2,
from the take itself: scaled to twice its crop (Lanczos) and moved by twice the composite's own shift for it, frame by
frame (its alpha file: comp_s<seed>_<face>_alpha.npz "shift"), as the composite laid it at 720p.
Where: the face's alpha in the composite (the same file), times where the composite still shows the take as it was
laid: the take laid at 720p as the composite laid it, against the composite itself (the cut's file, with its breath
puffs), the same within "agree" grey levels (mean of R, G, B, smoothed 1 px), none past "differ"; so the breath, the
fills, the painted boxes, a face laid in front and the base's own people keep the upscaled composite. The weight is
scaled to x2 (bilinear).
Faces back to front, as the composite lays them. Out: assets/gen/upscaled/lipsync/faces/<clip>/<stem>_faces.mp4 (every
frame, H.264 4:4:4 CRF 10) and _faces.json (per face: its scale, the mean weight laid); scripts/rough_cut.py takes the
_faces file for a verse when it is there.
Usage: .venv/bin/python -I scripts/face_detail.py [verse id ...]   (CPU)
"""
import json
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image
from scipy import ndimage

ROOT = Path(__file__).resolve().parents[1]
FACES = ROOT / "assets/gen/lipsync/faces"
UP = ROOT / json.load(open(ROOT / "config/upscale.json"))["dir"]
SEED = json.load(open(ROOT / "config/seeds.json"))["main"]
AGREE, DIFFER = 3.0, 8.0
F = 2
FPS = 25


def shifted(img, d):
    """scripts/lipsync_faces.py's shifted(): img moved by d px, its pixel at x + d landing on x, the edges repeated."""
    m = np.float32([[1, 0, d[0]], [0, 1, d[1]]])
    return cv2.warpAffine(img, m, (img.shape[1], img.shape[0]), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP,
                          borderMode=cv2.BORDER_REPLICATE)


def size(video):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                        "-of", "csv=p=0", str(video)], capture_output=True, text=True, check=True).stdout
    return tuple(int(x) for x in r.strip().split(",")[:2])


def reader(video):
    w, h = size(video)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(video), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(w * h * 3)
        if len(b) < w * h * 3:
            break
        yield np.frombuffer(b, np.uint8).reshape(h, w, 3)
    p.wait()


def weight(alpha, t1, c):
    """The take's weight at 720p: its alpha where the composite c still shows the take t1 as laid."""
    d = ndimage.gaussian_filter(np.abs(t1.astype(np.float32) - c.astype(np.float32)).mean(axis=2), 1.0)
    return alpha.astype(np.float32) * np.clip((DIFFER - d) / (DIFFER - AGREE), 0, 1)


def lay(c2, c, faces, i):
    """Frame i: the upscaled composite c2 with each face take laid at x2 over it; c is the 720p composite."""
    out = c2.astype(np.float32)
    for fc in faces:
        if i >= fc["n"]:
            continue
        x0, y0, x1, y1 = fc["crop"]
        w, h = x1 - x0, y1 - y0
        take = Image.fromarray(fc["take"][i])
        t1 = shifted(np.asarray(take.resize((w, h), Image.LANCZOS)), fc["shift"][i])
        wt = weight(fc["alpha"][i], t1, c[y0:y1, x0:x1])
        fc["laid"] += float(wt.mean())
        if not wt.any():
            continue
        t2 = shifted(np.asarray(take.resize((w * F, h * F), Image.LANCZOS)), fc["shift"][i] * F)
        w2 = cv2.resize(wt, (w * F, h * F), interpolation=cv2.INTER_LINEAR)[..., None]
        sl = (slice(y0 * F, y1 * F), slice(x0 * F, x1 * F))
        out[sl] = out[sl] * (1 - w2) + t2.astype(np.float32) * w2
    return np.clip(out + 0.5, 0, 255).astype(np.uint8)


def load_faces(cfg, out_dir):
    comp = cfg.get("comp", "comp")
    faces = []
    for face in cfg["faces"]:
        a = out_dir / f"{comp}_s{SEED}_{face['name']}_alpha.npz"
        if not a.exists():
            sys.exit(f"no alpha for {face['name']}: {a}")
        z = np.load(a)
        take = out_dir / f"{face['name']}_s{face.get('seed', SEED)}.mp4"
        frames = np.stack(list(reader(take)))
        assert list(z["crop"]) == list(face["crop"]), (a, z["crop"], face["crop"])
        faces.append({"name": face["name"], "crop": face["crop"], "scale": face.get("scale", 2), "alpha": z["alpha"],
                      "shift": z["shift"], "take": frames, "n": min(len(frames), len(z["alpha"])), "laid": 0.0})
    return faces


def main():
    rel = json.load(open(ROOT / "config/release.json"))
    vids = sorted({e["src"][6:] for e in rel["events"] if e["src"].startswith("verse:")})
    if len(sys.argv) > 1:
        vids = [v for v in vids if v in sys.argv[1:]]
    for vid in vids:
        cfg = json.load(open(ROOT / f"config/lipsync_verse/{vid}.json"))
        out_dir = FACES / cfg["out"]
        stem = "comp_s1225_puffs" if vid.endswith("_open") else "comp_s1225"  # scripts/rough_cut.py verse_file()
        c_path = out_dir / f"{stem}.mp4"
        c2_path = UP / c_path.relative_to(ROOT / "assets/gen").with_suffix(".mp4")
        dest = c2_path.with_name(f"{stem}_faces.mp4")
        if dest.exists():
            print(f"{vid}: exists, skipped", flush=True)
            continue
        if not c2_path.exists():
            print(f"{vid}: not upscaled yet ({c2_path.relative_to(ROOT)}), skipped", flush=True)
            continue
        faces = load_faces(cfg, out_dir)
        w2, h2 = size(c2_path)
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w2}x{h2}",
                                "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "10",
                                "-pix_fmt", "yuv444p", str(dest)], stdin=subprocess.PIPE)
        n = 0
        for i, (c, c2) in enumerate(zip(reader(c_path), reader(c2_path))):
            enc.stdin.write(lay(c2, c, faces, i).tobytes())
            n += 1
        enc.stdin.close()
        if enc.wait():
            sys.exit(f"{vid}: the encoder failed")
        rep = {"verse": vid, "composite": str(c_path.relative_to(ROOT)), "upscaled": str(c2_path.relative_to(ROOT)),
               "frames": n, "agree": AGREE, "differ": DIFFER,
               "faces": [{"name": f["name"], "scale": f["scale"], "mean weight": round(f["laid"] / max(1, f["n"]), 4)}
                         for f in faces]}
        dest.with_suffix(".json").write_text(json.dumps(rep, indent=1) + "\n")
        print(json.dumps(rep), flush=True)


if __name__ == "__main__":
    main()
