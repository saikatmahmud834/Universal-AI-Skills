---
name: kotlin-development
description: Write safe, idiomatic, maintainable Kotlin using clear types, structured concurrency, null safety, and tested design.
---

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
