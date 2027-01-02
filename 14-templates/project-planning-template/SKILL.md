---
name: "project-planning-template"
description: "Structured project planning template uniting objective, non-goals, locked assumptions, vertical milestones with owners and verify commands, RAID risk table, and rollback plan."
license: "MIT"
---

# Reusable Vertical-Slice Project Plan Template

## When to Use
- Drafting a clean `docs/PLAN.md` or project kickoff document for engineering, product, content, or cross-functional initiatives.

## When Not to Use
- Learning vertical-slicing strategy or critical-path methods (pair with 01-core-ai/planning or 10-business/project-management).

## Purpose
Turn goals into an executable, scannable plan with zero ambiguity on scope boundaries, verification checks, risks, and rollback.

## Decision Rules
- **If** Populating Milestones in this template -> **Then** Pair EVERY milestone with exact target files/deliverables, Owner, Dependency, and a runnable Verification Check—zero unverified horizontal 'do backend' lines.
- **If** Target dates or effort estimates are uncertain -> **Then** Enter explicit confidence ranges (e.g., `3-5 days [Estimate]`) plus key assumptions rather than fabricated precision.

## Workflow
1. 1. Fill Objective, Success Criteria & Explicit Non-Goals.
2. 2. List Verified Constraints, Base State & Locked Decisions.
3. 3. Populate Ordered Vertical Milestones (M1..Mn) with Files + Verify Checks.
4. 4. Fill RAID Risk Table (Risk | Impact | Mitigation | Owner) + Rollback & Approval Gates.

## Output Contract
- **template_markdown:**
  - # Project Plan: <Name>
  - - **Owner:** <name> | **Date:** YYYY-MM-DD | **Status:** Draft / Approved
  - ## Objective & Success Criteria: <measurable outcome>
  - ## Explicit Non-Goals (Out of Scope): <bullet list>
  - ## Ordered Vertical Milestones: | ID | Deliverable / Scope | Files/Assets | Verify Check | Owner | Target |
  - ## Risks, Dependencies & Rollback: | Risk/Dep | Severity | Mitigation | Owner | + Rollback Command/Plan
  - ## Approval Gates: <actions requiring explicit human sign-off>

## Failure Recovery
- **Failure:** Plan exceeds 2 pages because scope is massive -> **Recovery:** Split into Phase 1 MVP Plan (detailed milestones) + Phase 2 High-Level Backlog so active execution stays razor-sharp.

## Anti-Patterns
- Omitting Non-Goals so scope silently doubles.
- Milestones with zero verification commands or owners.
- Leaving empty placeholder tables or guessing repo paths without checking.

## Worked Example
- **scenario:** Filled Mini-Plan for Universal-AI-Skills V2.
- **filled:** Objective: Upgrade 162 skills + add 33 AI Image/Video skills in dual-sync JSON <=23KB. Non-Goals: Do not break existing SKILL.md CI. M1: sync_json_skills.py -> Verify: exits 0. M2-M9: Domain batches -> Verify: SYNC PASSED + push branch. M10: Update quality.yml + merge main. Rollback: keep main untouched until final CI passes.

## Auto-Switch Triggers (Load Next Skill When)
- If Applying full vertical-slice planning strategy -> load `planning`
- If Freezing approved plan into a DoR-gated coding kickoff -> load `project-planning-handoff`

## Verification Checklist
- [ ] Objective, measurable success criteria, and Non-Goals filled cleanly.
- [ ] Every milestone is a vertical slice with an explicit verify check and owner.
- [ ] Top risks, dependencies, approval gates, and rollback strategy populated.
- [ ] Estimates/assumptions clearly tagged; zero empty template stubs.
