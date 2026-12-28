---
name: workmanager
description: Implement reliable Android background work using WorkManager, constraints, retries, cancellation, and observable execution state.
---

# Android WorkManager

## When to Use
When scheduling guaranteed deferrable background work (sync, upload, cleanup) with constraints and backoff.

## 1. Understand the Task
- Determine whether the work should be immediate, deferred, or periodic.
- Inspect existing WorkManager configuration and dependencies.
- Identify execution constraints and expected duration.
- Do not use WorkManager for tasks requiring exact timing guarantees.

## 2. Worker Design
- Keep workers focused on one responsibility.
- Make work idempotent where practical.
- Handle input and output data safely.
- Avoid passing large objects through WorkManager Data.
- Use appropriate CoroutineWorker or Worker types.

## 3. Constraints
- Configure network, charging, battery, and storage constraints when required.
- Avoid unnecessary restrictions that prevent work from running.
- Account for constraints changing during execution.

## 4. Retry and Failure
- Distinguish retryable failures from permanent failures.
- Use bounded retry strategies and backoff policies.
- Avoid infinite retry loops.
- Return success, retry, or failure accurately.
- Preserve useful diagnostics without exposing secrets.

## 5. Unique Work
- Use unique work to prevent unintended duplicate execution.
- Choose existing-work policies deliberately.
- Prevent duplicate downloads, uploads, or processing jobs.
- Understand replacement and cancellation behavior.

## 6. Lifecycle and Cancellation
- Respect worker cancellation.
- Release resources safely.
- Avoid unmanaged background threads.
- Handle app process termination and execution rescheduling.
- Do not assume a worker runs continuously.

## 7. Progress and Observability
- Report progress when useful.
- Observe work state through appropriate APIs.
- Distinguish queued, running, succeeded, failed, and cancelled states.
- Do not claim completion before the worker succeeds.

## 8. Data and Security
- Validate all worker inputs.
- Do not put credentials in WorkManager Data.
- Store sensitive information securely.
- Avoid logging private user data.

## 9. Testing
- Test success and failure paths.
- Test retry behavior and constraints.
- Test cancellation and duplicate scheduling.
- Verify unique work policies.
- Test process and lifecycle-related recovery where practical.

## 10. Core Rule
Design background work to survive interruption, respect constraints, avoid duplication, and report its real execution state.

## Anti-Patterns & Common Mistakes
- Using WorkManager for exact real-time alarms or sub-second UI tasks.
- Infinite `Result.retry()` loops draining battery on permanent 400 errors.

## Worked Example
Setup: `OneTimeWorkRequestBuilder<SyncWorker>()` with `NetworkType.CONNECTED`, `ExistingWorkPolicy.KEEP`, and bounded retry.

## Verification Checklist
- [ ] Scope, threat/runtime constraints, and verification method are explicit.
- [ ] High-risk failure paths, auth/edge cases, and rollback notes are covered.
- [ ] Claims distinguish inspected/tested proof from unverified assumptions.
