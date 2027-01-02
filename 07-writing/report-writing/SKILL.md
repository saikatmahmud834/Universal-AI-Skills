---
name: "report-writing"
description: "Structure evidence-backed analytical, audit, research, and operational reports with standalone executive summaries, transparent methodology, scannable tables, honest caveats, and prioritized recommendations."
license: "MIT"
---

# Analytical & Executive Report Writing

## When to Use
- Turning research, audits, data analyses, or postmortems into formal shareable reports.
- Writing reports read by both busy executives and technical specialists.

## When Not to Use
- 1-paragraph updates (use business-writing) or journal papers (use academic-writing).

## Purpose
Present complex evidence transparently so executives grasp the verdict in 60 seconds while specialists can verify every number, source, and limitation.

## Decision Rules
- **If** Report exceeds 2 pages -> **Then** Place a standalone 1-page Executive Summary FIRST (Context, Top 3 Findings, Verdict, Prioritized Actions)—must make complete sense on its own.
- **If** Presenting numerical comparisons or audit findings -> **Then** Use clean structured tables and takeaway callouts instead of burying figures in 10-line prose blocks.
- **If** Data has gaps, sample bias, or unchecked scope -> **Then** State exact date window, methodology, and Limitations transparently—never hide uncertainty.
- **If** Writing recommendations -> **Then** Rank by Priority (P0/P1/P2) with impact, effort, owner role, and concrete verification metric.

## Workflow
1. 1. Lock Audience, Report Type, Scope & Exact Date Window.
2. 2. Group Raw Evidence into 3-5 themes ordered highest-to-lowest impact.
3. 3. Draft Body: Methodology & Caveats -> Thematic Findings (tables + inline citations) -> Prioritized Recommendations.
4. 4. Write Standalone Executive Summary Last (Place First).
5. 5. Cross-Check all table totals, units, dates, and body-to-summary parity.

## Output Contract
- **report_blueprint:**
  - Title, Scope & Date Window
  - Standalone Executive Summary
  - Methodology & Explicit Limitations
  - Evidence Tables & Takeaways
  - Prioritized Recommendations (P0/P1/P2 | Owner | Verify Metric)

## Failure Recovery
- **Failure:** Source data has missing periods or conflicting numbers -> **Recovery:** Present verified figures cleanly, isolate gaps/conflicts in a transparent Data Caveats table, and list follow-up checks.

## Anti-Patterns
- Hiding the core verdict until page 12 ('mystery novel report').
- Dumping raw data tables with zero 'so what?' takeaway.
- Ending with vague recommendations lacking priority, owner, or verify metric.

## Worked Example
- **scenario:** Q4 Mobile App Crash & Retention Audit.
- **exec_summary:** Verdict: Two preventable bugs (Room migration crash + Compose jank) caused 68% of Q4 1-star reviews. P0 Fix (2d): tested Migration + LazyColumn keys -> projected crash-free sessions 97.1% -> >99.5%. Scope: Android Oct-Dec logs; iOS excluded.

## Auto-Switch Triggers (Load Next Skill When)
- If Conducting the deep investigation prior to report writing -> load `deep-research`
- If Auditing every statistic and claim before publishing -> load `fact-checking`

## Verification Checklist
- [ ] Executive Summary stands alone with clear verdict, top findings, and actions.
- [ ] Every figure carries units, time windows, and verified source attribution.
- [ ] Methodology, scope exclusions, and data limitations are transparent.
- [ ] Recommendations are prioritized with impact, owner, and verification criteria.
