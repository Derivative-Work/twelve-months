"""Rough cut (production log 45): config/rough_cut.json's events, laid on the Suno take as it is.

Three passes, all CPU (ffmpeg and Pillow):
  1. the picture: each event's frames from its pick (config/picks.json "clips"), its verse clip (song-locked, so the
     lip sync holds), a still or black, scaled and cropped to 1280x720 at 25 fps, piped raw into one encoder ->
     renders/rough/<v>/picture.mp4 (segments joined by stream copy decoded wrong frames at the joins);
  2. a layer drawn in code over it: each event's label, the placeholder cards and slates, and the marks (AUDIO, CODE,
     CHECK, GAP), each mark held at least note_min_s -> renders/rough/<v>/overlay/*.png, then overlay.mov;
  3. both with the take (delayed by song_at, padded with silence past its end) and a running timecode ->
     review/m5/rough_cut_<v>.mp4 and a _send copy under the 30 MiB upload limit; the marks listed in review/m5/rough_cut_<v>_marks.md.
Usage: .venv/bin/python -I scripts/rough_cut.py [v1]
"""
import glob
import hashlib
import json
import subprocess
import sys
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
V = sys.argv[1] if len(sys.argv) > 1 else "v1"
CFG = json.load(open(ROOT / "config/rough_cut.json"))
PICKS = json.load(open(ROOT / "config/picks.json"))["clips"]
VERSE = {c["id"]: c for c in json.load(open(ROOT / "config/verse_clips.json"))["clips"]}
FPS, (W, H) = CFG["fps"], CFG["size"]
AT = CFG["song_at"]
WORK = ROOT / "renders/rough" / V
OUT = ROOT / "review/m5"
FONT = "/usr/share/fonts/truetype/dejavu/"
KIND = {"A": ("AUDIO", (232, 84, 72)), "C": ("CODE", (240, 178, 40)), "R": ("CHECK", (76, 170, 232)),
        "G": ("GAP", (204, 96, 204))}


def font(name, size):
    return ImageFont.truetype(FONT + name, size)


def frame(t):
    return round((t + AT) * FPS)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"failed: {' '.join(map(str, cmd))}\n{r.stderr[-2000:]}")


def tc(t):
    s = max(t, 0)
    return f"{int(s // 60)}:{s % 60:05.2f}"


# ---------- sources ----------
def pick_file(key):
    name = PICKS[key]
    found = glob.glob(str(ROOT / f"assets/gen/clips/**/{name}.mp4"), recursive=True)
    if not found:
        sys.exit(f"no clip for pick {key} ({name})")
    return Path(found[0]), name


def verse_file(vid):
    c = json.load(open(ROOT / f"config/lipsync_verse/{vid}.json"))
    stem = "comp_s1225_puffs" if vid.endswith("_open") else "comp_s1225"
    return ROOT / f"assets/gen/lipsync/faces/{c['out']}/{stem}.mp4"


def clean_loop(key, src):
    """A source's clean frame ranges, joined and played forward then back, as a seamless loop."""
    f, name = pick_file(src["pick"])
    out = WORK / f"src/{key}_clean.mp4"
    if not out.exists():
        out.parent.mkdir(parents=True, exist_ok=True)
        parts = [f"[0:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[p{i}]"
                 for i, (a, b) in enumerate(src["clean"])]
        n = len(src["clean"])
        graph = ";".join(parts) + ";" + "".join(f"[p{i}]" for i in range(n)) + \
            f"concat=n={n}:v=1:a=0,split[f][r0];[r0]reverse[r];[f][r]concat=n=2:v=1:a=0[v]"
        run(["ffmpeg", "-v", "error", "-y", "-i", f, "-filter_complex", graph, "-map", "[v]", "-c:v", "libx264",
             "-crf", "14", "-preset", "veryfast", "-pix_fmt", "yuv420p", out])
    return out, name + " (clean frames " + ", ".join(f"{a}-{b - 1}" for a, b in src["clean"]) + ", looped)"


def resolve(ev):
    """-> (kind, file, in-point s, opts, label)"""
    s = ev["src"]
    if s == "slate":
        return "black", None, 0, {}, "slate (code)"
    if s.startswith("verse:"):
        vid = s[6:]
        inp = ev["t"] - VERSE[vid]["start"]
        return ("freeze" if ev.get("freeze") else "clip"), verse_file(vid), inp, {}, \
            f"{vid} (lip-synced, take {VERSE[vid]['start']:.2f}-{VERSE[vid]['end']:.2f} s) · in {inp:.2f} s"
    src = CFG["sources"][s]
    if "still" in src:
        return "still", ROOT / src["still"], 0, {}, Path(src["still"]).stem + " (still)"
    if "clean" in src:
        f, label = clean_loop(s, src)
        return "clip", f, 0, {"loop": True}, label
    f, name = pick_file(src["pick"])
    inp = ev.get("in", src.get("in", 0))
    opts = {k: src[k] for k in ("loop", "speed", "pan") if k in src}
    extra = f" · x{src['speed']:g}" if "speed" in src else ""
    return "clip", f, inp, opts, f"{name} · in {inp:.2f} s{extra}"


# ---------- pass 1: the picture ----------
def raw(cmd, n, sink):
    """Run an ffmpeg that writes raw yuv420p frames to stdout; copy exactly n frames into sink."""
    size = W * H * 3 // 2
    p = subprocess.Popen([str(c) for c in cmd], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    got = 0
    while got < n:
        buf = p.stdout.read(size)
        if len(buf) < size:
            break
        sink.write(buf)
        got += 1
    p.stdout.close()
    err = p.stderr.read().decode(errors="replace")
    p.wait()
    if got < n:
        sys.exit(f"{got}/{n} frames from {' '.join(map(str, cmd))}\n{err[-2000:]}")


def segment(i, ev, n, sink):
    """One event's n frames, raw, into the picture's encoder (one encode, so no joins to mend)."""
    kind, f, inp, opts, _ = resolve(ev)
    enc = ["-frames:v", str(n), "-an", "-pix_fmt", "yuv420p", "-f", "rawvideo", "-"]
    fit = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1"
    if kind == "black":
        raw(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={FPS}"] + enc, n, sink)
    elif kind == "still":
        raw(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", f, "-vf", f"{fit},fps={FPS}"] + enc, n, sink)
    elif kind == "freeze":
        png = WORK / f"src/freeze_{i:04d}.png"
        png.parent.mkdir(parents=True, exist_ok=True)
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{inp:.3f}", "-i", f, "-frames:v", "1", png])
        raw(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", png, "-vf", f"{fit},fps={FPS}"] + enc, n, sink)
    else:
        vf = []
        if "speed" in opts:
            vf.append(f"setpts=(PTS-STARTPTS)/{opts['speed']}")
        if "pan" in opts:  # a 16:9 window moving across a wide plate
            x0, x1 = opts["pan"]
            d = n / FPS
            vf.append(f"crop=ih*16/9:ih:x={x0}+({x1}-{x0})*min(t/{d:.3f}\\,1):y=0,scale={W}:{H},setsar=1")
        else:
            vf.append(fit)
        vf += [f"fps={FPS}", "tpad=stop_mode=clone:stop_duration=60"]
        pre = ["-ss", f"{inp:.3f}"] + (["-stream_loop", "-1"] if opts.get("loop") else [])
        raw(["ffmpeg", "-v", "error", "-y"] + pre + ["-i", f, "-vf", ",".join(vf)] + enc, n, sink)


# ---------- pass 2: the layer drawn in code ----------
F_LABEL, F_SMALL = font("DejaVuSans-Bold.ttf", 19), font("DejaVuSansMono.ttf", 14)
F_NOTE, F_TAG = font("DejaVuSans.ttf", 17), font("DejaVuSans-Bold.ttf", 14)


def box(d, xy, fill):
    d.rounded_rectangle(xy, radius=6, fill=fill)


def centered(d, y, text, f, fill):
    w = d.textlength(text, font=f)
    d.text(((W - w) / 2, y), text, font=f, fill=fill)


def draw_slate(d, sl):
    style, lines = sl["style"], sl["lines"]
    if style == "legend":
        y = 90
        d.text((120, y), lines[0], font=font("DejaVuSerif-Bold.ttf", 32), fill=(245, 238, 220))
        y += 62
        names = {n: c for n, c in KIND.values()}
        for ln in lines[1:]:
            head = ln.split("  ")[0]
            if not ln:
                y += 14
            elif head in names:
                box(d, (120, y, 196, y + 24), names[head] + (255,))
                d.text((120 + (76 - d.textlength(head, font=F_TAG)) / 2, y + 4), head, font=F_TAG, fill=(0, 0, 0))
                d.text((212, y), ln[len(head):].strip(), font=font("DejaVuSans.ttf", 20), fill="white")
                y += 36
            else:
                for part in textwrap.wrap(ln, 96):
                    d.text((120, y), part, font=font("DejaVuSans.ttf", 20), fill="white")
                    y += 28
    elif style == "title":
        centered(d, 270, lines[0], font("DejaVuSerif-Bold.ttf", 64), (245, 238, 220))
        centered(d, 360, lines[1], font("DejaVuSerif.ttf", 44), (245, 238, 220))
    elif style == "card":
        centered(d, 330, lines[0], font("DejaVuSerif.ttf", 36), (245, 238, 220))
    elif style == "gap":
        d.rectangle((150, 200, W - 150, 460), outline=KIND["G"][1] + (255,), width=3)
        y = 270
        for i, ln in enumerate(lines):
            centered(d, y, ln, font("DejaVuSans-Bold.ttf" if i == 0 else "DejaVuSans.ttf", 26 if i == 0 else 22),
                     "white")
            y += 44


def draw_card(d, card):
    f1, f2 = font("DejaVuSerif-Bold.ttf", 30), font("DejaVuSerif.ttf", 21)
    w = max(d.textlength(card[0], font=f1), d.textlength(card[1], font=f2)) + 60
    x0, y0 = (W - w) / 2, 78
    box(d, (x0, y0, x0 + w, y0 + 92), (245, 238, 220, 225))
    centered(d, y0 + 12, card[0], f1, (40, 30, 30))
    centered(d, y0 + 54, card[1], f2, (60, 45, 40))


def draw_tm65(d, ex, phase):
    f = font("DejaVuSerif.ttf", 32)
    cap = ex["caption"]
    w = d.textlength(cap, font=f)
    x = (W - w - d.textlength(ex["ghost"], font=f)) / 2
    y = 455
    box(d, (x - 16, y - 8, x + w + d.textlength(ex["ghost"], font=f) + 16, y + 46), (0, 0, 0, 150))
    d.text((x, y), cap, font=f, fill="white")
    if phase == 0:
        d.text((x + w, y), ex["ghost"], font=f, fill=(150, 150, 150, 200))
    for k in range(max(0, phase)):
        ty = 150 + k * 46
        s = f"{ex['stamps'][k]}   {ex['line']}"
        fs = font("DejaVuSans.ttf", 22)
        box(d, (360, ty, 360 + d.textlength(s, font=fs) + 28, ty + 38), (250, 250, 248, 235))
        d.text((374, ty + 6), s, font=fs, fill=(30, 30, 30))


def draw_notes(d, notes):
    lines = []
    for n in notes:
        k, text = n["kind"], n["text"]
        wrapped = textwrap.wrap(f"{n['tm']} · {text}", 118)
        lines.append((k, wrapped[0]))
        lines += [(None, w) for w in wrapped[1:]]
    lines = lines[-9:]
    y = H - 14 - 25 * len(lines)
    for k, ln in lines:
        tx = 96
        tw = d.textlength(ln, font=F_NOTE)
        box(d, (tx - 6, y - 1, tx + tw + 8, y + 23), (0, 0, 0, 170))
        if k:
            name, col = KIND[k]
            box(d, (12, y, 88, y + 22), col + (255,))
            centered_x = 12 + (76 - d.textlength(name, font=F_TAG)) / 2
            d.text((centered_x, y + 3), name, font=F_TAG, fill=(0, 0, 0))
        d.text((tx, y + 1), ln, font=F_NOTE, fill="white")
        y += 25


def layer(ev, label, card, notes, tm65_phase):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if ev["src"] == "slate":
        draw_slate(d, ev["slate"])
    if card:
        draw_card(d, card)
    if "tm65" in ev:
        draw_tm65(d, ev["tm65"], tm65_phase)
    head = f"{ev['tm']} · {ev.get('what', '')}".rstrip(" ·")
    w = max(d.textlength(head, font=F_LABEL), d.textlength(label, font=F_SMALL))
    box(d, (8, 8, 8 + w + 20, 60), (0, 0, 0, 160))
    d.text((18, 12), head, font=F_LABEL, fill="white")
    d.text((18, 38), label, font=F_SMALL, fill=(200, 200, 200))
    draw_notes(d, notes)
    return im


def main():
    WORK.mkdir(parents=True, exist_ok=True)
    (WORK / "overlay").mkdir(exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    evs = CFG["events"]
    starts = [frame(e["t"]) for e in evs] + [frame(CFG["end"])]
    f0, f_end = starts[0], starts[-1]

    # pass 1: every event's frames, raw, into one encoder
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "14",
                            "-pix_fmt", "yuv420p", str(WORK / "picture.mp4")], stdin=subprocess.PIPE)
    for i, ev in enumerate(evs):
        segment(i, ev, starts[i + 1] - starts[i], enc.stdin)
        print(f"\r{i + 1}/{len(evs)} events", end="", flush=True)
    print()
    enc.stdin.close()
    if enc.wait():
        sys.exit("the picture's encoder failed")

    # pass 2: every mark becomes a note held at least note_min_s
    notes = []
    for i, ev in enumerate(evs):
        for m in ev.get("marks", []):
            k, text = m.split(": ", 1)
            a = starts[i]
            notes.append({"kind": k, "text": text, "tm": ev["tm"], "a": a,
                          "b": max(starts[i + 1], a + round(CFG["note_min_s"] * FPS)), "t": ev["t"]})
    cut_points = set(starts)
    for n in notes:
        cut_points |= {n["a"], min(n["b"], f_end)}
    card_len = round(2.4 * FPS)
    tm65 = {}
    for i, ev in enumerate(evs):
        if "card" in ev:
            cut_points.add(min(starts[i] + card_len, starts[i + 1]))
        if "tm65" in ev:  # the ghost text, then the four updates stacking
            span = starts[i + 1] - starts[i]
            marks = [starts[i] + round(span * x) for x in (0.38, 0.53, 0.68, 0.84)]
            tm65[i] = marks
            cut_points |= set(marks)
    cuts = sorted(p for p in cut_points if f0 <= p <= f_end)
    lines = ["ffconcat version 1.0"]
    for a, b in zip(cuts, cuts[1:]):
        i = max(j for j in range(len(evs)) if starts[j] <= a)
        ev = evs[i]
        card = ev["card"] if "card" in ev and a < starts[i] + card_len else None
        if card is None and i > 0 and "card" not in ev:  # a card keeps its bar across a cutaway
            j = max((j for j in range(i) if "card" in evs[j]), default=None)
            if j is not None and a < starts[j] + card_len and all(evs[k]["tm"] == evs[j]["tm"] for k in range(j, i + 1)):
                card = evs[j]["card"]
        phase = sum(a >= m for m in tm65[i]) if i in tm65 else -1
        active = [n for n in notes if n["a"] <= a < n["b"]]
        im = layer(ev, resolve(ev)[4], card, active, phase)
        h = hashlib.sha1(im.tobytes()).hexdigest()[:16]
        p = WORK / f"overlay/{h}.png"
        if not p.exists():
            im.save(p)
        lines += [f"file '{p}'", f"duration {(b - a) / FPS:.6f}"]
    lines.append(lines[-2])
    (WORK / "overlay.ffconcat").write_text("\n".join(lines) + "\n")
    # the layer as a video of its own (overlaying the image list directly dropped frames)
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", WORK / "overlay.ffconcat", "-vf",
         f"fps={FPS},format=argb", "-frames:v", str(f_end - f0), "-c:v", "qtrle", WORK / "overlay.mov"])

    # pass 3
    total = (f_end - f0) / FPS
    off = (frame(0) - f0) / FPS  # the cut's time of the take's 0 s
    run(["ffmpeg", "-v", "error", "-y", "-i", ROOT / CFG["song"], "-af",
         f"adelay=delays={round(off * 1000)}:all=1,apad=whole_dur={total:.3f}",
         "-ar", "48000", "-t", f"{total:.3f}", WORK / "audio.wav"])
    graph = (f"[0:v][1:v]overlay=0:0:eof_action=pass:format=auto,"
             f"drawtext=fontfile={FONT}DejaVuSansMono.ttf:fontsize=15:fontcolor=white:box=1:boxcolor=black@0.6:"
             f"boxborderw=6:x=w-tw-14:y=14:text='cut %{{pts\\:hms}}   take %{{pts\\:hms\\:{-off:.3f}}}'[v]")
    (WORK / "final.fc").write_text(graph)
    main_out = OUT / f"rough_cut_{V}.mp4"
    common = ["-filter_complex_script", WORK / "final.fc", "-map", "[v]", "-map", "2:a", "-pix_fmt", "yuv420p",
              "-movflags", "+faststart", "-t", f"{total:.3f}"]
    ins = ["-i", WORK / "picture.mp4", "-i", WORK / "overlay.mov", "-i", WORK / "audio.wav"]
    run(["ffmpeg", "-v", "error", "-y"] + ins + common + ["-c:v", "libx264", "-preset", "medium", "-crf", "18",
                                                          "-c:a", "aac", "-b:a", "192k", main_out])
    run(["ffmpeg", "-v", "error", "-y", "-i", main_out, "-c:v", "libx264", "-preset", "slow", "-crf", "29",
         "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", OUT / f"rough_cut_{V}_send.mp4"])

    # the marks, listed
    md = [f"# Rough cut {V[1:]}: the marks", "",
          f"`review/m5/rough_cut_{V}.mp4` ({tc(total)}), from `config/rough_cut.json` by `scripts/rough_cut.py`: every "
          "shot made so far on the Suno take as it is (production log 45). Cut time is the video's; take time is "
          f"the Suno take's (the take starts at {tc(off)}).", ""]
    for k, (name, _) in KIND.items():
        n = sum(1 for x in notes if x["kind"] == k)
        md.append(f"- **{name}** ({n}): " + {"A": "the brief needs room or a change in the take here: the audio edit",
                                             "C": "words, digits, window states and lanterns still to make in code (M5)",
                                             "R": "for the human: a flagged take, a deviation from the brief, or a choice",
                                             "G": "nothing made yet: a placeholder"}[k])
    md += ["", "| Cut | Take | Shot | Kind | Mark |", "| --- | --- | --- | --- | --- |"]
    for x in notes:
        take = f"{x['t']:.1f} s" if 0 <= x["t"] <= 283.6 else "—"
        md.append(f"| {tc((x['a'] - f0) / FPS)} | {take} | {x['tm']} | {KIND[x['kind']][0]} | {x['text']} |")
    (OUT / f"rough_cut_{V}_marks.md").write_text("\n".join(md) + "\n")
    print(f"{len(evs)} events, {len(cuts) - 1} overlay spans, {len(notes)} marks, {total:.2f} s -> {main_out}")


if __name__ == "__main__":
    main()
