---
name: superpowers
description: Use a disciplined software-development workflow for requirements, planning, implementation, debugging, testing, review, and delivery.
---

# Structured Software Development

## When to Use
When running disciplined spec -> plan -> TDD -> verification engineering workflows on complex tasks.

## 1. Understand the Task
- Restate the requested outcome.
- Identify acceptance criteria and constraints.
- Inspect the existing repository before proposing changes.
- Identify relevant project instructions and existing conventions.
- Ask only for essential missing information.

## 2. Plan Before Implementation
- Break complex work into small verifiable tasks.
- Identify dependencies, risks, and affected components.
- Define the verification strategy.
- Prefer incremental delivery over large unverified changes.

## 3. Inspect Existing Code
- Read relevant source files and configuration.
- Understand interfaces and dependency relationships.
- Check Git status before editing.
- Preserve unrelated user modifications.
- Do not assume a repository is clean.

## 4. Implement Carefully
- Make the smallest complete change.
- Follow established project conventions.
- Avoid unnecessary dependencies and abstractions.
- Keep security, privacy, and compatibility requirements intact.
- Do not replace working code without evidence and justification.

## 5. Debug Systematically
- Inspect the first meaningful error.
- Reproduce the failure where practical.
- Identify the root cause before editing.
- Apply a targeted correction.
- Never hide errors by disabling validation or tests.

## Anti-Patterns & Common Mistakes
- Jumping straight to big edits skipping plan/verification.
- Reporting 'done' before running checks on the final diff.

## 6. Verify Continuously
- Run focused tests after relevant changes.
- Run regression tests and applicable static checks.
- Build the affected target.
- Inspect the final diff.
- Distinguish local success from remote CI success.

## 7. Git and Delivery
- Keep changes organized and reviewable.
- Never commit or push without authorization.
- Never include secrets or signing credentials.
- Do not bypass branch protection or required checks.
- Report the exact commit or CI state only when verified.

## 8. Failure Recovery
- Stop when evidence indicates an unsafe or destructive operation.
- Preserve logs and relevant diagnostic evidence without secrets.
- Fix the actual cause instead of repeatedly retrying unchanged failures.
- Explain blockers and request approval when necessary.

## 9. User Control
- Do not make irreversible changes without approval.
- Do not silently expand task scope.
- Explain important trade-offs.
- Keep progress reports concise and factual.

## 10. Completion Criteria
A task is complete only when its acceptance criteria are met and the required verification has actually succeeded. Clearly identify anything not verified.

## Core Rule
Understand, plan, inspect, implement, verify, and report. Preserve working code throughout.

## 11. Spec-Driven and Incremental Agentic Delivery

- **Spec -> Acceptance Criteria First:** Before coding from a spec or feature prompt, extract explicit acceptance criteria, edge cases, and non-goals (pair with `14-templates/technical-spec-template`). Call out contradictions or missing constraints before writing code.
- **Incremental Vertical Delivery:** Implement one small, testable slice at a time instead of generating large unverified batches across many files.
- **Per-Slice Verification:** Compile/lint/test each slice before starting the next. Keep working tree diffs small enough to inspect line by line.
- **Checkpoint Discipline:** Summarize completed slices cleanly with verified evidence so progress survives session resets or handoffs.
- **Spec Sync:** If implementation uncovers a necessary change to the original spec, pause, flag the trade-off, and update the spec/plan rather than diverging silently.
