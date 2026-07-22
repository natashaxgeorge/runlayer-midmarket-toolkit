# Runlayer Mid-Market ICP Criteria

This is the default targeting profile the account-finder skill uses. Override any part of it if the user gives specific instructions (a different headcount band, industry, or region), but fall back to this when they don't.

## Why this segment

Runlayer's public case studies (Gusto, Jane, Homebase, PagerDuty, dbt Labs, Decagon) are companies large enough to have appointed a dedicated owner for AI risk — titles like "Chief AI Transformation Officer" or "Senior Manager of AI Acceleration." That's an enterprise buying motion: a security or platform committee evaluates the purchase.

Mid-market companies are adopting the same AI tools (Claude, Cursor, Copilot, internal MCP servers) at the same pace, but without anyone in that governance role. That's a sharper pitch, not a weaker one: the shadow AI risk Runlayer sells against is *more* acute here, because nobody is watching for it. The account-finder skill looks for that specific combination — active AI adoption plus absence of a governance owner — rather than just "medium-sized tech company."

## Headcount band

Target roughly 100–1500 employees.

- Below ~100: usually too early to have formalized tool procurement or a real Shadow AI surface worth governing.
- Above ~1500: increasingly likely to already have (or be actively hiring for) a dedicated AI platform/security function, which shifts them into Runlayer's existing enterprise motion.
- Sweet spot is roughly 300–800: big enough to have real engineering/IT organizations and multiple teams independently adopting AI tools, small enough that nobody owns governance yet.

## Industries

Weight these first, since they mirror Runlayer's existing customer base and indicate a culture that already trusts AI tools in production workflows:

fintech, insurtech, healthtech, proptech, HR tech, developer tools / infrastructure, vertical SaaS, e-commerce infrastructure, and general B2B SaaS with an engineering-heavy headcount.

Don't hard-exclude other industries — a strong signal match (see below) can outweigh an industry mismatch.

## Positive signals (AI adoption)

Look for evidence that a company's employees are actively using AI coding/agent tools, ideally in public job postings, engineering blogs, or changelogs:

- Job postings (especially engineering, IT, platform, or ops roles) that mention Cursor, Claude, GitHub Copilot, Windsurf, or "AI-assisted development" as part of the day-to-day toolset or as a stated expectation.
- Mentions of "MCP," "MCP server," "AI agents," or "agentic workflows" in job descriptions, engineering blog posts, or conference talks.
- Careers pages or culture docs that describe the company as "AI-native," "AI-forward," or requiring AI fluency.
- Public G2, Crunchbase, or comparison-site listings that show the company already using AI developer tools or agent platforms.

## Negative / counter signals (absence of governance — this is what makes them a *good* target, not a disqualifier)

These aren't reasons to exclude a company — they're the actual signal that the company needs Runlayer. Look for their absence:

- No job postings for "AI Platform," "AI Governance," "Head of AI," "AI Security," "Chief AI Officer," or similar titles.
- No public mention of an AI usage policy, AI review board, or similar governance function.

A company with strong positive signals and no governance counter-signal is the ideal candidate: real adoption, no one managing the risk.

## Where to look

- General web search for combinations of industry + headcount + tool keywords (e.g., "fintech company engineering jobs Cursor Claude MCP").
- Job boards and company careers pages directly.
- Company engineering blogs and changelogs (search for phrases like "we built our internal tools with Claude" or "our MCP server").
- G2 and Crunchbase public profiles for headcount, industry, and funding stage confirmation (free-tier data only — no paid API access assumed).
- Public comparison/review pages for AI agent platforms, AI governance, or MCP gateways, which often surface companies already shopping in this exact category.

## Buying-intent tiers

Not every AI-adoption signal carries the same weight. Tag every candidate with an `intent_tier` so the strongest leads float to the top instead of getting lost among generic ones:

**High intent** — the company has done something that requires real, deliberate investment in this exact problem space:
- Publishes or maintains a public MCP server (on GitHub, npm, or an MCP registry) under the company's name.
- Left a named review or case study on G2, Capterra, or TrustRadius for an AI coding tool (Cursor, Copilot, Claude), an AI agent platform, or an AI governance/MCP gateway product — including competitors, since evaluating the category at all is the signal.
- Sponsored, spoke at, or is listed as an attendee of an AI-agent or MCP-focused conference or meetup.
- A job posting that explicitly names Cursor, Claude, Copilot, or MCP as a required or expected part of the role (not just "AI" in general).

**Medium intent** — real but generic evidence of AI investment:
- A job posting or company careers page that talks about "hiring AI engineers," "building AI features," or "AI-forward culture" without naming a specific tool.
- Appearing in a curated industry roundup (e.g. a "companies hiring AI engineers" article) with a substantive, specific description of what they're building.

**Low intent** — surface-level mentions:
- A passing "AI" reference in a generic company description with no hiring or adoption evidence behind it.

When in doubt between two tiers, tag the lower one — an overstated intent tier just wastes the seller's time on a cold account.

## Scaling to 50-100 accounts

A 3-5 account pull is a proof of concept; a real target list needs volume. One-off generic web searches don't scale well (see the note below on search reality) — instead, fan out across several source *categories*, each of which can yield many named companies from a single search or fetch, and merge the results:

1. **Hiring roundups, multiple industries and cities.** Sites like Built In publish long list-articles ("Companies Hiring AI Engineers," city-specific and industry-specific variants). A single article can contain 30-100+ named companies with descriptions — mine the whole list, not just the first few hits, and filter to the headcount band afterward.
2. **Public MCP server authors.** Search GitHub, npm, and MCP registries/directories (e.g. "awesome-mcp-servers" style lists) for company-branded MCP servers. A company that built and published one has already invested real engineering time in this exact space — automatic high intent tier.
3. **Review-site adoption evidence.** Search G2, Capterra, and TrustRadius for named companies reviewing or comparing AI coding tools, AI agent platforms, or AI governance/MCP gateway products (including Runlayer's competitors). Reviewers often list their company name and size directly on the review.
4. **Conference sponsor and speaker lists.** AI-engineering and MCP-focused conferences and meetups publish sponsor and speaker rosters — cross-reference the company names against the headcount band.
5. **Industry-specific sweeps.** Repeat the hiring-roundup search once per target industry (fintech, healthtech, insurtech, proptech, HR tech, devtools) rather than one broad search, since broad searches skew toward whichever industry has the most content online.

If subagents are available, run these source categories in parallel — each one is an independent research task, and running them one at a time is the main thing that makes a 50-100 account pull slow. Give each parallel task the same schema and the same instruction to only include companies with a real, citable source URL; never fabricate a company, headcount, or signal to hit a target count. A shorter, fully-verified list beats a padded one.

Merge everything into one candidates JSON and run `score_accounts.py` once at the end — it already deduplicates companies that show up from more than one source category (and treats that overlap as a good sign, keeping the strongest intent tier found).

## A note on search reality (learned from a live test run)

General-purpose web search rarely surfaces individual job postings that name-drop "Cursor," "Claude," or "MCP" directly — job boards like LinkedIn and Wellfound are poorly indexed by search engines, and specific-tool mentions inside job descriptions are even less discoverable. Two things worked better in practice:

- Curated "companies hiring AI engineers" roundups (Built In and similar sites) surface real, named mid-market companies with citable descriptions of their AI hiring intent, even when they don't mention a specific tool by name. This is a weaker signal than a job posting that says "we use Cursor," but it's real and verifiable, which is what matters.
- If browser tooling is available (e.g. Claude in Chrome), navigating directly to a company's careers page or to LinkedIn Jobs will surface far more specific signals than general web search. Prefer that route when it's available and the list of candidates is already narrowed down.

Don't stall waiting for the ideal signal. A verifiable "this company is actively investing in AI engineering and shows no sign of a governance function" is a usable, honest data point even without a literal tool-name match.

## Output expectations

For every candidate company, capture enough to fill the score_accounts.py input schema (see SKILL.md): company name, estimated headcount, industry, the specific signal(s) found with source URLs, and whether a governance counter-signal was found. Don't include a company with no verifiable public signal — a guess without evidence isn't useful to a seller who has to open the conversation with something concrete.
