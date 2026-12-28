---
name: test-coverage-quality-gates
description: Measure meaningful test coverage and enforce reliable quality gates without rewarding superficial tests or hiding failures.
---

# Test Coverage and Quality Gates

## When to Use
When setting meaningful coverage thresholds, mutation/branch checks, and fail-closed merge gates.

## 1. Coverage Purpose
- Use coverage to identify untested code.
- Treat coverage as a diagnostic measure, not proof of correctness.
- Review important behavior and risk areas beyond percentages.
- Consider branch and condition coverage where appropriate.

## 2. Coverage Measurement
- Use maintained tools compatible with the project.
- Measure the relevant modules and source sets.
- Exclude generated code only with documented justification.
- Keep baseline and new-change coverage distinguishable.
- Report the tool and measurement scope.

## 3. Meaningful Tests
- Test critical business behavior.
- Include error paths and boundary conditions.
- Test security-sensitive decisions.
- Verify regression scenarios.
- Avoid tests written solely to increase coverage.

## Anti-Patterns & Common Mistakes
- Chasing 100% line coverage with assertion-free smoke tests.
- Allowing CI to pass green when test commands silently fail.

## Worked Example
Gate: changed-file branch coverage >= 80%, 100% critical auth/payment tests pass, zero unreviewed skipped tests.

## 4. Quality Gates
Define clear rules for:
- Required tests passing.
- Lint and static analysis.
- Type and build validation.
- Security scanning.
- Dependency vulnerability checks.
- Coverage thresholds where justified.

## 5. CI Enforcement
- Run mandatory checks on relevant changes.
- Protect main with required status checks.
- Fail closed when a required check fails or is skipped.
- Do not treat missing results as successful.
- Verify branch protection settings rather than assuming enforcement.

## 6. Threshold Management
- Set realistic thresholds based on project maturity.
- Avoid arbitrary high thresholds that encourage meaningless tests.
- Increase thresholds gradually when justified.
- Document approved exceptions and their review dates.

## 7. Failure Management
- Investigate the first failed gate.
- Fix the actual cause.
- Preserve existing tests and assertions.
- Do not disable or weaken gates merely to obtain a passing status.

## 8. Reporting
Include coverage scope, metric, threshold, actual result, failed gates, exceptions, and remaining risks.

## Core Rule
Use coverage to guide testing and quality gates to enforce verified engineering standards.
