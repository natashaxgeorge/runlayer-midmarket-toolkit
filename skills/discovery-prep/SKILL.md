---
name: discovery-prep
description: Generates a quick-scan markdown call-prep cheat sheet for a specific mid-market prospect ahead of a discovery call -- buyer persona framing, an opening hook built from the company's specific signal, discovery questions, and objection responses tailored to an IT/Ops generalist buyer rather than a CISO. This is for the seller to read before the call, not something handed to the prospect. Use this skill whenever the user wants call prep, talking points, a discovery-call cheat sheet, or objection-handling notes for a named Runlayer mid-market prospect. Trigger this even if the user just says something like "prep me for my call with Mercury" or "what should I ask on this discovery call."
---

# Discovery Prep

## Why this reads differently than a generic sales cheat sheet

Runlayer's existing customers talk to CISOs and Chief AI Transformation Officers -- titles that only exist once a company is big enough to have appointed someone to own AI risk. Mid-market companies usually haven't done that yet, so the person on the other end of a mid-market discovery call is very likely an IT/Ops generalist or engineering lead wearing the security responsibility as one of several jobs. That person responds to different language than a CISO does -- less compliance framework, more "will this slow my team down."

Read `references/persona-playbook.md` before generating a prep sheet. It has the specific priorities, discovery questions, and objection responses for this persona, plus language borrowed directly from Runlayer's own IT & Security positioning ("golden path," discover-then-enable-then-restrict) rather than generic security-vendor talk. Use that framing, not a compliance-heavy pitch.

## Workflow

1. **Pull what's already known.** Check `skills/account-finder/sample_run/accounts_scored.csv` and any existing `shadow-ai-exposure-teaser` or `roi-one-pager` output for this company. Reuse the industry, headcount, adoption signal, and governance-gap status rather than re-deriving them.

2. **Check whether this is a greenfield or displacement account.** If `governance_gap` is `no` (the company is already using a competing AI gateway or governance tool -- account-finder flags this, e.g. FloQast and examroom.ai in the sample data), the talk track changes: lead with "what's not working about your current setup" rather than "here's the risk you don't know about yet." Note which case applies at the top of the sheet.

3. **Assemble the intake JSON**, matching this schema, and write it to a file (e.g. `prep_intake.json`):
   ```json
   {
     "company": "Mercury",
     "headcount_estimate": 790,
     "industry": "fintech",
     "tools_signal": "Advertises and documents a native AI-ready MCP server for agentic finance workflows",
     "governance_absent": true,
     "is_displacement": false,
     "buyer_persona": "Head of IT / VP Engineering",
     "call_context": "First discovery call, inbound from a LinkedIn message referencing their MCP server"
   }
   ```
   `call_context` is optional free text -- if the user tells you anything about how this call came about (inbound, referral, cold outreach) or who specifically will be on it, include it; it shapes the opening line.

4. **Generate the cheat sheet** by running the bundled script:
   ```
   python scripts/generate_prep_sheet.py --input prep_intake.json --output "Mercury_Discovery_Prep.md"
   ```
   Run `python scripts/generate_prep_sheet.py --write-example prep_intake_example.json` first to see the exact input format.

5. **Hand back the file** and, in your reply, call out the single most useful thing on the sheet (usually the opening hook or the top objection to expect) rather than repeating the whole document in chat.

## Notes

- This is written for the seller, not the prospect -- keep the tone direct and skimmable, not polished sales copy. Bullet points and short lines are fine here in a way they wouldn't be in the exposure report or ROI one-pager.
- If there's no real adoption signal for this company yet (account-finder or exposure-teaser hasn't been run for it), say so and generate a sheet based on generic mid-market patterns rather than inventing a company-specific signal -- an honest gap beats a fabricated hook.
- Keep the objection-handling section grounded in `references/persona-playbook.md`'s language -- don't drift into generic sales-training objection scripts that could apply to any product.
