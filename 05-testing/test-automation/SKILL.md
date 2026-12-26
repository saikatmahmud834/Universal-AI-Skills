---
name: test-automation
description: Build maintainable automated test workflows with deterministic execution, safe test data, clear reporting, and reliable CI integration.
---

# Test Automation

## 1. Automation Strategy
- Identify repetitive and high-value test scenarios.
- Choose suitable tools for the application and test layer.
- Prefer automation that provides reliable feedback.
- Avoid automating unstable workflows prematurely.

## 2. Framework Design
- Follow established project conventions.
- Separate test logic, fixtures, and configuration.
- Reuse helpers without creating unnecessary abstractions.
- Keep tests readable and independently understandable.

## 3. Test Data
- Use synthetic or dedicated test data.
- Avoid production credentials and personal information.
- Isolate test accounts and databases.
- Clean up temporary resources safely.
- Make test setup repeatable.

## 4. Deterministic Execution
- Avoid arbitrary sleeps.
- Control clocks, randomness, and external responses when necessary.
- Isolate shared state.
- Make tests independent of execution order.
- Investigate flaky tests instead of repeatedly rerunning them without diagnosis.

## 5. CI Integration
- Run appropriate tests on pull requests.
- Separate fast feedback checks from longer test suites.
- Preserve failure logs without exposing secrets.
- Use explicit timeouts and controlled concurrency.
- Fail required checks when mandatory tests fail or are skipped.

## 6. Failure Handling
- Identify the first meaningful failure.
- Distinguish test defects from application defects.
- Preserve diagnostic evidence.
- Fix the root cause with minimal changes.
- Never suppress failures to make automation appear successful.

## 7. Maintenance
- Remove obsolete tests only with justification.
- Update tests when requirements change.
- Review test dependencies and framework versions.
- Keep automation compatible with supported environments.

## 8. Security
- Restrict CI permissions.
- Store test credentials securely.
- Avoid executing untrusted scripts with privileged credentials.
- Redact secrets from reports and artifacts.

## 9. Reporting
Report automated scenarios, environment, execution status, failures, flaky behavior, and unverified areas.

## Core Rule
Automate valuable checks without sacrificing determinism, security, or diagnostic quality.
