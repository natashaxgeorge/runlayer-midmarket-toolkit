---
name: account-finder
description: Finds and scores mid-market target accounts for Runlayer's AI governance / MCP gateway platform by searching public job postings, engineering blogs, and company data for AI-tool-adoption signals (Cursor, Claude, Copilot, MCP, AI agents) paired with the absence of a dedicated AI governance function. Use this skill whenever the task involves building a prospect list, target account list, or lead list for Runlayer's mid-market segment; researching or prioritizing companies for outbound sales or account-based marketing; or identifying companies at risk of "shadow AI" that don't yet have an AI platform, security, or governance hire. Trigger this even if the user doesn't say "Runlayer" or "account list" explicitly but describes wanting to find companies that have adopted AI coding tools without oversight, or asks to prioritize a set of mid-market companies for prospecting.
---

# Runlayer Mid-Market Account Finder

## Why this exists

Runlayer's public customers (Gusto, Jane, Homebase, PagerDuty, dbt Labs, Decagon) are large enough to have a dedicated owner for AI risk — titles like "Chief AI Transformation Officer." That's an enterprise motion: a security committee evaluates the deal.

Mid-market companies are adopting the same tools (Claude, Cursor, Copilot, internal MCP servers) just as fast, but nobody owns the risk yet. This skill exists to surface that specific combination — real AI adoption, no governance owner — because it's a sharper, more urgent story to tell a mid-market prospect than a generic "AI is risky" pitch.

Read `references/icp-criteria.md` before starting a search. It defines the default targeting profile (headcount band, industries, signal keywords, what counts as a governance counter-signal, and where to look). If the user gives their own criteria — a different headcount range, industry, or region — use theirs instead, but the reference file is the fallback and explains *why* each criterion matters, which matters when judging edge cases.

## Scaling beyond a handful of accounts

A 3-5 account pull is a proof of concept; a real target list needs volume (50-100+). Don't just repeat generic web searches more times — that's slow and the results plateau fast. Instead, read the "Scaling to 50-100 accounts" section of `references/icp-criteria.md`, which lays out several source *categories* that each yield many named companies at once (hiring roundups, public MCP server authors, review-site adoption evidence, conference sponsor/speaker lists, industry-specific sweeps). If subagents are available, run each source category as a parallel research task rather than working through them one at a time — this is the single biggest lever for turning a slow 3-account pull into a same-session 50-100 account one. Give every parallel task the same schema and the same non-negotiable rule: only include a company with a real, citable source URL, never fabricate one to hit a target count.

## Workflow

1. **Confirm or default the ICP.** If the user hasn't specified headcount range, industries, or region, use the defaults in `references/icp-criteria.md` and say so, rather than silently guessing.

2. **Search for candidates.** Run a mix of searches combining industry + headcount signals + tool keywords, for example:
   - `"[industry] company jobs Cursor OR Claude OR Copilot engineer"`
   - `"[industry] engineering blog \"we use Claude\" OR \"MCP server\""`
   - `"[industry] mid-size company AI agents internal tools"`
   Also check job boards and company careers pages directly when a promising lead surfaces, and look at G2/Crunchbase public profiles to confirm headcount and industry (free-tier data only — don't assume paid API access).

3. **Verify before including.** Only include a company if you found a real, citable public signal (a specific job posting, blog post, or listing) — not a guess based on "this seems like the kind of company that would use AI tools." A seller needs to open the conversation with something concrete; an unverified guess is worse than a shorter list.

4. **Check for the governance counter-signal.** For each candidate, also look (briefly) for whether they've already hired for AI platform/governance roles. Its *absence* is part of what makes a company a good target, not a disqualifying fact — see the reference file for why.

5. **Assemble candidates into JSON** matching this schema, then write it to a file (e.g. `candidates.json`):
   ```json
   [
     {
       "company": "Acme Corp",
       "headcount_estimate": 450,
       "industry": "fintech",
       "signals": ["Job posting for Senior Platform Engineer lists Cursor and internal MCP servers", "Engineering blog post on internal AI agents (March 2026)"],
       "governance_signals_absent": true,
       "source_urls": ["https://...", "https://..."]
     }
   ]
   ```

6. **Score and rank.** Run the bundled script rather than hand-scoring — it applies a consistent, explainable formula (headcount fit, industry fit, signal strength, governance gap) instead of an ad hoc judgment call that would vary between runs:
   ```
   python scripts/score_accounts.py --input candidates.json --output accounts_scored.csv
   ```
   Run `python scripts/score_accounts.py --write-example candidates_example.json` first if you want to see the exact input format before assembling real data.

7. **Present the result.** Share the CSV, plus a short summary (3-5 sentences) of the top few accounts and why they scored well. Flag explicitly that headcount and signals are inferred from public sources and should be sanity-checked before outreach — this is a prioritized research starting point, not verified firmographic data.

## Notes

- Quality over quantity: 10-15 well-evidenced accounts beat 50 vague ones. Whoever uses this list has to actually open conversations with these signals.
- If a search comes up thin for a given industry, say so rather than padding the list with weak matches — a shorter, honest list is more useful than a bloated one.
- This skill's output (`accounts_scored.csv`) is the input for the other skills in this plugin (exposure report, ROI one-pager, discovery prep), so keep the company names and signals specific enough that those skills can pick up where this one leaves off.
