#!/usr/bin/env python3
"""
generate_prep_sheet.py

Takes a JSON intake file describing one prospect company and produces a
markdown discovery-call cheat sheet -- for the seller to read before a call,
not something handed to the prospect. Talk track is built for an IT/Ops
generalist buyer, not a CISO -- see references/persona-playbook.md.

Input schema:
{
  "company": "Mercury",
  "headcount_estimate": 790,                 # optional
  "industry": "fintech",                     # optional
  "tools_signal": "string describing the specific AI-adoption evidence found",
  "governance_absent": true,                 # bool
  "is_displacement": false,                  # bool -- true if already using a competing gateway/governance tool
  "buyer_persona": "Head of IT / VP Engineering",  # optional
  "call_context": "First discovery call, inbound from a LinkedIn message"  # optional free text
}

Usage:
  python generate_prep_sheet.py --input prep_intake.json --output prep.md
  python generate_prep_sheet.py --write-example prep_intake_example.json
"""

import argparse
import json
from datetime import date
from pathlib import Path

EXAMPLE = {
    "company": "Mercury",
    "headcount_estimate": 790,
    "industry": "fintech",
    "tools_signal": "Advertises and documents a native AI-ready MCP server for agentic finance workflows (balances, transactions, 'agentic CFO' use cases)",
    "governance_absent": True,
    "is_displacement": False,
    "buyer_persona": "Head of IT / VP Engineering",
    "call_context": "First discovery call, inbound from a LinkedIn message referencing their MCP server",
}

DISCOVERY_QUESTIONS = [
    "How many different AI tools or MCP servers would you guess are already in use across your engineering team?",
    "If someone stood up a new AI agent with access to customer data tomorrow, would you find out -- and how?",
    "Who signs off today before a team adopts a new AI coding tool or connects an agent to internal systems?",
    "What would it take for you to feel comfortable saying yes to more AI adoption, rather than slowing it down?",
    "Has anything close to a near-miss happened yet -- an agent doing something unexpected, or a tool touching data it shouldn't have?",
]

OBJECTIONS_GREENFIELD = [
    ("\"We're too small for this.\"",
     "Shadow AI risk tracks adoption speed, not headcount -- and smaller companies typically have less budget "
     "to absorb an incident's cost than a large enterprise would, not more room for one."),
    ("\"This will slow my engineers down.\"",
     "Lead with 'golden path,' not 'lockdown' -- the pitch is making the sanctioned way easier than the current "
     "ad hoc way, not adding a gate in front of it."),
    ("\"We already trust our engineers.\"",
     "This was never about trust -- even a fully trusted engineer creates shadow AI risk just by adopting a new "
     "tool nobody else knows about yet. Visibility, not suspicion."),
    ("\"We don't have budget for an enterprise security platform.\"",
     "This is exactly why this segment exists -- point to the ROI one-pager's benchmark figures and note this "
     "isn't priced or positioned as the CISO-tier compliance platform their enterprise peers buy."),
]

OBJECTIONS_DISPLACEMENT = [
    ("\"We already have something for this.\"",
     "Ask what's NOT working about it rather than pitching against it directly -- coverage gaps, setup friction, "
     "or lack of adoption are usually the real opening, not a feature comparison."),
    ("\"Switching costs / migration effort.\"",
     "Find out how deeply the current tool is embedded before pitching a rip-and-replace -- sometimes the real "
     "opportunity is filling a gap the current tool doesn't cover, not a full swap."),
]


def format_industry(industry):
    acronyms = {"hr": "HR", "it": "IT", "ai": "AI", "b2b": "B2B", "saas": "SaaS"}
    if not industry:
        return ""
    return " ".join(acronyms.get(w.lower(), w.title()) for w in industry.strip().split())


def build_markdown(data):
    company = data.get("company", "Unknown Company")
    headcount = data.get("headcount_estimate")
    industry = data.get("industry")
    tools_signal = data.get("tools_signal", "")
    governance_absent = bool(data.get("governance_absent"))
    is_displacement = bool(data.get("is_displacement"))
    buyer_persona = data.get("buyer_persona") or "Head of IT / VP Engineering / Ops lead wearing the security hat"
    call_context = data.get("call_context", "")

    lines = []
    lines.append(f"# Discovery Prep: {company}")
    meta = [date.today().strftime("%B %d, %Y")]
    if industry:
        meta.append(format_industry(industry))
    if headcount:
        meta.append(f"~{headcount} employees")
    lines.append(" | ".join(meta))
    lines.append("")
    lines.append(f"**Account type:** {'Displacement (already using a competing tool)' if is_displacement else 'Greenfield (no governance tool in place yet)'}")
    lines.append(f"**Likely buyer:** {buyer_persona} -- treat as a generalist wearing the security hat, not a CISO with a dedicated security budget.")
    if call_context:
        lines.append(f"**Call context:** {call_context}")
    lines.append("")

    lines.append("## Opening hook")
    if tools_signal:
        lines.append(f"Lead with what you actually found, don't open generic: \"{tools_signal}\"")
        lines.append("Reference the source directly if asked -- it's public and citable, which builds trust fast.")
    else:
        lines.append("No specific public signal on file for this company yet -- open with a general mid-market "
                      "shadow-AI framing instead of inventing a hook. Consider running account-finder or "
                      "shadow-ai-exposure-teaser for this company first if there's time before the call.")
    lines.append("")

    lines.append("## What this buyer actually cares about")
    lines.append("- Not slowing down engineering velocity -- speed is a point of pride here, not something to trade away.")
    lines.append("- Not becoming the personal bottleneck for every new AI tool request.")
    lines.append("- Budget reality: smaller security budget than an enterprise peer -- avoid anything that reads as enterprise security theater.")
    lines.append("- Low lift to deploy -- there's likely no dedicated platform team to run a long rollout.")
    lines.append("")

    lines.append("## Discovery questions to ask")
    for q in DISCOVERY_QUESTIONS:
        lines.append(f"- {q}")
    lines.append("")

    lines.append("## Likely objections and how to answer them")
    objections = OBJECTIONS_DISPLACEMENT if is_displacement else OBJECTIONS_GREENFIELD
    if is_displacement:
        lines.append("_This looks like a displacement account -- expect \"we already have something\" framing._")
        lines.append("")
    for objection, response in objections:
        lines.append(f"- **{objection}** {response}")
    lines.append("")

    lines.append("## What NOT to lead with")
    lines.append("- Compliance-framework jargon (SOC 2 audit language, formal risk committees) -- that's CISO language.")
    lines.append("- Anything implying distrust of engineers -- frame every risk point around visibility and speed, never \"your people might do something wrong.\"")
    lines.append("- A long feature tour before establishing the specific pain -- open with the signal above, not a platform walkthrough.")
    lines.append("")

    lines.append("## If they ask for proof")
    lines.append("> \"Runlayer enabled us to drive AI transformation without every MCP, skill, or agent becoming another lengthy security review.\"")
    lines.append("> — Justin Nazari, Senior Manager of AI Acceleration, Homebase")
    lines.append("")

    lines.append("## Next step")
    lines.append("Low-friction ask only -- a short follow-up call or a walkthrough of their specific setup, not a full proposal on this first call.")

    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description="Generate a markdown discovery-call cheat sheet.")
    parser.add_argument("--input", "-i", type=str, help="Path to input intake JSON file")
    parser.add_argument("--output", "-o", type=str, default="discovery_prep.md", help="Path to output markdown file")
    parser.add_argument("--write-example", type=str, help="Write an example input JSON file to this path and exit")
    args = parser.parse_args()

    if args.write_example:
        Path(args.write_example).write_text(json.dumps(EXAMPLE, indent=2), encoding="utf-8")
        print(f"Wrote example input to {args.write_example}")
        return

    if not args.input:
        parser.error("--input is required (or use --write-example to generate a sample file)")

    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    md = build_markdown(data)
    Path(args.output).write_text(md, encoding="utf-8")
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
