# Runlayer Mid-Market Toolkit

A Claude Code plugin built to spearhead Runlayer's mid-market segment — the part of the market Runlayer's current motion doesn't reach yet.

## The thesis

Runlayer's public customers (Gusto, Jane, Homebase, PagerDuty, dbt Labs, Decagon) are large enough to have appointed someone to own AI risk — titles like "Chief AI Transformation Officer." That's an enterprise sale: a security or platform committee evaluates the deal over months.

Mid-market companies (roughly 100-1500 employees) are adopting the same AI tools — Claude, Cursor, Copilot, internal MCP servers — at the same pace, but usually without anyone assigned to govern it. That's not a weaker pitch, it's a sharper one: the shadow AI risk Runlayer sells against is *more* acute where nobody's watching for it, and the sales cycle is faster because there's no committee to route through.

This toolkit is built to find those companies, make the risk concrete, and get a mid-market rep into a discovery call with something specific to say.

## What's in it

| Skill | Status | What it does |
|---|---|---|
| `account-finder` | Built | Searches public job postings, company blogs, and hiring roundups for AI-tool-adoption signals paired with the absence of a governance hire, then scores and ranks candidate accounts into a CSV |
| `shadow-ai-exposure-teaser` | Built | Turns one company (pulled from `account-finder`'s output, or named directly) into a polished one-page "Shadow AI Exposure Report" PDF — a sales teaser with a specific adoption signal, an exposure rating, and a call to action |
| Mid-market ROI one-pager | Planned | Generates a simplified business case sized for a mid-market buyer, not an enterprise procurement cycle |
| Segment-aware discovery prep | Planned | Researches a specific prospect and preps talk tracks aimed at the actual mid-market buyer (Head of IT/Ops, not a CISO) |

`account-finder` is first because everything downstream depends on its output — you can't write an exposure report, discovery-prep sheet, or ROI case for an account you haven't found yet. `shadow-ai-exposure-teaser` is second because it's the most natural next step once you have a ranked list: turning one row of a spreadsheet into something you'd actually hand to a prospect.

### Using `shadow-ai-exposure-teaser`

[#using-shadow-ai-exposure-teaser](#using-shadow-ai-exposure-teaser)

Ask something like: *"Make a Shadow AI exposure report for Ashby."* Claude checks `skills/account-finder/sample_run/accounts_scored.csv` first for anything already known about that company (industry, headcount, the specific adoption signal, buying-intent tier), asks you for anything missing (mainly your name/contact info for the footer), computes an exposure rating using the rubric in `references/report-structure.md`, and generates a one-page PDF with `scripts/generate_report.py`.

A real sample is included at `skills/shadow-ai-exposure-teaser/sample_run/`: `intake_ashby.json` (the assembled input, built from Ashby's real engineering-blog signal already in the account-finder data) and `Ashby_Exposure_Report.pdf` (the generated one-pager). This needs the `reportlab` Python package (`pip install reportlab`).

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
