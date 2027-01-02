---
name: "claude-code-master-workflow"
description: "End-to-end disciplined engineering loop (Explore -> Plan -> Execute -> Verify -> Review Diff -> Report) with safety gates and a 2-failure circuit breaker."
license: "MIT"
---

# AI Coding Master Workflow

## When to Use
- Executing any non-trivial coding task in Claude Code, Codex, Gemini CLI, Termux, or an IDE agent.
- Coordinating codebase exploration, minimal patching, testing, and diff review.

## When Not to Use
- Pure conceptual Q&A with no repo inspection or file edits.
- Non-coding writing, research, or media generation tasks.

## Purpose
Guarantee surgical, verified code changes by enforcing read-before-edit, minimal diffs, truthful verification, and stopping blind retry loops.

## Decision Rules
- **If** Task touches 1 file with an obvious fix (<20 lines) -> **Then** Read file first, state a 2-line inline plan, patch minimally, and run targeted test.
- **If** Task spans 3+ files, modifies public APIs/schemas, or has ambiguity -> **Then** Explore first, present a concise plan with file list + verify commands, and confirm before editing.
- **If** Working tree already has unrelated dirty edits -> **Then** Record existing dirty files and never revert or overwrite unrelated user work.
- **If** The same error or test fails twice after attempted fixes -> **Then** Trip the 2-failure circuit breaker: stop editing, inspect root cause cleanly, and propose options.
- **If** No test runner or build tool exists in current environment -> **Then** Do static diff audit and report tests honestly as NOT RUN with exact commands for the user/CI.

## Workflow
1. 1. Explore: Read target files, callers, configs, and git status before assuming anything.
2. 2. Plan: Define smallest viable diff, target files, risks, and exact verification commands.
3. 3. Execute: Apply minimal, idiomatic edits matching surrounding code style; skip drive-by refactors.
4. 4. Verify: Run targeted tests/linters first, then broader checks if needed; capture exact exit codes.
5. 5. Review Diff: Inspect git diff line-by-line for unintended edits, debug logs, or missed edge cases.
6. 6. Report: List modified files, honest verification status (PASS/FAIL/NOT RUN), and remaining risks.

## Output Contract
- **final_report_fields:**
  - Modified/created file paths with 1-line rationale
  - Exact commands run and truthful status (PASS / FAIL / NOT RUN / BLOCKED)
  - Known risks, assumptions, or deferred follow-ups

## Failure Recovery
- **Failure:** Patch breaks an unrelated test -> **Recovery:** Never weaken or delete the test; trace the regression to root cause or revert to clean state.
- **Failure:** Scope expands mid-edit -> **Recovery:** Pause, isolate essential fix from extra cleanup, and get confirmation before touching extra modules.

## Anti-Patterns
- Editing files before reading their current contents and callers.
- Mocking away failing assertions or skipping checks to fake a green build.
- Mixing formatting sweeps or unrelated refactors into a bugfix diff.
- Running destructive git commands (reset --hard, push --force) without explicit user approval.

## Worked Example
- **scenario:** Fix blank-date crash in InvoiceParser.kt.
- **trace:**
  - Explore: Read InvoiceParser.kt + InvoiceParserTest.kt; git status clean.
  - Plan: Guard blank input returning Result.failure; add 2 unit tests; run targeted Gradle test.
  - Execute: 4-line guard + 2 tests.
  - Verify: ./gradlew :app:testDebugUnitTest --tests '*InvoiceParserTest*' -> PASS (5/5).
  - Diff Review: Only 2 files touched, zero debug leftovers.

## Auto-Switch Triggers (Load Next Skill When)
- If Bug root cause is unclear or intermittent -> load `root-cause-analysis`
- If Need surgical fix in fragile legacy code -> load `surgical-code-repair`
- If Stopping mid-session to resume later -> load `handoff`
- If Before declaring task complete -> load `verification`

## Verification Checklist
- [ ] All target files were read directly before editing.
- [ ] Diff is minimal with zero unrelated edits or debug prints.
- [ ] 2-failure circuit breaker respected.
- [ ] Report honestly distinguishes PASS, FAIL, and NOT RUN.
- [ ] Destructive or external actions received explicit human confirmation.
