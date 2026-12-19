"""Every source the release's picture reads, upscaled x2 with SeedVR2 before any effect, so that the 1440p release is cut
from them (production log 68; human interventions 55: "go ahead with your recommendation"; decisions 35).

Which frames: the cut's own (config/release.json, through scripts/rough_cut.py): each source's frames the cut shows,
in runs (gaps of up to "join" frames filled), widened by "margin" frames each side and cut into pieces of "segment"
frames that overlap by "overlap" frames, cross-faded where they overlap. A clean loop's source is its pick (the loop's
clean ranges), so the loop is made again from the upscaled pick; a freeze is its one frame; a still is one frame.
Which model (config/upscale.json): the 7B "sharp" model, closer to its source, for every source (production log 72;
decisions 36). The 3B (the sharper on branches, siding, the lanterns' wires, window bars: production log 67) was the
default for the sets and the B-roll until it drew letters into a cap's badge and a door's grime and a print into the
shirt's sweat; the 7B, as fast (the VAE takes most of the time), left them as they were. Its 3B files are in
archive/upscaled/3b/ (and 3b_kept/, those scripts/upscale_keep.py had mended).
The graph: ComfyUI's own nodes in the graph of its template "Upscale Video (SeedVR2 3B Int8)", as in
scripts/upscale_test.py, with the VAE's tiles and the temporal chunks' overlap from the config.
Out, beside the source's path under assets/gen/ (renders/ for files the cut makes): assets/gen/upscaled/<path>.mp4,
every frame of the source at x2 (those the cut never shows scaled with Lanczos), H.264 4:4:4 at the config's CRF, or
<path>.png for a still; <path>.json lists the runs, the model and the seconds. The PNGs SeedVR2 made are moved (not
copied) out of ComfyUI's output folder into assets/gen/upscaled/_frames/<key>/<model>/<first>_<last>/<frame>.png,
one folder a piece. Resumable: a source whose .mp4 exists is skipped, and a piece whose PNGs are all there is not run
again.

Usage: .venv/bin/python -I scripts/upscale_sources.py [--list] [--probe] [--only <path part> ...] [--model <model>]
       [--no-assemble]
       (inside scripts/comfy_batch.sh; --list needs no server)
"""
import argparse
import json
import math
import subprocess
import sys
import time
import uuid
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import comfy_client as cc  # noqa: E402

CFG = json.load(open(ROOT / "config/upscale.json"))
SEED = json.load(open(ROOT / "config/seeds.json"))["main"]
OUT = ROOT / CFG["dir"]
COMFY_OUT = Path.home() / "ComfyUI/output"
FPS = 25
F = CFG["factor"]


def rel(path):
    """A source's path under assets/gen/ (or renders/), without its suffix: its name here."""
    p = Path(path).resolve().relative_to(ROOT)
    parts = p.parts[2:] if p.parts[:2] == ("assets", "gen") else p.parts
    return str(Path(*parts).with_suffix(""))


def model_for(key):
    return "7b_sharp" if any(key.startswith(p) for p in CFG["7b_sharp"]) else CFG["default"]


def count(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
                        "stream=width,height,nb_read_packets", "-of", "csv=p=0", str(path)],
                       capture_output=True, text=True, check=True)
    w, h, n = map(int, r.stdout.strip().split(","))
    return w, h, n


def plan():
    """{key: {"file", "kind" (clip|still), "frames": the cut's, "n", "size", "model"}} from the release's cut."""
    argv = sys.argv
    sys.argv = [argv[0], "release"]
    import rough_cut as rc  # reads config/release.json at import
    sys.argv = argv
    evs = rc.CFG["events"]
    starts = [rc.frame(e["t"]) for e in evs] + [rc.frame(rc.CFG["end"])]
    srcs = {}
    for i, ev in enumerate(evs):
        n = starts[i + 1] - starts[i]
        s = ev["src"]
        if s == "slate":
            continue
        if s.startswith("verse:"):
            kind, f, inp, _, _ = rc.resolve(ev)
            want = ([rc.clip_frame(inp, 0)] if kind == "freeze" else [rc.clip_frame(inp, k) for k in range(n)])
            loop, kind = False, "clip"
        else:
            src = rc.CFG["sources"][s]
            if "still" in src:
                f, kind, want, loop = ROOT / src["still"], "still", [0], False
            elif "clean" in src:
                f, kind, loop = rc.pick_file(src["pick"])[0], "clip", False
                want = [x for a, b in src["clean"] for x in range(a, b)]
            else:
                f, kind = rc.pick_file(src["pick"])[0], "clip"
                inp, sp, loop = ev.get("in", src.get("in", 0)), src.get("speed", 1), bool(src.get("loop"))
                if "pan" in src:
                    want = list(range(n))
                else:
                    want = [rc.clip_frame(inp, k, sp) for k in range(n)]
        key = rel(f)
        e = srcs.setdefault(key, {"file": str(Path(f).resolve()), "kind": kind, "frames": set(), "loop": False,
                                  "model": model_for(key), "events": []})
        e["frames"].update(want)
        e["loop"] |= loop
        e["events"].append(ev["tm"])
    for key, e in srcs.items():
        if e["kind"] == "still":
            im = cv2.imread(e["file"])
            e["size"], e["n"] = [im.shape[1], im.shape[0]], 1
        else:
            w, h, n = count(e["file"])
            e["size"], e["n"] = [w, h], n
        e["frames"] = sorted({x % e["n"] if e["loop"] else min(x, e["n"] - 1) for x in e["frames"]})
        e["pieces"] = pieces(e["frames"], e["n"])
    return srcs


def pieces(frames, n):
    """Runs of the frames (gaps up to "join" filled), widened by "margin", cut into overlapping pieces: [(a, b)], b
    inclusive."""
    runs = []
    for x in frames:
        if runs and x - runs[-1][1] <= CFG["join"] + 1:
            runs[-1][1] = x
        else:
            runs.append([x, x])
    out = []
    seg, ov = CFG["segment"], CFG["overlap"]
    for a, b in runs:
        a, b = max(0, a - CFG["margin"]), min(n - 1, b + CFG["margin"])
        if b - a + 1 <= seg:
            out.append((a, b))
            continue
        k = math.ceil((b - a + 1 - ov) / (seg - ov))
        step = (b - a + 1 - ov) / k  # k pieces, each step + ov long (at most seg)
        for j in range(k):
            pa = a + round(j * step)
            pb = min(b, a + round((j + 1) * step) + ov - 1)
            out.append((pa, pb))
    return out


def upload(path):
    boundary = uuid.uuid4().hex
    body = (f"--{boundary}\r\nContent-Disposition: form-data; name=\"image\"; filename=\"{path.name}\"\r\n"
            f"Content-Type: video/x-matroska\r\n\r\n").encode() + path.read_bytes() + \
        (f"\r\n--{boundary}\r\nContent-Disposition: form-data; name=\"overwrite\"\r\n\r\ntrue\r\n"
         f"--{boundary}--\r\n").encode()
    return json.loads(cc._req("/upload/image", body, {"Content-Type": f"multipart/form-data; boundary={boundary}"}))["name"]


def graph(video, model, prefix):
    t = CFG["vae_tile"]
    return {
        "1": {"class_type": "LoadVideo", "inputs": {"file": video}},
        "2": {"class_type": "GetVideoComponents", "inputs": {"video": ["1", 0]}},
        "3": {"class_type": "ResizeImageMaskNode",
              "inputs": {"input": ["2", 0], "resize_type": "scale by multiplier", "resize_type.multiplier": float(F),
                         "scale_method": "lanczos"}},
        "4": {"class_type": "SeedVR2Preprocess", "inputs": {"resized_images": ["3", 0]}},
        "5": {"class_type": "VAELoader", "inputs": {"vae_name": CFG["vae"]}},
        "6": {"class_type": "UNETLoader", "inputs": {"unet_name": CFG["models"][model], "weight_dtype": "default"}},
        "7": {"class_type": "VAEEncodeTiled", "inputs": {"pixels": ["4", 0], "vae": ["5", 0], **t}},
        "8": {"class_type": "SeedVR2TemporalChunk",
              "inputs": {"latent": ["7", 0], "temporal_overlap": CFG["chunk_overlap"], "chunking_mode": "auto"}},
        "9": {"class_type": "SeedVR2Conditioning", "inputs": {"model": ["6", 0], "vae_conditioning": ["8", 0]}},
        "10": {"class_type": "KSampler",
               "inputs": {"model": ["6", 0], "positive": ["9", 0], "negative": ["9", 1], "latent_image": ["8", 0],
                          "seed": SEED, "steps": 1, "cfg": 1.0, "sampler_name": "euler", "scheduler": "simple",
                          "denoise": 1.0}},
        "11": {"class_type": "SeedVR2TemporalMerge", "inputs": {"latents": ["10", 0], "temporal_overlap": ["8", 1]}},
        "12": {"class_type": "VAEDecodeTiled", "inputs": {"samples": ["11", 0], "vae": ["5", 0], **t}},
        "13": {"class_type": "SeedVR2PostProcessing",
               "inputs": {"images": ["12", 0], "original_resized_images": ["3", 0],
                          "color_correction_method": CFG["color"]}},
        "14": {"class_type": "SaveImage", "inputs": {"images": ["13", 0], "filename_prefix": prefix}},
    }


def frames_dir(key, model, a, b):
    return OUT / "_frames" / key / model / f"{a:05d}_{b:05d}"


def run_piece(key, e, a, b, log):
    """SeedVR2 on frames a..b of the source -> _frames/<key>/<model>/<frame>.png."""
    model = e["model"]
    dest = frames_dir(key, model, a, b)
    if all((dest / f"{x:05d}.png").exists() for x in range(a, b + 1)):
        return
    flat = key.replace("/", "__")
    tmp = OUT / "_in" / f"{flat}_{a:05d}_{b:05d}.mkv"
    tmp.parent.mkdir(parents=True, exist_ok=True)
    if e["kind"] == "still":
        cmd = ["ffmpeg", "-v", "error", "-y", "-i", e["file"], "-frames:v", "1"]
    else:
        cmd = ["ffmpeg", "-v", "error", "-y", "-i", e["file"], "-vf", f"select=between(n\\,{a}\\,{b})", "-vsync", "0",
               "-frames:v", str(b - a + 1)]
    subprocess.run(cmd + ["-an", "-c:v", "ffv1", "-pix_fmt", "rgb24", str(tmp)], check=True)
    name = upload(tmp)
    outs, secs = cc.run(graph(name, model, f"twelve-months/upscaled/{flat}/{model}_{a:05d}"), timeout=7200)
    imgs = outs["14"]["images"]  # the saved frames only (LoadVideo's preview is an output too)
    if len(imgs) != b - a + 1:
        sys.exit(f"{key} {a}-{b}: {len(imgs)} frames back, {b - a + 1} expected")
    dest.mkdir(parents=True, exist_ok=True)
    for i, im in enumerate(imgs):
        (COMFY_OUT / im["subfolder"] / im["filename"]).rename(dest / f"{a + i:05d}.png")
    row = {"source": key, "model": model, "frames": [a, b], "seconds": round(secs, 1),
           "s_per_frame": round(secs / (b - a + 1), 2), "size": e["size"], "seed": SEED,
           "vae_tile": CFG["vae_tile"], "chunk_overlap": CFG["chunk_overlap"]}
    log.append(row)
    with (OUT / "timings.jsonl").open("a") as fh:
        fh.write(json.dumps(row) + "\n")
    print(json.dumps(row), flush=True)


def assemble(key, e):
    """The source at x2, every frame: SeedVR2's where a piece holds it (cross-faded where two do), Lanczos's
    elsewhere."""
    dest = OUT / f"{key}.{'png' if e['kind'] == 'still' else 'mp4'}"
    dest.parent.mkdir(parents=True, exist_ok=True)
    if e["kind"] == "still":
        dest.write_bytes((frames_dir(key, e["model"], 0, 0) / "00000.png").read_bytes())
    else:
        w, h = e["size"]
        W2, H2 = w * F, h * F
        wt = {}  # frame -> [(weight, the piece's folder)]: a ramp from each end of the piece, so overlaps cross-fade
        for a, b in e["pieces"]:
            for x in range(a, b + 1):
                wt.setdefault(x, []).append((min(x - a + 1, b - x + 1), frames_dir(key, e["model"], a, b)))
        dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", e["file"], "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                               stdout=subprocess.PIPE)
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s",
                                f"{W2}x{H2}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium",
                                "-crf", str(CFG["crf"]), "-pix_fmt", "yuv444p", str(dest)], stdin=subprocess.PIPE)
        for x in range(e["n"]):
            fr = np.frombuffer(dec.stdout.read(w * h * 3), np.uint8).reshape(h, w, 3)
            if x in wt:
                acc, tot = 0.0, 0
                for w_, fd in wt[x]:
                    im = cv2.cvtColor(cv2.imread(str(fd / f"{x:05d}.png")), cv2.COLOR_BGR2RGB)
                    if im.shape[:2] != (H2, W2):
                        sys.exit(f"{key} frame {x}: {im.shape[1]}x{im.shape[0]}, {W2}x{H2} expected")
                    acc, tot = acc + im.astype(np.float32) * w_, tot + w_
                im = np.clip(acc / tot + 0.5, 0, 255).astype(np.uint8)
            else:
                im = cv2.resize(fr, (W2, H2), interpolation=cv2.INTER_LANCZOS4)
            enc.stdin.write(np.ascontiguousarray(im).tobytes())
        dec.wait()
        enc.stdin.close()
        if enc.wait():
            sys.exit(f"{key}: the encoder failed")
    side = {k: e[k] for k in ("file", "kind", "model", "n", "size", "pieces", "events")}
    side["file"] = str(Path(e["file"]).relative_to(ROOT))
    side["cut_frames"] = len(e["frames"])
    side["graph"] = {"vae_tile": CFG["vae_tile"], "chunk_overlap": CFG["chunk_overlap"], "color": CFG["color"],
                     "seed": SEED, "factor": F}
    (OUT / f"{key}.json").write_text(json.dumps(side, indent=1) + "\n")
    print(f"{key}: {dest.relative_to(ROOT)}", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--list", action="store_true", help="print the plan and stop (no server)")
    ap.add_argument("--probe", action="store_true",
                    help="one 49-frame piece of verse 5 (frames 40-88, as the test's), into _probe/")
    ap.add_argument("--only", nargs="*", default=[], help="only sources whose path contains one of these")
    ap.add_argument("--model", help="this model for the sources chosen, not the config's (a test: production log 72)")
    ap.add_argument("--no-assemble", action="store_true",
                    help="the pieces only, into _frames/<source>/<model>/, even where the source's file exists")
    args = ap.parse_args()
    srcs = plan()
    if args.only:
        srcs = {k: v for k, v in srcs.items() if any(o in k for o in args.only)}
    if args.model:
        for e in srcs.values():
            e["model"] = args.model
    if args.list:
        tot = 0
        for k, e in sorted(srcs.items(), key=lambda kv: (kv[1]["model"], kv[0])):
            n = sum(b - a + 1 for a, b in e["pieces"])
            tot += n * e["size"][0] * e["size"][1] / (1280 * 720)
            print(f"{e['model']:8} {k:60} {e['size'][0]}x{e['size'][1]} {e['n']:4} frames, cut {len(e['frames']):4},"
                  f" pieces {e['pieces']}")
        print(f"{len(srcs)} sources, {tot:.0f} frames at 1280x720's size")
        return
    if args.probe:
        global OUT
        OUT = OUT / "_probe" / f"t{CFG['vae_tile']['tile_size']}"
        key = next(k for k in srcs if "verse_05/v05_open" in k)
        e = srcs[key]
        e["pieces"] = [(40, 88)]
        log = []
        run_piece(key, e, 40, 88, log)
        return
    log = []
    order = sorted(srcs, key=lambda k: (srcs[k]["model"] != "7b_sharp", k))  # one model, then the other
    last = None
    for key in order:
        e = srcs[key]
        if not args.no_assemble and (OUT / f"{key}.{'png' if e['kind'] == 'still' else 'mp4'}").exists():
            print(f"{key}: exists, skipped", flush=True)
            continue
        if last and e["model"] != last:
            cc.free()
        last = e["model"]
        for a, b in e["pieces"]:
            run_piece(key, e, a, b, log)
        if not args.no_assemble:
            assemble(key, e)
    cc.free()
    print(f"{len(log)} pieces run, {sum(r['seconds'] for r in log) / 3600:.2f} h", flush=True)


if __name__ == "__main__":
    main()
