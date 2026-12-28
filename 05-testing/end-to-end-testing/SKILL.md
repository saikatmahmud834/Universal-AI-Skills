---
name: end-to-end-testing
description: Validate complete user journeys across application interfaces, services, persistence, and external integrations.
---

# End-to-End Testing

## When to Use
When verifying critical user journeys across UI, API, and DB in a browser/device harness.

## 1. Objective
Verify that complete user workflows behave as expected from entry point to final outcome.

## 2. Define User Journeys
- Identify critical user workflows.
- Define expected starting conditions and final states.
- Include important success and failure paths.
- Prioritize workflows based on user impact.

## 3. Environment Preparation
- Use dedicated test environments.
- Use synthetic accounts and data.
- Control external dependencies where possible.
- Avoid production credentials and personal data.
- Ensure test environments can be reset safely.

## 4. Test Execution
- Exercise workflows through realistic interfaces.
- Verify visible state and persisted outcomes.
- Validate navigation and transitions.
- Check loading, empty, error, and success states.
- Verify permissions and authentication boundaries.

## 5. Reliability
- Avoid arbitrary timing delays.
- Prefer explicit state and condition waits.
- Make test setup and cleanup repeatable.
- Prevent tests from depending on execution order.
- Handle external service instability explicitly.

## 6. Coverage
Prioritize:
- Registration and authentication.
- Critical transactions.
- Data creation and retrieval.
- File upload and download.
- Background processing.
- Recovery and cancellation.
- Logout and access revocation.

Use only workflows relevant to the application.

## 7. Failure Diagnosis
- Identify the first failed user action or assertion.
- Capture safe diagnostic logs and screenshots where useful.
- Trace the failure across application and service boundaries.
- Separate environment failures from product defects.

## 8. Safe Repair
- Fix only the verified defect.
- Preserve unrelated working functionality.
- Do not weaken user-journey assertions to force a pass.
- Re-run the original scenario after correction.

## Anti-Patterns & Common Mistakes
- Hard `sleep(5000)` waits causing flaky CI runs.
- Duplicating 100 unit checks as slow brittle E2E specs.

## Worked Example
Flow: signup -> add item -> mock payment success -> verify order row + confirmation email state; use `data-testid` selectors.

## 9. Verification Report
Record test environment, user journey, steps, expected and actual results, evidence, and unresolved limitations.

## Core Rule
Validate complete user-visible workflows, not just isolated functions, and report only observed outcomes.
