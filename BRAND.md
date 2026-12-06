# Brand and PR playbook

Source of truth for how Petteri Kaikkonen is presented on this site, LinkedIn and GitHub.
Any person or agent updating public copy reads this first.

## Positioning

**One line:** Agile delivery leader who builds with AI hands-on.

**Why it is rare:** Most AI builders have never run a multi-vendor program, and most program
managers have never shipped an AI system. Petteri has done both:

- 19 years of software delivery (2007–today): test analyst, test manager, development manager at
  OP Financial Group, then program and project manager, QA manager, agile coach and stream lead at Deloitte (2019–present).
- 2026: complete systems built hands-on with AI agents, each with CI, tests and measurements.

**Target roles:** AI transformation or AI delivery lead; program or project manager for AI and
data initiatives; head of QA/quality engineering for teams adopting AI; agile coach for
AI-assisted development.

**Proof points to repeat** (verifiable on LinkedIn or in public repos):
- Seven-figure budget, 30+ product owners, 100+ products, 40+ vendors (OP, Development Manager)
- Multi-vendor, multi-project transformation program for a financial-sector client (Deloitte)
- QA tooling moved from on-premises to SaaS; test data strategy that enabled continuous delivery
- ISTQB Advanced Test Manager, ITIL Foundation
- On-device computer vision with YOLOv8 and ArcFace, 113+ tests (clairvoyant-optics)
- LLM agent skill running in Docker (spotify-curator)
- Architecture chosen from benchmarks: 0.30× vs 1.36× realtime (pvr-cubox-fleet)

## Voice

- Plain, specific, measured. Numbers and named technologies over adjectives.
- Never "expert", "guru", "passionate", "visionary", "from good to great". Show the artefact.
- AI is a co-developer, not magic: say what the agent did and what the human decided.
- Client names stay confidential. Industry and scale are fine.
- English for reach; Finnish posts are fine for Finnish-only projects.

### Writing that sounds like a person

Readers now spot machine-written text by its habits. These rules apply to Pete, the PR team and every
agent that drafts a post, README or portfolio card.

- State, don't stage. No "Not X, but Y", no one-line dramatic closer, no run-up before the point, no
  arguing with someone who isn't there.
- Vary the rhythm. No default lists of three, no repeated sentence openings, no stacked qualifiers.
- Say is, are, has. Not "serves as", "stands as" or "boasts".
- Banned words: elevate, seamless, unleash, cutting-edge, next-gen, synergy, pixel-perfect, delve,
  leverage, testament, game-changer, landscape, journey. Banned phrases: "where X meets Y", "not just
  X, but Y", "in today's fast-paced world".
- No borrowed authority or inflation ("experts agree", "revolutionary"). Give a number or a named
  technology instead.
- No formatting as decoration: no bold for emphasis, and no headings or bullet lists in LinkedIn posts.
- No chatbot leftovers ("Great question", "I hope this helps"), and don't repeat the heading in the
  first sentence.
- Never invent a number, quote, logo or result. If it wasn't supplied, leave it out.
- Read-aloud test: would Pete say this sentence to another hobbyist at a meetup? If not, rewrite it.

Sources: the "Signs of AI writing" patterns behind the MIT-licensed humanizer skill (blader/humanizer)
and the copy rules in juliobsz/skills (`awwwards/references/content.md`). We copy the rules, not the
skills.

## Signature term: Digital Upcycling

**Definition:** Digital Upcycling is Pete's point of view for home hobbyists and enthusiasts: it is
wasteful to throw away working processing power when it can be upcycled into a useful function.
An old board, TV or set-top box keeps its hardware; the software, packaging and operations around
it become modern, so it does a real job again.

It has two sides:
1. **Second life:** hardware that is retired or too slow for its first job gets a new, useful one.
2. **Keep it current:** hardware still in use doesn't drop out of use just because the vendor
   stopped shipping updates or features. It gets them from outside, and sometimes ends up doing
   more than what is otherwise available for it.

**Scope:** home and hobby hardware only. Enterprise is a different beast: maintainability, spare
parts, support and scaling outweigh a one-off hardware saving, so the term is not a pitch for
keeping old kit alive in a company. Don't tie it to client work or to systems renewal programmes.

**Status of the term (checked 5 Dec 2026):** used in fashion and design for AI or virtual redesign
of old garments (Dutch Design Week 2015, Circle Economy, FIT) and in one HCI workshop paper, but
not as a name for IT or legacy-platform renewal. No trade mark contains "digital upcycling" in
TMview (EUIPO, national EU offices incl. Finland's PRH, USPTO). Related marks exist: UPCYCLING
(EUIPO, class 35) and UPCYCLING DATA (USPTO, class 42, software). So the phrase can be owned in
use, in the IT sense, but not as an exclusive mark without legal advice.

**How to use it:**
- Say "Digital Upcycling" with capitals when it is the label, "digitally upcycled" in running text.
- Frame it as a personal view for hobbyists ("my view", "at home"), never as enterprise advice.
- Claim the framing, not the invention: "what I call Digital Upcycling", never "I invented".
- Every use points at an artefact: the device, its age or limit, and what now runs on it.
- Not every project is upcycling. Use it only where an old or constrained platform is the starting
  point. Greenfield builds (clairvoyant-optics, rainer-devloop, viikkoraha-react) don't get the label.
- Hashtag, when one is used: #DigitalUpcycling (counts toward the two-hashtag limit).

**Projects that qualify today** (each fact is already in its featured blurb in
`.github/scripts/sync_projects.py`):
- multiroom-audio (both sides): a Raspberry Pi Zero W (ARMv6) becomes an AirPlay 2 and Spotify Connect speaker,
  with CI-built signed apt packages and canary releases.
- webos-webcam-viewer (keep it current): the living room LG TV runs webOS 4, whose browser is
  Chromium 53. A plain ES5 app adds live IP camera viewing, driven entirely by the remote.
- pvr-cubox-fleet (second life): two CuBox i.MX6 nodes use their hardware encoder to convert a DVB library once,
  so Jellyfin can direct-play it.
- home-automation-renewal fits too, but the repo is private, so it can be named in posts and not
  shown as a featured card.
- Not an upcycling case: spotify-curator (Spotify is a current platform, not old hardware).

**Where it goes:**
- Site hero intro: one sentence naming the term (done in the PR that added this section).
- LinkedIn About: add the same sentence after the campaign ends (12 Dec 2026 or later). The headline
  stays as is until Pete decides.
- Project posts for the three projects above can open with the device and its age, then the term.

## LinkedIn refresh

### Fix first (the profile is "dusty" because of these)

1. **Current role is missing.** Add the Aug 2026 stream lead engagement as the newest role under Deloitte.
2. **Phone, email and WeChat are in the About text**, readable by anyone and by scrapers. Move them to the
   Contact info section, which only connections see.
3. **Portfolio link** points to petekaik.github.io; use https://gitpages.morgeweb.com/ (the same site).
   Drop the Docker Hub link; those images are from 2019.
4. **Top skills** are SDLC, Corporate Advisory and QA Management. Replace with: AI-assisted software
   development, Agile program management, Quality engineering. Keep SAFe, ITIL, Azure DevOps lower down.
5. **Deloitte appears as three separate entries.** Merge them into one, Deloitte 2019–present, with the roles inside.
6. **Add a Featured section**: the portfolio, clairvoyant-optics, spotify-curator.
7. Turn on **Open to work** for recruiters only, if you want that, with the target roles above.

### Headline (220 characters max)

Agile delivery leader who builds with AI | 19 years in software quality, programs and DevOps | Deloitte, ex-OP | Shipping AI-built systems end to end

### About

I lead software delivery, and I build with AI myself.

For 19 years I've worked on how software gets shipped well: from test automation and performance
testing at OP Financial Group, to running a seven-figure development budget across 100+ products
and 40+ vendors, to program and QA leadership in Deloitte's consulting projects for banks,
industry and the public sector.

Alongside client work I build complete systems with AI agents as co-developers: on-device
computer vision for macOS, an LLM agent that curates music, fleet monitoring, a signed package
repository, a TV app and a custom sensor board. Agents write much of the code. I set the
architecture, review every change and decide what ships, the same job I did for delivery teams.

That gives me both views of AI adoption: what it takes to run it as a program, and what actually
happens when a team builds with it.

Currently Migration and Reconciliation Stream Lead and Cutover Lead in a core business platform
renewal for a financial-sector client.

Interested in: AI delivery and transformation roles, program leadership for AI and data
initiatives, quality engineering for teams adopting AI.

Portfolio and code: https://gitpages.morgeweb.com/

### Experience rewrites (paste into each role)

**Deloitte Finland, 2019–present** (merge the three entries; the current engagement goes first)
Program and project leadership in multi-vendor IT programs for financial, industrial and
public-sector clients.
- Program Manager for a multi-vendor, multi-project systems transformation (financial sector)
- Project and cutover manager: payroll implementation, finance-function ramp-up, credit-risk stream
- Governance review of a large public-transport development program run in hybrid-agile format
- QA lead for a Nordic end-user device upgrade rollout
- Agile coaching with Azure DevOps; ITIL service discovery and Jira Service Management rollout

**OP Financial Group, Development Manager, 2017–2019**
Seven-figure annual budget, 30+ product owners, 100+ products and services, 40+ vendors.
Introduced SAFe and Lean-Agile practice and DevOps culture. Built the governance and tooling for
external resourcing, giving tighter control of pricing and cost variance. Brought in solutions
with potential for seven-figure annual savings.

**OP Financial Group, Test Manager, 2013–2016**
Moved QA tooling from on-premises to SaaS. Owned budget and roadmap for QA environments and
tools. Product owner for test data management; wrote the organisation-wide test data strategy
that enabled continuous delivery while enforcing data security.

**OP Financial Group, Application Manager, 2012–2013**
Built a central support team for test environments with root-cause analysis and automated
monitoring, cutting testers' lost time.

**OP Financial Group, Test Analyst, 2007–2011**
Built the performance testing framework (LoadRunner) and test automation lab (QuickTest Pro).

**Deloitte, newest role: Migration and Reconciliation Stream Lead, financial-sector client, Aug 2026–present**
Migration and Reconciliation Stream Lead and Interim Project Manager for a financial-sector
client. Client-side representative in a multi-year, multi-system, multi-vendor core business
platform renewal run with agile methods. Additional role: Cutover Lead.

## The PR team

| Who | What | When |
|---|---|---|
| `Sync projects` GitHub Action | Rebuilds the project timeline and lists in `index.html` from the GitHub API; commits only if something changed | Daily 05:17 UTC, on push, or manually from the Actions tab |
| You | Curate `FEATURED` blurbs and `LIVE` links in `.github/scripts/sync_projects.py`; edit the Career section in `index.html` | When a project or role is worth showing |
| Weekly AI routine (optional) | Reviews the last week's repo activity, proposes blurb updates as a PR and drafts one LinkedIn post following this file | Weekly, once you approve setting it up |


### Pull requests: review and merge

Every repo shown under *Selected work* follows one flow (agreed 30 Nov 2026):

1. The project session opens the PR with the fact sheet in its description (what changed, each figure with a pinned SHA and file line range, and what is not measured) and adds the `qa-review` label. GitHub is the only channel between projects: Career Builder checks for `qa-review` PRs every two hours and watches each one, so questions and answers go in PR comments. A question outside a PR goes in an issue with the same label.
2. The **Portfolio checks** workflow must pass: README shape, no em dashes, links resolve, no secrets, home network addresses or email addresses in tracked text.
3. Career Builder reviews: each figure against its cited line, each claim against this file, caveats present, nothing private, and the portfolio and LinkedIn copy still agree. The review is posted as a PR comment with the checklist, so every merge has a written review behind it.
4. Career Builder merges if the review passes (label `qa-approved`), and sends it back with the reasons if not (label `qa-changes`). The project session pushes fixes to the same branch and replies in the PR; Career Builder re-reviews. Project sessions do not merge their own PRs.
5. After the merge, Career Builder updates the portfolio pages and copy that depend on it.

#### Copy checklist for reviews

Career Builder checks these on any PR that changes a post, README intro or portfolio card:

- None of the banned words or phrases from *Writing that sounds like a person*.
- A featured write-up gives the problem in two or three sentences, the decision that made it work,
  what shipped, and a real outcome only.
- No invented metrics, testimonials or logo walls.
- Meta descriptions are unique per page, 120 to 160 characters, written as sentences.
- Alt text describes what the image shows and why it is there.
- One name per action across the site: if a link says "Read the code", it says that everywhere.


### Release-to-post checklist

1. Repo has a one-sentence description and a README that opens with what it does and why.
2. Add it to `FEATURED` if it is among the best 6–8; drop the weakest one.
3. Post on LinkedIn within a week: the problem, one decision you made, one number, the link.
   Tie it back to delivery: what this teaches about running AI work in a team.
4. Pin the repo on your GitHub profile if it is featured here.
