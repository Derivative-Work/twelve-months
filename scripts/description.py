"""The release's words off screen, from the configs the cards come from (production log 66):

- docs/youtube_description.txt: the video's description for YouTube (plain text, at most 5,000 characters,
  no angle brackets): what it is, who made it, the chapters (from config/release.json), the notes the M6 audits asked
  for (config/closing_cards.json "description"), what the set stands for ("set"), the tools, the main sources, and a
  link to the full list.
- docs/sources.md: every card's and note's claims with their links: the fact cards (config/fact_cards.json), the
  cards on black, the end cards, the closing cards, the notes and the set.

Usage: .venv/bin/python -I scripts/description.py   (from the repo root)
"""
import json
import sys
from pathlib import Path

REPO = "https://github.com/Derivative-Work/twelve-months"
rel = json.loads(Path("config/release.json").read_text())
close = json.loads(Path("config/closing_cards.json").read_text())
facts = json.loads(Path("config/fact_cards.json").read_text())["cards"]
FID = {c["id"]: c for c in facts}
evs = rel["events"]
STATUS_POST = "https://github.blog/news-insights/company-news/bringing-more-transparency-to-githubs-status-page/"
NOV_REPORT = "https://github.blog/news-insights/company-news/github-availability-report-november-2026/"


def mmss(t):
    return f"{int(t // 60)}:{int(t % 60):02d}"


# ---------- chapters: the month cards, November's opening (it has no card), the end cards, the closing cards ----------
chapters = [(0.0, "Intro")]
for e in evs:
    if "card" in e:
        chapters.append((e["t"], e["card"][0].capitalize()))
    elif e["src"] == "verse:v11_open" and not any(c[1] == "November" for c in chapters):
        chapters.append((e["t"], "November"))
chapters.append((next(e["t"] for e in evs if e["tm"] == "TM81"), "End cards"))
chapters.append((next(e["t"] for e in evs if e["tm"] == "TM84"), "Credits, power, disclosure and fairness"))
chapters.sort()
chapters = [(0.0, "Intro and January")] + chapters[2:]  # January's verse runs 9.4 s, under YouTube's 10 s chapter
chapters = [(int(t), name) for t, name in chapters]  # as YouTube reads them: whole seconds
for (a, _), (b, name) in zip(chapters, chapters[1:]):
    assert b - a >= 10, f"chapter before {name} is {b - a} s (YouTube: at least 10 s)"

credit = next(c for c in close["cards"] if c["role"] == "credit")
tools = next(ln["text"] for ln in credit["lines"] if ln["text"].startswith("Stills:")).replace("**", "")  # no bold here
claudia = next(ln["text"] for ln in credit["lines"] if "Claudia" in ln["text"])
disc_at = mmss(next(e["t"] for e in evs if e["tm"] == "TM85"))

D = ["A cumulative carol about GitHub’s 2026: each verse a month, each gift a reliability incident from GitHub’s own "
     "availability reports, sung to “The Twelve Days of Christmas”.", "",
     "AI-generated satire. Claude (Anthropic) wrote the lyrics and every card and made this video with Claude Code; "
     "Suno v6 generated the music and every voice, a cover of its public-domain seed of the carol. The creator edited "
     f"the audio and approved each step. Claude is part of the load the song is about, and Claude Code competes with "
     f"GitHub Copilot: the disclosure card at {disc_at} says how.", ""]
D += [f"{mmss(t)} {name}" for t, name in chapters] + [""]
D += ["NOTES"] + [f"• {ln['text']}" for ln in close["description"]] + [""]
D += ["THE SET"] + [f"• {s['on_screen']}: {s['means']}" for s in close["set"]] + [""]
D += ["MADE WITH", tools, claudia, ""]
D += ["SOURCES",
      f"Every card’s source, with links: {REPO}/blob/main/docs/sources.md",
      f"Status-page method (Apr 17): {STATUS_POST}",
      f"The Aug 17 outage: {FID['F08']['refs'][0]}", ""]
D += ["Video: CC BY-NC-SA 4.0. Code, prompts and logs: " + REPO]
# Straight quotes (production log 81): the Data API counts the description in UTF-8 bytes (5,000 at most), and a
# curly quote is 3 of them; with them the text was 4,937 characters but 5,026 bytes. The bullets stay.
ASCII_QUOTES = str.maketrans({"\u2019": "'", "\u2018": "'", "\u201c": '"', "\u201d": '"'})
text = ("\n".join(D) + "\n").translate(ASCII_QUOTES)
bad = [ch for ch in "<>" if ch in text]
out = Path("docs/youtube_description.txt")
out.parent.mkdir(parents=True, exist_ok=True)
assert len(text.encode()) <= 5000, f"the description is {len(text.encode())} bytes (YouTube: 5,000 at most)"
out.write_text(text)
print(f"{out}: {len(text)} characters, {len(text.encode())} bytes (YouTube: 5,000 at most){' ANGLE BRACKETS' if bad else ''}; "
      f"{len(chapters)} chapters")

# ---------- docs/sources.md: a list to check by hand ----------
def rows(path, ncol):
    """A fact-check log's table rows, as cells (an escaped pipe inside a cell is kept)."""
    out = []
    for ln in Path(path).read_text().splitlines():
        if ln.startswith("| ") and not ln.startswith("| ---"):
            cells = [c.strip() for c in ln.strip()[1:-1].split(" | ")]
            if len(cells) == ncol:
                out.append(cells)
    return out


CARDS_CHECK = rows("log/fact_checks/2026-12-18_cards.md", 5)  # card | claim | found | the page's words | card now
CLOSE_CHECK = rows("log/fact_checks/2026-12-18_closing.md", 4)  # claim | finding | source read | verbatim
CLOSE_KEYS = {"4% of public": "4%", "Sonnet 4.5": "Sonnet 4.5", "Opus 4.8 on Jun 16, 2026": "Opus 4.8",
              "Azure compute": "stake in Anthropic", "monthly availability report": "per-service uptime",
              "1.4 billion": "1.4 billion", "outside model providers": "outside model providers",
              "technical preview in 2021": "mass-market", "Pragmatic Engineer": "GitLab"}
UNREAD = [  # pages the agent's fetches never read: the human's first
    ("Business Insider, June 2026: GitHub sourcing compute from AWS (the set's extension cord)",
     "https://www.businessinsider.com/microsoft-github-amazon-ai-cloud-capacity-2026-6",
     "refused the fetch; the cord rests on TechRadar's report of it (Jun 16, 2026)"),
    ("SemiAnalysis's own Claude Code estimate (the disclosure's 4%)", "",
     "not found; the card cites OfficeChai's report of it (Feb 7, 2026), which was read"),
]
SET_READ = ("extension cord", "nursery tag")  # the set's lines read against a page by the agent (production log 60)


def found(words):
    return f"  - *Read Dec 18:* {words}" if words else "  - *Not read by the agent: check this one.*"


S = ["# Sources: a list to check", "",
     "Every claim the video's cards and its description make, the pages it rests on, and what those pages said when "
     "the production's agents read them on December 18, 2026 (their checks: `log/fact_checks/`; the cross-lab audit: "
     "`log/audits/`). Tick each box once you have read the page yourself. Generated by `scripts/description.py` from "
     "`config/fact_cards.json`, `config/closing_cards.json` and `config/release.json`.", "",
     "## Pages the agent could not read (check these first)", ""]
for what, url, why in UNREAD:
    S.append(f"- [ ] **{what}:** {why}" + (f"  \n  {url}" if url else ""))
S += ["- [ ] **The set's lines on the sale signs, the plaque, the roots, the chant and the coda** (below, marked *not "
      "read*): the brief's sources, given to the auditors but never fetched by the agent", ""]
S += ["## The fact cards", ""]
for c in facts:
    head = " · ".join(c["month"]) if "month" in c else c["head"]
    S.append(f"- [ ] **{c['id']} · {head}** ({c['tm']}, on “{c['line']}”): {c['body']} *({c['source']})*")
    S += [f"  - {r}" for r in c["refs"]]
    for _, claim, verdict, words, _ in [r for r in CARDS_CHECK if r[0] == c["id"]]:
        S.append(f"  - *Read Dec 18 ({verdict}):* {words}")
S += ["", "## The month cards", ""]
months = [e["card"] for e in evs if "card" in e]
S.append("- [ ] " + "; ".join(f"{m[0].capitalize()}: {m[1]}" for m in months) + " (December's card gives the target)")
S += [f"  - *Read Dec 18 ({r[2]}):* {r[3]}" for r in CARDS_CHECK if "month" in r[0]]
S += ["", "## The cards on black", ""]
for e in evs:
    sl = e.get("slate", {})
    if sl.get("style") == "card" and e["tm"] != "TM81":
        S.append(f"- [ ] **{e['tm']}:** “{' '.join(sl['lines'])}”" + (f" *({sl['source']})*" if sl.get("source") else ""))
        S.append(f"  - {STATUS_POST}")
        S += [f"  - *Read Dec 18 ({r[2]}):* {r[3]}" for r in CARDS_CHECK if "TM29" in r[0]]
t65 = next(e for e in evs if "tm65" in e)
S.append(f"- [ ] **TM65:** “{t65['tm65']['line']}” at {', '.join(t65['tm65']['stamps'])} UTC, Nov 25")
S.append("  - https://www.githubstatus.com/incidents/qn8mfv6q5hlx")
S += [f"  - *Read Dec 18 ({r[2]}):* {r[3]}" for r in CARDS_CHECK if r[0] == "TM65"]
S += ["", "## The end cards", "",
      "The third card is dated the day of release: read GitHub's blog and status page that day, and if GitHub has said "
      "the target is met or missed, the card changes (the brief's ending branches A and B).", ""]
end_refs = [FID["F12"]["refs"], [NOV_REPORT], ["https://github.blog/", "https://www.githubstatus.com/"]]
for e, refs in zip([e for e in evs if e["tm"] == "TM81"], end_refs):
    S.append(f"- [ ] “{' '.join(e['slate']['lines'])}”")
    S += [f"  - {r}" for r in refs]
S += ["", "## The closing cards", ""]
for c in close["cards"]:
    S += [f"### {c['tm']}: {c['head']}", ""]
    for ln in c["lines"]:
        S.append(f"- [ ] {ln['text']}")
        S += [f"  - {r}" for r in ln.get("sources", [])]
        key = next((v for k, v in CLOSE_KEYS.items() if k in ln["text"]), None)
        for r in [r for r in CLOSE_CHECK if key and key in r[0]][:1]:
            S.append(f"  - *Read Dec 18 ({r[1].replace('**', '')}):* {r[3]}" if r[3] != "—" else
                     f"  - *Checked Dec 18:* {r[1].replace('**', '')} ({r[2]})")
    if c.get("foot"):
        S.append(f"- [ ] *{c['foot']}*")
    S.append("")
pw = next((e["slate"] for e in evs if e.get("slate", {}).get("style") == "power"), None)
if pw:  # TM84a, what it took (production log 67): the numbers are the logs', the factors EIA's
    S += ["## What it took (TM84a)", "",
          "From every run's power log (`log/render_logs/*_power.json`, totalled by `scripts/power_card.py`); the "
          "conversion factors from the EIA.", ""]
    S += [f"- {' · '.join(r)}" for r in pw["table"]]
    S += [f"- [ ] {pw['headline']}: {pw['note']}"]
    S += [f"  - {u}" for u in close["power"]["sources"]] + [""]
S += ["## Notes (in the description)", "",
      "Each note restates a card above or adds to it; the pages under a note are the ones it adds. The notes came from "
      "the cross-lab audit's triage (`log/audits/2026-12-18_m6_triage.md`).", ""]
for ln in close["description"]:
    S.append(f"- [ ] {ln['text']}")
    S += [f"  - {r}" for r in ln.get("sources", [])]
S += ["", "## The set", ""]
for st in close["set"]:
    S.append(f"- [ ] **{st['on_screen']}:** {st['means']}")
    S += [f"  - {r}" for r in st.get("sources", [])]
    if not any(k in st["on_screen"] for k in SET_READ):
        S.append("  - *Not read by the agent: the brief's source.*")
Path("docs/sources.md").write_text("\n".join(S) + "\n")
n = sum(1 for ln in S if ln.lstrip().startswith("- http") or "http" in ln and ln.startswith("  - http"))
print(f"docs/sources.md: {len(S)} lines, {sum(ln.startswith('- [ ]') for ln in S)} boxes, "
      f"{sum(1 for ln in S if '*Read Dec 18' in ln)} with the page's words")
sys.exit(1 if bad or len(text) > 5000 else 0)
