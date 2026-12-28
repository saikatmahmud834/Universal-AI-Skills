# Universal-AI-Skills Bundle: Engineering, Android, Security & Testing (Part 3/7)

> Auto-generated copyright-safe bundle. Contains 5 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `02-engineering/surgical-code-repair/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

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

---

## Skill: `02-engineering/tdd/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Test-Driven Development (TDD)

## When to Use
When driving implementation via tight Red -> Green -> Refactor loops with fast, behavior-focused tests.

## 1. Core Principle
Use tests to define expected behavior before implementing the corresponding functionality.

## 2. Red-Green-Refactor
1. Red: Write a focused test that demonstrates the missing or incorrect behavior.
2. Green: Implement the smallest change that makes the test pass.
3. Refactor: Improve the implementation without changing verified behavior.
4. Repeat for the next requirement.

Never claim a test failed or passed unless it was actually executed.

## 3. Understand Requirements
- Identify expected inputs, outputs, and side effects.
- Define normal, boundary, and failure cases.
- Clarify ambiguous requirements before encoding assumptions.
- Identify compatibility and security constraints.

## 4. Test Design
- Test observable behavior rather than private implementation details.
- Include meaningful edge cases and invalid inputs.
- Keep tests deterministic and isolated.
- Use descriptive names and clear assertions.
- Avoid unnecessary mocking.
- Test security-sensitive behavior explicitly.

## 5. Implementation
- Write only enough production code to satisfy the current test.
- Avoid speculative features and premature abstractions.
- Preserve existing APIs and working functionality.
- Keep changes focused and reviewable.

## 6. Refactoring
- Refactor only after relevant tests pass.
- Preserve the behavior established by tests.
- Remove duplication when justified.
- Avoid unrelated cleanup and large rewrites.

## 7. Existing Projects
- Inspect existing test frameworks and conventions first.
- Do not replace a test framework without justification.
- Add tests around existing behavior before risky changes.
- Never delete or weaken a failing test merely to obtain a passing build.

## Anti-Patterns & Common Mistakes
- Writing tests *after* code that merely mirror buggy logic.
- Skipping the Red failure check (risks always-passing tests).

## Worked Example
Cycle: 1) Red test `rejects expired token` -> 2) minimal check -> Green -> 3) clean helper -> re-run suite green.

## 8. Verification
- Run the focused test first.
- Run relevant regression tests.
- Run lint, static analysis, and build checks when applicable.
- Report skipped tests and environmental blockers honestly.

## 9. Final Report
Describe the behavior tested, tests added, implementation changed, commands executed, actual results, and remaining limitations.

## Core Rule
Test the behavior, implement the smallest solution, and refactor only while preserving verified results.

## 10. Agent-Assisted TDD Safeguards

- **Confirm Failure Reason:** In the Red step, inspect the actual failure message to prove the test fails for the *missing behavior*—not because of a typo, missing import, or broken fixture.
- **Do Not Mock Away the Unit:** Avoid over-mocking internal logic until tests merely assert mock wiring. Test observable contracts and real invariants.
- **Bug-Fix Lock-In:** When fixing a bug, keep the new regression test proving it fails before the patch and passes after.
- **Deterministic & Fast Tests:** Eliminate wall-clock sleeps, live network calls, random ordering, and shared mutable global state from unit tests so AI loops can re-run them reliably.

---

## Skill: `03-android/android-performance/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Android Performance Optimization

## When to Use
When profiling startup time, frame jank, Compose recomposition, memory leaks, battery drain, or APK size.

## 1. Measure First
- Identify the actual performance complaint.
- Establish a baseline before changing code.
- Use Android Studio Profiler, Perfetto, Macrobenchmark, or appropriate tools.
- Record device, Android version, build type, and test conditions.
- Do not optimize based on guesses alone.

## 2. Startup Performance
- Minimize unnecessary application initialization.
- Defer nonessential work.
- Avoid blocking the main thread.
- Inspect dependency initialization and startup operations.
- Measure cold and warm startup separately.

## 3. UI and Rendering
- Investigate slow frames and jank.
- Avoid expensive main-thread operations.
- Reduce unnecessary layout and recomposition work.
- Optimize images and large lists.
- Use appropriate background processing.

## 4. Memory Management
- Inspect heap usage and allocation patterns.
- Detect activity, context, and listener leaks.
- Release resources appropriately.
- Avoid unnecessary object retention.
- Test large media and data workloads.

## 5. Networking
- Avoid duplicate requests.
- Use appropriate caching and connection reuse.
- Apply timeouts and cancellation.
- Handle poor connectivity gracefully.
- Avoid loading large responses unnecessarily.

## 6. Storage and Database
- Avoid synchronous disk operations on the main thread.
- Use efficient database queries.
- Avoid repeated unnecessary file reads and writes.
- Handle large files with streaming where appropriate.
- Check storage pressure and cleanup behavior.

## 7. Battery and Background Work
- Reduce unnecessary wakeups and polling.
- Use WorkManager for appropriate deferrable tasks.
- Respect platform background restrictions.
- Stop unnecessary work when it is no longer needed.

## 8. Build and App Size
- Inspect APK and App Bundle contents.
- Remove genuinely unused resources and dependencies.
- Use R8 and resource shrinking appropriately.
- Evaluate ABI splits and native library size.
- Verify release behavior after optimization.
- Never remove required functionality just to reduce size.

## 9. Optimization Safety
- Make one measurable change at a time.
- Preserve correctness, compatibility, and security.
- Compare results against the baseline.
- Avoid speculative micro-optimizations.
- Keep unrelated working code untouched.

## 10. Final Report
Report baseline, tools, measured improvements, changed files, test results, device conditions, and remaining bottlenecks.

## Core Rule
Measure, identify the bottleneck, make a targeted optimization, and measure again.

## Anti-Patterns & Common Mistakes
- Optimizing debug builds instead of minified R8 release builds.
- Doing DB/JSON/disk work directly on the UI main thread.

## Worked Example
Fix loop: capture Macrobenchmark/Profiler baseline -> isolate main-thread IO or unstable list keys -> re-measure on release build.

## Verification Checklist
- [ ] Scope, threat/runtime constraints, and verification method are explicit.
- [ ] High-risk failure paths, auth/edge cases, and rollback notes are covered.
- [ ] Claims distinguish inspected/tested proof from unverified assumptions.

---

## Skill: `03-android/android-security/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Android Security

## When to Use
When hardening manifests, exported components, WebViews, TLS/network config, Keystore storage, and backups.

## 1. Security Baseline
- Follow current Android platform security guidance.
- Inspect minSdk, targetSdk, compileSdk, and supported device requirements.
- Understand the app architecture and threat model.
- Apply least privilege.
- Avoid collecting or retaining unnecessary sensitive data.

## 2. Secrets and Signing
- Never hardcode API keys, passwords, tokens, or signing credentials.
- Keep keystores and private keys outside source control.
- Use secure CI secret storage for release signing.
- Exclude sensitive files through repository rules.
- Scan changes and Git history for exposed credentials.
- Rotate any credential confirmed exposed.
- Never print secret values in logs.

## 3. Android Components
- Export components only when required.
- Protect sensitive activities, services, receivers, and providers.
- Validate intents and incoming extras.
- Use explicit intents where appropriate.
- Apply appropriate permissions and component access restrictions.
- Review deep links and app links for unsafe input.

## 4. Storage and Data Protection
- Use internal app storage for private data.
- Apply appropriate encryption for sensitive stored information.
- Use Android Keystore for cryptographic key protection.
- Avoid unsafe external storage access.
- Protect backups and exported files.
- Do not log personal data or credentials.

## 5. Network Security
- Prefer HTTPS.
- Validate server certificates normally; never disable certificate validation.
- Avoid trusting arbitrary user-provided URLs.
- Protect against SSRF, unsafe redirects, and private-network access where relevant.
- Configure cleartext traffic restrictions.
- Apply safe WebView settings.
- Do not expose JavaScript bridges to untrusted content without strict controls.

## 6. Authentication and Authorization
- Validate identity and permissions at the appropriate trust boundary.
- Do not treat client-side checks as server-side authorization.
- Handle tokens securely.
- Apply safe session expiration and logout behavior.
- Avoid leaking authentication details through logs or errors.

## 7. Dependencies and Build
- Review third-party libraries and update security-sensitive dependencies.
- Avoid untrusted repositories and unknown binary artifacts.
- Inspect manifest permissions and exported components.
- Keep debug-only functionality out of production builds.
- Secure CI workflows and release artifacts.

## 8. Security Testing
- Test authorization boundaries.
- Test malformed and hostile input.
- Test deep links, file handling, WebViews, and network failures.
- Review backup, storage, and permission behavior.
- Use static analysis and dependency scanning where available.

## 9. Safe Remediation
- Fix the exact vulnerability with the smallest effective change.
- Preserve unrelated functionality.
- Do not weaken security controls to make tests pass.
- Verify the fix and relevant regression behavior.

## 10. Reporting
Report findings, severity, affected components, evidence, remediation, verification, and unresolved risks. Redact all sensitive values.

## Core Rule
Apply least privilege, protect secrets, validate trust boundaries, and verify security controls rather than assuming they work.

## Anti-Patterns & Common Mistakes
- Embedding server API secrets inside `BuildConfig` or strings.
- Shipping `allowBackup='true'` with sensitive auth tokens.

## Worked Example
Manifest check: `android:exported='false'` unless intent needed; Keystore-backed prefs; disable cleartext & JS bridge unless scoped.

## Verification Checklist
- [ ] Scope, threat/runtime constraints, and verification method are explicit.
- [ ] High-risk failure paths, auth/edge cases, and rollback notes are covered.
- [ ] Claims distinguish inspected/tested proof from unverified assumptions.

---

## Skill: `03-android/android-testing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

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
