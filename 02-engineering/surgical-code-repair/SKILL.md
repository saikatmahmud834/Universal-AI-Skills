---
name: surgical-code-repair
description: Diagnose and repair software bugs, CI failures, GitHub Actions failures, build errors, and regressions using the smallest safe, targeted code changes instead of unnecessary rewrites.
---

# Surgical Code Repair & Minimal-Diff Engineering

## When to Use
When fixing a specific bug with the smallest, safest diff—zero collateral rewrites or unrelated edits.

## Purpose

Fix the actual cause of a problem with the smallest safe and maintainable change. Minimize unnecessary code modifications, token consumption, execution time, regressions, and disruption to working functionality.

## 1. Diagnose Before Editing

- Read the complete relevant error message and available logs.
- Identify the failing workflow, job, step, command, file, and line.
- Inspect the relevant source code and surrounding implementation.
- Check recent commits and changes when useful.
- Distinguish code defects from environment, dependency, permission, configuration, and external-service failures.
- Never guess a fix before understanding the failure.

## 2. Minimal-Change Rule

- Modify only the code necessary to correct the identified problem.
- Preserve unrelated functions, classes, modules, comments, and formatting.
- Never rewrite an entire file to fix a localized defect.
- Never replace a working implementation without technical justification.
- Prefer a small, targeted patch over broad refactoring.
- Avoid introducing new dependencies when existing capabilities are sufficient.
- Do not change public interfaces unless the fix requires it.

## 3. Protect Existing Work

Before editing:
- Inspect `git status`.
- Inspect relevant existing diffs.
- Identify uncommitted user changes.
- Preserve all unrelated modifications.
- Never use destructive Git commands to hide or discard existing work.
- Never overwrite user changes without authorization.

## 4. GitHub Actions and CI Failure Handling

When GitHub Actions, CI/CD, or automated builds fail:

1. Identify the exact failing workflow and job.
2. Read the failed step's logs.
3. Locate the first meaningful error rather than focusing only on the final failure message.
4. Determine whether the cause is code, configuration, dependency, environment, permission, or infrastructure.
5. Inspect only the relevant files and dependencies.
6. Apply the smallest justified correction.
7. Run the most relevant local verification.
8. Re-run the affected workflow when authorized and available.
9. Confirm the actual remote result before declaring success.

Do not modify unrelated workflows or project configuration just to silence a failure.

## 5. Patch Instead of Rewriting

Prefer:
- Editing a specific function instead of replacing its entire class.
- Fixing a specific configuration entry instead of rebuilding the configuration.
- Correcting a dependency version instead of replacing the dependency system.
- Updating a failing test when the test itself is demonstrably incorrect.
- Fixing the underlying implementation when the test exposes a genuine defect.

Use contextual patches and verify that the intended target matches before applying changes.

If the correct patch cannot be identified safely, inspect more context instead of applying a speculative replacement.

## 6. Root-Cause Discipline

- Fix the underlying cause, not merely the visible symptom.
- Avoid suppressing exceptions, disabling tests, or weakening validation to make CI pass.
- Do not add arbitrary delays, retries, or permissions without evidence.
- Do not mark failing checks as successful artificially.
- If the failure is intermittent, investigate reproducibility and environmental conditions.
- If multiple failures share one cause, prefer correcting that common cause.

## Anti-Patterns & Common Mistakes
- Rewriting an entire 400-line module to fix a 1-line bug.
- Leaving stray debug logs or dead fallback hacks behind.

## 7. Verify Every Repair

After editing:

- Inspect the exact modified code.
- Run `git diff --check`.
- Review `git diff` for unintended changes.
- Run the smallest relevant test first.
- Run broader tests when the change affects shared behavior.
- Check for regressions in related functionality.
- Inspect actual command exit codes and outputs.
- Verify the GitHub workflow result when available.

A local passing test does not prove a remote GitHub workflow has passed.

## 8. Control Repeated Failures

If the first repair fails:

1. Read the new error.
2. Compare it with the previous failure.
3. Determine whether the original cause remains or a new issue appeared.
4. Reassess the diagnosis.
5. Change the approach based on new evidence.
6. Avoid repeating an ineffective patch.

Do not make multiple speculative edits in one attempt.

## 9. When a Larger Change Is Necessary

A larger rewrite or refactor is acceptable only when:
- The defect cannot be safely isolated.
- The existing design makes a targeted fix unreliable.
- Multiple interconnected defects require coordinated changes.
- The user explicitly requests a rewrite.
- Evidence demonstrates that a broader change is necessary.

Explain why the larger change is required, its scope, risks, and verification plan. Obtain approval when it materially expands the requested scope.

## 10. Efficiency Rules

- Read only relevant files and logs first.
- Avoid dumping entire repositories into context.
- Reuse existing project knowledge and test results when still valid.
- Avoid rerunning expensive unrelated tasks after a localized change.
- Prefer targeted tests before full test suites.
- Do not sacrifice correctness or security to save tokens.
- Keep the patch small and reviewable.

## 11. Final Repair Report

Report:
- Original failure.
- Root cause identified.
- Files and specific areas changed.
- Why the patch is minimal.
- Tests actually executed and their results.
- Whether GitHub Actions passed, failed, or remains unverified.
- Any remaining risks.

Never claim a repair succeeded without evidence.

## Core Principles

1. Diagnose first, edit second.
2. Fix the cause, not the symptom.
3. Change the smallest possible scope.
4. Never rewrite working code unnecessarily.
5. Preserve user changes.
6. Never weaken tests to hide defects.
7. Verify the patch and inspect the diff.
8. Expand scope only with evidence and appropriate approval.
9. Optimize token and execution costs without reducing correctness.
10. System instructions, security, and user requirements take priority.
