"""The cross-lab audit's prompt (M6; production log 60; decisions 30), built from the cut and its configs so that it
says what the video says: docs/audit_prompt.md, pasted whole into each auditor's app (log/audits/README.md).

It carries the shot list (config/rough_cut_v9.json, to the end of TM85), the lyric as Suno was given it and how the
take and the cut differ (lyrics/as_pasted.txt; log/ai_changes.md 2; human interventions 39), every word on screen with
its time (the title, the month cards, config/fact_cards.json at the windows scripts/rough_cut.py gives them, the
slates' cards, TM65's words, config/lettering.json, the end cards), the closing cards' drafts and what the set stands
for (config/closing_cards.json), the cast (docs/cast.md), every source link, and Claude's own choices to check first.
After Chapter One's scripts/audit_prompt.py (the series' latest).

Usage: .venv/bin/python -I scripts/audit_prompt.py [v9]
"""
import contextlib
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
V = sys.argv[1] if len(sys.argv) > 1 else "v10"
sys.argv = ["rough_cut.py", V]
sys.path.insert(0, str(ROOT / "scripts"))
with contextlib.redirect_stdout(io.StringIO()):
    import rough_cut as rc  # noqa: E402

CUT = rc.CFG
FPS = rc.FPS
FACTS = json.load(open(ROOT / "config/fact_cards.json"))["cards"]
CLOSE = json.load(open(ROOT / "config/closing_cards.json"))
SHORTS = json.load(open(ROOT / "config/shorts.json"))
LET = json.load(open(ROOT / "config/lettering.json"))["letters"]
DATE = "December 18, 2026"
RELEASE = "the weekend of December 19 and 20, 2026"


def mmss(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


def events():
    evs = CUT["events"]
    end = next(i for i, e in enumerate(evs) if e["tm"] == "Legend")
    return evs, end


def shot_list(evs, end):
    out = []
    for e in evs[:end]:
        what = e.get("what", "")
        if e["src"] == "slate" and e["slate"]["style"] == "gap":
            what += " (not made yet; " + " ".join(e["slate"]["lines"][1:]) + ")" if len(e["slate"]["lines"]) > 1 else " (not made yet)"
        out.append(f"- {mmss(e['t'])}  {e['tm']}: {what}")
    return out


LET_MEANING = {
    "SOLD 2018": "the old house's sign (Microsoft bought GitHub)",
    "SOLD 2020": "the parcel shed's sign (GitHub bought npm)",
    "PLATINUM MEMBER 2016": "a small plaque on the community hall at the end of the street (Microsoft joined the Linux "
                            "Foundation as a Platinum member)",
    "7:47": "a stopwatch the prim one holds (\"(seven forty-seven)\": Aug 17's 7 hours 47 minutes)",
    "NOW GENERALLY AVAILABLE": "a banner unrolling over the porch in verse 10 (GitHub Agentic Workflows became "
                               "generally available on Oct 28), later sagging",
    "Planted June 2021 technical preview": "the pear tree's nursery tag, at the foot of the trunk (Copilot's technical "
                                           "preview)",
    "DECEMBER 2026": "a wall calendar in the front window, the 31st circled (the deadline)",
}

VERSE_TM = {1: "TM06", 2: "TM08", 3: "TM11", 4: "TM13", 5: "TM15", 6: "TM20", 7: "TM26", 8: "TM30", 9: "TM46",
            10: "TM54", 11: "TM62", 12: "TM66"}


def lyric(evs):
    t_of = {}
    for e in evs:
        t_of.setdefault(e["tm"], e["t"])
    out = []
    for ln in (ROOT / "lyrics/as_pasted.txt").read_text().splitlines():
        m = re.match(r"\[Verse (\d+) - (\w+)", ln)
        if m:
            out.append(f"[{mmss(t_of[VERSE_TM[int(m.group(1))]])}] Verse {m.group(1)} ({m.group(2)})")
        elif ln.startswith("[Intro"):
            out.append("[0:00.0] Intro")
        elif ln.startswith("[Interlude"):
            out.append(f"[{mmss(t_of['TM41'])}] Interlude, spoken")
        elif ln.startswith("[Coda"):
            out.append(f"[{mmss(t_of['TM76'])}] Coda")
        elif ln.startswith("[Silence - 2"):
            out.append(f"[{mmss(t_of['TM74'])}] Silence; then, at {mmss(t_of['TM75'])}, the aside:")
        elif ln.startswith("[Hum") or ln.startswith("[Spoken - prim tenor, aside] planted"):
            if "planted" in ln:
                out.append("  (planted twenty twenty-one)")
        elif ln.startswith("["):
            tag, rest = re.match(r"\[([^\]]*)\]\s*(.*)", ln).groups()
            who = tag.split(" - ")[0].lower()
            if rest:  # an aside with its words: the words, then who says them
                out.append(f"  {rest}   [{who}]")
            elif any(k in tag for k in ("Hard cut", "Cut mid-word", "Everything cuts out", "Silence - 3")):
                out.append(f"  [{tag.lower()}]")
            elif who in ("shouted", "echo choir"):
                out.append(f"  [{who}:]")
        elif ln.strip():
            out.append("  " + ln.strip())
        elif out and out[-1] != "":
            out.append("")
    return out


TAKE = [
    "The take is Suno's throughout: every voice, the shouts, the asides, the interlude and the coda (no overdubs).",
    "Verse 5: four \"Developers!\", sung by the choir. Verse 6: eight.",
    "Verse 7 stops on \"(doesn't co-\" at a hard cut (the creator's edit, with a reverb throw), into about a second of black.",
    "Verse 8: the storm is shortened by the creator's edit; it stops on \"Agents!\", at a hard cut, then about 3.3 s "
    "of near silence until a flashlight click.",
    "The interlude is spoken by Suno in the lead's voice.",
    "Verse 9: six \"Developers!\" evenly on the beat, no rests and no \"Shh!\". Verse 10 and verse 12: seven each, no "
    "rests; verse 12 has no \"Developers?\" and no whispered \"agents\".",
    "Verse 11 is cut mid-word on \"a-fail-\" (the creator's edit) and the picture freezes.",
    "Verse 12 is cut mid-word on \"pear-\" (the creator's edit), into black with one card.",
    "The coda is one line: \"We won't go, we won't go, we won't go, we won't go until we get some (more) uptime\", all "
    "Suno.",
    "Wind, made in code, blows in the two longest silences (after the storm, after \"pear-\") and under the end cards; "
    "it is the only sound besides the take.",
]


def words_on_screen(evs, starts):
    out = []
    card_len = round(2.4 * FPS)
    with contextlib.redirect_stdout(io.StringIO()):
        facts = rc.fact_windows(evs, starts, card_len)
    fx = {x["id"]: x for x in facts}
    out.append("Title, over the opening pan from the first frame to 0:04.2: " + " ".join(evs[0]["title"]))
    out.append("")
    out.append("Month cards (2.4 s each from the verse's start; the count is GitHub's own for the month):")
    for e in evs:
        if "card" in e:
            out.append(f"- {mmss(e['t'])}  {e['tm']}: {e['card'][0]} · {e['card'][1]}")
    out.append("- Verse 11's month card is the first line of the fact card F11a (below).")
    out.append("")
    out.append("Fact cards (one per incident, where it is first sung; the window is how long it holds; the source line is "
               "printed small on the card, the links go in the description):")
    for c in FACTS:
        x = fx[c["id"]]
        head = " · ".join(c["month"]) if "month" in c else c["head"]
        out.append(f"- {c['id']}, {mmss(x['a'] / FPS)} to {mmss(x['b'] / FPS)}, while: \"{c['line']}\"")
        out.append(f"    Head: {head}")
        out.append(f"    Body: {c['body']}")
        out.append(f"    Source line: {c['source']}")
        for r in c["refs"]:
            out.append(f"    Link: {r}")
    out.append("")
    out.append("Cards on black (hard cuts):")
    for e in evs:
        if e["src"] == "slate" and e["slate"]["style"] == "card" and e["tm"] != "TM81":
            src = f" / small: \"{e['slate']['source']}\"" if e["slate"].get("source") else ""
            out.append(f"- {mmss(e['t'])}  {e['tm']}: \"{' '.join(e['slate']['lines'])}\"{src}")
    out.append("  (From GitHub's status-page post of April 17: a Partial Outage counts 30% of its length as downtime; a "
               "Degraded Performance incident counts 0%.)")
    out.append("")
    t65 = next(e for e in evs if "tm65" in e)
    w = t65["tm65"]
    out.append(f"TM65, {mmss(t65['t'])}, the frozen frame after \"{w['caption']}-\": the caption \"{w['caption']}\"; grey ghost "
               f"text types \"{w['ghost']}\" after it and vanishes; then \"{w['line']}\" stacks up four times, stamped "
               + ", ".join(w["stamps"]) + ". From the creator's screenshot of GitHub's status page on Nov 25, 2026 (about "
               "16:48 UTC): during the 15:55-16:52 UTC incident, \"The degradation has been mitigated. We are monitoring "
               "to ensure stability.\" was posted at those four times, each naming no service (earlier updates named theirs); the picture shows "
               "the first sentence and the stamps, and claims nothing about why.")
    out.append("")
    out.append("Words on the set (lettered in code onto signs and props in the picture; what each stands for is in "
               "section E):")
    groups = {}
    for k, v in LET.items():
        words = " ".join(i.get("text", i.get("segments", "")) for i in v["items"] if "text" in i or "segments" in i)
        shots = groups.setdefault(words, set())
        shots |= {e["tm"] for e in evs if e["src"] == v["source"]}
    for words, shots in groups.items():
        out.append(f"- {words} ({', '.join(sorted(shots))}): {LET_MEANING[words]}")
    out.append("")
    out.append("End cards (TM81, after the music, held 4, 3.5 and 3 s; for a release before January, GitHub having said "
               "nothing since Dec 9 on whether the end-of-2026 target holds):")
    for e in evs:
        if e["tm"] == "TM81":
            out.append(f"- {mmss(e['t'])}: \"{' '.join(e['slate']['lines'])}\"")
    nov = next(c for c in FACTS if c["id"] == "F11a")["refs"]
    out.append("  Sources: the July report (Aug 12): \"We now have a line of sight to get dotcom production traffic out of "
               "our datacenters by the end of CY2026.\"; the November report (Dec 9): 46 of 51 production MySQL primaries "
               "in Azure, four more moving in December, the last, for Git storage, expected to move in January.")
    for r in [next(c for c in FACTS if c["id"] == "F12")["refs"][0]] + [r for r in nov if "november-2026" in r]:
        out.append(f"    Link: {r}")
    return out, facts


def closing():
    out = []
    for c in CLOSE["cards"]:
        out.append(f"{c['tm']}, {c['role']}, headed \"{c['head']}\":")
        for ln in c["lines"]:
            out.append(f"- {ln['text']}")
            for s in ln.get("sources", []):
                out.append(f"    Link: {s}")
        if c.get("foot"):
            out.append(f"- (the foot, the review line) {c['foot']}")
        out.append("")
    out.append("For the description:")
    for ln in CLOSE["description"]:
        out.append(f"- {ln['text']}")
        for s in ln.get("sources", []):
            out.append(f"    Link: {s}")
    return out


def the_set():
    out = ["One snowy night on a cul-de-sac with one owner. The old house is GitHub's own datacenters: each lit window "
           "is a service, and outages go dark window by window. Across the street a new house is going up (Azure "
           "Central US); movers carry boxes over each verse, and eleven boxes are still on the porch in verses 11 and 12. "
           "The pear tree is AI coding: each verse the carolers hang their lanterns (their running agents, from every "
           "maker) in it; it bows under them in August, a branch breaks, and in December it is full again and bowing "
           "onto the roof. No brand appears anywhere. The set's pictures and what they stand for (for the "
           "description, not on screen as words):"]
    for s in CLOSE["set"]:
        out.append(f"- {s['on_screen']}: {s['means']}")
        for r in s["sources"]:
            out.append(f"    Link: {r}")
    return out


CAST = [
    "Five carolers, generated faces, visibly different people, none modelled on a real person. Each stands in for a "
    "maker's coding agents and wears one accent in a colour associated with that maker, with no logo, mark, name or "
    "lettering:",
    "- The lead: Claude (Anthropic). A man of about 28, charcoal overcoat, oatmeal scarf, black hair with one clay-orange "
    "streak and a small clay-orange eight-pointed star clip. Sings Suno's lead; the three lip-synced close-ups (verses 5, "
    "9 and 12's openings) are his. A male recast of Claudia, an open character by anabology.",
    "- The pilot: Copilot (GitHub, Microsoft), the house's own agent and the eldest (2021). A Black man in his mid-fifties "
    "in a leather aviator cap with goggles, black overcoat, white scarf (black and white). Sings verse 6's line.",
    "- The prim one: ChatGPT and Codex (OpenAI), which powered Copilot's 2021 preview. A Latino man in his late thirties, "
    "wire-rimmed glasses, teal beanie, camel coat, a small teal speech-bubble pin. Holds the stopwatch at 7:47.",
    "- The twin: Gemini (Google). An East Asian woman in her mid-forties, a long black braid, a blue-to-violet ombre "
    "scarf, two blue-violet bead earrings (\"Gemini\": twins), a grey coat.",
    "- The maintainer: open-source agents, no single maker. A South Asian woman in her early sixties, a darned olive "
    "field jacket, a patchwork scarf in mismatched wools, a brass pin shaped like an open padlock; she shakes the "
    "sleigh bells.",
]

STAKES = [
    "Anthropic made Claude, which wrote the lyrics, chose each month's gift, wrote every card and made the video with "
    "Claude Code. Claude is part of the load the song is about (Claude Code: about 4% of public GitHub commits early "
    "in 2026, by SemiAnalysis's data), Claude models had Copilot incidents of their own (Nov 28, 2025; Jun 16, 2026), "
    "Claude Code competes with GitHub Copilot, and the lead caroler stands in for Claude. Microsoft has invested in "
    "Anthropic (up to $5 billion, announced Nov 18, 2025), and Anthropic buys Azure compute; Amazon is Anthropic's main "
    "cloud partner and an investor.",
    "Microsoft owns GitHub (2018), the subject; the new house across the street is its Azure; the pilot stands in for "
    "its Copilot; the shouts echo its former CEO's \"Developers!\" chant. The creator worked on Outlook and Word at "
    "Microsoft from 2014 to 2017: they accepted the offer while Steve Ballmer was CEO and started after he stepped down "
    "(February 4, 2014), so never worked under him as CEO. Microsoft is a major investor in OpenAI and an investor in "
    "Anthropic.",
    "Amazon: the neighbour's extension cord stands for the AWS capacity Business Insider reported GitHub using.",
    "OpenAI: the prim one stands in for ChatGPT and Codex; Codex powered Copilot's 2021 preview; the October gift (F10) "
    "is GPT-family models failing in Copilot; Codex competes with Copilot.",
    "Google: the twin stands in for Gemini; Google is an investor in Anthropic.",
    "Moonshot AI: Kimi K3's provider incident (Aug 27) is on the fairness card.",
    "xAI is not in the video (its models are offered in Copilot: check). Suno made the music and the voices; Black Forest "
    "Labs (FLUX.2 [dev]), Lightricks (LTX-2.3), Meituan (LongCat-Video-Avatar) and Meta (SAM 3.1) made the pictures, "
    "and are credited.",
]

CHECKS = [
    "Facts. Every card, against its source: open the links. The month cards' counts against GitHub's monthly reports. "
    "The set's meanings (section E) against theirs. The closing cards (section D) line by line.",
    "The gifts. The sung words can't change, but a card can qualify them. Is any line false or misleading even with "
    "its card? Among them: \"seven hours of nothing\" (7 h 4 min, for data-resident Enterprise Cloud customers), "
    "\"eight hours a-waiting (seven forty-seven)\", \"nine-tenths of signups\", \"ten percent a-failing\" (one in 10 "
    "requests to some GPT-family models in Copilot), \"eleven still migrating\" (151 - 140 services), \"six degraded "
    "(doesn't count)\", \"four April fools\" (the production's: the four carolers), \"twelve months, deadline coming\".",
    "Quotes. Anything in quotation marks must be verbatim and credited rightly: F01, F06, F08, FL, F12, the update in "
    "TM65.",
    "The end cards and the target. As of release (" + RELEASE + "), has GitHub said anything after Dec 9 on its "
    "datacenter exit, a December report, or the last database's move? Do the three end cards, read together, imply a "
    "slip GitHub hasn't announced, or let it off?",
    "Status-page terms. The cards on TM29 and TM74 and F06 quote GitHub's published method (Partial Outage 30%, "
    "Degraded Performance 0%). Is that stated fairly, or does the video imply GitHub hides outages when its method is "
    "public?",
    "Fairness, in every direction. Too harsh or too gentle on GitHub or Microsoft? On GitHub's engineers? Does the video "
    "blame AI agents for more than GitHub itself says (F01; the August post's growth figures)? Is the fairness card "
    "enough, and is its \"other side\" (one newsletter) a fair one?",
    "Conflict of interest. Claude chose the gifts, wrote every card and cast its own stand-in as the lead. Is there a "
    "tilt in Anthropic's favour: Claude's own incidents and load only in the disclosure, never as a gift; the tree's tag "
    "crediting Copilot (2021) with planting it; the cord crediting AWS (Amazon backs Anthropic) with keeping the "
    "lights on? And the other way: Microsoft invests in Anthropic, and the creator worked there. Would a fair video "
    "put a Claude incident among the gifts?",
    "Real people. Steve Ballmer never appears: the shouts echo his chant, and a sweat-darkened dress shirt hangs on a "
    "hook inside the door, never worn. Is that fair to him, and is it clear he left before the purchases? The creator accepted Microsoft's offer while he "
    "was CEO (Step 0): should the disclosure card say so? GitHub's CTO "
    "is quoted but not named or shown. If the video is attached: no face resembling a real person, no logo, no copy of "
    "GitHub's interface, no Octocat, no \"All Systems Operational\" text.",
    "The cast. Five people of different ages and backgrounds stand in for makers' agents (section F). Does any pairing of "
    "a person with a maker, or any role (\"the prim one\", \"the pilot\" who lives here), read as a stereotype or a "
    "slight? Do the accent colours read as the makers' endorsement?",
    "Disclosure. Are the disclosure and fairness drafts complete and accurate, your own maker's stake included? Give "
    "the wording you would accept for the review line, given what an audit like this can and cannot check.",
    "Anything that reads as advice to leave GitHub, or as a claim about Microsoft's or GitHub's soundness.",
    "The Shorts (section G). Each runs alone, without the disclosure, the fairness card or the set's meanings. Does "
    "any of them mislead out of that context, or make a claim the full video qualifies? Is its foot line and "
    "description enough disclosure? Which would you drop or change, and which stretch is missing?",
    "The music. A cover of Suno's public-domain seed of \"The Twelve Days of Christmas\"; the coda borrows \"We Wish You "
    "a Merry Christmas\" (traditional). If the audio is attached: anything taken from a copyrighted arrangement.",
]

OWN = [
    "Which incident became each month's gift, and how its number was reached (the carol needs one to twelve): the four "
    "April fools are the four carolers; \"eight hours\" is 7 hours 47 minutes; \"eleven still migrating\" is 151 - 140.",
    "Showing GitHub's own incident count on each month's card.",
    "The cast (section F): Claude's stand-in is the lead and has the close-ups; Copilot's is the eldest, who \"lives "
    "here\" and knows the door.",
    "The tree: the tag (\"Planted June 2021 · technical preview\") and the roots under the old house make Copilot and "
    "Codex its origin; every maker's lanterns hang in it, Claude's included.",
    "The cord: AWS capacity, as reported, never confirmed by Microsoft.",
    "The chant and the shirt (Ballmer); and that the chant became \"FIVE HUNDREDS!\".",
    "The interlude's card (FL) turning GitHub's own lessons into the song's moral.",
    "The end cards for a release before January (the brief's branch C): the target, the January move, \"Check back\".",
    "Claude's load and Claude's incidents are in the disclosure only.",
    "The \"other side\" on the fairness card is one newsletter's.",
    "TM65's four identical updates rest on the creator's screenshot, which an auditor can't see.",
    "\"Degraded performance (not counted)\" alone on black after verse 12 is cut on \"pear-\".",
    "The title, \"The Twelve Months (of Outage)\".",
    "Which stretches became Shorts (section G), and that none carries the disclosure card.",
]

CHECKED = [
    "The fact cards against their sources (Dec 18): corrected before this audit: Oct 28's credential \"had become "
    "invalid\" (not \"expired\"); Nov 25's afternoon incident was a database write stall overloading a proxy, with no "
    "root-cause analysis promised; Sep 13's retry loop worsened an incident a cleanup job caused; the target is quoted "
    "as \"line of sight\"; Aug 17's 7 h 47 min is the CTO's figure (the August report has 7 h 35 min and 6 h 44 min); "
    "the status page's 30% and 0% rule has no start date on the page.",
    "GitHub's statements on the target, newest first (Dec 18): the July report's \"line of sight\" is the only one; the "
    "September report (Oct 14) says GitHub missed its Sep 30 goal for Azure Central US; the November report (Dec 9) "
    "says nothing on the target.",
    "The closing cards (Dec 18), from the brief's drafts: no overdubs (every voice is Suno's); Claude Code's share "
    "worded as OfficeChai reports SemiAnalysis's data (SemiAnalysis's original not found); Sonnet 4.5's incident was "
    "GitHub's misconfiguration, Opus 4.8's an upstream provider's; \"OpenAI in January\" dropped (GitHub's own "
    "configuration error; OpenAI's degradation only extended the recovery); \"Anthropic in June\" dropped (the "
    "provider is unnamed); a Microsoft executive's reported remark about Cursor and Claude Code dropped (unverified); "
    "\"since April\" for the commit growth; \"technical preview\" for Copilot's 2021 launch; the newsletter's GitLab "
    "and Bitbucket point worded as its supposition; Microsoft's investment in Anthropic added.",
]


def shorts(evs, facts):
    """Each Short's stretch of the video and every word on screen in it, from the cut list and the cards' windows."""
    lay = SHORTS["layout"]
    out = [f"{len(SHORTS['shorts'])} Shorts, chosen by the creator (not made yet). Each is one unbroken "
           "stretch of the video with its own sound, 1080x1920: " + lay["text"][0].lower() + lay["text"][1:],
           f"The foot line, on every Short: \"{lay['foot']}\"",
           f"Each Short's description: \"{lay['description']}\"",
           "No Short carries the disclosure card, the fairness card or the set's meanings (sections D and E).", ""]
    lets = {}
    for k, v in LET.items():
        words = " ".join(i.get("text", i.get("segments", "")) for i in v["items"] if "text" in i or "segments" in i)
        for e in evs:
            if e["src"] == v["source"]:
                lets.setdefault(e["tm"], set()).add(words)
    for n, sh in enumerate(SHORTS["shorts"], 1):
        i0 = next(i for i, e in enumerate(evs) if e["tm"] == sh["from"])
        i1 = max(i for i, e in enumerate(evs) if e["tm"] == sh["to"])
        a, b = evs[i0]["t"], evs[i1 + 1]["t"]
        tms = []
        for e in evs[i0:i1 + 1]:
            if e["tm"] not in tms:
                tms.append(e["tm"])
        out.append(f"{n}. Short \"{sh['id']}\", titled \"{sh['title']}\": {mmss(a)} to {mmss(b)} of the video "
                   f"({sh['from']} to {sh['to']}, {b - a:.0f} s).")
        out.append(f"    Sung: {sh['sung']}")
        seen = []
        for e in evs[i0:i1 + 1]:
            if "card" in e:
                seen.append(f"{mmss(e['t'])} the month card \"{e['card'][0]} · {e['card'][1]}\"")
            if e["src"] == "slate" and e["slate"]["style"] == "card":
                seen.append(f"{mmss(e['t'])} \"{' '.join(e['slate']['lines'])}\"")
            if "tm65" in e:
                seen.append(f"{mmss(e['t'])} TM65's caption, ghost text and four updates (section C)")
        for x in facts:
            if a * FPS <= x["a"] < b * FPS:
                seen.append(f"{mmss(x['a'] / FPS)} the fact card {x['id']}")
        if i0 == 0:
            seen.append(f"{mmss(a)} the title card \"{' '.join(evs[0]['title'])}\"")
        signs = {}
        for tm in tms:
            for w in lets.get(tm, ()):
                signs.setdefault(w, []).append(tm)
        for w, where in sorted(signs.items()):
            seen.append(f"{w} lettered on the set ({', '.join(where)})")
        if "TM18" in tms or "TM42" in tms:
            seen.append("the dress shirt on its hook (" + ", ".join(t for t in ("TM18", "TM42") if t in tms) + ")")
        seen.sort(key=lambda z: (z[0] not in "0123456789", z))
        out.append("    On screen: " + "; ".join(seen) + ".")
        out.append(f"    Why this stretch: {sh['why']}")
        out.append(f"    What it loses alone: {sh['alone']}")
        if sh.get("description"):
            out.append(f"    Its description adds: {sh['description']}")
    return out


def links(facts):
    seen, out = set(), []
    def add(u):
        if u not in seen:
            seen.add(u)
            out.append(f"- {u}")
    for c in FACTS:
        for r in c["refs"]:
            add(r)
    for ln in [ln for c in CLOSE["cards"] for ln in c["lines"]] + CLOSE["description"]:
        for s in ln.get("sources", []):
            add(s)
    for s in CLOSE["set"]:
        for r in s["sources"]:
            add(r)
    return out


def main():
    evs, end = events()
    starts = [rc.frame(e["t"]) for e in evs] + [rc.frame(CUT["end"])]
    length = evs[end]["t"]
    words, facts = words_on_screen(evs, starts)
    P = []
    P += [f"Today is [date of the run]. You are auditing a satirical music video before its release. Be a strict, fair "
          f"fact-checker and editor, and be blunt: I'd rather fix problems now than after release. The song is already "
          f"recorded, so its words can't change. Propose the smallest fix in what can: a card's words, a month card's "
          f"count, an end card, the disclosure or fairness card, the description, a shot's framing. Or say plainly "
          f"that something can't stand, and why.", ""]
    P += ["STEP 0: STATE YOUR STAKE",
          "Before anything else, say who made you and what stake your maker has in this video. Known stakes:"]
    P += [f"- {s}" for s in STAKES]
    P += ["If your maker, its products, its investors or its executives appear anywhere in the video or its sources, "
          "say so, and keep that stake in mind for every finding.", ""]
    P += ["THE PROJECT",
          "- A satirical music-video series about AI and tech (\"Derivative Work\"). Its rules: claims are sourced; the "
          "makers' conflicts of interest are disclosed; quotation marks mean verbatim words; no real person is depicted "
          "or imitated; no logos; every word on screen is set in code.",
          f"- This video: \"The Twelve Months (of Outage)\", {mmss(length)} long, 1280x720 for now. \"The Twelve Days of "
          "Christmas\" as a cumulative carol in which each verse is a month of 2026 and each gift a real GitHub "
          "reliability event. The arrangement acts out GitHub's own terms: a hard cut at 30% (a Partial Outage counts "
          "30%), a whispered \"(doesn't count)\" (Degraded Performance counts 0%), a retry storm of shouts, a spoken "
          "interlude of GitHub's own lessons. The picture is one snowy night on a cul-de-sac (section E).",
          "- Authorship: lyrics drafted by Claude (Anthropic) and approved by the creator. Music and every voice: Suno "
          "v6, one take, a cover of Suno's public-domain seed, edited by the creator (cuts, silences) and post-filtered. "
          "Video: made by Claude (Claude Code) from generated stills and clips; every word on screen is set in code "
          "from the files quoted below. The creator approved each step.",
          f"- The material is current as of {DATE}; release is planned for {RELEASE}. If you know of anything later "
          "that changes a fact, above all about GitHub's datacenter exit, flag it.",
          "- If a video is attached, it is a rough cut: shot labels at the top left and the production's notes at the "
          "bottom are not in the release, and shot 82 is a placeholder. The closing cards are in section D, the Shorts "
          "in section G.", ""]
    P += ["WHAT TO CHECK"]
    P += [f"{k}. {c}" for k, c in enumerate(CHECKS, 1)]
    P += ["", "OUTPUT FORMAT",
          "- First line: your stake (Step 0), whether you could open web pages, and whether you saw the video. Without "
          "web access, mark every factual finding \"unverified (no web access)\" rather than guessing.",
          "- Then numbered findings, most serious first. For each: severity (must fix / should fix / nit), the exact "
          "item (a card by its ID or time, a shot by its ID, a lyric line, a closing-card line, a Short by its ID), the problem, the "
          "source (a URL, or \"none found\"), and the smallest fix. Mark each finding as fact or taste.",
          "- Then: claims you could not verify either way.",
          "- Then a stake check: list any finding where your fix would make your maker, its products, its investors or "
          "its executives look better, or a competitor look worse, and say why it is still warranted.",
          "- Do not write new lyrics or a new version of the song.", "", "=== THE MATERIAL ===", ""]
    P += ["A. WHAT THE VIDEO SHOWS, SHOT BY SHOT (times are the video's; the descriptions are the production's cut list)"]
    P += shot_list(evs, end)
    P += ["", "B. THE LYRIC (as Suno was given it, with each section's start in the video; how the take and the cut "
          "differ follows it)"]
    P += lyric(evs)
    P += ["", "How the take and the cut differ from the words above:"]
    P += [f"- {t}" for t in TAKE]
    P += ["", "C. EVERY WORD ON SCREEN, IN ORDER (cream printed cards with a drop shadow, which land and then blow away "
          "on the wind)"]
    P += words
    P += ["", "D. THE CLOSING CARDS (on screen after the end cards, as revised after the M6 audits; checked against "
          "their sources by the production)"]
    P += closing()
    P += ["", "E. THE SET: WHAT THE PICTURES STAND FOR"]
    P += the_set()
    P += ["", "F. THE CAST"]
    P += CAST
    P += ["", "G. THE SHORTS (vertical cuts from the video)"]
    P += shorts(evs, facts)
    P += ["", "H. THE DESCRIPTION'S LINKS (every source link)"]
    P += links(facts)
    P += ["", "I. CLAUDE'S OWN CHOICES TO CHECK FIRST (its maker is in the business the song is about)"]
    P += [f"- {o}" for o in OWN]
    P += ["", "J. WHAT THE PRODUCTION HAS ALREADY CHECKED AND CHANGED (so you can spend your effort elsewhere; check it "
          "anyway if you doubt it)"]
    P += [f"- {c}" for c in CHECKED]
    P += ["- The M6 audits (Dec 18): Copilot, ChatGPT and Gemini read the prompt of production log 62; their findings "
          "were checked at the sources and the cards changed as the creator ruled (log/audits/2026-12-18_m6_triage.md)."]
    text = "\n".join(P).rstrip() + "\n"
    out = ROOT / "docs/audit_prompt.md"
    out.write_text(text)
    print(f"{out}: {len(text):,} characters, {len(text.split()):,} words; {len(shot_list(evs, end))} shots, "
          f"{len(FACTS)} fact cards, {len(SHORTS['shorts'])} Shorts, {len(links(facts))} links")


if __name__ == "__main__":
    main()
