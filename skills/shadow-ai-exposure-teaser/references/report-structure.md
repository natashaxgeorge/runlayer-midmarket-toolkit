# Shadow AI Exposure Report — structure and intake

This report is a sales teaser, not the real product. Runlayer Watch does live, continuous discovery across a company's actual environment; this report is a rep-facing artifact built from public research and a short intake, meant to give a mid-market prospect a concrete, specific reason to take a call. It should feel like "here's what we already found out about you" — not a generic pitch deck.

## Where the input comes from

Check `skills/account-finder/sample_run/accounts_scored.csv` (or the most recent account-finder output) first. If the target company is already in there, pull its `industry`, `headcount_estimate`, `top_signal`, `intent_tier`, and `governance_gap` fields directly instead of asking the user to re-type them — account-finder already did that research. Only ask the user for what's missing:

1. **Company name** (required)
2. **Approximate headcount** (skip if already known from account-finder)
3. **Industry** (skip if already known)
4. **AI tools known or suspected to be in use** — Claude, Cursor, Copilot, ChatGPT, internal MCP servers, custom agents. Pull from account-finder's signal text if available; otherwise ask.
5. **The specific evidence/signal** behind that — a quote, a job posting, a published MCP server, a conference appearance. This is the single most important field: a report that says "companies like yours often adopt AI without governance" is generic and forgettable; a report that says "we found your engineering blog post from March describing your internal MCP server" is specific and gets read.
6. **Is there a known AI governance/security function?** (yes / no / unsure) — drives the framing of the risk section.
7. **Primary contact or buyer persona**, if known (e.g. "Head of IT," "VP Engineering") — used to tailor the framing (an IT generalist and a VP Eng care about different specifics), optional.
8. **Sender name and contact info** for the report footer (defaults to the user running the skill).

If a field truly can't be found or filled, leave it out rather than inventing a placeholder number or quote — an honest gap is fine; a fabricated one undermines the whole pitch the first time the prospect checks it.

## Report sections (one page, in this order)

1. **Header** — company name, "Shadow AI Exposure Snapshot," date, and a one-line disclaimer that this is based on public information, not an audit of their systems (sets honest expectations and avoids implying Runlayer accessed anything private).
2. **What we found** — 2-4 bullet-equivalent lines stating the specific adoption signal(s) found, each with enough detail that the reader recognizes it as true and specific to them, not boilerplate.
3. **Exposure rating** — Low / Medium / High, computed from: signal strength (intent tier), whether a governance function is confirmed absent, and headcount (bigger orgs with the same gap = larger blast radius). Show the rating with a one-line explanation of what drove it, not just the label.
4. **What's typically at risk** at this profile — 3-4 short, concrete risk statements (e.g. "AI agents with unaudited access to customer data," "no visibility into which employees are using which tools," "no audit trail if an agent takes a bad action"). Keep these grounded in the specific tools/signals found, not a generic listicle.
5. **What a governed setup looks like** — 2-3 lines on the alternative (visibility, access controls, audit trail), framed as the natural next step rather than a hard sell. This is a teaser, not a proposal — it should create a reason to talk, not attempt to close.
6. **Call to action + footer** — sender name, contact info, and a low-friction next step ("15-minute call to walk through your specific setup").

## Exposure rating logic

Use this simple rubric (mirrors account-finder's scoring philosophy: consistent and explainable, not vibes):

- **High**: intent_tier is "high" AND governance function is absent/unconfirmed
- **Medium**: intent_tier is "medium" AND governance function is absent/unconfirmed, OR intent_tier is "high" but a governance function exists (still worth a call, different angle: displacement, not greenfield)
- **Low**: signal is weak/generic, or a governance function is confirmed and well-established

State the rating's driver in one line so it's never a black box (e.g. "High — strong, specific adoption signal with no visible governance owner").
