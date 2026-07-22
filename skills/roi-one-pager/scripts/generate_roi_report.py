#!/usr/bin/env python3
"""
generate_roi_report.py

Takes a JSON intake file describing one prospect company and produces a
polished one-page "Mid-Market AI Governance Business Case" PDF. Grounded in
cited, third-party benchmark research (see references/roi-benchmarks.md) --
this script never invents an ROI multiple or a Runlayer price. The payback
figure is only computed when a real estimated_annual_cost is supplied;
otherwise that section is left as a clearly labeled template.

Input schema:
{
  "company": "Openly",
  "headcount_estimate": 361,                # optional
  "industry": "insurtech",                  # optional
  "tools_signal": "string describing the specific AI-adoption evidence found",
  "governance_absent": true,                # bool
  "estimated_annual_cost": null,             # number or null -- a REAL quote/estimate, never fabricated
  "sender_name": "Natasha Gift",
  "sender_contact": "natashakgiftos@gmail.com"
}

Usage:
  python generate_roi_report.py --input roi_intake.json --output report.pdf
  python generate_roi_report.py --write-example roi_intake_example.json
"""

import argparse
import json
import sys
from datetime import date
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, HRFlowable,
)

# Cited benchmark figures -- see references/roi-benchmarks.md for sources.
# Do not change these without updating the citation in lockstep.
SHADOW_AI_BREACH_INCREMENT = 670_000  # USD added to average breach cost when shadow AI is involved (IBM CODB 2025)

BENCHMARK_BULLETS = [
    ("20% of breached organizations studied experienced a breach linked to shadow AI -- "
     "unsanctioned AI tools adopted without IT or security oversight -- adding up to $670,000 "
     "to the average breach cost.", "IBM Cost of a Data Breach Report 2025"),
    ("63% of breached organizations lacked AI governance policies; only 37% had approval or "
     "oversight processes in place.", "IBM Cost of a Data Breach Report 2025"),
    ("97% of organizations that reported an AI-related breach lacked proper access controls.",
     "IBM Cost of a Data Breach Report 2025"),
    ("An estimated 60% of organizations have already experienced a data exposure event linked "
     "to an employee's use of a public generative AI tool.", "Cisco, 2024"),
    ("Only 15% of organizations have updated their Acceptable Use Policies with AI-specific "
     "guidance.", "ISACA"),
]

ACRONYM_WORDS = {"hr": "HR", "it": "IT", "ai": "AI", "b2b": "B2B", "saas": "SaaS"}


def format_industry(industry):
    words = industry.strip().split()
    return " ".join(ACRONYM_WORDS.get(w.lower(), w.title()) for w in words)


EXAMPLE = {
    "company": "Openly",
    "headcount_estimate": 361,
    "industry": "insurtech",
    "tools_signal": "Live job posting for 'IT Staff Engineer (AI Enablement & Automation)' explicitly naming MCP connectivity and scaling AI adoption 'safely' -- one IT role, not a dedicated governance function",
    "governance_absent": True,
    "estimated_annual_cost": None,
    "sender_name": "Natasha Gift",
    "sender_contact": "natashakgiftos@gmail.com",
}


def build_styles():
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="ReportTitle", fontSize=18, leading=22, fontName="Helvetica-Bold", textColor=colors.HexColor("#1A1A1A")))
    styles.add(ParagraphStyle(name="SubTitle", fontSize=10, leading=13, textColor=colors.HexColor("#666666")))
    styles.add(ParagraphStyle(name="SectionHeader", fontSize=12, leading=15, fontName="Helvetica-Bold", spaceBefore=12, spaceAfter=6, textColor=colors.HexColor("#1A1A1A")))
    styles.add(ParagraphStyle(name="Body", fontSize=10, leading=14, textColor=colors.HexColor("#222222")))
    styles.add(ParagraphStyle(name="BulletBody", fontSize=9.5, leading=13.5, leftIndent=12, textColor=colors.HexColor("#222222")))
    styles.add(ParagraphStyle(name="Citation", fontSize=8, leading=11, leftIndent=12, textColor=colors.HexColor("#888888"), fontName="Helvetica-Oblique"))
    styles.add(ParagraphStyle(name="Footer", fontSize=9, leading=12, textColor=colors.HexColor("#666666")))
    styles.add(ParagraphStyle(name="Disclaimer", fontSize=8, leading=11, textColor=colors.HexColor("#888888"), fontName="Helvetica-Oblique"))
    styles.add(ParagraphStyle(name="CalloutNumber", fontSize=20, leading=24, fontName="Helvetica-Bold", textColor=colors.HexColor("#1E5A8A")))
    return styles


def build_pdf(data, output_path):
    styles = build_styles()
    doc = SimpleDocTemplate(
        str(output_path), pagesize=LETTER,
        topMargin=0.6 * inch, bottomMargin=0.6 * inch,
        leftMargin=0.7 * inch, rightMargin=0.7 * inch,
    )
    story = []

    company = data.get("company", "Unknown Company")
    headcount = data.get("headcount_estimate")
    industry = data.get("industry")
    tools_signal = data.get("tools_signal", "")
    governance_absent = bool(data.get("governance_absent"))
    estimated_annual_cost = data.get("estimated_annual_cost")
    sender_name = data.get("sender_name", "")
    sender_contact = data.get("sender_contact", "")

    # Header
    story.append(Paragraph(f"{company}: Mid-Market AI Governance Business Case", styles["ReportTitle"]))
    meta_bits = [date.today().strftime("%B %d, %Y")]
    if industry:
        meta_bits.append(format_industry(industry))
    if headcount:
        meta_bits.append(f"~{headcount} employees")
    story.append(Paragraph(" &nbsp;|&nbsp; ".join(meta_bits), styles["SubTitle"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "The figures below are industry-wide benchmarks from third-party research, not a specific "
        "prediction of this company's breach risk -- actual exposure depends on data volume, customer "
        "count, and regulatory environment.",
        styles["Disclaimer"],
    ))
    story.append(Spacer(1, 8))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#DDDDDD")))

    # What we know
    story.append(Paragraph(f"What we know about {company}'s AI adoption", styles["SectionHeader"]))
    if tools_signal:
        story.append(Paragraph(f"&bull; {tools_signal}", styles["BulletBody"]))
    if governance_absent:
        story.append(Paragraph("&bull; No dedicated AI governance function found in public sources.", styles["BulletBody"]))

    # Cost of inaction
    story.append(Paragraph("The cost of inaction (industry benchmarks)", styles["SectionHeader"]))
    for text, source in BENCHMARK_BULLETS:
        story.append(Paragraph(f"&bull; {text}", styles["BulletBody"]))
        story.append(Paragraph(f"Source: {source}", styles["Citation"]))

    # Payback calculator
    story.append(Paragraph("Quick payback calculator", styles["SectionHeader"]))
    if estimated_annual_cost:
        years = SHADOW_AI_BREACH_INCREMENT / float(estimated_annual_cost)
        story.append(Paragraph(
            f"At an estimated <b>${estimated_annual_cost:,.0f}/year</b>, avoiding just <b>one</b> shadow-AI-linked "
            f"incident (using the ${SHADOW_AI_BREACH_INCREMENT:,.0f} industry benchmark increment) would cover "
            f"<font color='#1E5A8A'><b>{years:.1f} years</b></font> of this investment.",
            styles["Body"],
        ))
        story.append(Paragraph(
            "This is conditional on preventing at least one such incident -- treat it as a framing tool, not a guarantee.",
            styles["Disclaimer"],
        ))
    else:
        story.append(Paragraph(
            "Your Runlayer investment: ______________ /year &mdash; ask your account executive for an exact quote "
            "to complete this calculation live.",
            styles["Body"],
        ))

    # What changes
    story.append(Paragraph("What a governed setup changes", styles["SectionHeader"]))
    story.append(Paragraph(
        "Centralized visibility into every agent, MCP, and AI client in use. Access controls tied to identity "
        "instead of ad hoc permissions. An audit trail for every tool call an agent makes -- so the adoption "
        "already happening can keep accelerating without anyone flying blind.",
        styles["Body"],
    ))

    # Footer
    story.append(Spacer(1, 14))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#DDDDDD")))
    story.append(Spacer(1, 6))
    footer_bits = ["Want to build out the exact numbers together?"]
    contact_line = " / ".join([p for p in [sender_name, sender_contact] if p])
    if contact_line:
        footer_bits.append(contact_line)
    story.append(Paragraph("<br/>".join(footer_bits), styles["Footer"]))

    doc.build(story)


def main():
    parser = argparse.ArgumentParser(description="Generate a one-page Mid-Market AI Governance Business Case PDF.")
    parser.add_argument("--input", "-i", type=str, help="Path to input intake JSON file")
    parser.add_argument("--output", "-o", type=str, default="roi_report.pdf", help="Path to output PDF file")
    parser.add_argument("--write-example", type=str, help="Write an example input JSON file to this path and exit")
    args = parser.parse_args()

    if args.write_example:
        Path(args.write_example).write_text(json.dumps(EXAMPLE, indent=2), encoding="utf-8")
        print(f"Wrote example input to {args.write_example}")
        return

    if not args.input:
        parser.error("--input is required (or use --write-example to generate a sample file)")

    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    build_pdf(data, args.output)
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
