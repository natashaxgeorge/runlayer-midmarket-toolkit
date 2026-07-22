# ROI one-pager — benchmark figures and model

## Why benchmarks instead of a fake ROI multiple

Nobody building this outside of Runlayer has access to Runlayer's actual pricing. A report that invents a number like "10x ROI" and attributes it to a real prospect is the fastest way to lose credibility the moment someone asks where it came from -- and it would misrepresent a real company if this were ever actually sent. Instead, this report does two honest things: it grounds the "cost of inaction" side in real, cited, third-party research, and it leaves the "cost of the platform" side as something the rep fills in with an actual quote, so the payback math is only ever computed from real numbers.

Treat every figure below as an industry-wide benchmark, not a specific prediction for any one company's breach risk -- actual exposure depends on data volume, customer count, and regulatory environment. Say this explicitly in the report itself; don't let the reader assume more precision than the data supports.

## Cited figures (use these verbatim, don't round differently than the source)

1. **Shadow AI breach prevalence and cost**: 20% of breached organizations studied experienced a breach linked to shadow AI (unsanctioned AI tools adopted without IT or security oversight); these incidents added up to $670,000 to the average breach cost.
   Source: IBM Cost of a Data Breach Report 2025, via https://www.ibm.com/think/insights/data-matters/cost-of-a-data-breach

2. **Governance gap**: 63% of breached organizations lacked AI governance policies; only 37% had approval or oversight processes in place.
   Source: IBM Cost of a Data Breach Report 2025, via https://www.ibm.com/think/insights/data-matters/cost-of-a-data-breach

3. **Access control gap**: 97% of organizations that reported an AI-related breach lacked proper access controls.
   Source: IBM Cost of a Data Breach Report 2025, via https://www.ibm.com/think/insights/data-matters/cost-of-a-data-breach

4. **Data exposure prevalence**: an estimated 60% of organizations have already experienced at least one data exposure event linked to an employee's use of a public generative AI tool.
   Source: Cisco 2024 study, via https://investor.cisco.com/news/news-details/2024/More-than-1-in-4-Organizations-Banned-Use-of-GenAI-Over-Privacy-and-Data-Security-Risks---New-Cisco-Study/default.aspx (as cited in JumpCloud's "11 Stats About Shadow AI in 2026")

5. **Policy gap**: only 15% of organizations have updated their Acceptable Use Policies to include AI-specific guidance.
   Source: ISACA, via JumpCloud's "11 Stats About Shadow AI in 2026" (https://jumpcloud.com/blog/11-stats-about-shadow-ai-in-2026)

If you gather a fresher or more specific figure during a real run (industry reports get updated annually), prefer it over these -- just keep the same standard of a real, checkable source over a rounder or more dramatic-sounding invented one.

## The payback calculator

The report has one real, computed number: if (and only if) the user provides an actual estimated annual cost for a governed setup (a real Runlayer quote, or a rough placeholder they explicitly acknowledge is a placeholder), compute:

```
years_covered_by_one_avoided_incident = 670000 / estimated_annual_cost
```

This states: a single avoided shadow-AI-linked incident (using the $670K industry benchmark increment) would cover this many years of the stated investment. Frame it exactly that way -- conditional on "if this prevents even one such incident" -- rather than as a guaranteed return.

If no cost figure is provided, don't fabricate one. Leave that section as a clearly labeled blank ("Your Runlayer investment: ______ /year -- ask your AE for an exact quote to complete this calculation") rather than guessing at Runlayer's pricing.

## Report sections (one page, in this order)

1. **Header** -- company name, "Mid-Market AI Governance: Business Case Snapshot," date, and the precision disclaimer (benchmarks, not a specific prediction for this company).
2. **What we know about [Company]'s AI adoption** -- reuse the signal and governance-gap fields from account-finder / the exposure teaser if they already exist for this company, so the report opens with something specific rather than generic.
3. **The cost of inaction** -- the cited benchmark figures above, each attributed to its source.
4. **Quick payback calculator** -- the computed (or blank, templated) figure described above.
5. **What a governed setup changes** -- 2-3 lines on visibility, access control, and audit trail, framed as the natural fix for the gap just described. Keep this short; the point of the benchmarks is to make the case, not to re-pitch the whole product here.
6. **Footer / CTA** -- sender name, contact info, and a low-friction next step.
