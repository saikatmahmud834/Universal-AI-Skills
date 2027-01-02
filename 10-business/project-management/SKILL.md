---
name: "project-management"
description: "Deliver multi-stream projects predictably on scope, time, and budget using Work Breakdown Structures, critical-path dependencies, RACI ownership, RAID registers, and formal change control."
license: "MIT"
---

# Project Delivery, Critical Path & RAID Control

## When to Use
- Planning and tracking cross-functional projects with deadlines, external dependencies, budgets, risks, and stakeholder sign-offs.

## When Not to Use
- Pure single-developer software task slicing (use 01-core-ai/planning) or recurring operational SOPs (use operations-management).

## Purpose
Make delivery predictable and transparent by exposing critical-path blockers early, controlling scope changes formally, and reporting accepted deliverables instead of optimistic percentages.

## Decision Rules
- **If** Estimating project timelines -> **Then** Use explicit confidence ranges (Optimistic / Likely / Pessimistic + explicit assumptions & review buffers)—NEVER present rough estimates as guaranteed fixed dates.
- **If** Tracking progress on a milestone -> **Then** Measure ACCEPTED DELIVERABLES (binary Done against acceptance criteria)—NEVER vague '85% done' status theater.
- **If** Stakeholder requests a mid-project scope addition -> **Then** Run Formal Change Control: show exact impact on Timeline, Cost, or What Gets Cut BEFORE accepting—never absorb silent scope creep.
- **If** Managing project uncertainty -> **Then** Maintain a live RAID Register (Risks, Assumptions, Issues, Dependencies) where every High item has 1 named Owner, Trigger Indicator, and Mitigation plan.

## Workflow
1. 1. Charter: Measurable goal, sponsor, scope + exclusions, budget/deadline constraints.
2. 2. WBS & Critical Path: Break into owner-assigned deliverables with acceptance criteria and dependency order.
3. 3. Assign RACI Ownership (strictly 1 Accountable owner per deliverable).
4. 4. Track Live RAID Register + Honest GREEN/YELLOW/RED Status Updates.
5. 5. Control Changes & Formally Close (acceptance sign-off, operational handover, lessons learned).

## Output Contract
- **pm_pack:**
  - Charter (Scope, Exclusions, Acceptance Criteria)
  - Milestone Schedule & Critical Path (with Confidence Ranges)
  - RACI Matrix & Live RAID Register
  - Change Log & Operational Handover Checklist

## Failure Recovery
- **Failure:** Critical-path external dependency slips and threatens launch date -> **Recovery:** Trigger escalation immediately: present 3 clear executive options (descope non-critical items | add parallel capacity/mock | shift launch date honestly) instead of hiding delay until launch week.

## Anti-Patterns
- Hiding schedule slips behind fake GREEN status until the day before launch.
- Multiple co-owners ('Team') where nobody is truly accountable.
- Absorbing 'just one small addition' silently until timeline implodes.

## Worked Example
- **scenario:** RAID Risk entry for payment integration.
- **row:** Risk: Payment sandbox keys delayed | Likelihood: Med | Impact: High (blocks QA) | Owner: Ops Lead | Trigger: Unissued by Day 5 | Mitigation: Build mock payment adapter on Day 2 so dev/unit tests proceed unblocked.

## Auto-Switch Triggers (Load Next Skill When)
- If Writing crisp executive status updates on YELLOW/RED risks -> load `business-writing`
- If Handing off an approved tech plan to coding agents -> load `project-planning-handoff`

## Verification Checklist
- [ ] Measurable goals, scope exclusions, and acceptance criteria locked.
- [ ] Every deliverable and High risk has 1 named Accountable owner.
- [ ] Critical-path dependencies and range estimates (not false certainties) documented.
- [ ] Change control and honest accepted-deliverable tracking enforced.
