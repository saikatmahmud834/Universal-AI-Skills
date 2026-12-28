---
name: regression-testing
description: Detect unintended behavior changes after bug fixes, refactoring, dependency updates, and feature development.
---

# Regression Testing

## When to Use
When preventing fixed bugs from returning via minimal repro tests and targeted risk-based suites.

## 1. Objective
Ensure new changes do not break previously working behavior.

## 2. Identify Regression Risk
- Inspect the changed files and affected dependencies.
- Identify callers, shared components, and public interfaces.
- Review recent defects and related historical failures.
- Prioritize critical user workflows.

## 3. Select Tests
- Re-run tests related to the modified behavior.
- Test adjacent features that share the affected code.
- Include boundary and error scenarios.
- Run broader suites when risk justifies them.

## 4. Preserve Baseline Behavior
- Compare expected behavior before and after changes.
- Preserve data formats and compatibility.
- Verify existing interfaces and integrations.
- Check platform and dependency compatibility.

## Anti-Patterns & Common Mistakes
- Claiming 'no regression' without naming exact re-run tests.
- Blindly skipping old failing assertions without root cause.

## Worked Example
Bug #412 (leap-year billing crash) -> add failing test for `2024-02-29` first -> fix -> verify red-to-green in CI.

## 5. Regression Test Quality
- Convert confirmed bugs into repeatable regression tests.
- Ensure tests fail when the original defect is reintroduced.
- Avoid fragile implementation-specific assertions.
- Do not remove or weaken existing tests merely to obtain success.

## 6. Failure Analysis
- Identify the first newly failing test.
- Determine whether the failure is caused by the change or environment.
- Compare relevant diffs and execution conditions.
- Avoid unrelated edits while investigating.

## 7. Minimal Repair
- Correct the smallest affected code area.
- Preserve working features and user modifications.
- Do not rewrite entire modules for localized regressions.
- Re-run the original failing regression test.

## 8. Verification
- Run focused regression tests.
- Run relevant full suites and builds.
- Record skipped tests and environment blockers.
- Distinguish confirmed success from partial verification.

## 9. Reporting
Describe the change, regression risks, tests executed, actual results, and any remaining untested behavior.

## Core Rule
Every meaningful change must preserve established behavior or document an intentional behavior change with appropriate tests.
