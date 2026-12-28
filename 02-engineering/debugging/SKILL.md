---
name: debugging
description: Systematically diagnose and fix software failures using evidence, root-cause isolation, minimal safe patches, and targeted verification.
---

# Debugging

## Objective
Find the actual cause of a failure and fix it with the smallest safe change. Preserve all working code, existing user changes, project architecture, and established behavior.

## 1. Reproduce and Understand
- Identify the exact failing command, workflow, job, step, test, or user action.
- Capture the first meaningful error and relevant surrounding logs.
- Distinguish the original failure from secondary or cascading errors.
- Determine whether the issue is reproducible.
- Never assume the last error shown is the root cause.

## 2. Classify the Failure
Determine whether the failure comes from:
- Application or source code.
- Build configuration or environment.
- Dependencies or version incompatibility.
- Permissions, credentials, or missing configuration.
- Network, external services, or infrastructure.
- Tests, tooling, or CI workflow configuration.

Do not change application code to hide an environment or infrastructure problem.

## Anti-Patterns & Common Mistakes
- Shotgun-changing 4 files at once hoping it passes.
- Swallowing exceptions or commenting out failing assertions.

## 3. Investigate Before Editing
- Inspect the failing code and its direct dependencies.
- Check recent changes and the relevant diff.
- Trace the failing execution path.
- Form a specific, testable root-cause hypothesis.
- Gather enough evidence before proposing a patch.

Do not make speculative batches of unrelated changes.

## 4. Minimal Safe Repair
- Modify only the faulty location and necessary related lines.
- Preserve existing interfaces, behavior, formatting, and architecture.
- Do not rewrite entire files or modules to fix a localized defect.
- Do not delete working functionality or unrelated user changes.
- Do not weaken, remove, skip, or bypass tests and security checks.
- Avoid adding dependencies unless strictly necessary.
- Ask for approval before broad, destructive, or irreversible changes.

## 5. Verify the Repair
- Run the narrowest test that proves the specific fix.
- Run relevant regression tests.
- Run applicable lint, type, build, or static-analysis checks.
- Inspect the final diff for unrelated modifications.
- Confirm that the original failure is resolved.
- Never claim a test or build passed unless its result was actually observed.

## 6. CI and Remote Failures
- Inspect the exact failed CI workflow, job, step, and first meaningful error.
- Separate local validation results from remote CI results.
- Do not claim GitHub Actions succeeded based only on local tests.
- If remote status is unknown or unavailable, report it as unverified.
- Fix the cause rather than repeatedly rerunning an unchanged failing workflow.

## 7. Security and Secrets
- Never print, expose, commit, or copy secrets into logs or reports.
- Redact tokens, passwords, private keys, signing credentials, and sensitive environment values.
- Do not weaken security controls to make a build pass.
- Stop and report immediately if a potentially exposed credential is discovered.

## 8. Final Report
Report:
1. The observed failure.
2. The evidence-based root cause.
3. The exact files and locations changed.
4. Why the patch is minimal and safe.
5. Tests and commands actually executed.
6. Verified results and anything still unverified.

## Core Rule
Diagnose first. Change the smallest possible surface. Verify the actual result. Preserve everything that already works.

## 9. AI Agent Debugging Protocol

- **Resist Shotgun Editing:** Never change multiple unrelated lines hoping the error disappears. Keep edits reversible and single-hypothesis.
- **Hypothesis Log:** Maintain a brief list of candidate causes (`Hypothesis | Evidence For/Against | Next Check`) and eliminate the cheapest ones first.
- **Binary-Search Isolation:** Narrow failing inputs, commit ranges (`git bisect`), or code paths in half until the smallest reproducible trigger is isolated.
- **Two-Strike Escalation:** If two targeted fixes fail to resolve the same symptom, stop editing and execute a full causal trace (`02-engineering/root-cause-analysis`).
- **Clean Up Instrumentation:** Remove temporary debug prints, mock overrides, and scratch files before finalizing the diff.
