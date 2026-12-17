"""Start frames for a caroler who snaps (production log 41): the face's crop of the plate, as LTX-2.3 is given it
(scripts/ltx_take.py), and a mask beside his face where FLUX.2 redraws his raised hand already in the snapping pose
(config/stills.json items snap_start_<clip>, by scripts/stills.py, which takes the crop as image 1 and as its init).
The LTX take then starts from the picked still (a face's "start" in config/verse_clips.json): from the plate, with
his hand down, LTX raised it as an open palm, and the human read none of those takes as a snap.

  .venv/bin/python -I scripts/snap_start.py
  -> assets/gen/snap_start/<clip>_crop.png, <clip>_mask.png (white: redrawn), review/m4/snap_start_masks.jpg

paste: the start frame for a face with a guide (scripts/snap_guide.py), made from the guide's own first hand, as Sugar
Push made its keys: the human's hand as the guide places it (<face>_guide_first.png), its colour matched to the base
still's hand (Lab: the lightness's mean and spread, the colour's mean), pasted over the base still, after the "clear" boxes, but
the wrist kept in "keep", are filled from "fill" (the plate, where his hand is down: OpenCV's inpaint smeared his
cheek and the base hand's skin across a gap this size), or else inpainted (OpenCV, Telea); and a mask round both, for FLUX.2 to
redraw it as his hand at a partial denoise (config/stills.json snap_paste_<face>), but never in "protect" (his face). From the guided takes whose start
still held another hand, LTX made up a digit between the two (two thumbs, the human's call).
A "sleeve" (a polygon from below the frame's people in front up to the wrist) is painted first in the coat's colour,
sampled from its "coat" box, with a soft shadow on the coat beside it, for FLUX.2 to redraw as his forearm: in the
start still with his hand beside his face, the sleeve ran sideways into his shoulder and the human read the arm as
"absurdly short". An "upper" polygon paints his upper arm first, for an elbow out to his side. With "his" (a point on his coat), the sleeve stays behind the plate's other people, the carolers
in front, and so does the mask. The base may then be the plate itself (no "clear"), with the skin's colour from "skin_from"'s
"skin_box" (the earlier start still's hand). "clear_poly" takes away the plate's arm hanging at his side, filled with the
background as it shows at "fill_row" (above his shoulder) carried straight down, so that the raised upper arm, swung
out from his side, leaves background between it and his body (the human: "it still needs to re-angle the upper arm
too, which would expose the background behind him a little"); "hand_from" takes the hand's pixels from an earlier
still that redrew it at the same place, instead of the human's hand colour-matched.

  .venv/bin/python -I scripts/snap_start.py paste --config config/lipsync_verse/<id>.json --face <name>
  -> assets/gen/snap_start/<face>_paste.png, <face>_paste_mask.png, review/m4/snap_paste_<face>.jpg
  (--variant <block>: the paste's block of that name laid over its settings, written with the block's "suffix": verse
  9's cleared background alone, "bg_only", healed below the porch, "heal", for the composite's matte "still")

arm: the mask for a second pass over a picked start still whose hand is right, that redraws only his arm at a higher
denoise (the face's guide's paste's "arm"; see arm()).

  .venv/bin/python -I scripts/snap_start.py arm --config config/lipsync_verse/<id>.json --face <name>
  -> assets/gen/snap_start/<face>_arm_mask.png, review/m4/snap_arm_<face>.jpg

crop: the plate's crop for a face whose crop is its own (verse 9's snapper, framed so that his head is verse 8's size,
so that verse 8's hand fits him: the paste's "hand_from_at" shifts it, and "fill_col" fills the cleared arm from the
background just left of it, row by row, where verse 9's porch and snow run across).

  .venv/bin/python -I scripts/snap_start.py crop --config config/lipsync_verse/<id>.json --face <name>
  -> assets/gen/snap_start/<face>_crop.png
"""
import argparse
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

OUT = Path("assets/gen/snap_start")
# clip: (the face whose crop it is, the box redrawn in the crop's px: his raised forearm and hand and the space beside
# his face, off his face and off the carolers in front)
BOXES = {"v08_open": ("chatgpt_snap_l3", (48, 140, 244, 560)), "v09_open": ("chatgpt_snap", (16, 140, 204, 560))}
FEATHER = 12


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    tiles = []
    for cid, (face, (x0, y0, x1, y1)) in BOXES.items():
        cfg = json.load(open(f"config/lipsync_verse/{cid}.json"))
        f = [g for g in cfg["faces"] if g["name"] == face][0]
        cx0, cy0, cx1, cy1 = f["crop"]
        s = f.get("scale", 2)
        size = (int(round((cx1 - cx0) * s)), int(round((cy1 - cy0) * s)))
        crop = Image.open(cfg["plate"]).convert("RGB").crop((cx0, cy0, cx1, cy1)).resize(size, Image.LANCZOS)
        crop.save(OUT / f"{cid}_crop.png")
        m = Image.new("L", size, 0)
        m.paste(255, (x0 + FEATHER, y0 + FEATHER, x1 - FEATHER, y1 - FEATHER))
        m = m.filter(ImageFilter.GaussianBlur(FEATHER / 2))
        Image.merge("RGB", (m, m, m)).save(OUT / f"{cid}_mask.png")
        a = np.asarray(crop, np.float32)
        r = np.asarray(m, np.float32)[..., None] / 255
        tiles.append((a * (1 - 0.5 * r) + np.array([255, 60, 60]) * 0.5 * r).astype(np.uint8))
        print(f"{cid}: {OUT / (cid + '_crop.png')} {size}, mask box {x0, y0, x1, y1}")
    Image.fromarray(np.concatenate(tiles, 1)).save("review/m4/snap_start_masks.jpg", quality=86)


def crop(config, face):
    """The plate's crop for a face, as LTX-2.3 is given it (scripts/ltx_take.py), for a face whose crop is its own
    (verse 9's snapper, framed so that his head is verse 8's size): assets/gen/snap_start/<face>_crop.png."""
    cfg = json.load(open(config))
    f = [g for g in cfg["faces"] if g["name"] == face][0]
    cx0, cy0, cx1, cy1 = f["crop"]
    s = f.get("scale", 2)
    size = (int(round((cx1 - cx0) * s)), int(round((cy1 - cy0) * s)))
    OUT.mkdir(parents=True, exist_ok=True)
    Image.open(cfg["plate"]).convert("RGB").crop((cx0, cy0, cx1, cy1)).resize(size, Image.LANCZOS).save(OUT / f"{face}_crop.png")
    print(f"{OUT / (face + '_crop.png')} {size}")


def plate_people(cfg, f, w, h):
    """The plate's people's mattes in the face's crop, at the crop's size."""
    x0, y0, x1, y1 = f["crop"]
    return [np.asarray(Image.fromarray(m[y0:y1, x0:x1].astype(np.uint8) * 255).resize((w, h), Image.BILINEAR)) > 127
            for m in np.load(cfg["plate_mattes"])["masks"]]


def heal(cfg, f, P, cp, c, img, w, h):
    """The paste's "heal" ({"from_row", "feather", "detail_shift", "detail_sigma"}, plate rows and px): below plate row
    from_row (feathered in over "feather" rows), inside the cleared polygon, the plate's own background where it shows
    one, and where it shows a person (his arm, his hand) that healed from the plate's background round it, the crop's
    and below it, with everyone masked (its mean within "sigma" plate px, default 8, falling back to 3 times that where
    there is too little: TELEA drew the hand's shape back, lighter than the drift beside it), given the grain of the plate "detail_shift" rows further down (its detail finer than
    "detail_sigma" px; none where a person is there): verse 9's snow runs light under his hanging hand, with a dark
    drift across it, and one colour a row ("fill_col") carried the porch's dark blue down to the crop's edge, a seam
    against the plate's snow below it. The drift itself is not copied: shifted up, it ran on as a zigzag."""
    Hh = P["heal"]
    cx0, cy0, cx1, cy1 = f["crop"]
    s = h / (cy1 - cy0)
    orig = np.asarray(Image.open(P["base"]).convert("RGB").resize((w, h), Image.LANCZOS))  # the crop as the plate has it
    ppl = cv2.dilate(np.any(plate_people(cfg, f, w, h), 0).astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
    plate = Image.open(cfg["plate"]).convert("RGB")
    PH = plate.size[1]
    pm = np.any(np.load(cfg["plate_mattes"])["masks"], 0)
    win = np.asarray(plate, np.float64)[cy0:PH, cx0:cx1]  # the crop and the plate below it
    known = ~ndimage.binary_dilation(pm[cy0:PH, cx0:cx1], iterations=3)
    sg = float(Hh.get("sigma", 8))
    num1, den1 = (ndimage.gaussian_filter(win * known[..., None], (sg, sg, 0)),
                  ndimage.gaussian_filter(known.astype(np.float64), sg)[..., None])
    num3, den3 = (ndimage.gaussian_filter(win * known[..., None], (3 * sg, 3 * sg, 0)),
                  ndimage.gaussian_filter(known.astype(np.float64), 3 * sg)[..., None])
    k = np.clip(den1 / 0.05, 0, 1)
    low = k * num1 / np.maximum(den1, 1e-12) + (1 - k) * num3 / np.maximum(den3, 1e-12)
    low = low[:cy1 - cy0].astype(np.float32)
    healed = np.asarray(Image.fromarray(np.clip(low + 0.5, 0, 255).astype(np.uint8)).resize((w, h), Image.LANCZOS), np.float32)
    sh = int(Hh["detail_shift"])
    src = np.asarray(plate.crop((cx0, cy0 + sh, cx1, cy1 + sh)).resize((w, h), Image.LANCZOS), np.float32)
    rows = np.ones((cy1 - cy0, cx1 - cx0), bool)  # past the plate's bottom: no detail
    r1 = min(PH, cy1 + sh)
    rows[:max(0, r1 - (cy0 + sh))] = pm[cy0 + sh:r1, cx0:cx1]
    bad = np.asarray(Image.fromarray(rows.astype(np.uint8) * 255).resize((w, h), Image.BILINEAR)) > 0
    bad = cv2.dilate(bad.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
    sig = float(Hh.get("detail_sigma", 3)) * s
    detail = (src - cv2.GaussianBlur(src, (0, 0), sig)) * cv2.GaussianBlur((~bad).astype(np.float32), (0, 0), 2)[..., None]
    # the hole: past the mattes by "grow" plate px (default 4; SAM stops inside the hand's light fringe, which stayed
    # as its outline), the switch feathered over a quarter of that
    gw = int(round(Hh.get("grow", 4) * s))
    # and his own person just outside the polygon, up to the others' mattes themselves (not the margin kept round
    # them): the tip of verse 9's hanging hand showed past the twin's edge, a pink fleck in every frame
    pp = plate_people(cfg, f, w, h)
    hx, hy = P["sleeve"]["his"]
    his = [q for q in pp if q[hy, hx]][0]
    others = np.any([q for q in pp if not q[hy, hx]], 0)
    near = cv2.dilate(cp.astype(np.uint8), np.ones((4 * gw + 1,) * 2, np.uint8)) > 0
    # the others' rims kept as the plate has them, "rim" plate px (default 2) round their mattes: the twin's coat has a
    # dark edge, which SAM gave to his hand where it hangs behind her
    rg = int(round(Hh.get("rim", 2) * s))
    rim = cv2.dilate(others.astype(np.uint8), np.ones((2 * rg + 1,) * 2, np.uint8)) > 0
    reach = (cp | (near & (cv2.dilate(his.astype(np.uint8), np.ones((2 * gw + 1,) * 2, np.uint8)) > 0))) & ~rim
    hole = reach & (cv2.dilate(ppl.astype(np.uint8), np.ones((2 * gw + 1,) * 2, np.uint8)) > 0)
    bridge = []
    for bx0, by0, bx1, by1 in Hh.get("boxes", []):  # plate rows where his skin lies in that rim (the tip of his hanging
        # hand, past the twin's edge): the rim there bridged down each column from the rows just above and below, and
        # the rest of the box healed
        ya, yb = int((by0 - cy0) * s), int(np.ceil((by1 - cy0) * s))
        xa, xb = int((bx0 - cx0) * s), int(np.ceil((bx1 - cx0) * s))
        b = np.zeros((h, w), bool)
        b[ya:yb, xa:xb] = True
        t = ((np.arange(ya, yb) - (ya - 1)) / (yb - (ya - 1)))[:, None, None]
        val = orig[ya - 1, xa:xb].astype(np.float32)[None] * (1 - t) + orig[yb, xa:xb].astype(np.float32)[None] * t
        bridge.append((ya, yb, xa, xb, rim[ya:yb, xa:xb], val))  # her matte's edge in the box too: SAM gave her a
        # pixel of the tip
        reach |= b & ~rim
        hole |= b & ~rim
    hw = (cv2.GaussianBlur(hole.astype(np.float32), (0, 0), max(1.0, gw / 4)) * reach)[..., None]
    new = orig.astype(np.float32) * (1 - hw) + (healed + detail) * hw
    for ya, yb, xa, xb, band, val in bridge:
        new[ya:yb, xa:xb][band] = val[band]
        hw[ya:yb, xa:xb][band] = 1
    c = np.maximum(c, hw)
    yp = cy0 + (np.arange(h) + 0.5) / s
    wr = np.clip((yp - Hh["from_row"]) / max(1, Hh.get("feather", 20)), 0, 1)[:, None, None]
    a = c * wr
    return (img * (1 - a) + new * a).clip(0, 255).astype(np.uint8)


def front_of(cfg, f, his, w, h):
    """The plate's people in the face's crop but the one at "his" (a point on his coat): the carolers in front."""
    pm = plate_people(cfg, f, w, h)
    hx, hy = his
    front = np.any([m for m in pm if not m[hy, hx] and m.any()], 0)
    return cv2.dilate(front.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0


def arm(config, face):
    """The mask for redrawing his arm over a picked start still whose hand is right (config/stills.json
    snap_arm_<face>): the painted sleeve's polygons grown by "grow" and the "boxes" (his shoulder and the side of his
    coat), less the hand as the guide places it (but its bottom "wrist" rows, where the cuff meets it), the carolers in
    front and "protect" (his face). At the denoise that kept the hand (0.75), FLUX.2 left the painted sleeve a smooth
    tube with no shoulder or elbow, and the human found that none of them "drew right"; at a higher one it drew a fifth
    finger, so the hand stays out of this pass."""
    cfg = json.load(open(config))
    f = [g for g in cfg["faces"] if g["name"] == face][0]
    P = f["guide"]["paste"]
    A = P["arm"]
    d = Path("assets/gen/lipsync/faces") / cfg["out"]
    hand = np.asarray(Image.open(d / f"{face}_guide_first.png"))
    h, w = hand.shape[:2]
    N = hand[..., 3] > 127
    m = np.zeros((h, w), np.uint8)
    for poly in [q for q in (P["sleeve"].get("upper"), P["sleeve"].get("poly")) if q]:
        cv2.fillPoly(m, [np.array(poly, np.int32)], 255)
    if P["sleeve"].get("elbow"):
        ex, ey, er = P["sleeve"]["elbow"]
        cv2.circle(m, (int(ex), int(ey)), int(er), 255, -1)
    m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * A.get("grow", 20) + 1,) * 2))
    for x0, y0, x1, y1 in A.get("boxes", []):
        m[y0:y1, x0:x1] = 255
    if P.get("clear_poly") and A.get("keep_clear", True):  # where the hanging arm was: background now, kept (FLUX painted coat back over all of it
        # at 0.9 and 0.95); only "edge" px round the painted arm are redrawn with it
        limbs = np.zeros((h, w), np.uint8)
        for poly in [q for q in (P["sleeve"].get("upper"), P["sleeve"].get("poly")) if q]:
            cv2.fillPoly(limbs, [np.array(poly, np.int32)], 255)
        if P["sleeve"].get("elbow"):
            ex, ey, er = P["sleeve"]["elbow"]
            cv2.circle(limbs, (int(ex), int(ey)), int(er), 255, -1)
        gap = np.zeros((h, w), np.uint8)
        for poly in P["clear_poly"]:
            cv2.fillPoly(gap, [np.array(poly, np.int32)], 255)
        e = A.get("edge", 6)
        m[(gap > 0) & ~(cv2.dilate(limbs, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * e + 1,) * 2)) > 0)] = 0
    ys = np.nonzero(N.any(1))[0]
    hand_kept = N.copy()
    hand_kept[ys.max() - A.get("wrist", 12) + 1:] = False  # the wrist's rows are redrawn with the cuff
    if A.get("hand_ring"):  # and a ring "hand_ring" px either side of its edge, to blend it into what is behind it
        # (verse 9's hand, at his chest, was drawn over the night)
        se = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * int(A["hand_ring"]) + 1,) * 2)
        m[(cv2.dilate(N.astype(np.uint8), se) > 0) & ~(cv2.erode(N.astype(np.uint8), se) > 0)] = 255
        hand_kept = cv2.erode(hand_kept.astype(np.uint8), se) > 0
    m[cv2.dilate(hand_kept.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0] = 0
    m[front_of(cfg, f, P["sleeve"]["his"], w, h)] = 0
    for x0, y0, x1, y1 in P.get("protect", []):
        m[y0:y1, x0:x1] = 0
    m = cv2.GaussianBlur(m, (0, 0), 3)
    OUT.mkdir(parents=True, exist_ok=True)
    name = f"{face}_arm_mask{A.get('suffix', '')}.png"
    Image.fromarray(np.dstack([m] * 3)).save(OUT / name)
    sheet = []
    for src in A["starts"]:
        im = np.asarray(Image.open(src).convert("RGB").resize((w, h), Image.LANCZOS), np.float32)
        sheet.append((im * (1 - 0.5 * m[..., None] / 255) + np.array([255, 60, 60]) * 0.5 * m[..., None] / 255)[150:700, 0:360])
    Image.fromarray(np.concatenate(sheet, 1).astype(np.uint8)).save(f"review/m4/snap_arm_{face}{A.get('suffix', '')}.jpg",
                                                                     quality=88)
    print(f"{OUT / name}: {int((m > 127).sum())} px")


def paste(config, face, variant=None):
    cfg = json.load(open(config))
    f = [g for g in cfg["faces"] if g["name"] == face][0]
    P = f["guide"]["paste"]
    if variant:  # its own block of settings over the paste's, written with its own "suffix"
        P = {**P, **P[variant]}
    d = Path("assets/gen/lipsync/faces") / cfg["out"]
    hand = np.asarray(Image.open(d / f"{face}_guide_first.png"))
    h, w = hand.shape[:2]
    base = np.asarray(Image.open(P["base"]).convert("RGB").resize((w, h), Image.LANCZOS))
    N = hand[..., 3] > 127

    def boxes(bs):
        m = np.zeros((h, w), bool)
        for x0, y0, x1, y1 in bs:
            m[y0:y1, x0:x1] = True
        return m

    def skin_of(im, m):
        r, g_, b = (im[..., k].astype(int) for k in range(3))
        return m & (r > g_) & (g_ > b) & (r - b > 25) & (r > 70)

    box = boxes(P.get("clear", []))
    keep = boxes([P["keep"]] if "keep" in P else [])
    # the base's hand (or the one in skin_from), for its colour only
    if P.get("skin_from"):
        skin_im = np.asarray(Image.open(P["skin_from"]).convert("RGB").resize((w, h), Image.LANCZOS))
        skin = skin_of(skin_im, boxes([P["skin_box"]]))
    else:
        skin_im, skin = base, skin_of(base, box)
    # everything in the boxes but the wrist, under the human's hand too (else the inpaint spreads the base hand's
    # skin from under it): a skin test missed the base hand's shadowed fingers, and the background is out of focus
    clear = box & ~keep
    if P.get("clear_poly"):  # e.g. the plate's arm hanging at his side, where the raised arm leaves background
        cm = np.zeros((h, w), np.uint8)
        for poly in P["clear_poly"]:
            cv2.fillPoly(cm, [np.array(poly, np.int32)], 255)
        cp = cm > 127
        fr = np.zeros((h, w), bool)
        if P.get("sleeve", {}).get("his"):  # not over the carolers in front
            fr = front_of(cfg, f, P["sleeve"]["his"], w, h)
            cp &= ~fr
        if P.get("fill_col") is None:
            # the background as it shows just above his shoulder ("fill_row"), carried down: the pillars run straight down
            row = cv2.GaussianBlur(base[P["fill_row"] - 2:P["fill_row"] + 3].astype(np.float32).mean(0)[None], (0, 0), 1.5)[0]
            bgf = np.repeat(row[None], h, 0)
        else:  # or as it shows just left of the arm, per row, carried right: verse 9's porch and snow run across
            # (each row: the 6 px of background nearest the polygon's left edge, "fill_col" px or more from it and off
            # the plate's people, grown 4 px; a row with none, where a caroler in front stands beside him, between)
            bgm = ~cv2.dilate(np.any(plate_people(cfg, f, w, h), 0).astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool)
            col = np.full((h, 3), np.nan, np.float32)
            for y in range(h):
                xs = np.nonzero(cp[y])[0]
                if xs.size:
                    xb = np.nonzero(bgm[y, :max(0, xs.min() - int(P["fill_col"]))])[0][-6:]
                    if xb.size >= 3 and xs.min() - xb[0] < 40:
                        col[y] = base[y, xb].astype(np.float32).mean(0)
            ok = ~np.isnan(col[:, 0])
            col = np.stack([np.interp(np.arange(h), np.nonzero(ok)[0], col[ok, k]) for k in range(3)], 1).astype(np.float32)
            # smoothed down the rows by "fill_blur" (default 1.5): verse 9's snowy ground, sampled row by row, came
            # out in horizontal bands
            col = cv2.GaussianBlur(col[:, None], (0, 0), float(P.get("fill_blur", 1.5)))[:, 0]
            bgf = np.repeat(col[:, None], w, 1)
        bgf += cv2.GaussianBlur(np.random.default_rng(1226).normal(0, 2.5, (h, w)).astype(np.float32), (0, 0), 0.8)[..., None]
        # its edge feathered by "fill_feather" px (default 1.5; a hard seam stood beside verse 9's snowy ground)
        # (and then kept off the people in front: the first pastes were made with neither)
        c = cv2.GaussianBlur(cp.astype(np.float32), (0, 0), float(P.get("fill_feather", 1.5)))
        c = (c * ~fr if "fill_feather" in P else c)[..., None]
        base = (base * (1 - c) + bgf * c).clip(0, 255).astype(np.uint8)
        if P.get("heal"):
            base = heal(cfg, f, P, cp, c, base, w, h)
        clear = clear | cp
    if not clear.any():
        img = base.copy()
    elif not box.any():  # only polygons, already filled above
        img = base.copy()
    elif P.get("fill"):  # from the plate, where his hand is down and beside his face is background
        fill = np.asarray(Image.open(P["fill"]).convert("RGB").resize((w, h), Image.LANCZOS), np.float32)
        c = cv2.GaussianBlur(clear.astype(np.float32), (0, 0), 3)[..., None]
        img = (base * (1 - c) + fill * c).astype(np.uint8)
    else:
        img = cv2.inpaint(np.ascontiguousarray(base), clear.astype(np.uint8) * 255, 9, cv2.INPAINT_TELEA)
    bg_img = img.copy()  # "bg_only": this alone, the cleared background with no sleeve, hand or top (verse 9's held
    # background under his raised forearm, which the composite's "still" follows up as he snaps, over the paste's elbow)
    sleeve = np.zeros((h, w), bool)
    front = np.zeros((h, w), bool)
    if P.get("sleeve"):  # his forearm, rising from his side to the wrist, in the coat's colour (and his upper arm)
        S = P["sleeve"]
        if S.get("his"):  # behind the carolers in front: the plate's people but the one at "his" (a point on his coat)
            front = front_of(cfg, f, S["his"], w, h)
        cx0, cy0, cx1, cy1 = S["coat"]
        coat = cv2.cvtColor(np.ascontiguousarray(img), cv2.COLOR_RGB2LAB).astype(np.float32)[cy0:cy1, cx0:cx1].reshape(-1, 3)
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        grain = cv2.GaussianBlur(np.random.default_rng(1225).normal(0, 4, (h, w)).astype(np.float32), (0, 0), 1.0)
        # the upper arm first (behind), then the forearm; each poly runs: its top side's two points, then its bottom's
        for poly in [q for q in (S.get("upper"), S.get("poly")) if q]:
            is_upper = poly is S.get("upper")
            poly = np.array(poly, np.int32)
            sm = np.zeros((h, w), np.uint8)
            cv2.fillPoly(sm, [poly], 255)
            if is_upper and S.get("elbow"):  # a rounded elbow ([x, y, r]) where the two meet: verse 9's elbow is in
                # the open, and where the two polygons ended in one straight edge FLUX.2 drew a sleeve cut off there
                ex, ey, er = S["elbow"]
                cv2.circle(sm, (int(ex), int(ey)), int(er), 255, -1)
            limb = (sm > 127) & ~front
            sm = limb.astype(np.uint8) * 255
            sleeve |= limb
            # across the limb, lighter on its left (the lanterns), darker on its right where it turns from the light
            (ax, ay), (bx, by) = np.mean(poly[:2], 0), np.mean(poly[2:], 0)
            nx, ny = by - ay, -(bx - ax)  # normal to the limb
            n = np.hypot(nx, ny)
            across = ((xx - (ax + bx) / 2) * nx + (yy - (ay + by) / 2) * ny) / n
            half = max(1.0, float(np.abs(across[limb]).max())) if limb.any() else 1.0
            L = coat[:, 0].mean() + S.get("shade", 14) * (-across / half) * np.sign(nx if abs(nx) > 1e-6 else 1)
            if is_upper:  # the upper arm behind the forearm, turned from the light ("upper_dark", Lab lightness)
                L = L - S.get("upper_dark", 0)
            paint = np.dstack([L + grain, np.full((h, w), coat[:, 1].mean()), np.full((h, w), coat[:, 2].mean())])
            paint = cv2.cvtColor(np.clip(paint, 0, 255).astype(np.uint8), cv2.COLOR_LAB2RGB).astype(np.float32)
            # its shadow on what is behind, offset to the right and down
            sh = cv2.GaussianBlur(np.roll(np.roll(sm, 6, 1), 4, 0).astype(np.float32) / 255, (0, 0), 5) * ~front
            img = (img * (1 - S.get("shadow", 0.35) * sh[..., None])).astype(np.float32)
            sa = cv2.GaussianBlur(sm.astype(np.float32) / 255, (0, 0), 1.5)[..., None]
            img = (img * (1 - sa) + paint * sa).astype(np.uint8)
    # the human's hand in the base hand's colour: Lab mean and spread matched to the base's skin
    lab_h = cv2.cvtColor(np.ascontiguousarray(hand[..., :3]), cv2.COLOR_RGB2LAB).astype(np.float32)
    lab_b = cv2.cvtColor(np.ascontiguousarray(skin_im), cv2.COLOR_RGB2LAB).astype(np.float32)
    src, ref = lab_h[N], (lab_b[skin] if skin.any() else lab_h[N])
    k = np.array([1.0, 0.0, 0.0])  # lightness: mean and spread; colour: the mean only (its spread overshot)
    lab_h = lab_h - src.mean(0) + ref.mean(0) + k * (lab_h - src.mean(0)) * (ref.std(0) / (src.std(0) + 1e-6) - 1)
    rgb = cv2.cvtColor(np.clip(lab_h, 0, 255).astype(np.uint8), cv2.COLOR_LAB2RGB).astype(np.float32)
    a = cv2.GaussianBlur(hand[..., 3].astype(np.float32) / 255, (0, 0), 1.2)[..., None]
    if P.get("hand_from"):  # the hand as an earlier pass redrew it at the same place (a picked start still)
        if P.get("hand_from_at"):  # or in another clip's crop, at its own size, shifted by [dx, dy]: verse 9's
            # snapper, his head scaled to verse 8's, with verse 8's hand
            dx, dy = P["hand_from_at"]
            src = np.asarray(Image.open(P["hand_from"]).convert("RGB"), np.float32)
            rgb = cv2.warpAffine(src, np.float32([[1, 0, dx], [0, 1, dy]]), (w, h), borderMode=cv2.BORDER_REPLICATE)
        else:
            rgb = np.asarray(Image.open(P["hand_from"]).convert("RGB").resize((w, h), Image.LANCZOS), np.float32)
        # its alpha grown 2 px, or shrunk by "hand_from_erode" px where the hand now lies over his coat, not the night
        # it was drawn on (verse 9's hand at his chest kept a dark rim)
        ke = int(P.get("hand_from_erode", 0))
        ha = cv2.erode(hand[..., 3], np.ones((2 * ke + 1,) * 2, np.uint8)) if ke else cv2.dilate(hand[..., 3], np.ones((5, 5), np.uint8))
        a = cv2.GaussianBlur(ha.astype(np.float32) / 255, (0, 0), 1.2)[..., None]
    out = (img * (1 - a) + rgb * a).astype(np.uint8)
    if P.get("top_from"):  # the top rows from a picked start still made on a shorter crop with the same top, scale
        # and width ({"image", "rows", "feather"}): verse 9's crop taken down past his hanging hand, which stayed
        # below the first crop's edge in the composite
        T = P["top_from"]
        top = np.asarray(Image.open(T["image"]).convert("RGB"), np.float32)
        r1, fe = int(T["rows"]), int(T.get("feather", 20))
        wgt = np.clip((r1 - np.arange(h)) / fe, 0, 1)[:, None, None]  # 1 above r1 - fe, 0 from r1
        wgt[top.shape[0]:] = 0
        tp = np.zeros_like(out, np.float32)
        tp[:min(h, top.shape[0])] = top[:h]
        out = (out * (1 - wgt) + tp * wgt).astype(np.uint8)
    m = cv2.dilate((N | clear | sleeve | (skin_of(base, keep))).astype(np.uint8) * 255,
                   np.ones((2 * P.get("grow", 12) + 1,) * 2, np.uint8))
    for x0, y0, x1, y1 in P.get("protect", []):  # never redrawn: his face
        m[y0:y1, x0:x1] = 0
    if P.get("sleeve", {}).get("his"):  # nor the carolers in front
        m[front] = 0
    m = cv2.GaussianBlur(m, (0, 0), 4)
    if P.get("bg_only"):
        out = bg_img
    OUT.mkdir(parents=True, exist_ok=True)
    sfx = P.get("suffix", "")  # e.g. "_hold": verse 9's background refilled for the composite's "hold", the paste
    # that started its picked still kept
    Image.fromarray(out).save(OUT / f"{face}_paste{sfx}.png")
    Image.fromarray(np.dstack([m] * 3)).save(OUT / f"{face}_paste{sfx}_mask.png")
    sheet = [base, img, out, (out * (1 - 0.5 * m[..., None] / 255) + np.array([255, 60, 60]) * 0.5 * m[..., None] / 255)]
    Image.fromarray(np.concatenate([np.asarray(x, np.uint8)[150:700, 0:360] for x in sheet], 1)).save(
        f"review/m4/snap_paste_{face}{sfx}.jpg", quality=88)
    print(f"{OUT / (face + '_paste' + sfx + '.png')}: hand {int(N.sum())} px, base hand cleared {int(clear.sum())} px, sleeve {int(sleeve.sum())} px, "
          f"mask {int((m > 127).sum())} px")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("step", nargs="?", default="boxes", choices=["boxes", "paste", "arm", "crop"])
    ap.add_argument("--config")
    ap.add_argument("--face")
    ap.add_argument("--variant", help="paste: the guide's paste with its block of this name laid over it (e.g. bg)")
    a = ap.parse_args()
    {"boxes": main, "paste": lambda: paste(a.config, a.face, a.variant), "arm": lambda: arm(a.config, a.face),
     "crop": lambda: crop(a.config, a.face)}[a.step]()
