# Planning chat: Planned song: The Twelve Months of Outages (GitHub "reliability")

Source: https://claude.ai/share/4ec9f565-183d-4337-b720-4bc9a1b9954c (snapshot taken 2026-12-13T14:15:58.157003Z). Raw snapshot: `planning_chat.json`.
Tool calls are shown as one-line placeholders; tool results are omitted (they are in the raw JSON).

---

## 1. User (2026-11-25T16:03:02.369950Z)

GitHub is down, again. Look at what's known about their uptime history over the past year to see if this could fit as a song along the others in the project, along with genre suggestions. I already know I want to include a shot evoking the Microsoft "DEVELOPERS DEVELOPERS DEVELOPERS DEVELOPERS" meme

---

## 2. Claude (2026-11-25T16:09:33.984718Z)

I'll start by reading the project's existing song notes and researching GitHub's outages over the past year.

> *[Projects]*

> *[Searched the web]*

> *[Searched the web]*

> *[Projects]*

> *[Projects]*

> *[Projects]*

> *[Projects]*

> *[Projects]*

> *[Searched past chats]*

> *[Searched past chats]*

> *[Searched the web]*

> *[Read a page]*

> *[Read a page]*

> *[Read a page]*

> *[Read a page]*

> *[Read a page]*

> *[Read a page]*

> *[Read a page]*

> *[Searched the web]*

> *[Searched the web]*

> *[Read a page]*

> *[Searched the web]*

> *[Searched the web]*

> *[Searched the web]*

> *[Read a page]*

> *[Searched the web]*

> *[Searched the web]*

> *[Read a page]*

> *[Read a page]*

> *[Searched the web]*

> *[Searched past chats]*

> *[Searched past chats]*

> *[Ran a command]*

> *[Ran a command]*

> *[Ran a command]*

> *[Ran a command]*

> *[Ran a command]*

> *[Searched the web]*

> *[Searched the web]*

> *[Searched the web]*

> *[Ran a command]*

> *[Read a page]*

GitHub fits the series. It's a stronger AI story than All Systems Operational, but it's a second Microsoft outage song in a month, so it has to be clearly different from that one.

**Today:** when I checked a few minutes ago, GitHub's status page showed no open incidents and "All Systems Operational." Today's two logged incidents were both Copilot: code completions from 00:08 to 01:15 UTC, and MAI Code 2 from 11:58 to 12:03 UTC. An outside monitor reported the site down at 3:50 PM GMT. So whatever you're seeing may not be on the status page yet, which fits the song.

## The year in numbers

- **Official count:** GitHub's 12 monthly reports from November 2025 to October 2026 add up to 68 incidents (I summed them). The peak was 10 in April and the low was two in September.
- **Unofficial count:** StatusStack logged 307 GitHub incidents in the past 12 months. Another tracker logged 68 between Aug 27 and Nov 25. That's the same 68 the reports give for the whole year. The two sources count different things, so explain that on the card if you use it.
- **The big ones:**
  - Aug 6: Actions down for 10h 42m, which GitHub called "unacceptable".
  - Aug 17: 7 hours 47 minutes; "If you were trying to ship software that day, we let you down." During recovery, a client-side retry loop increased traffic.
  - Oct 7: two write outages in one day.
- **The cause is agents.** GitHub planned for 10x capacity in October 2025; by February it was designing for 30x. The CTO dated the surge to agentic development workflows, accelerating sharply since mid-December 2025. Monthly commits went from 1.4 billion to 2.9 billion since April.
- **The response:** every report repeats "availability, then capacity, then features." GitHub expects to move its main site out of its own datacenters by the end of 2026. Business Insider reported that Microsoft is renting AWS capacity for GitHub. Microsoft confirmed it's using third-party clouds but didn't comment on Amazon.
- **How "down" is counted:** since April 17, a Degraded Performance incident "would not affect the uptime percentage at all", and a Partial Outage counts 30% of its length. Also, the unofficial "Missing GitHub Status Page" tracker runs on GitHub Pages.
- **For fairness:** GitLab and Bitbucket haven't had comparable outages despite similar AI-driven growth, which suggests part of this is GitHub's own doing. Some incidents were caused by outside model providers, and GitHub publishes far more about its outages than most companies.

## Fit with the other songs

- **The overlap:** both songs are about Microsoft outages, and "All Systems Operational" is GitHub's own status-page headline. Don't use the status page as the singer again.
- **What makes it different:** it's a year-long pattern, not one bad day. And the AI link is direct, where the M365 report ruled out AI tooling.
- **The disclosure:** this is the series' biggest conflict of interest so far.
  - Claude Code wrote about 4% of public GitHub commits by February (an estimate from SemiAnalysis), so Claude is part of the load.
  - Copilot had an outage affecting the Claude Sonnet 4.5 model last November.
  - Microsoft treats Claude Code as a competitor: an executive spoke about overhauling GitHub to compete with Cursor and Claude Code.
  
  So the song should go after the agent traffic, including Claude's, not just GitHub's uptime. Otherwise it reads as an Anthropic ad.
- **The ending:** like Effective Immediately, it could end on dated cards: the November report (due in December), the first East US 3 traffic ramp (expected the first week of December), and the end-of-2026 datacenter target.

## The Ballmer shot

- **The date is disputed.** Sources give 2000, 2001 and 2006. The clip reached YouTube in March 2006, after a newsletter had circulated it earlier. Say "early 2000s" on screen.
- **Ballmer's own explanation** works on a fact card: "We want you, we want you, we want you."
- **Microsoft did a robot version itself**: a "Ballmerbot" in Bill Gates's TechEd 2008 keynote. That backs up a twist where the word turns into "Agents!"
- **Staging idea:** play the chant as the retry storm. Each "Developers!" is a retry with no pause, until the venue overloads. Then GitHub's fix arrives, consistent retry limits and retry budgets, and the chant gets cut off after three.
- **Likeness:** follow the leather-jacket rule from Effective Immediately. He never appears. Show a sweat-soaked dress shirt on an empty mic stand, and have the crowd do the chant. No lookalike, no real footage, no Microsoft marks, no Octocat.
- **For your disclosure card:** Ballmer was CEO until February 2014, so check whether your start at Microsoft overlapped with him.

## Genres

These avoid everything the series has used or ruled out. I've also left out sea shanty and gospel, which you've already been pitched for other songs.

1. **Pep-rally fight song, with marching band and drumline (my pick).** The chant fits naturally here: eWeek compared his 2008 encore to a football pep rally. Developers are the fans of a team that keeps losing. They weigh their options but find few, so they stay. Spell out "availability, then capacity, then features" as a cheer, make the scoreboard the incident count, and turn the stadium wave that never stops into the retry storm. Then the crowd turns out to be bots.
2. **Y2K big beat with a looped vocal sample.** It's from the same era as the chant, and the loop is the retry storm: it stacks until the mix clips. The risk is that it's close to the EDM you ruled out, so keep it breakbeat with no drop.
3. **A cumulative carol, "The Twelve Months."** It would come out in December, and there are exactly 12 reports, so each verse adds a month. The chant takes the "five gold rings" spot. The carol's tune is public domain, but the format is so heavily parodied that it's hard to surprise anyone with it.

Do you want me to save these findings as working notes in the project, or start drafting the fight-song structure?

---

## 3. User (2026-11-25T16:10:43.983311Z)

Draft the Christmas carol

---

## 4. Claude (2026-11-25T16:27:10.322876Z)

I'll draft it as a doc with the lyrics, a style prompt, video notes and a fact card for each verse. First I'm checking two more months of GitHub's reports so every verse is sourced.

> *[Claude Docs: Guide]*

> *[Read a page]*

> *[Read a page]*

> *[Loaded a skill]*

> *[Claude Docs: Batch]*

Outline is up in [The Twelve Months (of Outage): Draft](https://claude.ai/artifact/GQB2eTzmScy9mzKQAoyemq). Now writing the concept.

> *[Claude Docs: Guide]*

> *[Claude Docs: Update]*

> *[Claude Docs: Update]*

> *[Claude Docs: Update]*

> *[Read a page]*

> *[Read a page]*

> *[Claude Docs: Update]*

> *[Claude Docs: Update]*

> *[Claude Docs: Update]*

> *[Claude Docs: Update]*

> *[Claude Docs: Update]*

> *[Projects]*

I've drafted [The Twelve Months (of Outage)](https://claude.ai/artifact/GQB2eTzmScy9mzKQAoyemq): lyrics, a style prompt, a fact card for every line, a video brief, and disclosure notes. It runs about four minutes.

**How it works:**
- **Verses:** each verse is a month of 2026, and every number in a gift is true. They run from "two cache stampedes" (two waves of errors on Feb 9) through "four April fools" (code search fully down on April 1) to "twelve months, deadline coming" (GitHub's end-of-2026 target to leave its own datacenters).
- **The refrain:** every verse ends "and an agent in a pear tree." That's the cause: GitHub's CTO dates the agent surge to late December 2025.
- **The arrangement acts out GitHub's own terms:**
  - "six degraded" gets a whispered "(doesn't count)", because that level hasn't counted toward uptime since April.
  - The July verse stops 30% of the way through, which is how much a partial outage counts.
  - The November verse breaks off mid-word, like today's code-completion outage.
- **The Ballmer chant:** the choir belts "FIVE HUNDREDS!" (server errors) where "five gold rings" goes, and a shouting voice answers "Developers!" like a client retrying. It grows each verse until the August outage, where it turns into a storm and the song cuts out. After that it's capped at three, and the last "Developers?" gets a small "(agents)" in reply.
- **On screen:** Ballmer never appears. Following the leather-jacket rule from Effective Immediately, a sweat-soaked dress shirt hangs inside the door and nobody wears it.

**Before anything goes on screen:**
- **Two lines rest on news reports, not GitHub's own posts.** These are the CTO's late-December wording and his March post covering three incidents. Check both against the original posts.
- **The tune:** the familiar melody is public domain in the US, but a generator may not reproduce it. The doc lays out your options.
- **One more Claude conflict:** one of June's six incidents was a Claude model failing inside Copilot. I added it to the disclosure card.

I also saved short working notes to the project, in the same format as your other songs.

---

## 5. User (2026-11-25T16:35:08.696739Z)

I feel like there could be something in here about how Microsoft bought up all of the developer infra (GitHub, NPM, them being the first platinum-level sponsor of the Linux Foundation (IIRC)), and how they literally helped brought this about in the first place via GitHub Copilot. See if this fits, or if it could work as a visual joke

---

## 6. Claude (2026-11-25T16:37:05.468066Z)

I'll check the facts behind the idea first: the GitHub and npm purchases, Microsoft's Linux Foundation membership, and Copilot's origins.

> *[Searched the web]*

> *[Searched the web]*

> *[Searched the web]*

> *[Searched the web]*

It fits. It works best as a visual joke, plus at most one new spoken aside. The strongest piece is Copilot, more than the acquisitions. One correction first: Microsoft wasn't the first platinum member of the Linux Foundation.

**Checking the facts**

- **GitHub:** On October 25, 2018, Microsoft acquired GitHub, Inc. in a $7.5 billion stock transaction.
- **npm:** GitHub bought JavaScript packaging vendor npm for an undisclosed amount in March 2020. The deal closed in April. The year before, GitHub had acquired Dependabot and Pull Panda.
- **Linux Foundation:** Microsoft became a Linux Foundation Platinum Member on 16 November 2016, but others were already there. Other Platinum members, which pay about $500,000 for the privilege, include Cisco, Fujitsu, HPE, Huawei, IBM, Intel, NEC, Oracle, Qualcomm and Samsung. The fun part is the reversal: in 2001, Microsoft CEO Steve Ballmer described Linux as a "… cancer that attaches itself in an intellectual property sense to everything it touches."
- **"All of the developer infra" is too broad.** GitLab, Bitbucket, PyPI and Docker Hub aren't Microsoft's. A narrower version holds up for JavaScript developers: Microsoft builds or owns the editor (VS Code), the language (TypeScript), the package registry (npm), the host (GitHub), the CI (Actions) and the AI (Copilot).
- **Copilot is the real hook.** GitHub released Copilot in a complimentary technical preview on June 29, 2021. It was developed in collaboration with OpenAI and powered by OpenAI Codex, and OpenAI had received a $1 billion investment from GitHub's parent Microsoft. Best of all, Codex's training data contains both natural language and billions of lines of source code from publicly available sources, including code in public GitHub repositories. In other words, the tree grew from the house's own soil.

**Three things to keep straight**

- **Ballmer didn't buy any of it.** He left in February 2014, and every purchase came later, under Nadella. So the shirt on the hook stands for Microsoft's old love of developers, not the buyer.
- **Joining the Linux Foundation is a membership, not a purchase.** It gets a plaque, not a "SOLD" sign.
- **Copilot started the wave, but it isn't the whole surge.** Claude Code was about 4% of public commits by February. The tree should still hold everyone's lanterns, Claude's included.

**How it could look**

1. **Opening pan, under the intro:** the whole street has one owner. The old house has a "SOLD 2018" sign. A garden shed piled with parcels has "SOLD 2020" (npm is a package registry, so it stores packages).
2. **The pear tree:** a nursery tag on the trunk reads "Planted June 2021 · technical preview." Its roots run under the old house, because the tree was trained on what's inside.
3. **The punchline, in verse 12:** right after "Developers?" and "(agents)", the camera tilts down the trunk to that tag. The owner planted the tree that's now crushing his own roof. Then cut on "pear-".
4. **Optional background detail:** a small "Platinum Member, 2016" plaque on a community hall at the end of the street, with no sign of ownership.

**One optional lyric change**

Give the aside voice from "(seven forty-seven)" a closing footnote. It would come in the silence after the final cut: "(planted twenty twenty-one)". Otherwise, leave the lyrics alone and let the tag do the work.

Should I add this to the draft's video brief and fact cards?

---

## 7. User (2026-11-25T16:37:49.624186Z)

Yes roll it in

---

## 8. Claude (2026-11-25T16:40:20.569167Z)

> *[Loaded tools]*

> *[Claude Docs: Read]*

> *[Claude Docs: Guide]*

> *[Claude Docs: Update]*

> *[Claude Docs: Update]*

> *[Claude Docs: Update]*

> *[Claude Docs: Update]*

> *[Projects]*

I've added the ownership joke to the draft:

- **Concept:** a new "Who planted the tree" point.
- **Video brief:**
  - The opening pan shows one owner: "SOLD 2018" on the old house, "SOLD 2020" on the package shed, and only a plaque on the Linux Foundation hall.
  - The pear tree gets its "Planted June 2021" tag and roots running under the house.
  - Verse 12 now tilts down to that tag.
- **Not-to-copy list:** don't cast the shirt as the buyer.
- **Lyrics:** I added the spoken "(planted twenty twenty-one)" over black before the coda. It's easy to cut if you'd rather leave the lyrics as they were.
- **Fact cards:** the purchases, the Linux Foundation membership, Copilot's launch and Codex's training data, plus a note that Ballmer left in 2014. I took these from search results rather than opening each page, so check them before they go on screen.
- **Fairness card:** a line saying Copilot started AI coding, but the 2026 surge is everyone's agents.

The project notes are updated too.

---

## 9. User (2026-11-25T16:46:03.889960Z)

As expected, the generators are not using the public-domain source material, which IMO is required for the joke to land. How might this land if I just do it myself -- I've previously produced a cappella, and Tuna Fish (to be featured in We Never Saw Her) can create a convincing group from my voice alone

---

## 10. Claude (2026-11-25T16:47:40.696256Z)

> *[Searched past chats]*

Doing it yourself should land better, and it gives the song a stronger meaning than the generated version had. One thing to avoid is the one-man-crew visual you're using in Never Saw Her.

**Why it works**

- **The joke needs the tune.** Every gag hits a beat the listener already knows. "FIVE HUNDREDS!" only works where they expect "five gold rings," and the cuts only feel wrong because people know how each line should end.
- **Carolers sing unaccompanied.** Four people at a door is an a cappella setting, so dropping the organ and brass makes the sound match the picture.
- **The timing jokes get precise.** The 30% cut, the mid-word stop, the rests between shouts and the August pile-up are all timing. A recorded human part edits much more cleanly than a generated take.
- **The tool becomes the point.** One developer's voice multiplied by software is a good stand-in for agents. Use Tuna Fish's copies for the agents, not just for harmony, and strip them out at the end.

**How I'd split the voices**

| Part | Voice |
| --- | --- |
| Melody | You, natural voice |
| The other three carolers | Tuna Fish copies of you |
| "Developers!" | You, raw and off-mic. Shout it as yourself, not as a Ballmer impression, for the same reason there's no lookalike. |
| "Agents!" echoes and the "(agents)" whisper | Tuna Fish copies left deliberately robotic and on the grid. Stack the most of them for the August storm. |
| "(doesn't count)", "(seven forty-seven)", "(planted twenty twenty-one)" and the interlude reading | You, spoken |
| Coda | It starts with all four voices, the copies drop out one by one, and you sing "until we get some" and "(uptime)" alone. |

In the video, each lantern could light up when its copy sings. That ties the voices to the agents in the tree without adding a new prop.

**Things to watch**

- **Don't repeat Never Saw Her.** There, every crew member is the same man. Here, keep the four carolers visibly different people, and let the credits reveal that they're all your voice.
- **Write your own harmony.** Austin's 1909 tune is public domain, but most choir arrangements you'll have heard are later and still in copyright. The same goes for "We Wish You a Merry Christmas."
- **The credit turns the series' usual split around.** Something like: "Words: Claude. Tune: traditional, in Frederic Austin's 1909 version. Every voice: [you], multiplied with Tuna Fish, a harmonizer vibe-coded with Claude." The machine wrote the words and a person sang everything, which is worth a line on the disclosure card.
- **Show that the generators wouldn't sing the old tune.** In your tries, they wrote their own melodies instead of the public-domain one. That's worth a few seconds in the closing real-footage segment, as the series has done with other failures.

**A timing idea**

The twelve days of Christmas run from December 25 to January 5. Releasing anywhere in that window fits the song. Releasing on or after January 1 also means the end card can say whether GitHub actually met its end-of-2026 target, instead of choosing between three endings.

Should I replace the style prompt in the doc with this arrangement and voice plan?

---

## 11. User (2026-11-25T16:51:03.484297Z)

Yes go ahead

---

## 12. Claude (2026-11-25T16:52:42.593555Z)

> *[Claude Docs: Read]*

> *[Claude Docs: Update]*

> *[Claude Docs: Update]*

> *[Claude Docs: Update]*

> *[Projects]*

I replaced the style prompt in the doc with an "Arrangement and voices" section. It covers the 1909 tune, a reminder to write your own harmony, a tempo map, a table of who sings each part, recording notes for the shout and the August storm, and the credit line.

The rest of the doc is updated to match:

- **Lyrics:** the handbells and organ cues are gone. The coda now says the copies drop out one line at a time.
- **Video brief:**
  - A lantern lights up whenever one of Tuna Fish's copies sings.
  - A new closing segment of real footage shows the generators' made-up tunes and your recording session.
  - The "Not to copy" list now says to keep the four carolers visibly different people, so it doesn't repeat Never Saw Her's one-man crew.
- **Disclosure card:** it says the lyrics are the only generated part, and that Tuna Fish was itself built with Claude's help.
- **Production notes:** the tune and choir questions are settled. Two new open questions: whether to release in January so the ending is settled, and whether Tuna Fish's repo is public.

The project notes are updated too.

---

## 13. User (2026-11-25T17:16:14.118887Z)

also make the full shot/cut list, as this is going to influence how I write the arrangement

---

## 14. Claude (2026-11-25T17:21:49.046071Z)

I'll add the shot and cut list to the doc. It will include what each shot needs from the arrangement (holds, rests, cut points), since that's what affects your writing. First I'm totalling the section lengths so the timings are consistent.

> *[Ran a command]*

> *[Claude Docs: Read]*

> *[Claude Docs: Update]*

> *[Claude Docs: Update]*

> *[Claude Docs: Update]*

> *[Ran a command]*

> *[Claude Docs: Update]*

> *[Claude Docs: Update]*

> *[Claude Docs: Update]*

> *[Projects]*

I've added the full shot and cut list to [the draft](https://claude.ai/artifact/GQB2eTzmScy9mzKQAoyemq): 85 shots, TM01 to TM85. At about 110 beats per minute, the song runs about 5:06 and the whole video about 5:44, which is longer than the four minutes I first guessed, so I updated the lyrics section to match.

The section starts with eleven things the picture needs from your arrangement, because it cuts on the music. The ones that most affect the writing:

- **Intro:** about 20 seconds of hum around the two solo lines, so the opening pan can pass the three signs.
- **"FIVE HUNDREDS!":** a one-beat rest after every one, so the door bursts open on the next downbeat.
- **August storm:** about five bars that speed up from quarter notes to eighths to sixteenths, ending in a hard cut on a downbeat. The picture cuts on those beats.
- **Verse 12:** a held chord of 3 to 4 seconds after "(agents)", for the camera to tilt down to the "Planted June 2021" tag.
- **Coda:** four phrases, losing one voice each time, with one lantern going out per phrase.

Each gift shot is made once and reused in every countdown, so keep each gift line's rhythm the same from verse to verse. Verse 12's slower version gets retimed clips.

All the lengths are estimates, so the cut list should follow whatever timings your arrangement lands on. I also updated the project notes.

---

## 15. User (2026-11-25T17:27:59.158960Z)

Were you able to find any details about today's outage? In case you weren't, here you go

---

## 16. Claude (2026-11-25T17:29:02.593282Z)

Thanks. Your screenshot shows I got this wrong earlier. When I checked at the start of our chat, I reported that GitHub's status page showed no open incident. But this incident was posted at 15:55 UTC, about eight minutes before your first message. My check probably got a stale copy of the page. Let me see how the incident ended and whether there's any coverage yet.

> *[Read a page]*

> *[Searched the web]*

You were right that it was down. The incident started at 15:55 UTC, about eight minutes before your first message. My earlier check said there was no open incident, probably because it returned an out-of-date copy of the page.

**What happened**

- **How it spread:** it started with Actions and Webhooks, and by the time it was resolved it had affected Git Operations, Webhooks, API Requests, Issues, Pull Requests, Actions, Packages and Pages.
- **The cause GitHub gave:** at 16:14 UTC it said it was investigating increased failures caused by high database load and was working on mitigations to reduce that load. At 16:25 it said it had updated GitHub's database load distribution and was beginning to see recovery.
- **The end:** it was resolved at 16:52 UTC, so it lasted about an hour. There's no root cause yet; the page says "A detailed root cause analysis will be shared as soon as it is available."
- **Coverage:** Neowin reported that hundreds of users online report GitHub outage. Another outlet noted it followed merge timeouts on November 13 and 16, which had a different cause.

**Two details in your screenshot that fit the song**

1. **API Requests showed "100% uptime" over 90 days.** GitHub had listed it as having degraded performance at 16:21, earlier in the same incident. That's the "six degraded (doesn't count)" joke happening for real, so it belongs on the verse 6 fact card. Credit it to the status page as your screenshot showed it, around 16:48 UTC.
2. **The same update was posted four times in four minutes:** "The degradation has been mitigated. We are monitoring to ensure stability," at 16:44, 16:45, 16:47 and 16:48. It reads like a retry loop. The likelier explanation is one post per service, so a card should just show the four timestamps without claiming a bug.

**Where it goes**

- **Verse 11:** its card currently says "report due in December." It could name today's incident instead.
- **Keep the mid-word cut.** The code-completion outage it's based on was overnight, the same day, so both fit the November verse.
- **The four identical updates** could stack on screen during the silence after "a-fail-". That would stretch that silence from about 1.5 seconds to about 3, which changes your arrangement, so it's your call.

Should I add these to the doc, and do you want the longer silence for the stacked updates?

---

## 17. User (2026-11-25T17:29:44.846717Z)

Yes, roll them in

---

## 18. Claude (2026-11-25T17:31:19.116636Z)

> *[Claude Docs: Read]*

> *[Ran a command]*

> *[Claude Docs: Update]*

> *[Claude Docs: Update]*

> *[Projects]*

I've added today's outage to the draft, including the longer silence.

- **Verse 11's card** now reads "Nov 25: eight services degraded for 57 minutes."
- **The silence after "a-fail-"** is now about 3 seconds in the lyrics, the cut list and the list of things the arrangement must leave room for. After the ghost text, "The degradation has been mitigated." stacks up four times with GitHub's timestamps, 16:44 to 16:48.
- **Fact cards:** two new verse 11 rows cover the incident and the four identical updates. The second notes that it was probably one post per service, so the card doesn't claim a bug. The verse 6 card now has the API showing "100% uptime" during the outage, credited to your screenshot.
- **Timings:** the video now runs about 5:45, and the start times after verse 11 have moved by a second or two.
- **Sources:** a new "Nov 25 incident" group, plus a note that my first status check returned an out-of-date page.

GitHub hasn't published a root cause for today's outage yet, so I added "check before locking the verse 11 card" to the open questions. The project notes are updated too.

---

## 19. User (2026-12-13T02:52:49.462806Z)

Suno ended up releasing remixable versions of common carols for the holiday season, 12 Days of Christmas one of them. It works well. Of the takes I had it make, I'm happiest with two of them:

* one that evokes modern, well-produced a cappella, roughly evoking the Pentatonix
* one with operatic singers and occasional organ, roughly as if a church choir did one secular song

---

## 20. Claude (2026-12-13T02:54:30.304912Z)

> *[Searched the web]*

> *[Projects]*

> *[Searched past chats]*

I'd go with the modern a cappella take. The operatic one runs into two of your other songs.

**Why the a cappella take fits**

- **It matches the picture.** The video is four carolers singing unaccompanied on a doorstep, and that's what this take sounds like.
- **The polish is part of the joke.** A glossy holiday-video sound singing about retry storms and degraded performance plays like a corporate holiday card.
- **Vocal percussion can carry the August storm.** Its speed-up can sit on the beatbox instead of only on stacked shouts.

**Why I'd set the operatic take aside**

- **Factoring in P** is a Gilbert and Sullivan patter song staged as an amateur operatic society in a parish hall. Operatic singers plus organ would sound like the same troupe singing a carol.
- **Sandbox Rhapsody already covers operatic territory,** and Did Not Sign Up had to remove operatic and choir tags to stop sounding like it.
- **An organ doesn't belong on a snowy doorstep,** and the brief rules out church interiors. Keep it as a fallback.

**What changes in the plan**

- **The take becomes the master.** That makes your earlier note true: Suno has added a collection of over 40 seasonal classics from the public domain for you to reimagine, including Jingle Bells, Silent Night, The Twelve Days of Christmas. The tune was the reason you were going to sing it yourself, and that problem is now solved.
- **You still sing the human parts, as overdubs:**
  - the "Developers!" shout, as yourself
  - the spoken asides
  - the coda's last line
  
  The generated voices drop out one per phrase and you finish "until we get some" alone. That reads more clearly than before: the generated choir stands for the agents, and the person stays.
- **Tuna Fish becomes optional.** It's only needed if you want copies of your shout in the storm.
- **Run the post-filter on the Suno audio before your overdubs**, as in Never Saw Her, if it's ready.
- **Most of the arrangement requirements become edits.** Suno won't leave the one-beat rest after "FIVE HUNDREDS!", hold a chord after "(agents)", or stop 30% of the way through verse 7. You'll create those in the edit, or generate those sections separately.
- **You'll need to extend it.** Each holiday seed is short, between 35 seconds and 1 minute 19 seconds long, so most finished remixes will need an extend step to reach full song length. Check that every extended verse stays on the tune, especially "FIVE HUNDREDS!" on the drawn-out fifth line.
- **Check your plan's rights.** One write-up notes that what you may do with your version depends on your Suno plan, and the announcement never mentions that.
- **The closing segment tells a better story now.** Show your earlier attempts making up their own tunes, then the moment Suno publishes "Remix the Holiday Classics on Suno" on December 2, then this take. The tool followed the public-domain tune once the company packaged it.
- **Add the usual borrowing rule.** Style tags only, never the group's name. Don't stage the carolers as a lineup of singers on a plain studio backdrop.
- **Credits:** "Words: Claude. Music: Suno, remixing its public-domain 'The Twelve Days of Christmas.' Shouts, asides and the last line: [you]."

Should I rework the doc around the a cappella take? If you upload it, I can also mark its section and beat times and retime the cut list to match.

---

## 21. User (2026-12-13T02:58:43.086380Z)

give me a style prompt that leans even more into the sound

---

## 22. Claude (2026-12-13T02:59:19.813461Z)

Here's a style prompt that leans harder into polished modern a cappella. As usual it uses style tags only, with no group names.

**Style (v1.0)**

```
modern pop a cappella, all-vocal arrangement, no instruments, holiday a cappella, five-part close harmony, bright tenor lead with falsetto runs, deep sub-bass vocal bass, crisp beatbox percussion with tight kick and snare, mouth sleigh bells and hi-hats, layered "doo" and "dm" backing syllables, stacked vocal pads and swells, tight cutoffs, vocal brass stabs, glossy studio production, heavy vocal compression, transparent pitch correction, wide stereo vocal stacks, punchy and bright, 110 bpm, big final-verse lift
```

**Exclude styles**

```
piano, organ, strings, orchestra, synth, guitar, live drums, choir hall reverb, operatic vibrato, church choir, gospel, barbershop, doo-wop, EDM drop, trap hi-hats, audible autotune, lo-fi
```

**Notes for generating**

- **What each part of the prompt does:** "110 bpm" keeps it near the tempo the cut list assumes. "Barbershop" and "doo-wop" are excluded to keep it from sliding into older a cappella styles. "Operatic vibrato" and "church choir" keep it away from your other take.
- **If the beatbox buries the tune,** soften "crisp beatbox percussion" to "light vocal percussion" before changing anything else. If it drifts back toward a choir sound, add "close-mic'd, dry."
- **Give Suno only the sung carol.** Leave your overdubs out of the lyrics so Suno doesn't sing them: the shouts, the asides, "Shh!", the interlude and the coda's last line. Do the rests and cuts in the edit.
- **For the August verse,** a tag like "[Verse 8 - beatbox doubling, building]" gives the storm a beat that speeds up for your shouts to ride.

Should I put this in the doc when I rework it around the a cappella take?

---

## 23. User (2026-12-13T03:01:08.296708Z)

yes, wrap it in, including a ready-to-paste lyrics block

---

## 24. Claude (2026-12-13T03:04:18.932439Z)

> *[Claude Docs: Read]*

> *[Claude Docs: Update]*

> *[Claude Docs: Update]*

> *[Claude Docs: Update]*

> *[Claude Docs: Update]*

> *[Projects]*

I've reworked the doc around the a cappella take, and the Lyrics section now has a block ready to paste into Suno.

- **Arrangement and voices:** this now covers the Suno take as the main recording, style prompt v1.0 with its exclude list, and a table of who sings what. Suno sings the carol and "(Now generally available!)". You record the shout, the spoken lines, "Shh!" and the coda's last line. It also lists the edits Suno won't do, plus a new credit line. The operatic take is noted as a fallback.
- **Lyrics:** there are now two blocks:
  - The full script, still including your parts and the cuts, as a reference for the edit.
  - The block for Suno, with only the sung carol. Verses 7 and 11 stop where the edit cuts them. Verse 12 has an "(Oooooh)" for you to stretch into the 3 to 4 second hold after "(agents)".
- **Separate take for the storm:** a short block for the "Agents!" chant, to stack under your shouts in verse 8.
- **Other updates:**
  - The lanterns now stand for the generated voices.
  - The video brief says not to stage the carolers like a studio a cappella group.
  - The closing segment now shows the earlier failed attempts, Suno's December 2 release, and then the take that worked.
  - The disclosure card now credits Suno for the music.
  - There's a new open question about whether your Suno plan covers remixes of the holiday tracks.

The cut list timings are still estimates at about 110 beats per minute. Upload the final take and I'll retime them to it. The project notes are updated too.

---

## 25. User (2026-12-13T03:26:52.693303Z)

Check the video generation plan as used in the previous songs -- I get the distinct feeling that this one is going to need better lip-synced visuals than what I'm able to achieve with local models (unless there have been advancements since the plan was written)

---

## 26. Claude (2026-12-13T03:28:59.133480Z)

I'll start with the video pipeline your earlier songs used, then check what's changed in lip-sync tools since that plan was written.

> *[Searched past chats]*

> *[Projects]*

> *[Searched the web]*

> *[Searched the web]*

> *[Searched the web]*

> *[Searched the web]*

> *[Searched the web]*

> *[Read a page]*

> *[Read a page]*

The earlier songs mostly avoided lip sync, and this one can avoid most of it too. With a few staging changes, only about 16 seconds need real lip sync, and the tools for short shots like that have improved since your plan was written.

**The plan your earlier songs used**

- **Effective Immediately and Buy It on Margin:** LTX-2.3 clips and local image-model stills on the 5090 through ComfyUI, one Remotion look layer, every word made in code, and milestone gates. They avoided lip sync entirely: every performer was a silhouette, with no faces.
- **Torment Nexus:** flat painted card figures, also with no lip sync.
- **Read-Only:** the only one that tried. It used Blender mouths from Rhubarb on the vocal stem, plus an audio-driven model in ComfyUI marked "pick the current best."

**Staging changes that cut it down**

- **Shoot most of the singing from behind.** The carolers sing toward the door, so an over-the-shoulder shot keeps the door, where the shout comes from, in frame and hides their mouths. Breath clouds in the cold can show who's singing, drawn in code from each voice's volume, so they're exactly in sync. That fits the "every word made in code" rule.
- **Keep front shots wide, with scarves up.** At that distance, mouth errors don't show. It also keeps them from looking like a studio a cappella video, which the brief already rules out.
- **Take your voice off-screen in the coda.** "Until we get some" is your voice. Coming out of a caroler who sang Suno's lead all song, it would be a different voice from the same mouth. Hold on the dark house, or the carolers from behind as the last lantern goes out.
- **Backlight the interlude reader** so the flashlight lights the page, not the mouth.

That leaves three close-ups of the lead caroler, in verses 5, 9 and 12, about 16 seconds of singing in total.

**What's changed in the tools**

- **Local:**
  - LTX-2.3 has built-in audio-to-video. It uses temporal masking via the LTXV Set Audio Video Mask By Time node to enforce lip sync, and its guide says to keep text prompts focused on visual appearance, lighting, and character description — never describe motion or speech pacing. If your earlier tests described the singing in the prompt, try again without it.
  - InfiniteTalk, which is built on Wan, now runs in ComfyUI without add-ons, with only minor degradation for two-person shots.
  - The newest is LongCat-Video-Avatar 1.6, from Meituan: a human preference study ranks it second of six systems, behind OmniHuman-2.0, while the weights are published under the MIT license. That ranking comes from Meituan itself. Its setup page calls it a "heavy, research-grade setup" with examples on two GPUs, and gives no figures for whether it fits in 32 GB or how well it sings. Worth one test, not a commitment.
- **Cloud, for just those 16 seconds:** an independent test on December 7 gave each model the same singing clip. OmniHuman 2.0 had head tilts and smiles between lines; the most natural singer, with lips about 0.1 seconds late, which you can shift in the edit. VEED Fabric 1.0 had big, clear mouth shapes and was rated best for faces that fill the screen. OmniHuman 2.0 costs 84 credits per second at 720p, about 8 cents a second, so even ten takes of every close-up stays cheap.

**How I'd run it**

1. **Split the lead voice out.** Separate Suno's lead from the harmonies, with Suno's stems or a lead-vocal separation model in UVR. The lead track drives the close-ups.
2. **Test locally first.** Run one close-up (verse 5) through LTX-2.3 audio-to-video and InfiniteTalk, and LongCat 1.6 too if its INT8 version fits.
3. **Fall back to the cloud for the close-ups only.** If none of the local results pass, use OmniHuman 2.0 or Fabric for those three shots. Everything else stays local. Name the model and its maker, ByteDance for OmniHuman, on the disclosure card.
4. **You judge the lip sync.** Claude Code can pull still frames but can't watch motion or hear the timing.

Should I add a video generation plan section to the doc with these changes? That would include asset types, a lip-sync column in the cut list, the local-first test and gates, plus the restaged shots.

---

## 27. User (2026-12-13T03:42:01.684230Z)

yes include the plan. promisingly, LongCat 1.6's int8 safetensors for the base model is roughly 16 GB total

---

## 28. Claude (2026-12-13T03:44:39.927168Z)

> *[Claude Docs: Read]*

> *[Claude Docs: Update]*

> *[Claude Docs: Update]*

> *[Claude Docs: Update]*

> *[Claude Docs: Update]*

> *[Claude Docs: Update]*

> *[Claude Docs: Update]*

> *[Projects]*

The doc now has a video generation plan, and I've restaged the shots to match. With LongCat 1.6 at about 16 GB in INT8, it goes first in the lip-sync test.

- **Video generation plan:**
  - **Pipeline:** it reuses the one from your earlier songs: LTX-2.3 clips, local stills, one Remotion look layer and gates M1 to M6.
  - **Asset types:** a table of what's made in code, as stills, as clips, as lip-synced close-ups and as real footage.
  - **Breath clouds:** made in code and driven by each voice's part, so the over-the-shoulder shots read as singing without showing mouths.
  - **Timing map:** made with librosa and WhisperX, for retiming the cut list.
- **Lip-sync test:** verse 5's opening line ("month", "my", "me" give three lip closures to check) goes through four options in order:
  1. LongCat 1.6, in INT8 with its fast 8-step mode, starting at low resolution.
  2. LTX-2.3 audio-to-video, prompting for appearance only.
  3. InfiniteTalk.
  4. OmniHuman 2.0 or VEED Fabric in the cloud, as the fallback for the close-ups only.
  
  The doc spells out what counts as a pass.
- **Gates and guardrails:** what you approve at each milestone, plus reject rules. The rules cover faces resembling Ballmer, any logos, the shirt being worn, and carolers lined up like a studio group.
- **Restaged shots:**
  - Most of the singing is now shot over the carolers' shoulders.
  - Only the three close-ups of the lead caroler (TM15, TM46, TM66) are lip-synced.
  - The interlude reader is backlit.
  - Your coda line stays off-screen.
- **Disclosure card:** it now has a placeholder for naming each video model and its maker, including whichever lip-sync tool wins.

The 16 GB is weights only, and LongCat's own setup guide gives no memory figures, so the low-resolution test is the real check. The project notes are updated too.
