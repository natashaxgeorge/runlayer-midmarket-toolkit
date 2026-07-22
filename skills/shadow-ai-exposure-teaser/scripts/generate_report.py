#!/usr/bin/env python3
"""
generate_report.py

Takes a JSON intake file describing one prospect company and produces a
polished one-page "Shadow AI Exposure Report" PDF -- a sales teaser artifact,
not the real Runlayer product.

Input schema:
{
  "company": "Acme Corp",
  "headcount_estimate": 450,               # optional
  "industry": "fintech",                   # optional
  "tools_signal": "string describing the specific AI-adoption evidence found",
  "governance_absent": true,               # bool
  "intent_tier": "high",                   # "high" | "medium" | "low"
  "exposure_rating": "High",               # "High" | "Medium" | "Low" -- see references/report-structure.md for the rubric
  "exposure_rationale": "one-line reason for the rating",
  "buyer_persona": "Head of IT",           # optional
  "sender_name": "Natasha Gift",
  "sender_contact": "natashakgiftos@gmail.com"
}

Usage:
  python generate_report.py --input intake.json --output report.pdf
  python generate_report.py --write-example intake_example.json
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
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable,
)

ACRONYM_WORDS = {"hr": "HR", "it": "IT", "ai": "AI", "b2b": "B2B", "saas": "SaaS"}


def format_industry(industry):
    words = industry.strip().split()
    return " ".join(ACRONYM_WORDS.get(w.lower(), w.title()) for w in words)


RATING_COLORS = {
    "high": colors.HexColor("#B3261E"),
    "medium": colors.HexColor("#B7791F"),
    "low": colors.HexColor("#2E7D32"),
}

EXAMPLE = {
    "company": "Acme Corp",
    "headcount_estimate": 450,
    "industry": "fintech",
    "tools_signal": "Job posting for Senior Platform Engineer lists Cursor and internal MCP servers as part of the required stack (posted March 2026)",
    "governance_absent": True,
    "intent_tier": "high",
    "exposure_rating": "High",
    "exposure_rationale": "Strong, specific adoption signal with no visible governance owner",
    "buyer_persona": "Head of IT",
    "sender_name": "Natasha Gift",
    "sender_contact": "natashakgiftos@gmail.com",
}


def build_styles():
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="ReportTitle", fontSize=20, leading=24, fontName="Helvetica-Bold", textColor=colors.HexColor("#1A1A1A")))
    styles.add(ParagraphStyle(name="SubTitle", fontSize=10, leading=13, textColor=colors.HexColor("#666666")))
    styles.add(ParagraphStyle(name="SectionHeader", fontSize=12, leading=15, fontName="Helvetica-Bold", spaceBefore=14, spaceAfter=6, textColor=colors.HexColor("#1A1A1A")))
    styles.add(ParagraphStyle(name="Body", fontSize=10, leading=14, textColor=colors.HexColor("#222222")))
    styles.add(ParagraphStyle(name="BulletBody", fontSize=10, leading=14, leftIndent=12, textColor=colors.HexColor("#222222")))
    styles.add(ParagraphStyle(name="Footer", fontSize=9, leading=12, textColor=colors.HexColor("#666666")))
    styles.add(ParagraphStyle(name="Disclaimer", fontSize=8, leading=11, textColor=colors.HexColor("#888888"), fontName="Helvetica-Oblique"))
    return styles


def risk_bullets(tools_signal, governance_absent):
    bullets = []
    if governance_absent:
        bullets.append("No visible owner for AI governance -- adoption is outpacing oversight.")
    bullets.append("AI agents and coding assistants with access to internal systems, without a consistent audit trail of what they did.")
    bullets.append("No centralized visibility into which tools, MCPs, or agents different teams have adopted independently.")
    if tools_signal:
        bullets.append("Specifically: the tooling noted above is typical of teams moving faster than policy can track.")
    return bullets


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
    rating = (data.get("exposure_rating") or "Medium").strip()
    rationale = data.get("exposure_rationale", "")
    buyer_persona = data.get("buyer_persona")
    sender_name = data.get("sender_name", "")
    sender_contact = data.get("sender_contact", "")

    # Header
    story.append(Paragraph(f"{company}: Shadow AI Exposure Snapshot", styles["ReportTitle"]))
    meta_bits = [date.today().strftime("%B %d, %Y")]
    if industry:
        meta_bits.append(format_industry(industry))
    if headcount:
        meta_bits.append(f"~{headcount} employees")
    story.append(Paragraph(" &nbsp;|&nbsp; ".join(meta_bits), styles["SubTitle"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "Based on publicly available information only -- this is not an audit of your internal systems.",
        styles["Disclaimer"],
    ))
    story.append(Spacer(1, 10))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#DDDDDD")))

    # What we found
    story.append(Paragraph("What we found", styles["SectionHeader"]))
    if tools_signal:
        story.append(Paragraph(f"&bull; {tools_signal}", styles["BulletBody"]))
    else:
        story.append(Paragraph("&bull; No specific public signal was available -- treat this report as directional only.", styles["BulletBody"]))
    if buyer_persona:
        story.append(Paragraph(f"&bull; Likely point of contact for this: {buyer_persona}", styles["BulletBody"]))

    # Exposure rating
    story.append(Paragraph("Exposure rating", styles["SectionHeader"]))
    rating_color = RATING_COLORS.get(rating.lower(), colors.HexColor("#555555"))
    rating_table = Table(
        [[Paragraph(f'<font color="white"><b>{rating.upper()}</b></font>', ParagraphStyle(name="RatingLabel", fontSize=12, alignment=1))]],
        colWidths=[1.4 * inch], rowHeights=[0.32 * inch],
    )
    rating_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), rating_color),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ]))
    story.append(rating_table)
    story.append(Spacer(1, 6))
    if rationale:
        story.append(Paragraph(rationale, styles["Body"]))

    # What's at risk
    story.append(Paragraph("What's typically at risk at this profile", styles["SectionHeader"]))
    for b in risk_bullets(tools_signal, governance_absent):
        story.append(Paragraph(f"&bull; {b}", styles["BulletBody"]))

    # What a governed setup looks like
    story.append(Paragraph("What a governed setup looks like", styles["SectionHeader"]))
    story.append(Paragraph(
        "Full visibility into every agent, MCP, and AI client in use across the company. Clear access controls tied to "
        "identity, not ad hoc permissions. An audit trail for every tool call an agent makes -- so adoption can keep "
        "accelerating without anyone flying blind.",
        styles["Body"],
    ))

    # Footer / CTA
    story.append(Spacer(1, 16))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#DDDDDD")))
    story.append(Spacer(1, 8))
    footer_bits = ["Worth 15 minutes to walk through your specific setup?"]
    contact_line = " / ".join([p for p in [sender_name, sender_contact] if p])
    if contact_line:
        footer_bits.append(contact_line)
    story.append(Paragraph("<br/>".join(footer_bits), styles["Footer"]))

    doc.build(story)


def main():
    parser = argparse.ArgumentParser(description="Generate a one-page Shadow AI Exposure Report PDF.")
    parser.add_argument("--input", "-i", type=str, help="Path to input intake JSON file")
    parser.add_argument("--output", "-o", type=str, default="exposure_report.pdf", help="Path to output PDF file")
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
