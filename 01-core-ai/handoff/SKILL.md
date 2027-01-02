---
name: "handoff"
description: "Transfer exact active work-in-progress state (branch, dirty files, verified vs unverified work, dead-ends, next command) across sessions or agents."
license: "MIT"
---

# Session Handoff

## When to Use
- Pausing an in-progress coding, research, or production task before context limit, reset, or agent switch.
- Passing active diffs, partial files, or blockers cleanly to another human or AI.

## When Not to Use
- Kicking off a new project/feature from an approved plan before coding starts (use project-planning-handoff).
- Mid-session trimming without stopping (use context-management).

## Purpose
Enable zero-guesswork resumption in seconds by capturing exact repo state, verified evidence, dead-ends to avoid, and the single concrete next action.

## Decision Rules
- **If** Git working tree has uncommitted or partial edits -> **Then** Record exact branch, HEAD SHA, every modified/untracked path, and whether each file is finished or mid-edit.
- **If** A file or test was NOT re-checked right before handoff -> **Then** Tag it explicitly as [Unverified] or [Stale]—never mark Verified from memory.
- **If** Stopping due to a hard blocker or failed attempt -> **Then** Document exact tried approaches, exact error output, and dead-ends NOT to repeat.
- **If** Working in Web AI without repo write access -> **Then** Output one self-contained copy-paste Handoff Block.

## Workflow
1. Inspect live state (git branch, HEAD, modified files, last run test outputs).
2. Document Goal, Completed [Verified], In-Progress/Dirty Files, Locked Decisions, and Dead-Ends Avoided.
3. Tag every factual claim as [Verified], [Inferred], or [Unverified].
4. Specify the single concrete First Next Action (exact file/skill/command).
5. Scrub all secrets, tokens, and private credentials before outputting.

## Output Contract
- **handoff_fields:**
  - Objective
  - Repo / Branch / HEAD
  - Completed [Verified]
  - In-Progress / Dirty Files
  - Locked Decisions & Dead-Ends Not to Repeat
  - Verification Status (PASS / FAIL / NOT RUN / BLOCKED)
  - Blockers / Risks
  - Exact First Next Action

## Failure Recovery
- **Failure:** Resuming agent detects live repo differs from handoff note -> **Recovery:** Trust live files and git status over the handoff note; reconcile drift before editing.
- **Failure:** Handoff lacks verification commands -> **Recovery:** Inspect AGENTS.md and CI configs before trusting 'nearly done' claims.

## Anti-Patterns
- Writing vague summaries like 'almost done, just polish remaining bugs'.
- Omitting dirty/untracked files or half-edited broken code.
- Hiding failed experiments so the next agent repeats the exact same dead-end.
- Leaking API keys, tokens, or private URLs into handoff notes.

## Worked Example
- **scenario:** Pausing an Android Room DB migration mid-session.
- **handoff_note:**
  - Objective: Add priority column to tasks table (v3 -> v4) without data loss.
  - Repo/Branch/HEAD: tasks-app | feat/task-priority | 9f2c1a4
  - Completed [Verified]: Added MIGRATION_3_4 in AppDatabase.kt; updated TaskEntity.kt.
  - Dirty Files: TaskDao.kt (query updated, untested); TaskMigrationTest.kt (unfinished).
  - Locked Decisions: Default priority=1. Dead-end avoided: Never use fallbackToDestructiveMigration().
  - Verification: compileDebugKotlin -> PASS | MigrationTest -> NOT RUN.
  - Blockers: Need v3 schema JSON in app/schemas/3.json.
  - First Next Action: Check app/schemas/3.json, finish TaskMigrationTest.kt, run migration test.

## Auto-Switch Triggers (Load Next Skill When)
- If Starting a brand-new planned initiative before coding -> load `project-planning-handoff`
- If Running final completion checks before handoff -> load `verification`

## Verification Checklist
- [ ] Exact branch, HEAD, and all dirty/untracked paths listed accurately.
- [ ] Claims tagged [Verified], [Inferred], or [Unverified].
- [ ] Dead-ends and honest test statuses (PASS/FAIL/NOT RUN) included.
- [ ] First Next Action is immediately executable.
- [ ] Zero secrets or sensitive credentials included.
