"""The upscaled sources reviewed (production log 70; decisions 35): what the agent looks at before the 1440p render.

For each source of scripts/upscale_sources.py (its assets/gen/upscaled/<path>.json), the middle frame of each of its
pieces, upscaled, against the same frame scaled x2 with Lanczos:
- detail: the high-frequency energy (the frame less a 3-px blur), upscaled over Lanczos;
- marks: where the upscaler drew strong edges on what the source shows flat (local deviation under 2 grey levels in
  the Lanczos frame, over 10 in the upscaled one, in blobs of 300 px or more at x2): letter-like marks on a blank
  surface would break "words on screen come from code"; the largest such blob of each source is cropped;
- faces: for a lip-synced verse, each face's head (the top of its crop in config/lipsync_verse/<id>.json), Lanczos |
  upscaled at 100%.
Out: review/m6/upscale_sources/review.md (a row a source), marks/<source>.jpg (the flagged crops, Lanczos | upscaled),
faces/<verse>.jpg.
Usage: .venv/bin/python -I scripts/upscale_review.py   (CPU)
"""
import json
import subprocess
from pathlib import Path

import cv2
import numpy as np
from scipy import ndimage

ROOT = Path(__file__).resolve().parents[1]
UP = ROOT / json.load(open(ROOT / "config/upscale.json"))["dir"]
OUT = ROOT / "review/m6/upscale_sources"
F = 2


def frame(video, k, w, h):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-vf", f"select=eq(n\\,{k})", "-vsync", "0",
                        "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.uint8).reshape(h, w, 3)


def local_std(g, r=3):
    m = cv2.blur(g, (2 * r + 1, 2 * r + 1))
    return np.sqrt(np.maximum(cv2.blur(g * g, (2 * r + 1, 2 * r + 1)) - m * m, 0))


def hf(g):
    return np.abs(g - cv2.GaussianBlur(g, (0, 0), 3)).mean()


def label(img, text):
    img = img.copy()
    cv2.putText(img, text, (8, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 4, cv2.LINE_AA)
    cv2.putText(img, text, (8, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 1, cv2.LINE_AA)
    return img


def main():
    (OUT / "marks").mkdir(parents=True, exist_ok=True)
    (OUT / "faces").mkdir(parents=True, exist_ok=True)
    rows = []
    verses = {json.load(open(p))["out"]: p.stem for p in (ROOT / "config/lipsync_verse").glob("v*.json")}
    for side in sorted(UP.rglob("*.json")):
        if "_frames" in side.parts or "_probe" in side.parts:
            continue
        e = json.loads(side.read_text())
        key = str(side.relative_to(UP).with_suffix(""))
        if e["kind"] == "still":
            continue
        w, h = e["size"]
        up = side.with_suffix(".mp4")
        gains, marks, best = [], 0, None
        for a, b in e["pieces"]:
            k = (a + b) // 2
            src = frame(ROOT / e["file"], k, w, h)
            u = frame(up, k, w * F, h * F)
            lz = cv2.resize(src, (w * F, h * F), interpolation=cv2.INTER_LANCZOS4)
            gl, gu = (cv2.cvtColor(x, cv2.COLOR_BGR2GRAY).astype(np.float32) for x in (lz, u))
            gains.append(hf(gu) / max(hf(gl), 1e-3))
            new = (local_std(gl) < 2) & (local_std(gu) > 10)
            lab, n = ndimage.label(ndimage.binary_closing(new, iterations=2))
            if n:
                sizes = ndimage.sum(np.ones_like(gl), lab, range(1, n + 1))
                big = np.nonzero(sizes >= 300)[0]
                marks += len(big)
                if len(big):
                    j = int(big[np.argmax(sizes[big])]) + 1
                    if best is None or sizes[j - 1] > best[0]:
                        ys, xs = np.nonzero(lab == j)
                        best = (sizes[j - 1], k, int(xs.mean()), int(ys.mean()), lz, u)
            if key.startswith("lipsync/") and k == (e["pieces"][len(e["pieces"]) // 2][0] +
                                                      e["pieces"][len(e["pieces"]) // 2][1]) // 2:
                out_dir = key.split("lipsync/faces/")[1].rsplit("/", 1)[0]
                vid = verses.get(out_dir)
                if vid:
                    cfg = json.load(open(ROOT / f"config/lipsync_verse/{vid}.json"))
                    tiles = []
                    for fc in cfg["faces"]:
                        x0, y0, x1, y1 = (v * F for v in fc["crop"])
                        side_ = min(x1 - x0, 560)
                        cx = (x0 + x1) // 2
                        xa = max(0, min(w * F - side_, cx - side_ // 2))
                        ya = y0
                        tiles.append(np.hstack([label(lz[ya:ya + side_, xa:xa + side_], f"{fc['name']} Lanczos"),
                                                label(u[ya:ya + side_, xa:xa + side_], f"{e['model']} f{k}")]))
                    wmax = max(t.shape[1] for t in tiles)
                    tiles = [np.pad(t, ((0, 0), (0, wmax - t.shape[1]), (0, 0))) for t in tiles]
                    cv2.imwrite(str(OUT / "faces" / f"{vid}.jpg"), np.vstack(tiles), [cv2.IMWRITE_JPEG_QUALITY, 90])
        if best:
            _, k, cx, cy, lz, u = best
            x0 = max(0, min(w * F - 640, cx - 320))
            y0 = max(0, min(h * F - 400, cy - 200))
            cv2.imwrite(str(OUT / "marks" / f"{key.replace('/', '__')}.jpg"),
                        np.hstack([label(lz[y0:y0 + 400, x0:x0 + 640], f"Lanczos f{k}"),
                                   label(u[y0:y0 + 400, x0:x0 + 640], e["model"])]), [cv2.IMWRITE_JPEG_QUALITY, 90])
        rows.append((key, e["model"], len(e["pieces"]), round(float(np.mean(gains)), 2), marks))
        print(rows[-1], flush=True)
    md = ["# The upscaled sources reviewed", "",
          "`scripts/upscale_review.py`: per source, the middle frame of each piece upscaled against Lanczos x2. Detail: "
          "high-frequency energy over Lanczos's. Marks: blobs of 300 px or more (at x2) where the upscaler drew strong "
          "edges on what the source shows flat; the largest of each source in `marks/`. Faces: `faces/<verse>.jpg`.",
          "", "| Source | Model | Pieces | Detail | Marks |", "| --- | --- | --- | --- | --- |"]
    md += [f"| {k} | {m} | {p} | x{g} | {n} |" for k, m, p, g, n in rows]
    (OUT / "review.md").write_text("\n".join(md) + "\n")


if __name__ == "__main__":
    main()
