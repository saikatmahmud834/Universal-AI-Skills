---
name: research-template
description: "Structured research and fact-checking template covering research questions, methodology, source evaluation, evidence logs, findings, limitations, and citations. Use when conducting technical, market, academic, or general research."
---

# Research Template

## When to Use
- Investigating a topic, tool, market, vulnerability, or technical decision.
- Compiling source-backed answers with transparent confidence levels.
- Fact-checking claims before publishing documentation or making recommendations.

## Instructions for AI Assistants
- Never invent citations, URLs, statistics, or publication dates.
- Separate **verified facts**, **reasonable inferences**, and **open uncertainties**.
- Record source quality (primary vs secondary) and recency.
- Explicitly note conflicting evidence instead of hiding it.

## Template

```markdown
# Research Brief: [Topic]

**Date:** [YYYY-MM-DD]
**Researcher:** [Name / AI Assistant]
**Primary Question:** [Exact question to answer]
**Status:** [In Progress / Draft / Verified]

## 1. Executive Summary
- **Short Answer:** [2–4 sentences]
- **Confidence Level:** [High / Medium / Low — brief reason]
- **Key Caveats:** [Important limits or missing evidence]

## 2. Sub-Questions & Scope
- Q1: [Sub-question]
- Q2: [Sub-question]
- **Out of Scope:** [What was not investigated]

## 3. Methodology & Search Strategy
- **Sources Consulted:** [Official docs, papers, repos, interviews, datasets]
- **Date Range / Version:** [e.g., 2024–2026, v2.x]
- **Selection Criteria:** [Why sources were included or excluded]

## 4. Evidence Log
| Claim / Finding | Source (Title / URL) | Source Type | Date | Status |
|---|---|---|---|---|
| [Claim] | [Citation] | [Primary / Secondary] | [YYYY-MM-DD] | [Verified / Unverified / Disputed] |

## 5. Detailed Findings
### [Theme / Sub-Question 1]
- **Evidence:** [Summary with source tags]
- **Analysis:** [Interpretation clearly labeled as analysis]

## 6. Contradictions & Gaps
- **Conflicting Views:** [Source A vs Source B]
- **Information Gaps:** [What could not be confirmed]

## 7. Conclusions & Recommendations
1. [Actionable conclusion grounded in evidence]
2. [Next research step if gaps remain]
```

## Anti-Patterns & Common Mistakes
- **Fabricated sources:** Inventing URLs, DOIs, stats, or dates instead of tagging `Unverified`.
- **Fact/opinion blending:** Mixing interpretation inside the Evidence Log without labeling analysis.
- **Cherry-picking:** Dropping contradictory studies instead of documenting the conflict.

## Quality Checklist
- [ ] Every factual claim maps to a real, inspected source or is marked `Unverified`.
- [ ] Facts and interpretations are clearly separated.
- [ ] Contradictions and research limits are documented.
- [ ] Citations include dates/versions where freshness matters.
