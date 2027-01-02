---
name: "product-management"
description: "Frame user problems from evidence, prioritize roadmaps by outcome over feature volume, author crisp testable PRDs with edge/non-functional states, and pair success metrics with guardrails."
license: "MIT"
---

# Outcome-Driven Product Management & PRDs

## When to Use
- Writing PRDs, prioritizing product backlogs/roadmaps, framing user problems, defining release metrics/guardrails, or cutting feature bloat.

## When Not to Use
- Low-level software module/database design (use 02-engineering/architecture) or day-to-day sprint schedule tracking (use project-management).

## Purpose
Ensure engineering builds the highest-impact solution to a real validated user problem—with crisp acceptance criteria, non-goals, and ethical UX guardrails.

## Decision Rules
- **If** Stakeholder submits a raw feature request ('Add AI chatbot to Settings') -> **Then** Reframe back to the UNDERLYING USER PROBLEM first (Who? What pain? Frequency? Evidence? Current workaround?) before committing to any solution.
- **If** Prioritizing competing roadmap items -> **Then** Score transparently on User Impact, Strategic Fit, Evidence Confidence, and Effort/Risk—and state explicitly what is DEFERRED and why.
- **If** Writing a Product Requirements Doc (PRD) -> **Then** Include MUST-HAVE sections: Problem & Evidence, Explicit Non-Goals, Testable Acceptance Criteria, Edge/Empty/Error States, Accessibility/Privacy/Security NFRs, and Primary Metric + Guardrail Metric.
- **If** Defining a launch metric (e.g., +15% conversion) -> **Then** ALWAYS pair with a GUARDRAIL metric (refund rate, crash rate, support tickets, opt-out complaints) so short-term hacks never silently destroy user trust.

## Workflow
1. 1. Frame Problem & User Evidence (separate requests from root needs).
2. 2. Prioritize ruthlessly with explicit Non-Goals.
3. 3. Author Lean Testable PRD (user flows, edge/error states, NFRs, rollout/rollback).
4. 4. Lock Metric Formulas (numerator, denominator, cohort, window) + Guardrails.
5. 5. Review Post-Launch Actuals vs Hypothesis & Iterate.

## Output Contract
- **prd_template:**
  - Problem Statement & User Evidence
  - Goal, Primary Metric & Guardrail Metric
  - Scope & Explicit Non-Goals
  - Testable Acceptance Criteria + Empty/Error/A11y/Security States
  - Rollout, Support Readiness & Rollback Plan

## Failure Recovery
- **Failure:** Shipped feature moves neither activation nor retention after rollout -> **Recovery:** Inspect funnel drop-off and user feedback honestly—iterate core friction or sunset cleanly instead of piling more features onto a dead bet.

## Anti-Patterns
- Building every loud stakeholder request without user evidence.
- Measuring shipped feature count (output) instead of user behavior change (outcome).
- PRDs omitting empty/error states, privacy, accessibility, or rollback.
- Using dark patterns (hidden cancels, forced upsells) to inflate metrics.

## Worked Example
- **scenario:** PRD brief for fixing 40% invoice tax-setup drop-off.
- **brief:** Problem: 40% new users abandon at manual tax code screen. Hypothesis: auto-default country tax with 1-click edit. Primary Metric: +12% completed first invoices (7d cohort). Guardrail: tax-error support tickets <= baseline. Non-Goal: multi-jurisdiction ERP filing.

## Auto-Switch Triggers (Load Next Skill When)
- If Converting approved PRD into engineering architecture -> load `architecture`
- If Validating unproved feature hypotheses with A/B tests -> load `experimentation-ab-testing`

## Verification Checklist
- [ ] Anchored to verified user problem (not unexamined feature request).
- [ ] Explicit Non-Goals, testable acceptance criteria, and edge/error/NFR states included.
- [ ] Primary metric paired with explicit guardrail metrics and denominators.
- [ ] Zero deceptive dark patterns.
