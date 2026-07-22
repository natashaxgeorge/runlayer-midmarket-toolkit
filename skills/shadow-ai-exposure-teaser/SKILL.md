---
name: shadow-ai-exposure-teaser
description: Generates a one-page "Shadow AI Exposure Report" PDF for a specific mid-market prospect, summarizing the public AI-adoption signals found for that company, an exposure rating, and a call-to-action -- built as a sales teaser to give a rep something concrete to open a discovery call with. Use this skill whenever the user wants to create a prospect-facing report, exposure snapshot, or "shadow AI" one-pager for a named company, especially one already surfaced by the account-finder skill. Trigger this even if the user just says something like "make me a report for Acme Corp" or "can you put together a one-pager on this company's AI risk" in the context of Runlayer prospecting.
---

# Shadow AI Exposure Teaser

## Why this exists

`account-finder` produces a ranked list of companies -- useful for prioritizing, but not something you hand to a prospect. This skill turns one row of that list (or a company the user names directly) into a polished, specific one-pager: "here's what we already found out about your AI adoption, and here's why it's worth 15 minutes." It's a sales artifact, not the real Runlayer product -- it should read as informed and specific, never as if Runlayer accessed anything private about the company.

Read `references/report-structure.md` before generating a report. It defines exactly which fields to gather, where to pull them from first (account-finder's output, before asking the user), the six sections every report must have in order, and the exposure-rating rubric. Follow it closely -- consistency here is what makes these reports feel like a real internal tool rather than one-off documents.

## Workflow

1. **Check for existing data first.** If the user names a company, look for it in `skills/account-finder/sample_run/accounts_scored.csv` (or a more recent account-finder run if one exists). If it's there, pull `industry`, `headcount_estimate`, `top_signal`, `intent_tier`, and `governance_gap` directly -- don't re-ask the user for information already sitting in that file.

2. **Fill the gaps.** For anything not already known -- especially the sender's name/contact info, and any additional signal detail worth including -- ask the user briefly rather than guessing. If a field genuinely can't be filled, leave it out of the report rather than inventing a number or quote; a fabricated detail is the fastest way to lose credibility the moment a prospect checks it.

3. **Compute the exposure rating** using the rubric in `references/report-structure.md` (driven by intent tier, governance gap, and headcount) -- don't eyeball it, the rubric exists so the rating is explainable and consistent across reports.

4. **Assemble the intake JSON**, matching this schema, and write it to a file (e.g. `intake.json`):
   ```json
   {
     "company": "Acme Corp",
     "headcount_estimate": 450,
     "industry": "fintech",
     "tools_signal": "Job posting for Senior Platform Engineer lists Cursor and internal MCP servers as part of the stack",
     "governance_absent": true,
     "intent_tier": "high",
     "exposure_rating": "High",
     "exposure_rationale": "Strong, specific adoption signal with no visible governance owner",
     "buyer_persona": "Head of IT",
     "sender_name": "Natasha Gift",
     "sender_contact": "natashakgiftos@gmail.com"
   }
   ```

5. **Generate the PDF** by running the bundled script rather than hand-laying-out text -- it guarantees consistent formatting across every report instead of a slightly different look each time:
   ```
   python scripts/generate_report.py --input intake.json --output "Acme_Corp_Exposure_Report.pdf"
   ```
   Run `python scripts/generate_report.py --write-example intake_example.json` first if you want to see the exact input format before assembling real data.

6. **Hand back the PDF** and briefly summarize the exposure rating and its driver in your reply -- don't repeat the whole report back in chat, the point of a one-pager is that it stands on its own.

## Notes

- One report per company, one page. If there's enough real signal to fill more than a page, that's a sign that this account might warrant a fuller writeup, not that this report should grow -- keep it a teaser.
- If a company has no real, citable AI-adoption signal at all, say so rather than generating a generic report -- an exposure report with nothing specific in it undercuts the entire "we did our homework" premise.
- This skill assumes `account-finder` has already been run for the relevant segment when possible; if it hasn't, do a quick, honest lookup for the one named company rather than requiring a full account-finder pass first.
