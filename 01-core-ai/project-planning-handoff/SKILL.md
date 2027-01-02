---
name: "project-planning-handoff"
description: "Freeze an approved plan into an ambiguity-free implementation Kickoff Packet with a 6-point Definition-of-Ready (DoR) gate, locked decisions, and vertical milestones."
license: "MIT"
---

# Project Planning Handoff

## When to Use
- Transitioning a new project, feature, or major refactor from approved plan/design into active implementation.
- Ensuring an implementing human or AI agent starts Milestone 1 without re-debating resolved decisions.

## When Not to Use
- Designing the roadmap or comparing options (use planning or reasoning).
- Pausing an already in-progress coding session mid-diff (use handoff).

## Purpose
Close the gap between approved plan and first clean commit using a strict Definition-of-Ready gate and a durable, version-controlled Kickoff Packet.

## Decision Rules
- **If** Any of the 6 Definition-of-Ready items is missing (goal/non-goals, locked decisions, vertical slices, file map, verify cmds, approval gates) -> **Then** BLOCK kickoff and resolve the missing item with the stakeholder first.
- **If** Feature is small (1-3 files) -> **Then** Use a 10-line inline Kickoff Block inside the task prompt.
- **If** Feature is medium/large (4+ files or multi-session) -> **Then** Commit docs/PLAN-<feature>.md (plus ADRs for irreversible decisions) before coding.
- **If** Implementing agent finds the real repo contradicts the Kickoff Packet -> **Then** STOP immediately, log the mismatch, and update the packet before improvising code.

## Workflow
1. Run the 6-point Definition-of-Ready (DoR) gate against the approved plan.
2. Verify target repo branch, base commit SHA, and file paths against live files.
3. Write the standardized Kickoff Packet with locked decisions, non-goals, expected file map, and vertical milestones.
4. Attach exact runnable verification commands and explicit First Executable Action.
5. Scrub all secrets or private credentials before storing in version control.

## Output Contract
- **kickoff_packet_fields:**
  - Objective & Non-Goals
  - Repo / Branch / Base SHA
  - Locked Decisions + Rationale (do not re-litigate)
  - Expected File Map (Create / Modify / Do Not Touch)
  - Vertical Milestones + Exact Verify Command each
  - Risks & Human Approval Gates
  - Exact First Executable Action

## Failure Recovery
- **Failure:** A milestone hits an unexpected external blocker -> **Recovery:** Split into an unblocked vertical slice + an explicitly tagged BLOCKED(reason, owner) item instead of stalling silently.
- **Failure:** New ideas appear mid-execution -> **Recovery:** Log them under Deferred/Phase 2 instead of silently mutating active milestones.

## Anti-Patterns
- Handing off a vague wishlist ('improve auth') with no file map or non-goals.
- Starting code while irreversible schema or API choices remain undecided.
- Confusing initial project kickoff with mid-session dirty-diff handoffs (handoff).
- Committing secrets or unverified guessed commands into planning docs.

## Worked Example
- **scenario:** Kickoff for Offline CSV Export in an Android Notes app.
- **packet:**
  - Objective: Export filtered notes to UTF-8 CSV via Android SAF with zero network permissions. Non-Goals: Cloud sync, PDF.
  - Locked Decisions: Use ACTION_CREATE_DOCUMENT (no legacy storage perms); stream via BufferedWriter on Dispatchers.IO.
  - File Map: Create CsvNoteExporter.kt + Test; Modify SettingsScreen.kt; Do Not Touch AppDatabase.kt.
  - M1: Pure RFC-4180 writer + Bangla UTF-8 unit tests -> Verify: ./gradlew :app:testDebugUnitTest --tests '*CsvNoteExporterTest*'.
  - M2: Wire SAF launcher + snackbar errors -> Verify: ./gradlew :app:assembleDebug :app:lintDebug.
  - First Action: Read data/model/Note.kt, then build M1.

## Auto-Switch Triggers (Load Next Skill When)
- If Repository lacks AGENTS.md or verified commands -> load `ai-coding-project-setup`
- If Starting active implementation of Milestone 1 -> load `claude-code-master-workflow`
- If Pausing active coding mid-session later -> load `handoff`

## Verification Checklist
- [ ] All 6 Definition-of-Ready criteria pass before implementation begins.
- [ ] Non-goals, locked decisions, and do-not-touch zones are explicit.
- [ ] Every milestone is a vertical slice with a real verify command.
- [ ] File paths and base branch were verified against the actual repo.
- [ ] Zero secrets or private credentials appear in the packet.
