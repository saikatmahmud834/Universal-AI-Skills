---
name: refactoring
description: Improve code structure, readability, maintainability, and design while preserving existing behavior and minimizing unnecessary changes.
---

# Refactoring

## When to Use
When improving readability, cohesion, and changeability while preserving exact external behavior.

## 1. Purpose
Improve internal code quality without changing externally observable behavior unless explicitly requested.

## 2. Understand Before Changing
- Inspect the target code and its callers.
- Understand existing architecture, interfaces, and dependencies.
- Identify current behavior and relevant tests.
- Check for uncommitted user changes.
- Establish a clear reason for every proposed refactor.

## 3. Scope Control
- Refactor only the requested or demonstrably problematic area.
- Prefer small, incremental changes.
- Preserve unrelated working code.
- Avoid rewriting entire files or modules without strong justification.
- Do not combine unrelated cleanup with a bug fix.
- Avoid unnecessary dependencies, abstractions, and new configuration.

## 4. Preserve Behavior
- Preserve public APIs and compatibility unless a change is authorized.
- Preserve data formats, persistence behavior, and error semantics.
- Preserve security checks and permission boundaries.
- Do not silently remove features or edge-case handling.
- Treat existing tests and documented behavior as compatibility constraints.

## Anti-Patterns & Common Mistakes
- Mixing bug fixes and feature changes inside a refactor PR.
- Over-abstracting tiny code used in only one place.

## 5. Improve Code Quality
Where justified:
- Remove genuine duplication.
- Clarify naming and control flow.
- Reduce unnecessary complexity.
- Improve cohesion and separation of responsibilities.
- Simplify error handling without hiding failures.
- Improve testability and maintainability.
- Keep abstractions proportionate to actual needs.

## 6. Safe Refactoring Process
1. Identify the specific improvement.
2. Inspect affected code and dependencies.
3. Confirm baseline behavior with relevant tests where practical.
4. Make one logical change at a time.
5. Run targeted tests after each meaningful change.
6. Inspect the diff for unintended modifications.
7. Run relevant regression and build checks.

## 7. Prohibited Shortcuts
- Do not remove failing tests to obtain a green build.
- Do not disable lint, validation, or security checks to hide problems.
- Do not change behavior under the label of refactoring.
- Do not perform speculative large-scale rewrites.
- Do not overwrite user modifications.
- Do not claim behavior is preserved without appropriate verification.

## 8. When Broader Changes Are Justified
A broader refactor may be appropriate when:
- The existing structure prevents a safe correction.
- Repeated defects demonstrate a systemic design problem.
- The user explicitly requests architectural restructuring.

Explain the reason, scope, risks, and verification plan. Obtain approval when the change is substantial or destructive.

## 9. Final Report
Report:
- Why the refactor was necessary.
- Which files and components changed.
- What structural improvements were made.
- Whether observable behavior was intended to remain unchanged.
- Tests, builds, and checks actually completed.
- Any remaining risks or unverified behavior.

## Core Rule
Improve structure without unnecessary behavior changes. Make the smallest maintainable refactor and verify that existing functionality still works.

## 10. Code Simplification and Complexity Reduction

- **Subtract Before Adding:** Look for dead code, unused flags, duplicate helpers, and redundant wrappers to remove before introducing new abstractions.
- **Flatten Complexity:** Replace deep nesting with early returns, clear guard clauses, and cohesive named steps—only extract a helper when it genuinely improves clarity or removes real duplication.
- **Strict Behavior Parity:** Keep refactoring separate from feature or bug-fix edits whenever possible so diffs stay easy to verify and revert.
- **Readability Over Cleverness:** Favor explicit, boring code that future humans and AI agents can trace accurately over terse one-liners or premature generic frameworks.
