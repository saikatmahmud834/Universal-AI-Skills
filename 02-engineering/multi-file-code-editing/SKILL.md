---
name: multi-file-code-editing
description: Plan and execute safe multi-file edits, cross-file refactors, symbol renames, and API contract migrations with dependency tracing, atomic batches, diff audits, and rollback readiness.
---

# Multi-File Code Editing

## When to Use
When applying coordinated changes across types, callers, migrations, configs, and tests without drift.

## Purpose

Perform coordinated changes across multiple files safely without leaving broken imports, partial migrations, or mixed conventions. For isolated single-bug fixes, prefer `02-engineering/surgical-code-repair`.

## 1. Pre-Edit Impact Analysis

- Confirm a clean working tree (`git status`) or create a safe checkpoint branch/commit before large edits.
- Search **all** references to the changed symbol, contract, config key, or file path:
  - Implementation files and re-exports
  - Unit, integration, and fixture tests
  - Docs, schemas, migrations, CI configs, and templates
- Classify consumers as **internal** (can update atomically) vs **external/public** (may need compatibility shims or deprecation).

## 2. Choose the Safest Change Strategy

- **Small atomic change (≤ 5 tightly coupled files):** Update definition and all callers together, then verify immediately.
- **Large cross-cutting change:** Use **expand -> migrate -> contract**:
  1. **Expand:** Add the new interface/field while keeping the old one working.
  2. **Migrate:** Update callers in small, verifiable batches.
  3. **Contract:** Remove the old interface only after zero remaining references are confirmed.
- Avoid mixing behavioral changes with pure formatting/rename commits—keep diffs reviewable.

## 3. Execution Discipline

- Edit definitions and schemas first, then callers, then tests/docs—keeping types/contracts coherent.
- Respect existing formatting, naming, and import conventions in each file.
- Do not perform blind global regex find-and-replace without inspecting matched lines and word boundaries.
- Leave unrelated files untouched even if minor improvements look tempting.

## Anti-Patterns & Common Mistakes
- Updating a function signature and forgetting indirect callers/mocks.
- Mixing unrelated style reformats into functional diffs.

## Worked Example
Plan: rename `userId -> accountId` -> update schema, repo, API DTO, callers, tests -> grep leftover refs -> run suite.

## 4. Verification and Diff Audit

1. Re-run the exact symbol search to confirm no stale references remain.
2. Run type-check/compile, linter, and targeted tests covering every affected boundary.
3. Inspect `git diff --stat` and review the full diff line by line for accidental edits, stray files, or logic drift.
4. Confirm rollback path (`git checkout -- <path>` or revert commit) if verification fails unexpectedly.

## 5. Checklist

- [ ] Clean baseline or checkpoint recorded
- [ ] All callers, tests, configs, and docs searched
- [ ] Strategy chosen (atomic vs expand-migrate-contract)
- [ ] No stale references left
- [ ] Relevant checks passed after final edit
- [ ] Diff reviewed for scope discipline
