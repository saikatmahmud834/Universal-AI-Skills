---
name: android-testing
description: Plan and execute Android unit, instrumented, UI, lifecycle, compatibility, and release verification tests.
---

# Android Testing

## When to Use
When writing JVM unit, Coroutines/Flow, Room, Compose UI, and instrumented tests on Android.

## 1. Understand the Test Target
- Identify the affected feature and expected behavior.
- Inspect existing test structure and Gradle configuration.
- Identify supported Android versions and device constraints.
- Choose the narrowest test type that can verify the behavior.

## 2. Unit Tests
- Test business logic independently of Android UI where possible.
- Cover normal, boundary, and invalid inputs.
- Verify error handling and state transitions.
- Keep tests deterministic.
- Avoid unnecessary mocks and fragile implementation-specific assertions.

## 3. Instrumented Tests
- Use instrumented tests when actual Android framework behavior matters.
- Verify database, filesystem, permissions, lifecycle, and platform integration.
- Clean up test data and temporary resources.
- Avoid depending on real user accounts or production services.

## 4. UI Tests
- Test critical user journeys.
- Verify loading, success, empty, and error states.
- Check navigation, accessibility, and interaction behavior.
- Avoid brittle tests based only on screen coordinates or timing assumptions.

## 5. Lifecycle and Background Work
- Test activity and process recreation where relevant.
- Verify cancellation and retry behavior.
- Test WorkManager constraints and scheduling.
- Check state restoration and resource cleanup.

## 6. Compatibility
- Test the declared minimum and important supported Android versions.
- Check behavior across screen sizes and configurations.
- Verify runtime permission changes.
- Test network and storage restrictions across platform versions.
- Do not claim compatibility with devices that were not tested.

## 7. Performance and Reliability
- Check startup, scrolling, memory, and background execution where relevant.
- Detect leaks and excessive resource usage.
- Test large inputs and interrupted operations.
- Verify behavior under poor connectivity and storage pressure.

## 8. Test Execution
- Run focused tests first.
- Run broader regression tests after the fix.
- Run lint and build checks.
- Record exact commands and results.
- Separate failed tests from tests that could not run due to environment limitations.

## Anti-Patterns & Common Mistakes
- Relying on `Thread.sleep` inside flaky UI tests.
- Testing everything on slow emulators instead of fast JVM unit tests.

## Worked Example
ViewModel test: inject `StandardTestDispatcher` + fake repo -> assert `UiState.Loading -> UiState.Success` via Turbine/assertions.

## 9. Test Quality
- Do not delete tests to make a build pass.
- Do not weaken assertions without justification.
- Avoid arbitrary sleeps and nondeterministic dependencies.
- Keep test fixtures isolated and maintainable.

## 10. Final Report
List test types, devices or API levels actually used, commands executed, pass/fail counts where available, and remaining untested areas.

## Core Rule
Test real behavior on the appropriate layer and platform. Report only results supported by execution evidence.
