---
name: report-template
description: "Universal report template for executive summaries, technical analyses, audits, progress updates, and incident postmortems. Use when presenting findings, evidence, metrics, risks, and prioritized recommendations to stakeholders."
---

# Report Template

## When to Use
- Writing progress, audit, technical, analytical, or business reports.
- Summarizing completed work with exact verification status.
- Communicating findings, trade-offs, and next steps to decision-makers.

## Instructions for AI Assistants
- Lead with the bottom line (summary + status) before supporting detail.
- Report exact results only (Passed / Failed / Skipped / Blocked / Unverified).
- Quantify impact when verified data exists; never fabricate numbers.
- Tailor technical depth to the target reader.

## Template

```markdown
# Report: [Title]

**Date:** [YYYY-MM-DD]
**Author:** [Name / Team]
**Audience:** [Executive / Engineering / Public / Client]
**Period / Scope:** [Dates, version, commit, or component]
**Overall Status:** [On Track / Attention Needed / Blocked / Complete]

## 1. Executive Summary
[3–5 concise sentences covering purpose, key results, main risk, and requested decision.]

## 2. Highlights & Key Metrics
| Metric / Check | Result | Target / Baseline | Status | Notes |
|---|---|---|---|---|
| [Item] | [Exact value] | [Target] | [Pass/Fail/Skipped/Blocked/Unverified] | [Context] |

## 3. Detailed Findings
### Finding 1: [Short Title]
- **Observation:** [What was observed]
- **Evidence:** [Log, output, metric, or reference]
- **Impact:** [Low / Medium / High — why it matters]

## 4. Risks, Issues & Limitations
- **Active Risks:** [Risk + mitigation]
- **Known Limitations:** [What was not tested or remains incomplete]

## 5. Recommendations & Action Plan
| Priority | Action | Owner | Target Date | Expected Outcome |
|---|---|---|---|---|
| P1 | [Action] | [Owner / TBD] | [Date / TBD] | [Outcome] |

## 6. Appendix (Optional)
- [Raw outputs, command list, methodology, or supporting links]
```

## Anti-Patterns & Common Mistakes
- **Burying the headline:** Forcing executives to scroll to section 5 just to find overall status.
- **Blurred check states:** Presenting skipped or unverified checks as Passed or Complete.
- **Unowned action items:** Listing recommendations with no priority, owner, or `TBD`.

## Quality Checklist
- [ ] Summary alone communicates the outcome and required action.
- [ ] No unverified item is presented as passed or complete.
- [ ] Limitations and skipped checks are explicitly disclosed.
- [ ] Recommendations are prioritized with clear owners or `TBD`.
