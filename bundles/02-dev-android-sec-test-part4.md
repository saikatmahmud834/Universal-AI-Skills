# Universal-AI-Skills Bundle: Engineering, Android, Security & Testing (Part 4/7)

> Auto-generated copyright-safe bundle. Contains 6 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `03-android/jetpack-compose/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Jetpack Compose

## When to Use
When building reactive Compose UIs with clean state hoisting, stable keys, accessibility, and side-effect hygiene.

## 1. Project Inspection
- Inspect Compose, Kotlin, AGP, and dependency versions.
- Follow the existing UI architecture and design system.
- Check existing navigation, state management, and theme conventions.
- Do not introduce incompatible APIs.

## 2. Composable Design
- Keep composables focused and reusable.
- Separate UI rendering from business logic.
- Use meaningful names and stable parameters.
- Avoid oversized composables with unrelated responsibilities.
- Use previews where practical.

## 3. State Management
- Keep state as close as practical to where it is used.
- Hoist state when multiple components need to share it.
- Use remember and rememberSaveable appropriately.
- Avoid unnecessary mutable global state.
- Handle configuration changes and process recreation.

## 4. Recomposition and Performance
- Understand Compose stability and recomposition.
- Avoid unnecessary state reads and unstable parameters.
- Use stable keys in lazy lists.
- Avoid expensive calculations inside frequently recomposed UI.
- Use derivedStateOf only when it provides a real benefit.
- Measure before applying complex optimizations.

## 5. Side Effects
- Use LaunchedEffect, DisposableEffect, and SideEffect according to their intended lifecycle.
- Choose effect keys carefully.
- Cancel obsolete work.
- Avoid launching uncontrolled coroutines from composables.
- Never perform blocking operations on the main thread.

## 6. Navigation
- Follow the existing navigation architecture.
- Pass minimal navigation arguments.
- Handle back navigation and restored state.
- Avoid placing sensitive data in navigation routes.

## 7. Accessibility
- Provide meaningful descriptions for important interactive elements.
- Support screen readers and appropriate touch targets.
- Preserve contrast and readable text.
- Avoid communicating information through color alone.

## 8. UI Testing
- Test important user interactions and visible states.
- Verify loading, empty, error, and success states.
- Use semantic selectors where possible.
- Avoid brittle tests based on screen coordinates.

## 9. Safe Changes
- Preserve existing visual behavior unless redesign is requested.
- Avoid rewriting unrelated screens.
- Maintain compatibility with existing themes and components.
- Test affected screens after changes.

## 10. Core Rule
Build declarative, accessible, lifecycle-aware interfaces with predictable state and measured performance.

## Anti-Patterns & Common Mistakes
- Mutating state or firing network calls directly inside composable body.
- Passing mutable unstable collections causing full-screen recomposition.

## Worked Example
Pattern: hoist `state` + callbacks to stateless composable; pass `key = { it.id }` in `LazyColumn`; run events in `LaunchedEffect`.

## Verification Checklist
- [ ] Scope, threat/runtime constraints, and verification method are explicit.
- [ ] High-risk failure paths, auth/edge cases, and rollback notes are covered.
- [ ] Claims distinguish inspected/tested proof from unverified assumptions.

---

## Skill: `03-android/kotlin/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Kotlin Development

## When to Use
When writing idiomatic Kotlin with null safety, sealed states, value classes, and structured coroutines/Flow.

## 1. Understand the Project
- Inspect Kotlin and Gradle versions.
- Follow existing architecture and code conventions.
- Check module boundaries and public APIs.
- Preserve compatibility requirements.
- Avoid introducing language or library features unsupported by the project toolchain.

## 2. Idiomatic Kotlin
- Prefer clear, expressive code over clever shortcuts.
- Use val by default and var only when mutation is necessary.
- Use appropriate data classes, sealed types, and enums.
- Keep functions focused and reasonably small.
- Prefer standard library features when they improve clarity.
- Avoid unnecessary extension functions and abstractions.

## 3. Null Safety and Types
- Model nullable values explicitly.
- Avoid unnecessary !! assertions.
- Validate external input at system boundaries.
- Use meaningful domain types where they prevent invalid states.
- Avoid unsafe casts and unchecked assumptions.

## 4. Coroutines and Concurrency
- Use structured concurrency.
- Respect coroutine cancellation.
- Avoid GlobalScope and unmanaged background jobs.
- Choose dispatchers according to the work being performed.
- Do not block the main thread.
- Handle exceptions at appropriate boundaries.
- Avoid swallowing CancellationException.
- Protect shared mutable state appropriately.

## 5. Error Handling
- Represent expected failures clearly.
- Do not use exceptions as routine control flow.
- Preserve useful error context without exposing secrets.
- Avoid empty catch blocks.
- Ensure resources are closed safely.

## 6. Collections and Performance
- Choose suitable collection types.
- Avoid unnecessary allocations and repeated transformations in hot paths.
- Use sequences only when they provide a real benefit.
- Measure performance before making speculative optimizations.

## 7. API and Architecture
- Keep interfaces explicit and stable.
- Prefer composition where appropriate.
- Separate platform concerns from business logic.
- Avoid unnecessary global state.
- Preserve existing contracts unless a change is requested.

## 8. Testing
- Test normal, boundary, and failure cases.
- Test coroutine behavior with appropriate test utilities.
- Verify cancellation and concurrency behavior.
- Keep tests deterministic.
- Run relevant project checks after modifications.

## 9. Safe Changes
- Inspect existing callers before changing signatures.
- Make the smallest safe patch.
- Preserve working code and user modifications.
- Avoid rewriting entire files for localized defects.
- Do not add dependencies without a clear need.

## 10. Final Report
Describe the Kotlin changes, compatibility considerations, tests executed, actual results, and remaining risks.

## Core Rule
Write clear, type-safe Kotlin. Respect structured concurrency, preserve contracts, and verify behavior.

## Anti-Patterns & Common Mistakes
- Spamming `!!` non-null assertions or `GlobalScope.launch`.
- Swallowing `CancellationException` inside generic `catch (e: Exception)`.

## Worked Example
State model: `sealed interface UiState { data object Loading; data class Ready(val items: List<Item>); data class Error(val msg: String) }`.

## Verification Checklist
- [ ] Scope, threat/runtime constraints, and verification method are explicit.
- [ ] High-risk failure paths, auth/edge cases, and rollback notes are covered.
- [ ] Claims distinguish inspected/tested proof from unverified assumptions.

---

## Skill: `03-android/room-database/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Room Database

## When to Use
When modeling Room entities, DAOs, Flow queries, transactions, indexes, and tested schema migrations.

## 1. Inspect Existing Database
- Inspect Room and SQLite versions.
- Review entities, DAOs, database configuration, and migrations.
- Understand existing schema and stored user data.
- Check destructive migration settings.
- Never assume the database can safely be recreated.

## 2. Entity Design
- Define explicit primary keys.
- Use appropriate column types and constraints.
- Add indexes for frequently queried fields when justified.
- Model relationships carefully.
- Avoid storing unnecessary sensitive information.

## 3. DAO Design
- Use clear query methods.
- Prefer parameterized queries.
- Use transactions for logically related operations.
- Handle empty results and nullable values correctly.
- Avoid unnecessary database calls.

## 4. Database Architecture
- Keep database access behind appropriate repository boundaries.
- Avoid accessing the database directly from UI components.
- Use suspend functions or Flow appropriately.
- Respect coroutine cancellation.
- Avoid blocking the main thread.

## 5. Migrations
- Increase database version when the schema changes.
- Provide explicit migrations for existing installations.
- Preserve existing user data.
- Test migrations from every supported historical schema.
- Never use destructive migration as a shortcut for production data.

## 6. Transactions and Consistency
- Use transactions for multi-step updates.
- Prevent partial writes where consistency matters.
- Handle constraint violations.
- Verify relationships and cascading behavior.

## 7. Performance
- Avoid loading unnecessarily large datasets.
- Use pagination when appropriate.
- Inspect query plans for expensive queries.
- Add indexes based on measured query patterns.
- Close or release resources according to lifecycle requirements.

## 8. Security and Privacy
- Do not store passwords or secrets in plaintext.
- Apply encryption when sensitive stored data requires it.
- Protect database backups and exports.
- Avoid logging private database contents.

## 9. Testing
- Test DAO queries and edge cases.
- Test transactions and relationships.
- Test migrations with existing database fixtures.
- Verify persistence across app restarts.
- Test concurrent access where relevant.

## 10. Safe Changes
- Preserve existing data and schema compatibility.
- Make targeted changes.
- Never delete user data without explicit authorization.
- Verify migration and regression behavior.

## Core Rule
Treat local databases as durable user data. Protect schema compatibility, preserve existing records, and test migrations.

## Anti-Patterns & Common Mistakes
- Enabling `fallbackToDestructiveMigration()` on production user data.
- Running queries without indexes or blocking main thread.

## Worked Example
Migration: export schema JSON -> write `Migration(1, 2)` SQL -> verify upgrade path with `MigrationTestHelper` before release.

## Verification Checklist
- [ ] Scope, threat/runtime constraints, and verification method are explicit.
- [ ] High-risk failure paths, auth/edge cases, and rollback notes are covered.
- [ ] Claims distinguish inspected/tested proof from unverified assumptions.

---

## Skill: `03-android/workmanager/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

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

---

## Skill: `04-security/application-security-testing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Application Security Testing

## When to Use
When planning or running authorized SAST/DAST/manual security checks across inputs, authz, sessions, and APIs.

## 1. Scope and Authorization
- Test only systems and applications the user owns or is authorized to assess.
- Define application scope, assets, trust boundaries, and testing limitations.
- Avoid destructive tests against production systems.

## 2. Threat Modeling
- Identify sensitive assets and entry points.
- Map trust boundaries and data flows.
- Consider authentication, authorization, storage, networking, and external dependencies.
- Prioritize realistic threats based on impact and likelihood.

## 3. Static Application Security Testing
- Inspect source code for insecure patterns.
- Use maintained SAST tools where appropriate.
- Review input validation, access control, cryptography, and error handling.
- Investigate findings instead of blindly trusting scanner output.

## 4. Dynamic Security Testing
- Test application behavior in an authorized environment.
- Check authentication and authorization boundaries.
- Test malformed inputs and unexpected states.
- Inspect session handling, file operations, and network behavior.
- Avoid exposing real user data.

## 5. API Security
- Verify authentication and authorization on sensitive endpoints.
- Test object-level and function-level access controls.
- Validate request schemas and input sizes.
- Check rate limiting and abuse protections.
- Prevent sensitive information from appearing in responses.

## 6. Mobile Application Security
- Inspect exported Android components and permissions.
- Review deep links, WebViews, local storage, and backup behavior.
- Verify secure network communication.
- Check debug settings and release configuration.

## 7. Findings and Remediation
- Record affected component, evidence, impact, and severity.
- Separate confirmed vulnerabilities from suspected issues.
- Recommend the smallest effective correction.
- Preserve unrelated working code.
- Never weaken security controls to silence findings.

## Anti-Patterns & Common Mistakes
- Testing unauthorized targets without written scope.
- Reporting scanner noise without verifying exploitability.

## Worked Example
IDOR test: swap `order_id=101` with user B's `102` using user A JWT -> expect `403/404`, zero leaked fields.

## 8. Verification
- Re-test the original finding after remediation.
- Run relevant regression tests.
- Confirm that the vulnerability is no longer reproducible.
- Record any limitations or untested areas.

## Core Rule
Use authorized testing, evidence-based findings, minimal remediation, and repeatable verification.

## 9. Evidence-Based Finding Validation

- **Proof of Reachability:** Record the exact entry point, data flow, precondition, and affected boundary for every reported vulnerability.
- **Filter False Positives:** Distinguish safe defaults, test-only fixtures, and dead code from production-reachable flaws before raising blocker findings.
- **Isolated Testing Only:** Never run untrusted exploit payloads or third-party scanners directly against production systems or host machines containing real secrets.
- **Boundary & Negative Cases:** Explicitly test unauthenticated access, cross-tenant IDs (IDOR), malformed payloads, missing headers, expired tokens, and oversized inputs.

---

## Skill: `04-security/authentication-authorization/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Secure Authentication and Authorization

## When to Use
When implementing or reviewing login, sessions, JWT/OAuth, MFA, RBAC, and object-level access checks.

## 1. Separate Authentication and Authorization
- Authentication establishes who or what is making a request.
- Authorization determines which actions that identity may perform.
- Never treat successful authentication as automatic permission for every action.
- Enforce authorization at the trusted service or data boundary.

## Anti-Patterns & Common Mistakes
- Relying on client-side hidden buttons for authz.
- Accepting `alg: none`, hardcoded JWT secrets, or missing expiry.

## Worked Example
Server rule: check `order.owner_id == req.user.id || role=='admin'` on every read/write—never trust client `role` flags.

## 2. Identity Verification
- Use established identity protocols and maintained libraries.
- Prefer platform-supported authentication mechanisms.
- Avoid custom password or token protocols.
- Validate identity assertions, issuers, audiences, and expiration where applicable.
- Protect account recovery and enrollment flows.

## 3. Password Handling
- Never store plaintext passwords.
- Use a modern password-hashing function designed for password storage.
- Use unique salts and suitable parameters.
- Avoid reversible encryption as a substitute for password hashing.
- Protect reset and recovery tokens.

## 4. Session Management
- Generate unpredictable session identifiers.
- Set appropriate expiration and revocation behavior.
- Rotate sessions after privilege changes or authentication events when appropriate.
- Protect session tokens in storage and transit.
- Avoid exposing tokens in URLs, logs, or analytics.

## 5. Authorization Design
- Apply least privilege.
- Define roles and permissions explicitly.
- Verify ownership and access rights for each protected resource.
- Prevent insecure direct object references.
- Deny access by default.
- Avoid relying exclusively on client-side permission checks.

## 6. Token Security
- Validate signatures and required claims.
- Check expiration and intended audience.
- Define refresh and revocation behavior.
- Store tokens securely.
- Never place long-lived credentials in public client code.
- Do not log bearer tokens.

## 7. Brute Force and Abuse Protection
- Apply proportionate rate limits.
- Detect suspicious authentication activity.
- Use secure account recovery.
- Avoid user-enumeration leaks.
- Do not implement lockout policies that unnecessarily enable denial of service.

## 8. Android Considerations
- Use Android Keystore for suitable cryptographic key protection.
- Prefer platform credential and biometric APIs where appropriate.
- Request only necessary permissions.
- Do not store authentication secrets in plaintext preferences.
- Treat the mobile client as an untrusted environment.

## 9. Testing
- Test unauthorized and insufficiently privileged requests.
- Test expired, revoked, malformed, and replayed tokens.
- Test ownership and role boundaries.
- Test session termination and recovery.
- Verify both successful and denied access paths.

## 10. Reporting and Remediation
Document the affected boundary, evidence, impact, correction, and test results. Fix the smallest effective area without weakening access controls.

## Core Rule
Verify identity, authorize every sensitive action, protect sessions, and deny access unless permission is established.
