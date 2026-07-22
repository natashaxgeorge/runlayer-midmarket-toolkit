---
name: roi-one-pager
description: Generates a one-page "Mid-Market AI Governance Business Case" PDF for a specific prospect -- a cited, industry-benchmarked cost-of-inaction case (not invented ROI numbers) plus a payback calculator that only computes real figures when given an actual cost estimate. Use this skill whenever the user wants a business case, ROI calculation, or cost-justification one-pager for a named company in the Runlayer mid-market prospecting context, especially one already surfaced by account-finder or written up by shadow-ai-exposure-teaser. Trigger this even if the user just says something like "build the business case for Openly" or "what's the ROI story for this account."
---

# Mid-Market ROI One-Pager

## Why this exists, and why it doesn't invent an ROI number

`account-finder` finds accounts; `shadow-ai-exposure-teaser` makes the risk specific to one company. This skill answers the next question a mid-market buyer asks: "why does this pay for itself?" The honest answer is that nobody outside Runlayer knows Runlayer's actual pricing for a specific deal -- so this report never invents one. Instead it does two things well: it grounds the cost-of-inaction case in real, cited, third-party research (IBM, Cisco, ISACA), and it computes a real payback figure only if given an actual cost estimate, leaving that field templated/blank otherwise. A specific, sourced case beats a generic, invented multiple every time -- and it protects whoever hands this report out from being caught flat-footed if a prospect asks "where did that number come from?"

Read `references/roi-benchmarks.md` before generating a report. It has the exact cited figures to use, the payback formula, and the section order. Don't substitute rounder-sounding numbers for the cited ones, and don't compute a payback figure without a real cost input.

## Workflow

1. **Reuse what's already known.** Check `skills/account-finder/sample_run/accounts_scored.csv` and, if one exists, a prior `shadow-ai-exposure-teaser` intake for the same company. Pull `industry`, `headcount_estimate`, the adoption signal, and the governance gap from there instead of re-deriving them.

2. **Ask only for what's missing** -- primarily whether the user has an actual estimated annual cost for the Runlayer engagement (a real quote, or an explicit placeholder they acknowledge is one) and sender name/contact info. If there's no cost figure, that's fine -- the report still works, just with that section left as a template rather than fabricated.

3. **Pull the benchmark figures** from `references/roi-benchmarks.md` verbatim, with their citations. Do not alter, round differently, or invent additional statistics -- the credibility of this whole report rests on every number being checkable.

4. **Compute the payback figure** only if a cost estimate was provided: `670000 / estimated_annual_cost` = years of investment covered by a single avoided shadow-AI-linked incident. State this conditionally ("if this prevents even one such incident"), never as a guaranteed return.

5. **Assemble the intake JSON**, matching this schema, and write it to a file (e.g. `roi_intake.json`):
   ```json
   {
     "company": "Openly",
     "headcount_estimate": 361,
     "industry": "insurtech",
     "tools_signal": "Live job posting for 'IT Staff Engineer (AI Enablement & Automation)' explicitly naming MCP connectivity and scaling AI adoption 'safely'",
     "governance_absent": true,
     "estimated_annual_cost": null,
     "sender_name": "Natasha Gift",
     "sender_contact": "natashakgiftos@gmail.com"
   }
   ```
   Leave `estimated_annual_cost` as `null` if no real figure is available -- the script handles that by templating the payback section instead of computing a fake number.

6. **Generate the PDF** by running the bundled script:
   ```
   python scripts/generate_roi_report.py --input roi_intake.json --output "Openly_ROI_OnePager.pdf"
   ```
   Run `python scripts/generate_roi_report.py --write-example roi_intake_example.json` first to see the exact input format.

7. **Hand back the PDF** and briefly note in your reply whether the payback figure was computed (real cost provided) or left templated (no cost provided yet) -- don't restate the whole report in chat.

## Notes

- This is a business-case teaser, not a procurement document. Keep it to one page and resist the urge to add more statistics just because more are available -- a handful of well-sourced points beat a wall of citations.
- If the benchmark figures in `references/roi-benchmarks.md` are more than a year or so old by the time this runs, it's worth a quick check for a fresher version of the same report (these industry breach-cost reports are published annually) -- prefer the newer number if one exists, with an equally real citation.
