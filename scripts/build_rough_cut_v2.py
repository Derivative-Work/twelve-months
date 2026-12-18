"""config/rough_cut_v2.json from rough cut 1's config/rough_cut.json: the B-roll's variations (decisions 22; production
log 50). Reads config/picks.json (a variation without a picked clip leaves rough cut 1's shot) and
config/rough_cut_v2_inputs.json (in-points, window sets).

Usage: .venv/bin/python -I scripts/build_rough_cut_v2.py [out.json]   (from the repo root; default config/rough_cut_v2.json)
"""
import copy
import json
import sys
from pathlib import Path

v1 = json.loads(Path("config/rough_cut.json").read_text())
v2 = copy.deepcopy(v1)
INPUTS = json.loads(Path("config/rough_cut_v2_inputs.json").read_text())
INS = INPUTS["in"]
PICKS = json.loads(Path("config/picks.json").read_text())["clips"]
WIN = INPUTS["windows"]

v2["_doc"] = (
    "Rough cut 2 (human interventions 38; decisions 22; production log 47): rough cut 1's cut (config/rough_cut.json; "
    "decisions 21) on the same Suno take, its B-roll varied so the countdowns' returning lines don't repeat the same "
    "clip: each gift's state builds through the year, the doors' porch keeps it, a different caroler catches the "
    "post-mortems and hangs a lantern each verse, a few reverse angles. Events as rough cut 1's; new: 'windows' (the "
    "old house's windows dark, going out or flickering, in code: 'set' names one of 'windows'), 'push' [from, to, "
    "centre x, y] (a slow push-in), 'snow' (the snow layer's flakes, else 'snow_layer' by the take's time on outdoor "
    "sources), a source's 'sign' (the guestbook page's corners: one signed line in ten) and 'indoor' (no snow layer). "
    "Times stay the take's: nothing is retimed.")
v2["windows"] = WIN
v2["snow_layer"] = {
    "_doc": "Flakes a frame in front of the outdoor B-roll, from each verse's start (the take's time): none to April, "
            "then heavier to December's 'heavy snow' (brief, TM66); none in the coda or after",
    "steps": [[-99, 0], [61.6, 60], [116.3, 120], [161.2, 160], [183.1, 220], [220.7, 280], [232.5, 450], [273.0, 0]]}

S = v2["sources"]
for k in ["shirt_lit", "shirt_dark", "reader_read", "reader_close", "coda", "w_dark", "tilt", "tag", "door_handle"]:
    S[k]["indoor"] = True  # no snow layer: inside, the interlude's dark, the coda, the appendix
S["g9"] = {"pick": "g9", "in": 3.2, "sign": [[880, 235], [1218, 268], [1015, 610], [632, 518]],
           "_in": "the pages settle by frame 80"}


def src(key, pick=None, **kw):
    S[key] = {"pick": pick or key, **kw}
    if key in INS:
        S[key]["in"] = INS[key]
    S[key].setdefault("in", 0)


for k in ["g3_pilot", "g3_prim", "g3_twin", "g3_maint", "g3_drift", "g3_heap", "g2_flood_q", "g2_flood_half",
          "g2_flood_most", "g2_spill", "g2_slow", "g7_more", "g7_most", "g7_last", "g7_sill_tl", "g8_more", "g8_most",
          "g11_back", "door_bang_env", "door_burst_env", "door_slam_env", "door_burst_half", "door_slam_half",
          "door_burst_dec", "door_slam_dec", "door_slow_dec"]:
    src(k)
for k in ["hang_lead", "hang_pilot", "hang_prim", "hang_twin", "hang_maint", "hang_lead_dark", "hang_pilot_dark"]:
    src(k)
src("g2_in_flood", indoor=True)
src("door_in_burst", indoor=True)
src("door_in_slam", indoor=True)
for k in ["g4_snow_l", "g4_deep_l", "g6_close_l", "g6_close_snow_l", "g6_close_clean_l", "g8_watch_door_l",
          "g8_watch_frost_l", "g9_dust_l", "g9_snow_l", "g10_sag_l", "w_rev_l", "w_rev_banner_l",
          "door_handle_frost_l", "door_handle_ice_l", "door_handle_snow_l"]:
    src(k[:-2], k, loop=True)
for k in ["g4_in_l", "g4_in_frost_l"]:
    src(k[:-2], k, loop=True, indoor=True)
for k in ["door_handle_frost", "door_handle_ice", "door_handle_snow"]:
    S[k]["indoor"] = True
S["w_rev"]["clean"] = [[87, 121]]
S["w_rev_banner"]["clean"] = [[0, 26]]  # w_rev_banner_l s1225: the focus pulls to the fence from frame 27
S["g4_in_frost"]["clean"] = [[58, 121]]  # g4_in_frost_l s1225: a dark shape passes low in front of the glass, 21-57  # w_rev_l s1225: a van crosses the street from frame 20 to 86 (production log 48)
# the retries (production log 49): a picked retry stands in for its first try
for k, alt in {"g3_pilot": "g3_pilot_2", "g3_maint": "g3_maint_2", "g9_snow": "g9_snow_l_2",
               "hang_twin": "hang_twin_2", "hang_lead_dark": "hang_lead_dark_2"}.items():
    if alt in PICKS:
        S[k]["pick"] = alt
        S[k]["in"] = INS.get(alt, 0)
SKIPPED = []


def have(key):
    """A source with a picked clip; a variation without one leaves rough cut 1's shot in place."""
    ok = key in S and S[key]["pick"] in PICKS
    if not ok and key not in SKIPPED:
        SKIPPED.append(key)
    return ok

E = v2["events"]


def at(t, s=None):
    hits = [e for e in E if abs(e["t"] - t) < 0.01 and (s is None or e["src"] == s)]
    assert len(hits) == 1, (t, s, hits)
    return hits[0]


def swap(t, old, new, what=None, marks=None, **kw):
    e = at(t, old)
    if not have(new):
        return None
    e["src"] = new
    if what:
        e["what"] = what
    if marks is not None:
        e["marks"] = marks
    e.pop("in", None)
    e.update(kw)
    return e


def insert_before(t, old, new, n, what, marks=(), **kw):
    """An insert of n seconds at the start of an event, which then starts n later."""
    e = at(t, old)
    if not have(new):
        return {}
    i = E.index(e)
    E.insert(i, {"t": t, "tm": e["tm"], "src": new, "what": what, "marks": list(marks), **kw})
    e["t"] = round(t + n, 3)
    return e


NEW = "R: New in rough cut 2 (decisions 22): "
# G1: a lantern hung each verse, then the tree; the tree's returns pushed in
insert_before(26.7, "g1b", "hang_lead", 2.0, "G1: the lead hangs one more lantern",
              [NEW + "each verse a different caroler hangs one more lantern in the tree (the brief: 'each verse the "
                     "carolers hang their lanterns'), then the tree"])
insert_before(40.7, "g1b", "hang_pilot", 2.0, "G1: the pilot hangs one").update(push=[1.0, 1.05, 760, 330])
insert_before(57.0, "g1b", "hang_prim", 2.0, "G1: the prim one hangs one").update(push=[1.05, 1.1, 760, 330])
insert_before(77.8, "g1c", "hang_twin", 2.0, "G1: the twin hangs one")
insert_before(102.2, "g1c", "hang_maint", 2.0, "G1: the maintainer hangs one").update(push=[1.0, 1.06, 700, 300])
insert_before(178.5, "g1e", "hang_lead_dark", 1.3,  # hang_lead_dark_2 s1226 drops the lantern at 34
              "G1: the lead hangs one among the dark ones").update(
    push=[1.0, 1.06, 640, 330])
insert_before(213.6, "g1e", "hang_pilot_dark", 2.0, "G1: the pilot hangs one among the dark ones").update(
    push=[1.0, 1.1, 640, 330])

# G2: the flood on a fuller pane each return, once from inside, then spilling, then in slow motion
swap(38.7, "g2_ret", "g2_flood_q", "G2: a few cards still on the glass", [
    NEW + "each return of G2 starts on a fuller pane; May's from inside the room; October's spill; December's in "
          "slow motion"])
swap(55.1, "g2_ret", "g2_flood_half", "G2: half the pane covered")
swap(75.9, "g2_ret", "g2_in_flood", "G2: from inside the room")
swap(100.2, "g2_ret", "g2_flood_most", "G2: most of the pane covered")
swap(211.6, "g2_ret", "g2_spill", "G2: the cards spill onto the porch roof")
swap(264.7, "g2_ret", "g2_slow", "G2: slow motion, the cards drifting down")

# G3: a different catcher each time; the dropped ones pile up
swap(52.6, "g3", "g3_pilot", "G3: the pilot catches them", [
    NEW + "a different caroler catches the post-mortems each time, and the dropped ones pile up on the step (and at "
          "the doors from June); in December nobody catches them"])
swap(73.6, "g3", "g3_prim", "G3: the prim one catches them")
swap(97.9, "g3", "g3_twin", "G3: the twin catches them")
swap(176.5, "g3", "g3_maint", "G3: the maintainer catches them")
swap(209.1, "g3", "g3_drift", "G3: the lead again, over the drift")
swap(262.2, "g3", "g3_heap", "G3: nobody catches them")

# G4: from inside in May and October; the snow on them as the verse's
swap(71.3, "g4", "g4_in", "G4: from inside the dark room", [
    NEW + "G4 from inside the dark room in May and October (shapes behind frosted glass, no faces); the snow on the "
          "four as their verse's"], push=[1.0, 1.04, 640, 300])  # the clip held still (production log 48)
swap(95.6, "g4", "g4_snow", "G4: more snow on them")
swap(206.7, "g4", "g4_in_frost", "G4: from inside, the glass frosted over", push=[1.0, 1.04, 640, 300])
e = swap(259.9, "g4", "g4_deep", "G4, the broad slowdown: deep snow on them")

# G6: the gauge close in July, October, December
if swap(113.9, "g6_hold", "g6_close", "G6: the gauge close (doesn't co-", None):
    at(113.9, "g6_close")["marks"] = at(113.9, "g6_close")["marks"] + [
        NEW + "G6's gauge close in July, October and December, frosting over, snowed on, then wiped clean, its "
              "needle where it was"]
swap(199.1, "g6_hold", "g6_close_snow", "G6: the gauge frosted and snowed on")
swap(252.2, "g6_hold", "g6_close_clean", "G6: the gauge wiped clean, the same reading")

# G7 and G8: the time-lapses go on
swap(124.2, "g7_ret", "g7_more", "G7: the time-lapse goes on", [
    NEW + "G7's and G8's time-lapses go on from where they ended, so the snow is deeper at every return; September's "
          "G7 on one sill"])
swap(168.3, "g7_ret", "g7_sill_tl", "G7, a jump cut: one sill")
swap(197.45, "g7_ret", "g7_most", "G7: deeper still", [
    "R: October's and December's G7 show the drift no deeper than July's end: LTX without a last-frame guide never "
    "built it up (the windows lit up or the camera wandered instead), and FLUX.2's masked inpaints for a deeper drift "
    "came back unchanged (production logs 48, 49); December's pushes in"])
swap(250.7, "g7_ret", "g7_last", "G7: the windows nearly buried", push=[1.0, 1.06, 640, 380])
swap(195.2, "g8_ret", "g8_more", "G8: the time-lapse goes on")
swap(247.9, "g8_ret", "g8_most", "G8: snow to their waists")
swap(197.1, "g8_stopwatch", "g8_watch_door", "G8: (seven forty-seven), held up to the doors",
     ["C: The stopwatch reads 7:47, in code"])
swap(249.8, "g8_stopwatch", "g8_watch_frost", "G8: (seven forty-seven), frosted",
     ["C: The stopwatch reads 7:47, in code"])

# G9, G10, G11
at(166.5, "g9")["marks"] = ["R: The guestbook's pages blow over in the clip's first 3 s; the cut starts once they "
                            "settle, the signatures drawn in code (one line in ten)"]
S["g9_dust"]["sign"] = S["g9"]["sign"]  # g9_snow s1226 sits within 0.1 px of the g9_guestbook pick
swap(192.7, "g9", "g9_dust", "G9: snow dusting the pages")
swap(245.7, "g9", "g9_snow", "G9: snow on the pages")
swap(244.5, "g10_unroll", "g10_sag", "G10: the banner, weeks later", [
    NEW + "the banner already up and sagging with snow, not unrolling again", "C: The banner's words, in code"])
swap(239.6, "g11", "g11_back", "G11: back for another; still eleven", ["C: Eleven boxes, counted in code if not"])

# W: the windows in code; October and December from the new house's lot
for t, w in [(132.0, WIN["storm"][0]), (140.3, WIN["storm"][1]), (141.5, WIN["storm"][2]), (142.2, WIN["storm"][3])]:
    e = at(t, "w_lit")
    e["windows"] = {"set": "front", **w}
    e["marks"] = []
at(128.3, "door_burst")["marks"] = [m for m in at(128.3, "door_burst")["marks"] if not m.startswith("C:")]
e = swap(188.3, "w_lit", "w_rev", "G10: ten percent a-failing, from across the street", [
    NEW + "W from the new house's lot in October and December; every tenth window flickers, in code"])
if e:
    e["windows"] = {"set": "rev", **WIN["rev_oct"]}
e = swap(242.1, "w_lit", "w_rev_banner", "G10: ten percent a-failing, the banner up")
if e:
    e["windows"] = {"set": "rev", **WIN["rev_dec"]}  # the banner hides the others
at(156.8, "w_dark")["marks"] = []
at(281.1, "w_dark")["marks"] = [m for m in at(281.1, "w_dark")["marks"] if not m.startswith("G:")]

# The doors: the porch keeps the year; D6 bangs twice; D10 from inside
e = swap(90.7, "door_bang", "door_bang_env", "D6: the door bangs open", [
    NEW + "the porch keeps the year: the dropped post-mortems at the door from June, half its light in September, "
          "the banner's edge, the boxes and deep snow in December; D10 from inside the hall"])
if e and have("door_slam_env"):
    e = at(92.7, "d5_gust")
    e.update(src="door_slam_env", what="D6: shut", marks=[])
    i = E.index(e)
    E.insert(i + 1, {"t": 93.4, "tm": "TM24", "src": "door_bang_env", "what": "D6: bangs open again", "marks": [],
                     "in": INS.get("door_bang_env_2", 0.3)})
for e in E:
    new = None
    if e["tm"] in ("TM37", "TM38", "TM39") and e["src"] in ("door_burst", "door_slam"):
        new = e["src"] + "_env"
    if e["tm"] == "TM51" and e["src"] in ("door_burst", "door_slam"):
        new = e["src"] + "_half"
    if e["tm"] == "TM60" and e["src"] in ("door_burst", "door_slam"):
        new = "door_in_burst" if e["src"] == "door_burst" else "door_in_slam"
    if e["tm"] == "TM70" and e["src"] in ("door_burst", "door_slam", "door_slow"):
        new = e["src"] + "_dec"
    if new and have(new):
        e["src"] = new

# what the variations still need (production logs 48, 49)
at(201.6, "door_in_burst")["marks"].append(
    "R: From inside the hall (October): four dark figures far off on the path, not five, in hats and coats unlike the "
    "cast's (two beanies, two aviator caps, a cream scarf); small and backlit, faces in shadow")
at(188.3, "w_rev")["marks"].append(
    "R: At this distance the tree's lit lanterns read as round glows, the unlit ones as boxes")
at(77.8, "hang_twin")["marks"].append(
    "R: The twin sets the lantern on top of a higher branch, half out of the picture: in every try at hooking it under "
    "the branch the hand took it away again")
at(71.3, "g4_in")["marks"].append(
    "R: Every take of G4 from inside held still (or a tripod walked in): the push-in is code, and October's plays its "
    "clean frames forward and back")

# the appendix: the door handle as the winter builds on it
e = at(322.1, "door_handle")
i = E.index(e)
hd = [(s, what) for s, what in [("door_handle_frost", "The rests, June and August: frost on the knob"),
                               ("door_handle_ice", "The rests, September and October: ice"),
                               ("door_handle_snow", "The rests, December: snow and icicles")] if have(s)]
for k, (s, what) in enumerate(hd):
    E.insert(i + 1 + k, {"t": round(324.1 + 2 * k, 3), "tm": "TM23 etc.", "src": s, "what": what, "marks": []})
for e in E[i + 1 + len(hd):]:
    e["t"] = round(e["t"] + 2 * len(hd), 3)
v2["end"] = round(v1["end"] + 2 * len(hd), 3)

ts = [e["t"] for e in E]
assert ts == sorted(ts), [x for x in zip(ts, ts[1:]) if x[1] < x[0]]
missing = [e["src"] for e in E if e["src"] != "slate" and not e["src"].startswith("verse:") and e["src"] not in S]
assert not missing, missing
unpicked = sorted({e["src"] for e in E if "pick" in S.get(e["src"], {}) and S[e["src"]]["pick"] not in PICKS})
assert not unpicked, unpicked
Path(sys.argv[1] if len(sys.argv) > 1 else "config/rough_cut_v2.json").write_text(json.dumps(v2, indent=2, ensure_ascii=False) + "\n")
print(len(E), "events; end", v2["end"], "; left as rough cut 1 (no pick):", ", ".join(SKIPPED) or "none")
