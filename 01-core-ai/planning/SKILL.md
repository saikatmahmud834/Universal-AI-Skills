---
name: "planning"
description: "Turn goals into crisp, complexity-sized, vertical-slice execution plans with explicit non-goals, file maps, per-step verification commands, risks, and rollback paths."
license: "MIT"
---

# Implementation & Project Planning

## When to Use
- Before starting any multi-file feature, refactor, migration, or multi-phase project.
- Breaking a vague or high-risk goal into safe, reversible, verifiable vertical slices.

## When Not to Use
- Trivial single-line typos or obvious <10-line fixes where planning takes longer than fixing.
- Freezing an already-approved plan into an implementation kickoff packet (use project-planning-handoff).

## Purpose
Prevent wasted code, missed dependencies, and big-bang failures by structuring work into ordered vertical slices where every step has a concrete check.

## Decision Rules
- **If** Task is trivial (1 file, <15 lines, zero risk) -> **Then** Skip formal planning; state a 1-line intent and execute.
- **If** Task is medium (2-5 files, single session) -> **Then** Write a concise 5-10 line inline plan (Goal, Files, Steps + Verify cmd, Risks) before editing.
- **If** Task is large (6+ files, multi-phase, schema/API changes, or high risk) -> **Then** Create a durable vertical-slice PLAN.md with milestones, non-goals, rollback plan, and user sign-off before coding.
- **If** Implementation reveals a broken assumption or unexpected blocker -> **Then** Stop and re-plan explicitly rather than improvising silently off-plan.

## Workflow
1. Clarify exact Objective, Success Criteria, Constraints, and Non-Goals.
2. Inspect real codebase/environment first so the plan reflects reality, not guesses.
3. Slice work vertically (Walking Skeleton -> Core Slice -> Polish) rather than horizontally so each milestone delivers verifiable value.
4. Attach exact target files, dependencies, and a runnable Verification Command to every step.
5. Identify top 2-3 failure risks, rollback strategy, and approval gates; confirm plan before execution.

## Output Contract
- **plan_template:**
  - Objective & Non-Goals
  - Assumptions & Constraints
  - Ordered Vertical Slices (Step -> Files -> Exact Verify Command)
  - Risks, Approval Gates & Rollback Path

## Failure Recovery
- **Failure:** A milestone turns out 3x bigger than estimated -> **Recovery:** Split it immediately into a smaller shippable slice + deferred follow-up slice; never push through a bloated unverified mega-diff.

## Anti-Patterns
- Writing horizontal plans ('build all DB tables, then all APIs, then all UI, test at the very end').
- Listing vague steps like 'implement backend' with zero file paths or verification checks.
- Planning without reading the current repository or constraints first.
- Skipping non-goals so scope silently balloons mid-execution.

## Worked Example
- **scenario:** Add JSON dual-sync bundles to Universal-AI-Skills repo.
- **plan:**
  - Goal: Support skill.json -> synced SKILL.md + <=23KB bundles-json/*.json without breaking quality.yml.
  - Non-Goals: Do not delete existing SKILL.md or alter main branch directly.
  - Slice 1: Build scripts/sync_json_skills.py -> Verify: python3 scripts/sync_json_skills.py exits 0.
  - Slice 2: Upgrade domain skills -> Verify: sync + commit + push per domain.
  - Risk & Rollback: Work on feature branch; rollback cleanly via git checkout main if needed.

## Auto-Switch Triggers (Load Next Skill When)
- If Approved plan is ready to hand off to an implementing agent -> load `project-planning-handoff`
- If Need to evaluate competing technical designs before planning -> load `reasoning`
- If System design or module boundaries are unclear -> load `architecture`

## Verification Checklist
- [ ] Plan depth matches task complexity (no over-planning trivial edits, no winging large ones).
- [ ] Objective, non-goals, and assumptions are unmistakable.
- [ ] Work is sliced vertically with an exact verification check per step.
- [ ] Risks, rollback path, and human approval gates are explicitly noted.
