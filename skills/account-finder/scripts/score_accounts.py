#!/usr/bin/env python3
"""
score_accounts.py

Takes a JSON file of candidate companies (gathered via research) and produces
a ranked, deduplicated CSV of mid-market target accounts for Runlayer.

Input schema (list of objects):
[
  {
    "company": "Acme Corp",
    "headcount_estimate": 450,
    "headcount_confidence": "verified",   # "verified" | "estimated" | "unknown" (default: "estimated")
    "industry": "fintech",
    "signals": [
      "Job posting for Senior Platform Engineer lists Cursor and internal MCP servers as part of the stack",
      "Engineering blog post 'How we ship faster with Claude' (March 2026)"
    ],
    "intent_tier": "high",   # "high" | "medium" | "low" (default: "medium") -- see references/icp-criteria.md for the rubric
    "governance_signals_absent": true,
    "source_urls": [
      "https://example.com/careers/senior-platform-engineer",
      "https://example.com/blog/how-we-ship-faster-with-claude"
    ]
  },
  ...
]

Why intent_tier exists: not all AI-adoption evidence carries the same buying
signal. A company that published its own public MCP server, or left a G2
review of an AI agent platform, has already spent real effort engaging with
this exact problem space -- that's a much hotter lead than a generic "we're
hiring AI engineers" blurb in a listicle. Weighting these differently keeps
the ranked list honest about which accounts are worth calling first.

Usage:
  python score_accounts.py --input candidates.json --output accounts_scored.csv
  python score_accounts.py --write-example candidates_example.json
"""

import argparse
import csv
import json
import sys
from pathlib import Path

# Industries that mirror Runlayer's existing customer base (Gusto, Jane,
# Homebase, PagerDuty, dbt Labs, Decagon, Lemonade, Opendoor, AngelList).
# Full credit if a candidate's industry matches; partial credit otherwise
# since a strong signal match can outweigh an industry mismatch.
TARGET_INDUSTRIES = {
    "fintech", "insurtech", "healthtech", "proptech", "hr tech", "hrtech",
    "developer tools", "infrastructure", "vertical saas", "b2b saas",
    "e-commerce infrastructure", "devtools",
}

# Ideal headcount band. Score peaks between IDEAL_LOW and IDEAL_HIGH and
# tapers to 0 at or beyond FLOOR / CEILING.
FLOOR, IDEAL_LOW, IDEAL_HIGH, CEILING = 50, 300, 800, 2000

# Point budget (sums to 100)
MAX_HEADCOUNT_PTS = 30
MAX_INDUSTRY_PTS = 15
MAX_SIGNAL_PTS = 20
MAX_GOVERNANCE_PTS = 15
MAX_INTENT_PTS = 20

INTENT_WEIGHTS = {"high": 1.0, "medium": 0.5, "low": 0.2}
HEADCOUNT_CONFIDENCE_DISCOUNT = {"verified": 1.0, "estimated": 0.85, "unknown": 0.4}


def score_headcount(headcount, confidence):
    if headcount is None:
        # No number at all: give partial, not zero -- an unverified lead is
        # still worth surfacing, just ranked with appropriate humility.
        return round(MAX_HEADCOUNT_PTS * HEADCOUNT_CONFIDENCE_DISCOUNT.get("unknown", 0.4) * 0.5, 1)
    if headcount <= FLOOR or headcount >= CEILING:
        base = 0.0
    elif IDEAL_LOW <= headcount <= IDEAL_HIGH:
        base = float(MAX_HEADCOUNT_PTS)
    elif headcount < IDEAL_LOW:
        frac = (headcount - FLOOR) / (IDEAL_LOW - FLOOR)
        base = MAX_HEADCOUNT_PTS * max(0.0, min(1.0, frac))
    else:
        frac = (CEILING - headcount) / (CEILING - IDEAL_HIGH)
        base = MAX_HEADCOUNT_PTS * max(0.0, min(1.0, frac))
    discount = HEADCOUNT_CONFIDENCE_DISCOUNT.get((confidence or "estimated").lower(), 0.85)
    return round(base * discount, 1)


def score_industry(industry):
    if not industry:
        return 5.0  # unknown industry, don't penalize heavily
    return float(MAX_INDUSTRY_PTS) if industry.strip().lower() in TARGET_INDUSTRIES else 6.0


def score_signals(signals):
    n = len(signals or [])
    return float(min(n * 7, MAX_SIGNAL_PTS))


def score_governance_gap(governance_signals_absent):
    return float(MAX_GOVERNANCE_PTS) if governance_signals_absent else 0.0


def score_intent(intent_tier):
    weight = INTENT_WEIGHTS.get((intent_tier or "medium").lower(), INTENT_WEIGHTS["medium"])
    return round(MAX_INTENT_PTS * weight, 1)


def build_rationale(headcount, confidence, industry, signals, governance_signals_absent, intent_tier):
    parts = []
    if headcount:
        conf_note = "" if (confidence or "estimated").lower() == "verified" else f", {confidence or 'estimated'}"
        parts.append(
            f"{headcount} employees{conf_note} (fits mid-market band)" if FLOOR < headcount < CEILING
            else f"{headcount} employees{conf_note} (outside ideal band)"
        )
    else:
        parts.append("headcount unverified")
    if industry:
        fit = "core target industry" if industry.strip().lower() in TARGET_INDUSTRIES else "adjacent industry"
        parts.append(f"{industry} ({fit})")
    if signals:
        parts.append(f"{len(signals)} adoption signal(s), top: \"{signals[0]}\"")
    parts.append(f"buying-intent: {(intent_tier or 'medium').lower()}")
    if governance_signals_absent:
        parts.append("no visible AI governance owner (shadow AI gap)")
    else:
        parts.append("some governance function may already exist")
    return "; ".join(parts)


def dedupe(candidates):
    merged = {}
    for c in candidates:
        key = (c.get("company") or "").strip().lower()
        if not key:
            continue
        if key not in merged:
            merged[key] = dict(c)
            merged[key]["signals"] = list(c.get("signals") or [])
            merged[key]["source_urls"] = list(c.get("source_urls") or [])
        else:
            existing = merged[key]
            for sig in c.get("signals") or []:
                if sig not in existing["signals"]:
                    existing["signals"].append(sig)
            for url in c.get("source_urls") or []:
                if url not in existing["source_urls"]:
                    existing["source_urls"].append(url)
            existing["governance_signals_absent"] = existing.get(
                "governance_signals_absent") or c.get("governance_signals_absent")
            if not existing.get("headcount_estimate") and c.get("headcount_estimate"):
                existing["headcount_estimate"] = c.get("headcount_estimate")
                existing["headcount_confidence"] = c.get("headcount_confidence")
            if not existing.get("industry") and c.get("industry"):
                existing["industry"] = c.get("industry")
            # Keep the stronger intent tier when the same company shows up in multiple tracks
            rank = {"high": 3, "medium": 2, "low": 1}
            if rank.get((c.get("intent_tier") or "medium").lower(), 2) > rank.get(
                    (existing.get("intent_tier") or "medium").lower(), 2):
                existing["intent_tier"] = c.get("intent_tier")
    return list(merged.values())


def score_candidates(candidates):
    scored = []
    for c in candidates:
        company = c.get("company", "Unknown")
        headcount = c.get("headcount_estimate")
        confidence = c.get("headcount_confidence", "estimated")
        industry = c.get("industry")
        signals = c.get("signals") or []
        gov_absent = bool(c.get("governance_signals_absent"))
        intent_tier = c.get("intent_tier", "medium")
        source_urls = c.get("source_urls") or []

        h_pts = score_headcount(headcount, confidence)
        i_pts = score_industry(industry)
        s_pts = score_signals(signals)
        g_pts = score_governance_gap(gov_absent)
        n_pts = score_intent(intent_tier)
        total = round(h_pts + i_pts + s_pts + g_pts + n_pts, 1)

        scored.append({
            "company": company,
            "fit_score": total,
            "intent_tier": intent_tier,
            "headcount_estimate": headcount if headcount is not None else "",
            "headcount_confidence": confidence,
            "industry": industry or "",
            "signal_count": len(signals),
            "governance_gap": "yes" if gov_absent else "unknown/no",
            "top_signal": signals[0] if signals else "",
            "source_urls": " | ".join(source_urls),
            "rationale": build_rationale(headcount, confidence, industry, signals, gov_absent, intent_tier),
        })
    scored.sort(key=lambda r: r["fit_score"], reverse=True)
    for i, row in enumerate(scored, start=1):
        row["rank"] = i
    return scored


FIELDNAMES = [
    "rank", "company", "fit_score", "intent_tier", "headcount_estimate", "headcount_confidence",
    "industry", "signal_count", "governance_gap", "top_signal", "source_urls", "rationale",
]


def write_csv(rows, output_path):
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        for row in rows:
            writer.writerow({k: row.get(k, "") for k in FIELDNAMES})


EXAMPLE = [
    {
        "company": "Example Fintech Co",
        "headcount_estimate": 420,
        "headcount_confidence": "verified",
        "industry": "fintech",
        "signals": [
            "Job posting for Staff Backend Engineer lists Cursor and 'building internal AI agents' as part of the role",
            "Engineering blog post describing an internal MCP server for support tooling",
        ],
        "intent_tier": "high",
        "governance_signals_absent": True,
        "source_urls": [
            "https://example.com/careers/staff-backend-engineer",
            "https://example.com/blog/internal-mcp-support-tooling",
        ],
    }
]


def main():
    parser = argparse.ArgumentParser(description="Score and rank mid-market target accounts for Runlayer.")
    parser.add_argument("--input", "-i", type=str, help="Path to input candidates JSON file")
    parser.add_argument("--output", "-o", type=str, default="accounts_scored.csv", help="Path to output CSV file")
    parser.add_argument("--write-example", type=str, help="Write an example input JSON file to this path and exit")
    parser.add_argument("--top", type=int, default=10, help="Number of top rows to print to stdout as a summary")
    args = parser.parse_args()

    if args.write_example:
        Path(args.write_example).write_text(json.dumps(EXAMPLE, indent=2), encoding="utf-8")
        print(f"Wrote example input to {args.write_example}")
        return

    if not args.input:
        parser.error("--input is required (or use --write-example to generate a sample file)")

    candidates = json.loads(Path(args.input).read_text(encoding="utf-8"))
    if not isinstance(candidates, list):
        print("Input JSON must be a list of candidate objects.", file=sys.stderr)
        sys.exit(1)

    deduped = dedupe(candidates)
    scored = score_candidates(deduped)
    write_csv(scored, args.output)

    print(f"Scored {len(scored)} unique accounts (from {len(candidates)} input rows). Wrote {args.output}\n")
    print(f"Top {min(args.top, len(scored))} accounts:")
    for row in scored[: args.top]:
        print(f"  #{row['rank']:>2}  {row['fit_score']:>5}  [{row['intent_tier']:>6}]  {row['company']}")


if __name__ == "__main__":
    main()
