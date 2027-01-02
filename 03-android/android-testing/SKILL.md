---
name: "android-testing"
description: "Build fast, flake-free Android test suites across JVM unit tests (Coroutines/Flow/ViewModel), Room migrations, and Compose UI semantics without Thread.sleep."
license: "MIT"
---

# Android Testing Strategy & Deterministic Suites

## When to Use
- Writing or fixing Android unit tests, ViewModel/Flow tests, Room DAO/migration tests, or Compose UI tests.
- Eliminating flaky instrumented tests or setting up fast CI/Termux test pyramids.

## When Not to Use
- Non-Android web/API testing (use unit-testing or api-testing).

## Purpose
Catch Android regressions fast and deterministically via JVM unit tests, controlled Coroutine dispatchers/Turbine, and lean semantic UI tests.

## Decision Rules
- **If** Testing domain logic, ViewModels, repos, or mappers -> **Then** Run as fast JVM unit tests (src/test/) with injected dispatchers, runTest, and lightweight fakes—skip slow emulators.
- **If** Testing Kotlin Flows or ViewModel UiState -> **Then** Use StandardTestDispatcher + runTest + Turbine test {}—NEVER use Thread.sleep().
- **If** Testing Compose UI -> **Then** Query by accessible semantics (onNodeWithContentDescription, onNodeWithText, stable testTag) and Compose idling.
- **If** Bumping Room DB version -> **Then** ALWAYS write MigrationTestHelper tests against exported schema JSONs (vN -> vN+1).
- **If** Running on Termux without emulator -> **Then** Run ./gradlew :app:testDebugUnitTest and report connectedDebugAndroidTest honestly as NOT RUN.

## Workflow
1. 1. Pick Fastest Layer: JVM Unit (70-80%) -> Room/Robolectric Integration (15-20%) -> Focused Compose Smoke (5-10%).
2. 2. Inject Dependencies: CoroutineDispatcher, Clock, and Repo interfaces.
3. 3. Assert Behavior: Loading -> Success/Error states, edge inputs, config survival, accessibility semantics.
4. 4. Remove Flakes: Replace Thread.sleep() and wall-clock checks with advanceUntilIdle().
5. 5. Run & Report Honestly: Separate JVM PASS from Instrumented NOT RUN.

## Output Contract
- **android_test_suite:**
  - JVM Unit Tests (Domain + ViewModel)
  - Room Migration / Compose Semantics Tests
  - Exact Gradle PASS/FAIL/NOT RUN Output

## Failure Recovery
- **Failure:** Coroutine test hangs or misses StateFlow emission -> **Recovery:** Confirm MainDispatcherRule is installed, call advanceUntilIdle(), and launch infinite collectors in backgroundScope.

## Anti-Patterns
- Using Thread.sleep(2000) to wait for coroutines or UI.
- Hardcoding Dispatchers.IO/Main inside ViewModels.
- Skipping Room migration tests on DB version bumps.

## Worked Example
- **scenario:** Deterministic ViewModel Flow test.
- **pattern:** MainDispatcherRule(StandardTestDispatcher()) + FakeNoteRepo -> inside runTest collect uiState with Turbine -> assert Loading -> call load() -> assert Success -> PASS in <1s on JVM.

## Auto-Switch Triggers (Load Next Skill When)
- If Driving implementation with Red-Green-Refactor -> load `tdd`
- If Testing Room SQLite migrations -> load `room-database`
- If Designing testable stateless Compose screens -> load `jetpack-compose`

## Verification Checklist
- [ ] Domain and ViewModels tested on fast JVM with injected dispatchers.
- [ ] Zero Thread.sleep() or flaky wall-clock dependencies.
- [ ] Room bumps verified with MigrationTestHelper.
- [ ] Compose tests assert accessible semantics; Gradle results reported truthfully.
