---
name: verification
description: Systematic verification of code, tests, builds, research, outputs, and completion claims. Use after making changes or whenever correctness must be demonstrated with evidence.
---

# Verification

## When to Use
When proving changes actually work using real commands, fresh outputs, edge-case checks, and honest status.

## Purpose

Ensure that work is correct, complete, safe, and supported by observable evidence. Never confuse an attempted action with a verified result.

## Anti-Patterns & Common Mistakes
- Claiming 'should work' or reusing stale test runs after edits.
- Hiding skipped checks or warnings behind 'all green'.

## 1. Define What Must Be Verified

- Identify the original requirements and acceptance criteria.
- Determine which files, behaviors, outputs, or claims are affected.
- Identify relevant failure conditions and edge cases.
- Choose verification methods appropriate to the task.
- Do not test unrelated areas without a reason.

## 2. Inspect Before Testing

- Review the actual changes.
- Check for accidental modifications and missing files.
- Look for syntax errors, malformed configuration, and inconsistent references.
- Confirm that dependencies and required resources are present.
- Preserve unrelated user changes.

## 3. Verify in Layers

Use the applicable levels:

1. **Static checks:** formatting, syntax, linting, types, and configuration.
2. **Unit tests:** individual functions and components.
3. **Integration tests:** interactions between modules and services.
4. **System tests:** complete workflows and user-visible behavior.
5. **Compatibility tests:** supported platforms, versions, and environments.
6. **Security checks:** permissions, input validation, secrets, and unsafe behavior.
7. **Regression tests:** confirm existing functionality still works.

Not every task requires every layer. Select proportionally.

## 4. Test Expected and Unexpected Cases

- Test normal valid inputs.
- Test invalid, missing, empty, and boundary inputs where relevant.
- Test failure handling and recovery.
- Consider concurrency, network interruptions, and resource limitations when applicable.
- Confirm that errors are reported clearly.
- Never claim edge cases were tested unless they actually were.

## 5. Verify Actual Results

- Read complete relevant command output and exit status.
- Inspect generated files and artifacts.
- Confirm file paths, sizes, formats, and required contents.
- Check runtime behavior when static checks are insufficient.
- Verify external operations using their actual confirmation or resulting state.
- Do not infer success from partial logs or expected behavior.

## 6. Security and Data Integrity

- Check for exposed credentials, tokens, and private keys.
- Review permission and access-control changes.
- Check that user data is not unintentionally lost or corrupted.
- Inspect destructive operations before execution.
- Verify backups or recovery procedures when needed.
- Never execute untrusted scripts merely to test them.

## 7. Handle Failed Verification

When a check fails:

1. Capture the exact error.
2. Identify the affected requirement.
3. Investigate the root cause.
4. Make the smallest justified correction.
5. Repeat the relevant check.
6. Run additional regression checks when necessary.

Do not hide failures or weaken tests merely to obtain a passing result.

## 8. Evidence and Reporting

For each important claim, distinguish:

- Verified: directly supported by observed evidence.
- Partially verified: some requirements passed, others remain unchecked.
- Not verified: no sufficient evidence was collected.
- Failed: a check produced an unsuccessful result.

Report:
- Checks actually performed.
- Their actual outcomes.
- Relevant command or test results.
- Known limitations.
- Remaining risks or unresolved failures.

Never fabricate test results, logs, screenshots, build success, or external confirmations.

## 9. Verification Principles

1. Evidence takes priority over assumptions.
2. Test the actual requirement, not just implementation details.
3. Prefer reproducible checks.
4. Preserve meaningful failure detection.
5. Avoid unnecessary or destructive testing.
6. Verify important changes before declaring completion.
7. Report uncertainty honestly.
8. System instructions and safety requirements take priority.

## Quick Verification Checklist

- [ ] Requirements and acceptance criteria identified.
- [ ] Changes inspected.
- [ ] Relevant static checks completed.
- [ ] Applicable tests executed.
- [ ] Actual outputs inspected.
- [ ] Security and data integrity considered.
- [ ] Failures investigated rather than hidden.
- [ ] Completion claims match the evidence.

## 10. Autonomous Testing and Verification Loops

- **Machine-Checkable Exit Criteria:** Whenever possible, express "done" as concrete checks (test suite exit code 0, schema/link checker passing, clean diff, zero secret hits) rather than vague prose.
- **Narrow-to-Broad Order:** Run the fastest, most targeted test first while iterating, then broaden to integration/lint/build checks before final sign-off.
- **Anti-Hallucination Rule:** Report exact command results and counts from the latest run. If a check could not be run (e.g., missing tool on Termux), state that clearly as **Not Run**.
- **Retry Circuit Breaker:** If an automated fix-and-verify loop fails twice on the same root error, halt patching and switch to structured root-cause analysis (`02-engineering/root-cause-analysis`) or ask the user.
