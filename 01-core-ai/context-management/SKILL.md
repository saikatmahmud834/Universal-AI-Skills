---
name: "context-management"
description: "Maximize signal-to-token ratio in long sessions through progressive disclosure, lossless fact retention, log compression, and milestone checkpoints."
license: "MIT"
---

# Context Management

## When to Use
- Long multi-step chats or multi-file coding sessions approaching context crowding.
- Compressing large logs, search outputs, or completed phases without losing exact technical facts.
- Deciding what files or skill bundles to load now versus deferring.

## When Not to Use
- Short 1-turn tasks needing no compression.
- Ending a session to hand off to a new chat or agent (use handoff).

## Purpose
Keep AI reasoning razor-sharp in long workflows by loading just-in-time context, pruning stale noise, and never losing hard facts.

## Decision Rules
- **If** Command or test output exceeds 50 lines -> **Then** Extract only failing test names, root error line, file:line pointers, and exit code; drop repetitive frames.
- **If** A milestone finishes or subtask switches domain -> **Then** Emit a 5-line State Checkpoint and load the new phase's relevant files/skills.
- **If** Deciding what to keep vs prune during compaction -> **Then** NEVER summarize away exact file paths, symbol names, exit codes, locked constraints, or blockers; DO prune dead-ends and raw exploration dumps.
- **If** Exploring a large repo or multi-bundle skill library -> **Then** Load progressively: index/headings first -> specific target files/bundles second.

## Workflow
1. Separate active state into 4 buckets: Locked Constraints, Current Goal/Step, Verified Facts, Open Blockers.
2. Load only files and skill bundles required for the immediate subtask.
3. At milestone transitions, compact completed work into a crisp State Checkpoint.
4. Tag retained items clearly as Verified (observed) vs Assumed (not yet checked).

## Output Contract
- **state_checkpoint_fields:**
  - Goal (1 line)
  - Locked Decisions
  - Verified State (exact files + check status)
  - Blockers / Open Questions
  - Next Single Action + skills/files to load

## Failure Recovery
- **Failure:** Unsure of an exact line, path, or command after compaction -> **Recovery:** Re-read the authoritative source file directly—never reconstruct from fuzzy memory.
- **Failure:** Requirements drift or contradict earlier locked choices -> **Recovery:** Pause, restate Locked Decisions, and ask user to confirm before continuing.

## Anti-Patterns
- Loading all skill bundles or entire repo directories upfront.
- Repeating the same status summary multiple times in one response.
- Compressing exact file paths and error codes into vague prose like 'some tests failed'.
- Blending unverified guesses into verified facts during compaction.

## Worked Example
- **scenario:** Compacting a 40-message API debugging session before moving to docs.
- **checkpoint:**
  - Goal: Fix payment webhook 504 timeout and update ops runbook.
  - Locked Decisions: Keep 15s timeout; move PDF generation to async worker queue.
  - Verified State: Edited api/webhook.py + workers/receipt_job.py; pytest tests/test_webhook.py -> PASS (12/12); load test -> NOT RUN.
  - Blockers: None.
  - Next Single Action: Load documentation-writing skill and update docs/runbook-webhooks.md.

## Auto-Switch Triggers (Load Next Skill When)
- If Pausing or ending session for another chat/agent -> load `handoff`
- If Mapping an unfamiliar codebase cleanly -> load `codebase-exploration-mapping`

## Verification Checklist
- [ ] Loaded only immediate subtask context (progressive disclosure).
- [ ] Exact paths, symbols, exit codes, and locked decisions preserved losslessly.
- [ ] Verified facts separated from assumptions.
- [ ] Dead-ends and raw log floods pruned cleanly.
