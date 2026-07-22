# Discovery prep — buyer persona and talk track playbook

## Why this skill talks differently than an enterprise pitch

Runlayer's own case studies quote a CISO & CIO (Gusto), a Chief AI Transformation Officer (Jane), and a Senior Manager of AI Acceleration (Homebase) -- all titles that exist because the company is big enough to have appointed someone specifically to own AI risk. Mid-market companies mostly haven't done that yet. Research on mid-market security buying confirms the pattern generally, not just for Runlayer: "plenty of mid-market enterprises do not have a dedicated security leadership role to begin with, instead incorporating the responsibilities... into job descriptions of other technology executives," and their security budgets are much smaller than Fortune 1000 counterparts (source: Foundry/CloudEagle research on CIO vs. CISO buying behavior). That means the person on a mid-market discovery call is very likely a Head of IT, VP/Head of Engineering, or a platform/ops lead wearing the security hat as one of several jobs -- not a CISO with a dedicated budget and a security committee behind them.

That difference changes what to lead with. A CISO wants to talk about audit frameworks and compliance posture. A generalist wearing five hats wants to know: will this slow my team down, is it easy to turn on, and does it actually reduce the number of fires I have to put out personally.

## Borrow Runlayer's own language for this persona

Runlayer's IT & Security solutions page (runlayer.com/solutions/it-security) already frames the pitch exactly the way a generalist buyer wants to hear it -- reuse this framing rather than defaulting to generic security-vendor language:

- **"Golden path"**: the core idea that workarounds spread when the sanctioned way of doing something is slower than the unsanctioned way. The pitch isn't "block AI," it's "make the approved way easier than what people are already doing."
- **"Find unmanaged setups → approve useful patterns → block high-risk cases"** -- this three-step framing (discover, then enable, only then restrict) is the opposite of a lockdown pitch, which is exactly the register a generalist buyer (not a compliance officer) responds to.
- A directly relevant social-proof quote for this persona: Justin Nazari, Senior Manager of AI Acceleration at Homebase -- "Runlayer enabled us to drive AI transformation without every MCP, skill, or agent becoming another lengthy security review." Have this ready if the prospect asks for proof it doesn't just slow things down.

## Likely buyer priorities at this profile

- Not slowing down engineering velocity -- adoption speed is a point of pride at fast-growing mid-market companies, not something they want to trade away for governance.
- Avoiding becoming the bottleneck personally -- a generalist wearing the security hat doesn't want every new AI tool request to become their problem to manually review.
- Budget reality -- smaller security budgets than enterprise, so anything that reads as "enterprise security theater" will stall. Lead with practical risk reduction, not compliance-framework language.
- Low lift to deploy -- they don't have a platform team to run a multi-month rollout.

## Discovery questions (ask these, don't just tell)

- "How many different AI tools or MCP servers would you guess are already in use across your engineering team?"
- "If someone stood up a new AI agent with access to customer data tomorrow, would you find out -- and how?"
- "Who signs off today before a team adopts a new AI coding tool or connects an agent to internal systems?"
- "What would it take for you to feel comfortable saying yes to more AI adoption, rather than slowing it down?"
- "Has anything close to a near-miss happened yet -- an agent doing something unexpected, or a tool touching data it shouldn't have?"

## Likely objections and how to answer them for this persona

- **"We're too small for this."** Shadow AI risk tracks adoption speed, not headcount -- and smaller companies typically have less budget to absorb an incident's cost than a large enterprise would, not more room for one.
- **"This will slow my engineers down."** Lead with "golden path," not "lockdown" -- the pitch is making the sanctioned way easier than the current ad hoc way, not adding a gate in front of it.
- **"We already trust our engineers."** This was never about trust -- even a fully trusted engineer creates shadow AI risk just by adopting a new tool nobody else knows about yet. Visibility, not suspicion.
- **"We don't have budget for an enterprise security platform."** This is exactly why the segment exists -- point to the ROI one-pager's benchmark figures and note this isn't priced or positioned as the CISO-tier compliance platform their enterprise peers buy.

## What not to lead with

- Compliance-framework jargon (SOC 2 audit language, formal risk committees) -- that's CISO language, and using it signals "not built for you" to a generalist buyer.
- Anything implying distrust of engineers -- frame every risk point around visibility and speed, never "your people might do something wrong."
- A long feature tour before establishing the specific pain -- open with the company's own signal (from account-finder/exposure-teaser data), not a generic platform walkthrough.
