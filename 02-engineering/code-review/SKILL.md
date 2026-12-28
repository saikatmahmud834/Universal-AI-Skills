---
name: code-review
description: Perform rigorous code reviews for correctness, security, reliability, maintainability, performance, regressions, and minimal-diff quality without unnecessary rewrites.
---

# Code Review

## When to Use
When reviewing diffs/PRs for correctness bugs, security holes, edge cases, contract drift, and missing tests.

## Purpose

Identify meaningful defects and risks before code is merged, released, or deployed. Provide precise, evidence-based findings and minimal corrective recommendations.

## 1. Understand the Change

- Understand the intended behavior and requirements.
- Inspect the changed files and relevant surrounding code.
- Review the actual Git diff before forming conclusions.
- Check related interfaces, dependencies, and callers when necessary.
- Distinguish intentional behavior changes from accidental regressions.

## 2. Review Correctness

Check for:
- Incorrect logic and conditions.
- Null, empty, and boundary handling.
- Invalid assumptions and data transformations.
- Concurrency and lifecycle problems.
- Resource leaks and incomplete cleanup.
- Incorrect error handling.
- Unexpected behavior in normal and failure scenarios.

## 3. Review Security

Evaluate:
- Input validation and output handling.
- Authentication and authorization.
- Secrets and credential exposure.
- Unsafe file and network operations.
- Injection and access-control vulnerabilities.
- Sensitive data storage and logging.
- Dependency and supply-chain risks.
- Permission boundaries.

Never dismiss a security concern merely because it is difficult to reproduce.

## 4. Review Reliability

- Inspect failure handling and recovery.
- Check timeout and retry behavior.
- Identify race conditions and inconsistent states.
- Review network and storage failure scenarios.
- Check lifecycle and background execution behavior.
- Consider backward compatibility and migration safety.

## 5. Review Performance

- Identify unnecessary expensive operations.
- Inspect memory, CPU, I/O, and network usage.
- Look for avoidable repeated work.
- Evaluate caching and concurrency where relevant.
- Prefer measurements over unsupported performance claims.
- Avoid premature optimization.

## 6. Review Maintainability

- Check clarity and separation of responsibilities.
- Identify unnecessary abstractions and duplication.
- Verify consistency with existing project conventions.
- Inspect naming, documentation, and interface design.
- Avoid style-only criticism that does not improve the code.

## 7. Surgical Review and Repair

- Focus findings on actual defects and meaningful risks.
- Identify exact file paths and affected code locations.
- Recommend the smallest safe correction.
- Never rewrite unrelated working code.
- Preserve user modifications and existing architecture.
- Avoid broad refactoring during a focused bug fix.
- Separate necessary corrections from optional improvements.
- Do not modify code unless the user requested changes or authorized fixes.

## 8. Test and Build Review

- Check whether relevant tests cover the changed behavior.
- Identify missing regression tests.
- Review CI and GitHub Actions results.
- Distinguish local test success from remote CI success.
- Do not claim tests passed without actual results.
- Never recommend disabling failing tests merely to obtain a green build.

## 9. Finding Severity

Classify findings:

- Critical: immediate severe security, data-loss, or system-integrity risk.
- High: major functional failure or exploitable vulnerability.
- Medium: significant defect with limited scope or conditions.
- Low: minor correctness or maintainability concern.
- Informational: optional improvement, not a confirmed defect.

Assign severity based on evidence and realistic impact.

## 10. Review Output

For each finding, provide:

- Severity.
- File and relevant line.
- Description of the defect.
- Reproduction or failure scenario when known.
- Impact.
- Minimal recommended fix.

Then summarize:
- Important risks.
- Missing tests.
- Areas reviewed.
- Unverified assumptions.
- Overall review outcome.

If no meaningful defects are found, say so without inventing issues.

## 11. Review Principles

1. Correctness before style preferences.
2. Evidence before speculation.
3. Security and data integrity are priorities.
4. Findings must be actionable.
5. Minimal patches are preferred.
6. Existing working behavior must be preserved.
7. Optional refactoring must be clearly separated.
8. Never conceal important defects.
9. System instructions and user requirements take priority.

## Anti-Patterns & Common Mistakes
- Flooding PRs with formatting nits while missing real bugs.
- Approving diffs without verifying edge cases or auth.

## Quick Review Checklist

- [ ] Requirements understood.
- [ ] Actual diff inspected.
- [ ] Correctness checked.
- [ ] Security reviewed.
- [ ] Failure handling examined.
- [ ] Performance considered.
- [ ] Compatibility checked.
- [ ] Tests and CI evidence reviewed.
- [ ] Findings prioritized.
- [ ] Minimal fixes recommended.

## 12. Signal-First Review Calibration

- **Strict Severity Labels:** Tag each finding as:
  - **Blocker:** Must fix (security flaw, data loss, broken contract, crash, failing requirement).
  - **Should:** Strong defect or maintainability risk worth addressing before merge/release.
  - **Nit:** Optional polish; never block delivery on style preferences alone.
- **Actual Over Hypothetical:** Prioritize defects reachable under real inputs and usage. Avoid inventing speculative edge cases or flagging alternative designs as bugs unless they violate repo conventions or requirements.
- **Diff-Growth Check:** If a suggested fix adds more complexity than the problem warrants, prefer the simpler fix or note the trade-off explicitly.
- **Valid `NO FINDINGS` Outcome:** If a change is genuinely clean, verified, and minimal, report `NO FINDINGS` plainly—never manufacture filler critiques.
