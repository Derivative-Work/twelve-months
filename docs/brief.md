<!-- Plain-text mirror of the Claude Doc https://claude.ai/artifact/GQB2eTzmScy9mzKQAoyemq (one tab, rev 79), read with the docs tools. The doc is the source of truth. Regenerate: scripts/mirror_brief.py. -->

# The Twelve Months (of Outage): Draft

2026-11-25 · Albert Armea

## Concept

A cumulative carol in which each verse is a month of 2026 and each gift is a real GitHub reliability event, while the arrangement acts out GitHub's own reliability terms.
- **Form:** "The Twelve Days of Christmas." Each verse opens "In the [Nth] month of outage, my true love gave to me." Verse n is month n of 2026, and every number in a gift is true (see the fact cards).
- **Narrator:** four carolers (developers) singing to their true love, GitHub, at the door of its old house. They keep coming back because they find few alternatives.
- **Anchor line:** "and an agent in a pear tree" ends every verse. It's the cause, present all year: the agent surge GitHub dates to the second half of December 2025.
- **Who planted the tree:** the whole street has one owner. Microsoft bought the house (GitHub, 2018) and the package shed (npm, 2020), then planted the pear tree in 2021 with Copilot, grown from code in public GitHub repositories. Everyone's agents hang in it now, Claude's included.
- **Why this carol:** the original is a pile of gifts (364 by day twelve) arriving faster than anyone could house them. That's a capacity problem.
- **The Ballmer chant:** it replaces the "five gold rings" melisma. The choir belts "FIVE HUNDREDS!" (server errors) and a shouting voice answers "Developers!", like a client retrying. It repeats more each verse, becomes the retry storm in August and takes the song down. After GitHub's fix it is capped at three, with growing pauses, and its last call is answered by "(agents)".

| Verse | GitHub's term | What the arrangement does |
| --- | --- | --- |
| 6 (June) | Degraded Performance, which since April 17 doesn't count toward uptime | A whisper after "six degraded": "(doesn't count)" |
| 7 (July) | Partial Outage, which counts 30% of its length | The verse stops about 30% of the way through |
| 8 (August) | Retry storm | The chant multiplies, echoes of "Agents!" pile up, then silence |
| Interlude | Post-incident lessons | A flat voice reads the fixes and the principle |
| 9 (September) | Limited functionality when a dependency fails | The countdown sings only every other gift |
| 10 (October) | "Generally available" | Backing voices announce a launch over "ten percent a-failing" |
| 11 (November) | Code completions disruption (Nov 25) | The line stops mid-word; ghost text finishes it on screen |
| 12 (December) | Retry budget | Three spaced calls, "Developers?", "(agents)", then the last note cuts out |

## Arrangement and voices

The master is Suno's modern a cappella remix of its public-domain "The Twelve Days of Christmas," and the creator adds the human parts on top. Suno released its holiday seeds on Dec 2, which solved the tune problem. The operatic take is kept only as a fallback, because it sits too close to Factoring in P's operatic society and Sandbox Rhapsody.

**Style (v1.0)**

```
modern pop a cappella, all-vocal arrangement, no instruments, holiday a cappella, five-part close harmony, bright tenor lead with falsetto runs, deep sub-bass vocal bass, crisp beatbox percussion with tight kick and snare, mouth sleigh bells and hi-hats, layered "doo" and "dm" backing syllables, stacked vocal pads and swells, tight cutoffs, vocal brass stabs, glossy studio production, heavy vocal compression, transparent pitch correction, wide stereo vocal stacks, punchy and bright, 110 bpm, big final-verse lift
```

**Exclude styles**

```
piano, organ, strings, orchestra, synth, guitar, live drums, choir hall reverb, operatic vibrato, church choir, gospel, barbershop, doo-wop, EDM drop, trap hi-hats, audible autotune, lo-fi
```

- **Steering:** if the beatbox buries the tune, soften "crisp beatbox percussion" to "light vocal percussion" first. If it drifts toward a choir sound, add "close-mic'd, dry."
- **Building it:** the seeds run 35 seconds to 1:19, so build the song with extend steps, splitting the lyrics at Verse 7 and Verse 9. Check that every section stays on the tune, especially "Fi-ive hun-dreds" on the drawn-out fifth line.
- **Rights:** what you may do with a remix depends on your Suno plan. Check it before release.
- **Post-filter:** run it on the Suno audio before the overdubs, as in Never Saw Her, if it's ready.

| Part | Voice |
| --- | --- |
| The carol: melody and harmony | The Suno take |
| "(Now generally available!)" | Suno, as a bright backing line |
| The "Agents!" echoes in the storm | A separate Suno take of the chant (block under Lyrics), stacked in the edit, or Tuna Fish copies of your shout |
| "Developers!" | You, raw and off-mic, as yourself. No Ballmer impression, for the same reason there's no lookalike. |
| "(doesn't count)," "(seven forty-seven)," "Shh!," the interlude and "(planted twenty twenty-one)" | You, spoken |
| "(agents)" | One generated voice, kept robotic: a slice of the Suno take or a Tuna Fish copy |
| Coda | Suno sings the three "we won't go" phrases, thinning out. You sing "until we get some" and "(uptime)" alone, dry. |

**Edits the take won't do for you:** the one-beat rest after each "Fi-ive hun-dreds!", the half bar for the whisper, the cuts in verses 7, 8, 11 and 12, the three-second silences, and the 3- to 4-second hold after "(agents)", built from verse 12's "(Oooh)" chord. If Suno doesn't thin the coda, do that in the edit too.

**Credit line:** "Words: Claude. Music: Suno, remixing its public-domain 'The Twelve Days of Christmas.' Shouts, asides and the last line: [creator]."

**Log:** the music is generated. Your overdubs are human interventions.

## Lyrics

About five minutes at roughly 110 beats per minute. Verses 7, 9 and 11 are short on purpose, and verse 8 never finishes. The full script includes your overdubs and marks the edits; the paste block below it is only what Suno sings.

**Full script**

```
[Intro - solo tenor, unaccompanied, slow]
We all went home for Christmas
and left the agents on.

[Hum - all four voices, opening chord]

[Verse 1 - January - choir]
In the first month of outage
my true love gave to me
an agent in a pear tree.

[Verse 2 - February]
In the second month of outage
my true love gave to me
two cache stampedes
and an agent in a pear tree.

[Verse 3 - March]
In the third month of outage
my true love gave to me
three post-mortems,
two cache stampedes
and an agent in a pear tree.

[Verse 4 - April]
In the fourth month of outage
my true love gave to me
four April fools,
three post-mortems,
two cache stampedes
and an agent in a pear tree.

[Verse 5 - May - full choir, broad]
In the fifth month of outage
my true love gave to me
FIVE HUN-DREDS!
[Shouted - breathless male baritone, conference-stage energy]
Developers! Developers! Developers! Developers!
[Choir]
Four April fools,
three post-mortems,
two cache stampedes
and an agent in a pear tree.

[Verse 6 - June]
In the sixth month of outage
my true love gave to me
six degraded
[Whispered] (doesn't count)
FIVE HUN-DREDS!
[Shouted - two voices, overlapping]
Developers! Developers! Developers! Developers!
Developers! Developers! Developers! Developers!
[Choir]
Four April fools,
three post-mortems,
two cache stampedes
and an agent in a pear tree.

[Verse 7 - July - partial outage, counts 30%]
In the seventh month of outage
my true love gave to me
seven hours of nothing,
six degraded
[Whispered] (doesn't co-
[Hard cut]

[Verse 8 - August - choir pushing ahead of the beat]
In the eighth month of outage
my true love gave to me
eight hours a-waiting
[Spoken - prim tenor, aside] (seven forty-seven)
seven hours of nothing,
six degraded
[Whispered] (doesn't count)
FIVE HUN-DREDS!
[Shouted - many voices, accelerating, overlapping]
Developers! Developers! Developers! Developers!
Developers! Developers! Developers! Developers!
[Echo choir - flat, robotic, multiplying]
(Agents! Agents! Agents! Agents!)
Developers! (Agents!) Developers! (Agents!)
Developers! (Agents!) Developers! (Agents!)
Develo- (Agents!) Deve- (Agents!) De- (Agents!) (Agents!) (Agents!)
[Everything cuts out]
[Silence - 3 seconds]

[Interlude - spoken, one flat voice]
Lessons.
Retry limits. Retry budgets. Timeouts.
Availability, then capacity, then features.

[Verse 9 - September - limited functionality, every other gift]
In the ninth month of outage
my true love gave to me
nine-tenths of signups,
seven hours of nothing,
FIVE HUN-DREDS!
[Shouted - one voice, spaced]
Developers! [rest 1 beat]
Developers! [rest 2 beats]
Developers! [rest half a beat]
Developers!
[Choir - sharply] Shh!
Three post-mortems
and an agent in a pear tree.

[Verse 10 - October]
In the tenth month of outage
my true love gave to me
ten percent a-failing
[Backing - bright, announcer] (Now generally available!)
nine-tenths of signups,
eight hours a-waiting
[Spoken aside] (seven forty-seven)
seven hours of nothing,
six degraded
[Whispered] (doesn't count)
FIVE HUN-DREDS!
[Shouted - one voice, spaced]
Developers! [rest 1 beat]
Developers! [rest 2 beats]
Developers! [rest 4 beats]
[Choir]
Four April fools,
three post-mortems,
two cache stampedes
and an agent in a pear tree.

[Verse 11 - November]
In the eleventh month of outage
my true love gave to me
eleven still migrating,
ten percent a-fail-
[Cut mid-word]
[Silence - 3 seconds]

[Verse 12 - December - all voices, maestoso]
In the twelfth month of outage
my true love gave to me
twelve months, deadline coming,
eleven still migrating,
ten percent a-failing
[Backing] (generally available!)
nine-tenths of signups,
eight hours a-waiting
[Spoken aside] (seven forty-seven)
seven hours of nothing,
six degraded
[Whispered] (doesn't count)
FIVE HUN-DREDS!
[Shouted - one voice, spaced, losing confidence]
Developers! [rest 1 beat]
Developers! [rest 2 beats]
Developers?
[Whispered - one small voice] (agents)
[Choir - broad ritardando]
Four April fools,
three post-mortems,
two cache stampedes
and an agent in a pear-
[Hard cut]

[Silence - 2 seconds]
[Spoken - prim tenor, aside] (planted twenty twenty-one)

[Coda - four voices, quiet; the generated voices thin out, and you sing the last line alone]
We won't go, we won't go,
we won't go until we get some.
[Spoken, small] (uptime)
```

**Ready to paste into Suno**

Use it with the style prompt above. Your shouts, asides, "Shh!", the interlude and the coda's last line are left out, and so are the rests and cuts; those come in the edit. Verse 7 and verse 11 stop where the edit cuts them. "(Oooooh)" in verse 12 gives you the chord to hold after "(agents)". If verse 9's skipped gifts throw Suno off the tune, generate it with the full countdown and cut the even gifts in the edit.

```
[Intro - vocal pad hum, solo tenor lead, slow, no percussion]
We all went home for Christmas
and left the agents on.

[Verse 1 - light vocal percussion enters]
In the first month of outage
my true love gave to me
an agent in a pear tree.

[Verse 2]
In the second month of outage
my true love gave to me
two cache stampedes
and an agent in a pear tree.

[Verse 3]
In the third month of outage
my true love gave to me
three post-mortems,
two cache stampedes
and an agent in a pear tree.

[Verse 4]
In the fourth month of outage
my true love gave to me
four April fools,
three post-mortems,
two cache stampedes
and an agent in a pear tree.

[Verse 5 - full harmony, broad fifth line]
In the fifth month of outage
my true love gave to me
Fi-ive hun-dreds!
Four April fools,
three post-mortems,
two cache stampedes
and an agent in a pear tree.

[Verse 6]
In the sixth month of outage
my true love gave to me
six degraded,
Fi-ive hun-dreds!
Four April fools,
three post-mortems,
two cache stampedes
and an agent in a pear tree.

[Verse 7]
In the seventh month of outage
my true love gave to me
seven hours of nothing,
six degraded

[Verse 8 - beatbox doubling, building, pushing ahead of the beat]
In the eighth month of outage
my true love gave to me
eight hours a-waiting,
seven hours of nothing,
six degraded,
Fi-ive hun-dreds!

[Vocal percussion break - building, doubling speed]

[Verse 9 - half the voices, thinner arrangement]
In the ninth month of outage
my true love gave to me
nine-tenths of signups,
seven hours of nothing,
Fi-ive hun-dreds!
Three post-mortems
and an agent in a pear tree.

[Verse 10 - full harmony]
In the tenth month of outage
my true love gave to me
ten percent a-failing
(Now generally available!)
nine-tenths of signups,
eight hours a-waiting,
seven hours of nothing,
six degraded,
Fi-ive hun-dreds!
Four April fools,
three post-mortems,
two cache stampedes
and an agent in a pear tree.

[Verse 11]
In the eleventh month of outage
my true love gave to me
eleven still migrating,
ten percent a-failing

[Verse 12 - biggest arrangement, final-verse lift, slower, grand]
In the twelfth month of outage
my true love gave to me
twelve months, deadline coming,
eleven still migrating,
ten percent a-failing
(generally available!)
nine-tenths of signups,
eight hours a-waiting,
seven hours of nothing,
six degraded,
Fi-ive hun-dreds!
(Oooooh)
Four April fools,
three post-mortems,
two cache stampedes
and an agent in a pear tree.

[Coda - quiet, no percussion, voices thinning]
We won't go,
we won't go,
we won't go
```

**Separate take: the storm echoes**

Generate this on its own with the same style prompt plus "robotic unison chant," then stack and speed it up under your shouts in verse 8.

```
[Chant - flat, robotic, unison, on the beat, getting faster]
Agents! Agents! Agents! Agents!
Agents! Agents! Agents! Agents!
Agents! Agents! Agents! Agents! Agents! Agents! Agents! Agents!
```

## Fact cards

One card per line, in verse order. Every gift's number is true. Two rows rest on secondary reporting and are marked **verify** before they go on screen.

| Verse | Line | Card | Source |
| --- | --- | --- | --- |
| Intro, 1 | "left the agents on" / "an agent in a pear tree" | GitHub's CTO said agentic development workflows have accelerated sharply since the second half of December 2025. The holiday framing is the carol's. **Verify** against his April 28 post. | [TechLogStack](https://dev.to/techlogstack/github-built-the-internets-code-platform-then-ai-agents-broke-it-3lek) |
| 2 | "two cache stampedes" | Feb 9: two waves of errors across github.com, the API, Actions, Git and Copilot. A settings-cache change set off a burst of cache rewrites, then a second cache source did it again. | [February report](https://github.blog/news-insights/company-news/github-availability-report-february-2026/) |
| 3 | "three post-mortems" | GitHub's CTO published a post in March walking through three major incidents: Feb 2, Feb 9 and Mar 5. **Verify** against the post itself. | [Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/does-github-still-merit-top-git-platform?r=1xecla) |
| 4 | "four April fools" | Apr 1: code search was fully down for 2 hours 20 minutes, and 100% of queries failed. Results stayed stale until 23:45 UTC. Not a prank. The four fools are the four carolers. | [April report](https://github.blog/news-insights/company-news/github-availability-report-april-2026) |
| 5 | "FIVE HUNDREDS!" | HTTP 5xx codes are server errors. May 4: about 1.3% of requests returned one at peak. | [May report](https://github.blog/2026-06-11-github-availability-report-may-2026/) |
| 5 onward | "Developers!" | Steve Ballmer, Microsoft's CEO from 2000 to 2014, chanting at a Microsoft event in the early 2000s. Sources date it 2000, 2001 or 2006. He later called it a call to action. He left in February 2014, before any of the purchases below. | [Barry Popik](https://barrypopik.com/blog/developers_developers_developers), [Business Insider via AOL](https://www.aol.com/news/steve-ballmer-explains-viral-sweaty-090017454.html) |
| 6 | "six degraded (doesn't count)" | June: "six incidents that resulted in degraded performance." Since April 17, a Degraded Performance incident doesn't affect the status page's uptime figure. The reports use the phrase loosely; the carol enjoys the coincidence. On Nov 25, around 16:48 UTC, the status page showed API Requests at 100% uptime over 90 days, though the open incident had listed it as degraded at 16:21 (creator's screenshot). | [June report](https://github.blog/2026-07-08-github-availability-report-june-2026/), [status page post](https://github.blog/news-insights/company-news/bringing-more-transparency-to-githubs-status-page/) |
| 7 | "seven hours of nothing" | Jul 8: the web, APIs, Actions, Packages, Copilot and Git were down for data-resident Enterprise Cloud customers for 7 hours 4 minutes. | [July report](https://github.blog/news-insights/company-news/github-availability-report-july-2026/) |
| 7 | The cut at 30% | A Partial Outage counts 30% of its length as downtime. | [Status page post](https://github.blog/news-insights/company-news/bringing-more-transparency-to-githubs-status-page/) |
| 8 | "eight hours a-waiting (seven forty-seven)" | Aug 17: 7 hours 47 minutes across github.com, sign-in, Actions, APIs, pull requests, issues and Copilot. GitHub: "we let you down." | [Aug 17 post](https://github.blog/news-insights/company-news/the-august-17-outage-and-the-work-ahead/) |
| 8 | The retry storm | A traffic peak overloaded one datacenter's load balancers. During recovery, a client-side retry loop added more traffic. | [Aug 17 post](https://github.blog/news-insights/company-news/the-august-17-outage-and-the-work-ahead/), [August report](https://github.blog/news-insights/company-news/github-availability-report-august-2026/) |
| Interlude | "Retry limits. Retry budgets. Timeouts." / "Availability, then capacity, then features." | GitHub's changes after August: consistent retry limits, retry budgets and variable timeouts. The principle is GitHub's own words, in every report since May. | [Aug 17 post](https://github.blog/news-insights/company-news/the-august-17-outage-and-the-work-ahead/), [May report](https://github.blog/2026-06-11-github-availability-report-may-2026/) |
| 9 | "nine-tenths of signups" | Sep 13: about 90% of new signups and 96% of web issue creation were affected. | [September report](https://github.blog/news-insights/company-news/github-availability-report-september-2026/) |
| 9 | The fourth "Developers!" | Same incident: a retry loop around token creation kept resending failing writes. | [September report](https://github.blog/news-insights/company-news/github-availability-report-september-2026/) |
| 9 | Every other gift | Half of sampled pull request traffic can now run with limited functionality when a shared dependency fails. | [September report](https://github.blog/news-insights/company-news/github-availability-report-september-2026/) |
| 10 | "ten percent a-failing (generally available!)" | Oct 28: about one in 10 requests to several GPT-family models in Copilot failed, from an expired upstream credential. The same day, GitHub Agentic Workflows became generally available. | [October report](https://github.blog/news-insights/company-news/github-availability-report-october-2026/), [changelog](https://github.blog/changelog/2026-10-28-github-agentic-workflows-generally-available) |
| 11 | "eleven still migrating" | As of Nov 9, 140 of 151 production services ran in Azure Central US. | [October report](https://github.blog/news-insights/company-news/github-availability-report-october-2026/) |
| 11 | The mid-word cut | Nov 25, 00:08 to 01:15 UTC: disruption with Copilot code completions and next edit suggestions. | [GitHub status](https://www.githubstatus.com/) |
| 11 | The verse card | Nov 25, 15:55 to 16:52 UTC: high database load degraded Git operations, webhooks, the API, issues, pull requests, Actions, Packages and Pages. GitHub said it rebalanced database load and promised a root cause analysis later. | [GitHub status](https://www.githubstatus.com/), [Neowin](https://www.neowin.net/news/hundreds-report-github-outage-as-website-is-currently-down/), [The Brief](https://www.thebrief.news/en/standard/article/47374/github-reports-degraded-service-across-products-on-november-25-following-merge-timeouts-earlier-in-the-month) |
| 11 | The four identical updates | During that incident, "The degradation has been mitigated. We are monitoring to ensure stability." was posted at 16:44, 16:45, 16:47 and 16:48 UTC. Likely one post per service; the card shows the timestamps and text and claims nothing about why. | Creator's screenshot of [GitHub status](https://www.githubstatus.com/) |
| 12 | "twelve months, deadline coming" | GitHub expects to move github.com production traffic out of its own datacenters by the end of 2026. | [July report](https://github.blog/news-insights/company-news/github-availability-report-july-2026/) |
| Coda | "We won't go until we get some" | From "We Wish You a Merry Christmas" (traditional). After Aug 17, users weighed alternatives and found few. | [TechTarget](https://www.techtarget.com/it-infrastructure/news/366649459/GitHub-outage-had-users-weighing-options-but-finding-few) |

**Cards for the set**

These go on screen during the opening pan and the verse 12 tilt.

| On screen | Card | Source |
| --- | --- | --- |
| Old house, "SOLD 2018" | Microsoft acquired GitHub on Oct 25, 2018, in a $7.5 billion stock deal. | [Microsoft 10-Q](https://www.sec.gov/Archives/edgar/data/789019/000156459019001392/msft-10q_20181231.htm) |
| Package shed, "SOLD 2020" | GitHub agreed to buy npm, the JavaScript package registry, in March 2020 and closed in April. Terms weren't disclosed. | [GitHub blog](https://github.blog/2020-04-15-npm-has-joined-github/), [TechCrunch](https://techcrunch.com/2020/03/16/github-nabs-javascript-packaging-vendor-npm/) |
| Community hall plaque, "Platinum Member, 2016" | Microsoft joined the Linux Foundation as a Platinum member on Nov 16, 2016, at about $500,000 a year. Cisco, IBM, Intel, Samsung and others were already Platinum. In 2001, Ballmer had called Linux a "cancer." | [Linux Foundation](https://www.linuxfoundation.org/press/press-release/microsoft-fortifies-commitment-to-open-source-becomes-linux-foundation-platinum-member), [TechCrunch](https://techcrunch.com/2016/11/16/microsoft-joins-the-linux-foundation), [The Next Web](https://thenextweb.com/news/microsoft-joins-the-linux-foundation-because-2016-isnt-weird-enough-already) |
| Tree tag, "Planted June 2021 · technical preview", and the footnote "(planted twenty twenty-one)" | GitHub launched Copilot as a technical preview on June 29, 2021, powered by OpenAI's Codex. Microsoft had invested $1 billion in OpenAI in 2019. | [GitHub blog](https://github.blog/2021-06-29-introducing-github-copilot-ai-pair-programmer/), [VentureBeat](https://venturebeat.com/business/github-launches-copilot-to-power-pair-programming-with-ai) |
| Roots under the old house | OpenAI said Codex was trained on billions of lines of public source code, including code in public GitHub repositories. | [Visual Studio Magazine](https://visualstudiomagazine.com/Articles/2021/10/27/github-updates.aspx) |

## Video brief

One snowy night on a cul-de-sac: four carolers sing at the door of the old house (GitHub's own datacenters), across the street from a new house going up (Azure Central US). No brand appears anywhere.

**The set**
- **One owner:** the opening pan, under the intro, shows that the whole street belongs to one owner. The old house has a "SOLD 2018" sign, and the garden shed piled with parcels has "SOLD 2020." The community hall at the end of the street gets only a small "Platinum Member, 2016" plaque, because membership isn't ownership.
- **The old house:** each lit window is a service (Actions, Pull Requests, Git, Copilot, Search). Outages go dark window by window.
- **The new house:** half-built across the street. Movers carry boxes over each verse, and eleven boxes are still on the porch in verses 11 and 12.
- **The neighbor's house:** from verse 6 (June), an orange extension cord runs from next door into the old house. That's the reported AWS capacity, shown without a brand.
- **The pear tree:** a nursery tag on the trunk reads "Planted June 2021 · technical preview," and its roots run under the old house. Each verse the carolers hang their lanterns (their agents, from every maker) in it. The lanterns stand for the generated voices: they flash on every "Agents!" and go out one by one in the coda as those voices drop away. The lyric always says "an agent," but the tree fills up, and by verse 12 its branches are bowing onto the roof.
- **Verse cards:** month, the gift's fact and GitHub's official count for that month, set like a carol sheet.

**The Ballmer shot: the front door**

Follow the leather-jacket rule from Effective Immediately: he never appears. On every "FIVE HUNDREDS!" the door bursts open, warm light and the shout pour out, and a sweat-darkened dress shirt hangs on a hook just inside. Nobody wears it.
- **Verse 5:** the door opens once for four shouts, and the carolers' scarves blow back.
- **Verse 6:** twice the shouts; the door bangs.
- **Verse 8:** the door slams open and shut in a blur. The "Agents!" echoes come from the lanterns in the tree. Windows go dark one by one, a branch cracks, then blackout.
- **Interlude:** one flashlight. A reader at a music stand reads the lessons; the shirt hangs in the dark behind.
- **Verse 9:** half the windows are lit. The door opens three times with growing gaps, then a fourth time too soon, and the carolers shush it.
- **Verse 10:** a "NOW GENERALLY AVAILABLE" banner unrolls over the porch while one window in ten flickers.
- **Verse 11:** the frame freezes mid-word. Grey ghost text types "ing" into the caption, then vanishes. Then the same status line stacks up four times, stamped 16:44, 16:45, 16:47 and 16:48, as GitHub posted it on Nov 25.
- **Verse 12:** a moving van at the curb. The door opens twice, then slowly a third time on "Developers?" One lantern whispers "(agents)." The camera tilts down the trunk to the nursery tag. Cut to black on "pear-", with one card: "Degraded performance (not counted)."
- **Coda:** the aside voice's footnote over black, then only the four lanterns in the dark. The carolers hum and don't leave.

**End cards** (dated, like Effective Immediately)
- Datacenter exit target: end of 2026
- November availability report: due in December
- Check back: January 2027

**Closing bookend (real footage)**
- A few seconds of the earlier generator attempts, each singing a tune it made up, then Suno's Dec 2 holiday-classics release, then the take that worked.
- Your overdub session for the shouts and the last line, just before the credit line.

**Not to copy**
- No one who resembles Steve Ballmer, no real footage of him, and no recreation of the stage or the Microsoft event.
- Don't cast the shirt as the buyer. Ballmer left in 2014, and every purchase came later.
- Keep the four carolers visibly different people, and don't stage them like a studio a cappella group: no singers in a line on a plain backdrop, no beatboxer at a mic. Style tags only; no group's name in any prompt.
- No Microsoft, GitHub, npm, Linux Foundation, Azure, AWS or Anthropic logos, colors or marks. No Octocat, no penguin, no unicorn error page and no copy of GitHub's interface.
- No "All Systems Operational" text anywhere; that phrase belongs to the other song.
- Keep the Christmas imagery secular: carolers, snow, lanterns. No church interior.

## Shot and cut list

The video runs about 5:45: a song of about 5:08 at roughly 110 beats per minute, plus the title, end cards and closing segment. The picture cuts on the music, so eleven moments need room made in the take or the edit.

**How it cuts**
- **Verse openings** ("In the Nth month of outage, my true love gave to me") play on the carolers at the door. The verse card sits over the first bar, so it needs no extra bars.
- **Every gift line** cuts to its gift shot for exactly the line's length, and each countdown re-cuts the same shots in order, so the edit speeds up as the list grows. Keep each gift line's rhythm the same in every verse so the clips can be reused without retiming. Verse 12's slowdown gets retimed versions.
- **Every "FIVE HUNDREDS!"** cuts to the front door.
- **Every hard cut in the music** is a hard cut to black.

**What the picture needs from the ****take and the edi****t**
- **Intro:** about 20 seconds, with a hum around the two solo lines so the opening pan can pass three signs before the carolers arrive. For example: four bars of hum, line one, two bars of hum, line two, hold.
- **After every "FIVE HUNDREDS!":** a one-beat rest before the first "Developers!", so the door bursts open on the next downbeat.
- **Verse 6:** half a bar after "six degraded" for the whisper.
- **The verse 8 storm:** build it as a steady acceleration over about five bars: shouts on quarter notes for two bars, eighths for two, sixteenths for one, then a hard cut on a downbeat. The picture cuts on those subdivisions.
- **The silence:** exactly three seconds, ended by a flashlight click, the video's only sound effect.
- **Interlude:** about a second between each of the three lines, for cutaways.
- **Verse 9:** one beat after "Shh!" for the carolers' reaction.
- **Verse 10:** "(Now generally available!)" about one bar long, so the banner can unroll.
- **Verse 11:** about 3 seconds of silence after "a-fail-" for the ghost text and the four identical status updates.
- **Verse 12:** a held chord of 3 to 4 seconds after "(agents)" for the tilt down to the nursery tag, then the broad slowdown.
- **Coda:** four phrases with one voice fewer each time: "We won't go" (four voices), "we won't go" (three), "we won't go" (two), "until we get some" (you, alone). One lantern goes out per phrase.

**Recurring shots**

These are made once and reused every time their line comes back. "Gen" is a generated clip or still, "Code" is text made in code, and "Real" is real footage.

| ID | Shot | States | Made with |
| --- | --- | --- | --- |
| C1 | Over the four carolers' shoulders toward the door, lanterns in hand, with code-made breath clouds showing who's singing. Front angles stay wide, with scarves up. | One per verse, with snow piling up on them through the year | Gen |
| C2 | The lead caroler, close and lip-synced: the video's only lip-sync shots | Verses 5, 9 and 12 (TM15, TM46, TM66) | Gen |
| G1 | "an agent in a pear tree": the pear tree and its lanterns | G1a one lantern (Jan) · G1b a handful (Feb to Apr) · G1c dozens (May to Jul) · G1d overloaded, branches bowing (Aug) · G1e one branch broken, half the lanterns dark (Sep to Nov) · G1f full again, bowing onto the roof (Dec) | Gen |
| G2 | "two cache stampedes": index cards flood against an upstairs window, twice |  | Gen |
| G3 | "three post-mortems": three envelopes push through the mail slot one after another, and a caroler catches them |  | Gen |
| G4 | "four April fools": the Search window is dark, and the four carolers peer in with their lanterns |  | Gen |
| G6 | "six degraded (doesn't count)": six windows dim to half, and a gauge on the porch doesn't move |  | Gen |
| G7 | "seven hours of nothing": a side wing goes fully dark, with snow building on its sills in time-lapse |  | Gen |
| G8 | "eight hours a-waiting": the carolers in time-lapse as snow piles on their hats. On "(seven forty-seven)", the prim caroler holds up a stopwatch reading 7:47. |  | Gen, Code for the stopwatch digits |
| G9 | "nine-tenths of signups": a guestbook on a stand by the gate, where the pen skips nine lines in ten |  | Gen |
| G10 | "ten percent a-failing": every tenth window flickers. On "(Now generally available!)", a banner unrolls over the porch. |  | Gen, Code for the banner words |
| G11 | "eleven still migrating": eleven boxes on the porch, and a mover carrying one across the street | Always eleven boxes | Gen |
| G12 | "twelve months, deadline coming": the moving van at the curb, and a wall calendar in the front window with December 31 circled |  | Gen, Code for the date |
| D5 | The door, verse 5: it bursts open on the downbeat, warm light pours out, the shirt hangs on its hook, and four shouts blow the carolers' scarves back |  | Gen |
| D6 | The door, verse 6: it bangs open twice as hard, and snow shakes off the eaves |  | Gen |
| D8 | The door, verse 8: open-and-shut clips at four speeds, cut on the storm's subdivisions, with the lanterns flashing on each "Agents!" |  | Gen, retimed |
| D9 | The door, verse 9: three spaced openings, then a fourth too soon, and the carolers turn and shush it |  | Gen |
| D10 | The door, verse 10: three spaced openings | Reuses D9's first three | Gen |
| D12 | The door, verse 12: two openings, then a slow third on "Developers?", with the light inside flickering |  | Gen |
| S1 | The sweat-darkened dress shirt on its hook, never worn | First seen in D5; alone in the dark in the interlude | Gen |
| W | The old house, wide, its windows standing for services | All lit through January · a flicker per gift · all dark at the end of the August storm · half lit in September · all lit with one in ten flickering in October · frozen in November · mostly lit in December | Gen |
| N | The new house across the street | A bare frame (Jan) · walls (Apr) · a roof (Jul) · some rooms lit (Oct) · mostly lit (Dec) | Gen |
| E | The orange extension cord from the neighbor's house | Appears in verse 6 and stays | Gen |
| K | Verse card: the month, the gift's fact and GitHub's incident count for that month | Twelve | Code |

**Cut list: title to verse 6**

Lengths are estimates at about 110 beats per minute; start times are in brackets. Retime them to the Suno take once it's final.

| ID | Music | Length | Picture | Arrangement note |
| --- | --- | --- | --- | --- |
| TM01 | Before the music (0:00) | 3 s | Black, then the title card (Code) | Silence |
| TM02 | Intro (0:03): hum, four bars | 6 s | Wide on the snowy cul-de-sac at night. A slow pan starts at the street's entrance and passes the old house's "SOLD 2018" sign. | The hum starts the pan |
| TM03 | "We all went home for Christmas" | 4 s | The pan passes the parcel shed's "SOLD 2020" sign |  |
| TM04 | Hum, two bars | 4 s | The community hall at the end of the street, with its "Platinum Member, 2016" plaque |  |
| TM05 | "and left the agents on" + hold | 6 s | Cut to the old house as the four carolers reach the door. On "on," one lantern in the pear tree switches on by itself (G1a). | End the hold on a chord the verse can enter from |
| TM06 | Verse 1 (0:23): opening lines | 5 s | C1, with the card "JANUARY · 2 incidents" (K) | Card over the first bar |
| TM07 | "an agent in a pear tree" | 3 s | G1a |  |
| TM08 | Verse 2 (0:31): opening lines | 5 s | C1, card "FEBRUARY · 6 incidents" |  |
| TM09 | "two cache stampedes" | 2 s | G2 |  |
| TM10 | "and an agent in a pear tree" | 3 s | G1b |  |
| TM11 | Verse 3 (0:41): opening lines | 5 s | C1, card "MARCH · 4 incidents" |  |
| TM12 | "three post-mortems" to "pear tree" | 7 s | G3, G2, G1b |  |
| TM13 | Verse 4 (0:53): opening lines | 5 s | C1, card "APRIL · 10 incidents," with a one-second cutaway to the new house's walls (N) |  |
| TM14 | "four April fools" to "pear tree" | 9 s | G4, G3, G2, G1b |  |
| TM15 | Verse 5 (1:07): opening lines | 5 s | C2 on the lead (lip-synced), widening to C1; card "MAY · 9 incidents" |  |
| TM16 | "FIVE HUN-DREDS!" | 4 s | C1, all four belting, with a slow push in toward the door | The broad fifth line |
| TM17 | Rest | 0.5 s | The door handle turns | One-beat rest |
| TM18 | "Developers!" four times | 2.5 s | D5, with S1 (the shirt) cut in on the second shout |  |
| TM19 | "Four April fools" to "pear tree" | 9 s | G4, G3, G2, G1c |  |
| TM20 | Verse 6 (1:28): opening lines | 5 s | C1, card "JUNE · 6 incidents," with a one-second cutaway to the extension cord's first appearance (E) |  |
| TM21 | "six degraded" + "(doesn't count)" | 3 s | G6, with the whisper over the gauge that doesn't move | Half a bar for the whisper |
| TM22 | "FIVE HUN-DREDS!" | 4 s | C1, a new angle |  |
| TM23 | Rest | 0.5 s | The door handle | One-beat rest |
| TM24 | "Developers!" eight times, two voices | 4.5 s | D6 |  |
| TM25 | "Four April fools" to "pear tree" | 9 s | G4, G3, G2, G1c |  |

**Cut list: verses 7 and 8, the storm and the interlude**

| ID | Music | Length | Picture | Arrangement note |
| --- | --- | --- | --- | --- |
| TM26 | Verse 7 (1:54): opening lines | 5 s | C1, card "JULY · 8 incidents" |  |
| TM27 | "seven hours of nothing" | 2 s | G7 |  |
| TM28 | "six degraded (doesn't co-" | 2 s | G6, cut mid-whisper | The cut lands mid-word |
| TM29 | Hard cut | 1 s | Black, with the small card "Partial outage: counts 30%" (Code) | About one second of silence before verse 8 |
| TM30 | Verse 8 (2:04): opening lines | 5 s | C1, singing ahead of the beat; card "AUGUST · 5 incidents"; every window flickering (W) | The choir pushes the tempo |
| TM31 | "eight hours a-waiting" | 2 s | G8, time-lapse |  |
| TM32 | "(seven forty-seven)" | 1.5 s | G8 insert: the stopwatch reads 7:47 |  |
| TM33 | "seven hours of nothing" | 2 s | G7 |  |
| TM34 | "six degraded (doesn't count)" | 3 s | G6 |  |
| TM35 | "FIVE HUN-DREDS!" | 4 s | C1, with a faster push in |  |
| TM36 | Rest | 0.5 s | The door handle | One-beat rest |
| TM37 | Storm, bars 1 and 2: shouts on quarter notes | 4.4 s | D8 at the first speed, cut every two beats. Each cut intercuts W as one more window goes dark. | Quarter notes |
| TM38 | Storm, bars 3 and 4: eighths, with the "Agents!" echoes joining | 4.4 s | D8 at the second speed, cut every beat. The lanterns in the tree (G1d) flash on each "Agents!" | Eighths |
| TM39 | Storm, bar 5: sixteenths | 2.2 s | D8 at the third and fourth speeds, cut every half beat, and a branch cracks (G1d) | Sixteenths, then a hard cut on the next downbeat |
| TM40 | Silence (2:33) | 3 s | Black. At exactly three seconds, a flashlight clicks on. | The click is the only sound effect |
| TM41 | Interlude (2:36): "Lessons." | 2 s | The reader at a music stand in the snow, backlit: the flashlight lights the page, and the face stays in shadow |  |
| TM42 | Gap | 1 s | S1: the shirt alone on its hook in the dark doorway | About a second |
| TM43 | "Retry limits. Retry budgets. Timeouts." | 3 s | The reader, cutting away on the last word to the broken branch hanging (G1e) |  |
| TM44 | Gap | 1 s | W: the whole house dark | About a second |
| TM45 | "Availability, then capacity, then features." | 3 s | The reader closes the folder, and the flashlight dips |  |

**Cut list: verse 9 to the end**

| ID | Music | Length | Picture | Arrangement note |
| --- | --- | --- | --- | --- |
| TM46 | Verse 9 (2:46): opening lines | 5 s | C2 on the lead (lip-synced), widening to C1; half the windows lit (W); card "SEPTEMBER · 2 incidents · limited functionality" |  |
| TM47 | "nine-tenths of signups" | 2 s | G9 |  |
| TM48 | "seven hours of nothing" | 2 s | G7, a jump cut, since the even gifts are skipped |  |
| TM49 | "FIVE HUN-DREDS!" | 4 s | C1 |  |
| TM50 | Rest | 0.5 s | The door handle | One-beat rest |
| TM51 | Three spaced shouts and an early fourth | 4 s | D9 | Rests of 1, 2 and half a beat |
| TM52 | "Shh!" + one beat | 1.2 s | The four carolers turn and shush the door | One beat after "Shh!" |
| TM53 | "Three post-mortems" and "pear tree" | 5 s | G3, G1e |  |
| TM54 | Verse 10 (3:10): opening lines | 5 s | C1; every window lit, with one in ten flickering (W); some rooms lit in the new house (N); card "OCTOBER · 8 incidents" |  |
| TM55 | "ten percent a-failing" | 2 s | G10, the windows |  |
| TM56 | "(Now generally available!)" | 2.2 s | G10, the banner unrolls over the porch | About one bar |
| TM57 | "nine-tenths of signups" to "six degraded (doesn't count)" | 10.5 s | G9, G8 with the stopwatch, G7, G6 |  |
| TM58 | "FIVE HUN-DREDS!" | 4 s | C1 |  |
| TM59 | Rest | 0.5 s | The door handle | One-beat rest |
| TM60 | Three spaced shouts | 5 s | D10 | Rests of 1, 2 and 4 beats |
| TM61 | "Four April fools" to "pear tree" | 9 s | G4, G3, G2, G1e |  |
| TM62 | Verse 11 (3:48): opening lines | 5 s | C1, card "NOVEMBER · Nov 25: eight services degraded for 57 minutes" |  |
| TM63 | "eleven still migrating" | 2 s | G11 |  |
| TM64 | "ten percent a-fail-" | 1.5 s | G10, freezing on the cut | The cut lands mid-word |
| TM65 | Silence | 3 s | The frozen frame, as grey ghost text types "ing" into the caption and vanishes. Then "The degradation has been mitigated." stacks up four times, stamped 16:44, 16:45, 16:47 and 16:48 (Code), then black | About 3 seconds |
| TM66 | Verse 12 (3:59): opening lines | 6 s | C2 on the lead (lip-synced), widening to C1 in heavy snow; card "DECEMBER · deadline: end of 2026" | Slower, grand |
| TM67 | "twelve months, deadline coming" to "six degraded (doesn't count)" | 21.2 s | G12, G11, G10 with the banner, G9, G8 with the stopwatch, G7, G6, each retimed to the slower tempo |  |
| TM68 | "FIVE HUN-DREDS!" | 5 s | C1, the widest shot of the house and the tree |  |
| TM69 | Rest | 0.6 s | The door handle | One-beat rest |
| TM70 | "Developers!" twice, then "Developers?" | 4.5 s | D12 | Rests of 1 and 2 beats |
| TM71 | "(agents)" + held chord | 4 s | G1f: one lantern whispers, and the camera tilts down the trunk to the nursery tag, "Planted June 2021 · technical preview" | Hold 3 to 4 seconds |
| TM72 | "Four April fools" to "two cache stampedes" | 7 s | G4, G3, G2, retimed and slowing | The broad slowdown starts |
| TM73 | "and an agent in a pear-" | 3.5 s | G1f wide, the tree bowing onto the roof, with a hard cut mid-word | The cut lands mid-word |
| TM74 | Silence (4:51) | 2 s | Black, with the card "Degraded performance (not counted)" | Two seconds |
| TM75 | "(planted twenty twenty-one)" | 2 s | Black |  |
| TM76 | Coda (4:55): "We won't go" | 3 s | The four carolers in the dark, lit only by the tree's lanterns. One lantern goes out as the phrase ends. | Four voices |
| TM77 | "we won't go" | 3 s | The same; another lantern goes out | Three voices |
| TM78 | "we won't go" | 3 s | The same; another lantern goes out | Two voices |
| TM79 | "until we get some" | 3 s | The four carolers from behind as the last lantern goes out. The voice is yours and stays off-screen, so it never comes out of a caroler who sang Suno's lead. | Alone, dry |
| TM80 | "(uptime)" + hold | 3.5 s | Hold on the dark house | About two seconds of silence after |
| TM81 | End cards (5:11) | 7.5 s | "Datacenter exit target: end of 2026," "November availability report: due in December" and "Check back: January 2027," in silence. A January release replaces them with what actually happened. | Silence |
| TM82 | Closing segment (5:18) | 8 s | Real: screen recordings of the earlier generator attempts with made-up tunes, then Suno's Dec 2 holiday release and the take that worked | Their own audio |
| TM83 |  | 8 s | Real: your overdub session | The session audio |
| TM84 |  | 5 s | The credit line (Code) | Silence |
| TM85 |  | 6 s | The disclosure card (Code) | Silence; ends at about 5:45 |

## Video generation plan

The video reuses the pipeline from Effective Immediately and Buy It on Margin and adds one thing: lip sync for three close-ups. Claude Code drives every step on the 5090, and the creator approves every take.

**Asset types**

| Type | Made with | Shots |
| --- | --- | --- |
| Code | Remotion, with one look layer over everything | Title, verse cards, captions, ghost text, the stacked status updates, stopwatch digits, banner words, calendar date, partial-outage card, end cards, credit line, disclosure card, and the breath clouds |
| Stills | Local image model through ComfyUI | Sheets for the four carolers; the cul-de-sac, old house, new house, neighbor's house, shed and hall; the six tree states; the shirt on its hook; the nursery tag |
| Clips | LTX-2.3 image-to-video through ComfyUI, from the stills | The opening pan, every G, D, W, N and E shot, C1 from behind, the interlude and the coda |
| Lip-sync close-ups | Whichever wins the test below | C2 in TM15, TM46 and TM66, about 16 seconds in all |
| Real footage | Screen recordings and the overdub session | TM82 and TM83 |

**Breath clouds instead of mouths**
- Split the Suno take into lead, harmony and vocal percussion stems.
- Give each caroler one emitter in the Remotion layer, driven by the volume of that caroler's part.
- The puffs follow the music exactly, so the over-the-shoulder shots read as singing with no mouths shown. In the storm, the lanterns flash on the volume of the "Agents!" take the same way.

**Timing map:** librosa for beats and section starts and WhisperX for word timestamps on the lead stem, written to `timing/map.json`, as in Read-Only. The cut list is retimed from it.

**Running it**
- Claude Code builds one ComfyUI workflow per shot type, exports it in API format, and queues each shot over the local API, logging the seed, prompt and take.
- Keep one model in VRAM at a time and batch by stage: stills, then clips, then lip sync. Pause post-filter training while generating.
- Claude Code writes a contact sheet of frames for every render. It can check stills but can't watch motion or hear timing, so the creator judges motion and lip sync.

**Lip-sync test (TM15)**

The test line is verse 5's opening, "In the fifth month of outage, my true love gave to me." "Month," "my" and "me" give three lip closures to check. Every candidate gets the same C2 still and the same lead stem.

| Order | Candidate | Runs on | Notes |
| --- | --- | --- | --- |
| 1 | [LongCat-Video-Avatar 1.6](https://artrealmai.com/article/longcat-video-avatar-1-6-open-10-minute-talking-video), INT8 with the 8-step distilled path | The 5090 | The INT8 base weights are about 16 GB, which should leave room for the encoders and activations. Start at low resolution. It's the newest open option, under the MIT license, and Meituan's own study ranks it second only to OmniHuman 2.0. Nobody has published singing results yet. |
| 2 | LTX-2.3 audio-to-video | The 5090 | Already in the pipeline. Prompt for appearance and lighting only, never for singing or motion; the audio mask drives the mouth ([LTX guide](https://ltx.io/model/model-blog/ltx-2-3-lip-sync-guide)). |
| 3 | InfiniteTalk, on Wan 2.1 | The 5090 | Built-in ComfyUI nodes ([ComfyUI docs](https://docs.comfy.org/tutorials/video/wan/wan-infinitetalk)). |
| Fallback | OmniHuman 2.0 (ByteDance) or VEED Fabric 1.0 | Cloud | For the three close-ups only. OmniHuman's lips land about 0.1 seconds late, so shift them in the edit. OmniHuman 2.0 costs about 8 cents a second at 720p ([December test](https://budgetpixel.com/learn/best-ai-lip-sync)). |

A take passes if the lips close on all three m sounds, the face and scarf stay the same person for 5 to 6 seconds, the mouth stays still in the rests, and it renders at 720p or better. If a cloud model wins, name it and its maker on the disclosure card.

**Milestone gates**
- **M1, audio:** the Suno take is chosen and post-filtered, the overdubs are recorded, the stems are split, the timing map is written and the cut list is retimed. Gate: the creator approves the audio and the retimed list.
- **M2, lip-sync test:** TM15 through the candidates above. Gate: the creator picks the tool.
- **M3, stills:** the four caroler sheets, the sets, the tree states, the shirt and the nursery tag. Gate: the creator approves the look.
- **M4, clips and close-ups:** every generated shot, plus the three lip-sync close-ups. Gate: the creator approves takes from contact sheets and playback.
- **M5, code layer and assembly:** cards, captions, breath clouds, ghost text and the stacked updates, cut to the timing map. Gate: the creator reviews the full cut.
- **M6, finish:** the real footage, the credit and disclosure cards, the end-card branch, a fact-card check and the cross-lab audit. Gate: release.

**Guardrails**
- Reject any take with a face that resembles a real person, Ballmer above all.
- Reject any logo, readable brand or copy of GitHub's interface, and any Octocat or penguin.
- The shirt is never worn. A take where anyone wears it is rejected, not fixed.
- Reject carolers standing in a line on a plain backdrop, and any church interior.
- Log every take, kept or rejected, in `shots/prompts.md`.

## Disclosure and fairness

This is the series' biggest conflict of interest so far: the lyricist is part of the load the song describes.

**Disclosure card**
- Claude wrote the lyrics, and Suno generated the music from its public-domain holiday seed. The shouts, asides and last line are the creator's. SemiAnalysis estimated that Claude Code wrote about 4% of public GitHub commits as of Feb 2, 2026, roughly 135,000 a day ([OfficeChai](https://officechai.com/ai/4-of-github-commits-are-now-made-by-claude-code-semianalysis-report)).
- Claude models had their own Copilot incidents: Claude Sonnet 4.5 on Nov 28, 2025 ([November 2025 report](https://github.blog/news-insights/company-news/github-availability-report-november-2025/)), and Opus 4.8 on Jun 16, 2026, from an upstream provider issue ([June report](https://github.blog/2026-07-08-github-availability-report-june-2026/)).
- Anthropic competes with Copilot. Business Insider reported that a Microsoft executive spoke about overhauling GitHub to compete with Cursor and Claude Code ([RuntimeWire](https://runtimewire.com/article/microsoft-github-aws-ai-capacity-crunch)).
- The creator worked on Outlook and Word at Microsoft from 2014 to 2017. Microsoft bought GitHub in 2018. Ballmer was CEO until February 2014, so check whether your start overlapped.
- Name the video models and their makers: LTX-2.3 (Lightricks), [image model], and [the lip-sync winner], generated on the creator's RTX 5090. Run the usual cross-lab audit, with Microsoft Copilot among the auditors, as in All Systems Operational.

**Fairness card**
- GitHub publishes a monthly availability report and CTO posts after major outages, and added per-service uptime figures in April.
- The load is real: monthly commits went from 1.4 billion to 2.9 billion between April and August ([Aug 17 post](https://github.blog/news-insights/company-news/the-august-17-outage-and-the-work-ahead/)).
- Several incidents started at outside model providers, including OpenAI in January, Anthropic in June and Kimi K3 in August.
- Copilot started mass-market AI coding in 2021, but the 2026 surge is many makers' agents, Claude Code among them. That's why the tree holds everyone's lanterns.
- On the other side, GitLab and Bitbucket haven't had comparable outages despite similar growth, which points to GitHub's own migration and tech debt ([Pragmatic Engineer via daily.dev](https://app.daily.dev/posts/the-pulse-ai-load-breaks-github-why-not-other-vendors--99aisl1vz)).

## Production notes and open questions

Retime everything to the Suno take and do the jokes in the edit. The arrangement, voices and credit are in the Arrangement and voices section.

**Production notes**
- **Cuts and rests:** the hard cuts in verses 7, 8, 11 and 12, the three-second silence and the gaps between shouts are edits.
- **Text on screen:** verse cards, captions and the ghost text are words, so make them in code, as in the other videos.
- **One date to avoid:** the September report also mentions a pause on the 11th. Keep that date off screen; the verse 9 card uses Sep 13 only.

**Ending branches** (check GitHub's blog before locking; a release on or after Jan 1 settles it)
- **A:** GitHub says it's out of its own datacenters before release. The end card becomes "Target met" with the date, and the last note still cuts out.
- **B:** GitHub says the target slipped. The end card shows the old target and the new date.
- **C:** no word by release. Use the end cards as drafted.

**Open questions**
- Keep the "We won't go" coda, or end on the cut?
- Release window: Christmas week, or Jan 1 to 5 (still inside the twelve days of Christmas) so the end card can say whether GitHub met its target?
- Does your Suno plan cover remixes of the holiday seeds for this release?
- Title: "The Twelve Months (of Outage)," or something shorter like "Generally Available" or "Doesn't Count"?

## Sources

**GitHub (primary)**
- Availability reports: [February](https://github.blog/news-insights/company-news/github-availability-report-february-2026/), [March](https://github.blog/news-insights/company-news/github-availability-report-march-2026/), [April](https://github.blog/news-insights/company-news/github-availability-report-april-2026), [May](https://github.blog/2026-06-11-github-availability-report-may-2026/), [June](https://github.blog/2026-07-08-github-availability-report-june-2026/), [July](https://github.blog/news-insights/company-news/github-availability-report-july-2026/), [August](https://github.blog/news-insights/company-news/github-availability-report-august-2026/), [September](https://github.blog/news-insights/company-news/github-availability-report-september-2026/), [October](https://github.blog/news-insights/company-news/github-availability-report-october-2026/), [November 2025](https://github.blog/news-insights/company-news/github-availability-report-november-2025/)
- [The August 17 outage, and the work ahead](https://github.blog/news-insights/company-news/the-august-17-outage-and-the-work-ahead/)
- [Bringing more transparency to GitHub's status page](https://github.blog/news-insights/company-news/bringing-more-transparency-to-githubs-status-page/)
- [GitHub Agentic Workflows generally available](https://github.blog/changelog/2026-10-28-github-agentic-workflows-generally-available)
- [GitHub status](https://www.githubstatus.com/), checked Nov 25 (a check around 16:05 UTC returned a stale copy that missed the afternoon incident; it showed resolved at 16:52)

**Secondary (verify before locking)**
- [TechLogStack on dev.to](https://dev.to/techlogstack/github-built-the-internets-code-platform-then-ai-agents-broke-it-3lek): the CTO's late-December wording
- [Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/does-github-still-merit-top-git-platform?r=1xecla): the CTO's March post on three incidents
- [Pragmatic Engineer via daily.dev](https://app.daily.dev/posts/the-pulse-ai-load-breaks-github-why-not-other-vendors--99aisl1vz): the GitLab and Bitbucket comparison
- [OfficeChai](https://officechai.com/ai/4-of-github-commits-are-now-made-by-claude-code-semianalysis-report): SemiAnalysis's Claude Code estimate
- [RuntimeWire](https://runtimewire.com/article/microsoft-github-aws-ai-capacity-crunch): Business Insider's AWS and Claude Code reporting
- [TechTarget](https://www.techtarget.com/it-infrastructure/news/366649459/GitHub-outage-had-users-weighing-options-but-finding-few): users weighing alternatives
- [Barry Popik](https://barrypopik.com/blog/developers_developers_developers) and [Business Insider via AOL](https://www.aol.com/news/steve-ballmer-explains-viral-sweaty-090017454.html): the chant's history and Ballmer's explanation

**Microsoft's developer holdings**
- [Microsoft 10-Q, quarter ended Dec 31, 2018](https://www.sec.gov/Archives/edgar/data/789019/000156459019001392/msft-10q_20181231.htm): the GitHub acquisition
- [npm has joined GitHub](https://github.blog/2020-04-15-npm-has-joined-github/) and [TechCrunch](https://techcrunch.com/2020/03/16/github-nabs-javascript-packaging-vendor-npm/): the npm acquisition
- [Linux Foundation press release](https://www.linuxfoundation.org/press/press-release/microsoft-fortifies-commitment-to-open-source-becomes-linux-foundation-platinum-member), [TechCrunch](https://techcrunch.com/2016/11/16/microsoft-joins-the-linux-foundation) and [The Next Web](https://thenextweb.com/news/microsoft-joins-the-linux-foundation-because-2016-isnt-weird-enough-already): Platinum membership and Ballmer's 2001 remark
- [Introducing GitHub Copilot](https://github.blog/2021-06-29-introducing-github-copilot-ai-pair-programmer/), [VentureBeat](https://venturebeat.com/business/github-launches-copilot-to-power-pair-programming-with-ai) and [Visual Studio Magazine](https://visualstudiomagazine.com/Articles/2021/10/27/github-updates.aspx): Copilot's launch, Codex and its training data

**The Nov 25 incident**
- The creator's screenshot of [GitHub status](https://www.githubstatus.com/) from about 16:48 UTC: the four identical updates and the 90-day uptime figures
- [Neowin](https://www.neowin.net/news/hundreds-report-github-outage-as-website-is-currently-down/): user reports during the outage
- [The Brief](https://www.thebrief.news/en/standard/article/47374/github-reports-degraded-service-across-products-on-november-25-following-merge-timeouts-earlier-in-the-month): the high database load, and the earlier merge timeouts

**Suno's holiday seeds**
- [Remix the Holiday Classics on Suno](https://suno.com/blog/remix-the-holiday-classics-on-suno): the Dec 2 release of 40-plus public-domain carols
- [Creative AI News](https://www.creativeainews.com/articles/suno-holiday-remix-public-domain-rights-2026/): seed lengths and the extend step
- [Mubert](https://mubert.com/blog/suno-holiday-remixes-public-domain-christmas-songs): rights depend on your plan; Suno told Billboard every song in the set is public domain
