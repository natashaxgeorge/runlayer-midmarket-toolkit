# Runlayer Mid-Market Toolkit

A Claude Code plugin built to spearhead Runlayer's mid-market segment — the part of the market Runlayer's current motion doesn't reach yet.

## Requirements / Quickstart

[#requirements-quickstart](#requirements-quickstart)

- Python 3.9+
- `pip install reportlab` — used by `shadow-ai-exposure-teaser` and `roi-one-pager` to generate PDFs. `account-finder` and `discovery-prep` need no extra dependencies.
- [Claude Code](https://code.claude.com/docs) installed, to actually run these as a plugin rather than just read the files.

```bash
git clone https://github.com/natashaxgeorge/runlayer-midmarket-toolkit.git
pip install reportlab
mkdir -p ~/.claude/skills
cp -r runlayer-midmarket-toolkit ~/.claude/skills/
```

Then start Claude Code (`claude`) from any directory and just ask, in plain language — e.g. *"find mid-market fintech companies for Runlayer,"* *"make a Shadow AI exposure report for Ashby,"* *"build the business case for Openly,"* or *"prep me for my call with Mercury."* Claude picks the right skill based on what you ask for; you don't need to name them.

## The thesis

Runlayer's public customers (Gusto, Jane, Homebase, PagerDuty, dbt Labs, Decagon) are large enough to have appointed someone to own AI risk — titles like "Chief AI Transformation Officer." That's an enterprise sale: a security or platform committee evaluates the deal over months.

Mid-market companies (roughly 100-1500 employees) are adopting the same AI tools — Claude, Cursor, Copilot, internal MCP servers — at the same pace, but usually without anyone assigned to govern it. That's not a weaker pitch, it's a sharper one: the shadow AI risk Runlayer sells against is *more* acute where nobody's watching for it, and the sales cycle is faster because there's no committee to route through.

This toolkit is built to find those companies, make the risk concrete, and get a mid-market rep into a discovery call with something specific to say.

## What's in it

| Skill | Status | What it does |
|---|---|---|
| `account-finder` | Built | Searches public job postings, company blogs, and hiring roundups for AI-tool-adoption signals paired with the absence of a governance hire, then scores and ranks candidate accounts into a CSV |
| `shadow-ai-exposure-teaser` | Built | Turns one company (pulled from `account-finder`'s output, or named directly) into a polished one-page "Shadow AI Exposure Report" PDF — a sales teaser with a specific adoption signal, an exposure rating, and a call to action |
| `roi-one-pager` | Built | Generates a one-page "Mid-Market AI Governance Business Case" PDF — a cited, industry-benchmarked cost-of-inaction case plus a payback calculator that only computes real numbers when given an actual cost estimate, never an invented ROI multiple |
| `discovery-prep` | Built | Generates a markdown call-prep cheat sheet for the seller (not the prospect) — buyer persona framing, an opening hook from the company's real signal, discovery questions, and objection responses tailored to an IT/Ops generalist buyer rather than a CISO |

All four originally planned skills are now built.

`account-finder` is first because everything downstream depends on its output — you can't write an exposure report, discovery-prep sheet, or ROI case for an account you haven't found yet. `shadow-ai-exposure-teaser` is second because it's the most natural next step once you have a ranked list: turning one row of a spreadsheet into something you'd actually hand to a prospect.

### Using `shadow-ai-exposure-teaser`

[#using-shadow-ai-exposure-teaser](#using-shadow-ai-exposure-teaser)

Ask something like: *"Make a Shadow AI exposure report for Ashby."* Claude checks `skills/account-finder/sample_run/accounts_scored.csv` first for anything already known about that company (industry, headcount, the specific adoption signal, buying-intent tier), asks you for anything missing (mainly your name/contact info for the footer), computes an exposure rating using the rubric in `references/report-structure.md`, and generates a one-page PDF with `scripts/generate_report.py`.

A real sample is included at `skills/shadow-ai-exposure-teaser/sample_run/`: `intake_ashby.json` (the assembled input, built from Ashby's real engineering-blog signal already in the account-finder data) and `Ashby_Exposure_Report.pdf` (the generated one-pager). This needs the `reportlab` Python package (`pip install reportlab`).

### Using `roi-one-pager`

[#using-roi-one-pager](#using-roi-one-pager)

Ask something like: *"Build the business case for Openly."* Claude pulls what's already known about the company from `account-finder` (and a prior exposure report if one exists), fills in five cited industry-benchmark stats on the cost of AI adoption without governance (IBM's Cost of a Data Breach Report 2025, a 2024 Cisco study, and ISACA — all with sources printed directly on the page), and generates a one-page PDF.

The one number this report computes — a payback period — only appears if you give it a real estimated annual cost (an actual Runlayer quote, or an explicit placeholder). Without one, that section is left as a clearly labeled blank for a rep to fill in live rather than guessing at pricing that isn't public. This was a deliberate design choice: an invented "10x ROI" claim attributed to a real company is the fastest way to lose credibility the moment someone asks where the number came from.

A real sample is included at `skills/roi-one-pager/sample_run/`: `roi_intake_openly.json` and `Openly_ROI_OnePager.pdf`, built from Openly's real MCP-related job posting already in the account-finder data. Also needs `reportlab`.

### Using `discovery-prep`

[#using-discovery-prep](#using-discovery-prep)

Ask something like: *"Prep me for my call with Mercury."* This one is different from the other two — it's a cheat sheet for the seller to read before a call, not something handed to the prospect, so it's plain markdown rather than a polished PDF. It pulls the company's known signal and industry from `account-finder`, opens with that specific signal instead of a generic hook, and builds the rest of the talk track around a real insight: Runlayer's existing case studies quote CISOs and Chief AI Transformation Officers, but mid-market companies mostly haven't appointed anyone to that role yet, so the actual buyer is almost always an IT/Ops generalist wearing the security responsibility as one of several jobs. That person responds to different language than a CISO — the sheet borrows Runlayer's own "golden path" framing (make the sanctioned way easier than the workaround, don't just lock things down) rather than generic security-vendor talk, and flags whether the account is greenfield or a displacement opportunity (already using a competing tool) since the objection-handling differs for each.

A real sample is included at `skills/discovery-prep/sample_run/`: `prep_intake_mercury.json` and `Mercury_Discovery_Prep.md`, built from Mercury's real MCP server signal already in the account-finder data. No extra dependencies needed — pure Python.

## Using `account-finder`

Point Claude Code at this plugin and ask something like: *"Find mid-market fintech companies that look like Shadow AI risks for Runlayer."* Claude will read `skills/account-finder/references/icp-criteria.md` for the default targeting profile (headcount band, target industries, signal keywords, and what counts as a governance gap), search for candidates, and score them with the bundled `scripts/score_accounts.py`.

A real, live-tested sample run is included at `skills/account-finder/sample_run/`:

- `candidates_all.json` — 66 real candidate rows gathered across six source tracks: a general hiring-roundup mining pass (`candidates_track1_builtin.json`, plus the original 3-account `candidates.json`), public MCP server authors (`candidates_track2_mcp_servers.json`), G2/review-site and vendor case-study adoption evidence (`candidates_track3_reviews.json`), AI/MCP conference sponsor & speaker lists (`candidates_track4_conferences.json`), and industry-specific sweeps across healthtech/insurtech/proptech/HR tech (`candidates_track5_verticals.json`)
- `accounts_scored.csv` — **63 unique, deduplicated, cited accounts** after scoring (37 high buying-intent, 26 medium), spanning fintech, healthtech, insurtech, proptech, HR tech, and developer tools

Getting from 3 accounts to 63 didn't come from running the same search more times — it came from switching to source *categories* that each surface many named companies at once, and running four of them as parallel research tasks instead of one at a time. The two standout tracks: companies that publish their own public MCP server (a company investing real engineering effort in this exact protocol is about as strong a buying-intent signal as exists), and conference attendee/speaker rosters from MCP-specific events — notably, Runlayer itself sponsors one of those conferences, which is a good sign the ICP thesis is pointed at a real, active buying community.

Notes from these runs, now folded into `icp-criteria.md`: general web search rarely surfaces individual job postings that name-drop "Cursor" or "MCP" directly, so curated hiring roundups (Built In) and direct source-category searches (GitHub, conference rosters, vendor case studies) outperform generic queries. Also, G2/Capterra/TrustRadius reviews for this category are almost entirely anonymized by employee-size band rather than company name — vendor-published case studies with named, attributed customer quotes turned out to be the workable substitute. A couple of accounts (FloQast, examroom.ai) turned up already using a competing AI gateway — those are flagged as displacement targets rather than greenfield ones, which the scoring model accounts for by withholding the "governance gap" points.

## Scoring model

`score_accounts.py` weighs five things per account, out of 100 points: headcount fit against the mid-market band (peaking 300-800 employees, discounted if the number is only estimated rather than verified), industry match against Runlayer's existing customer verticals, number of distinct adoption signals found, whether a governance counter-signal (an AI platform/security hire) is absent, and a buying-intent tier — high (published MCP server, named review/case study, conference sponsor or speaker), medium (generic "hiring AI engineers" evidence), or low. That last dimension is what keeps a company that built its own MCP server ranked above one that merely mentioned "AI" in a job listing. The formula is documented in the script itself so the scoring is consistent and explainable, not an ad hoc judgment call that changes between runs.

## Install

```
git clone <this-repo>
```

Then load it as a plugin in Claude Code (`claude plugin install <path>` or drop it in `~/.claude/skills/` as a `skills-dir` plugin — see the [Claude Code plugins reference](https://code.claude.com/docs/en/plugins-reference)).
