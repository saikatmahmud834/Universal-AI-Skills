---
name: "report-template"
description: "Ready-to-fill structured report skeleton featuring a standalone 1-page Executive Summary, scope/methodology/limitations, scannable evidence tables, prioritized recommendations, and dated citations."
license: "MIT"
---

# Reusable Executive & Analytical Report Template

## When to Use
- Formatting audit reports, quarterly analyses, research briefs, or technical assessments into a clean, executive-ready publication layout.

## When Not to Use
- Learning analytical report writing craft deeply (pair with 07-writing/report-writing) or 1-paragraph memos (use business-writing).

## Purpose
Make complex reports instantly scannable for decision-makers while keeping full methodology, caveats, numbers, and verifiable citations transparent.

## Decision Rules
- **If** Populating Executive Summary -> **Then** Draft it LAST and place it FIRST—must stand alone with Headline Verdict, Top 3 Findings, and P0/P1 Actions.
- **If** Populating Data Tables or Findings -> **Then** Require explicit Units, Time Windows, Sample Sizes (`n`), and Primary Source tags—NEVER leave unattributed or invented figures.

## Workflow
1. 1. Fill Title, Audience, Scope & Exact Date Window.
2. 2. Populate Methodology, Data Sources & Explicit Limitations.
3. 3. Enter Thematic Findings Tables with 1-Line Takeaways.
4. 4. Fill Prioritized Recommendations Table (Priority | Action | Impact | Owner | Verify Metric).
5. 5. Write Standalone Executive Summary at Top & Cross-Check All Totals.

## Output Contract
- **template_markdown:**
  - # <Report Title>
  - - **Author:** <name> | **Date:** YYYY-MM-DD | **Scope & Time Window:** <exact bounds>
  - ## 1. Executive Summary: Verdict | Top 3 Findings | Immediate Actions
  - ## 2. Methodology & Explicit Limitations: <sources, sample, unchecked scope>
  - ## 3. Key Findings: <tables with units/dates + crisp 'So What?' takeaways>
  - ## 4. Prioritized Recommendations: | Priority (P0/P1/P2) | Action | Expected Impact | Owner | Verify Metric |
  - ## 5. References & Appendix: <dated primary sources>

## Failure Recovery
- **Failure:** Key metrics or citations are not yet finalized -> **Recovery:** Mark `[PENDING VERIFICATION — OWNER]` visibly and flag report status as `DRAFT` rather than shipping guessed numbers.

## Anti-Patterns
- Hiding verdict in Section 5 while opening with 2 pages of generic background.
- Dropping raw unlabelled tables with missing units/dates or zero takeaway.
- Recommendations lacking priority, owner, or measurable check.

## Worked Example
- **scenario:** Filled Mini-Header for Skill Library Audit Report.
- **filled:** Title: Universal-AI-Skills V2 Quality Audit | Scope: 195 skills across 15 domains (Jan 2027) | Verdict: 100% synced to <=23KB JSON v2 + valid SKILL.md | Limitations: Local Termux check PASS; GitHub gitleaks runs on push.

## Auto-Switch Triggers (Load Next Skill When)
- If Applying full executive report writing craft -> load `report-writing`
- If Auditing every statistic and claim before publication -> load `fact-checking`

## Verification Checklist
- [ ] Executive Summary stands alone with clear verdict and actions.
- [ ] Methodology, scope, time windows, and limitations are transparent.
- [ ] All tables carry units, dates, and verified sources (zero invented numbers).
- [ ] Recommendations include priority, owner, and verification metric.
