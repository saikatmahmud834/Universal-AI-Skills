---
name: "kotlin"
description: "Write null-proof, expressive Kotlin using immutable value/sealed types, structured coroutines, CancellationException rethrow discipline, and clean Flow patterns."
license: "MIT"
---

# Idiomatic Kotlin & Structured Concurrency

## When to Use
- Writing, reviewing, or refactoring Kotlin for Android, KMP, or JVM backend.
- Designing Coroutines, Flows, sealed error models, and safe domain types.

## When Not to Use
- Compose-specific UI rules (use jetpack-compose) or Room SQLite specifics (use room-database).

## Purpose
Eliminate NPEs, leaked coroutines, broken cancellation, and exposed mutable state via modern idiomatic Kotlin standards.

## Decision Rules
- **If** Tempted to use non-null assertion (!!) in production code -> **Then** FORBIDDEN—use safe call (?.), Elvis (?:), requireNotNull() at boundary, or non-null types.
- **If** Catching Exception/Throwable inside a suspend function -> **Then** ALWAYS rethrow CancellationException (`if (e is CancellationException) throw e`) so cancellation never breaks silently.
- **If** Launching coroutines -> **Then** Bind to lifecycle-aware scope (viewModelScope/coroutineScope/supervisorScope) with injected dispatchers—NEVER GlobalScope.
- **If** Choosing Flow type -> **Then** StateFlow for current UI state, SharedFlow for broadcast events, cold Flow for streams/DB queries.
- **If** Modeling finite states or domain errors -> **Then** Use sealed interface/class with exhaustive when (no catch-all else hiding new cases).

## Workflow
1. 1. Prefer val, immutable collections, data class, value class (typed IDs), and sealed interfaces.
2. 2. Zero !! assertions; return sealed Result/DomainError cleanly.
3. 3. Enforce structured concurrency, injected dispatchers, and CancellationException rethrow.
4. 4. Keep MutableStateFlow private; expose read-only StateFlow; apply flowOn(ioDispatcher) upstream.
5. 5. Verify exhaustive when and zero main-thread runBlocking.

## Output Contract
- **kotlin_guarantees:**
  - Zero !! or GlobalScope
  - CancellationException always rethrown
  - Private MutableStateFlow -> public StateFlow
  - Injected dispatchers

## Failure Recovery
- **Failure:** One child coroutine failure cancels unrelated siblings -> **Recovery:** Use supervisorScope/SupervisorJob at the intentional failure boundary and handle each child error explicitly.

## Anti-Patterns
- Using !! in production code.
- Swallowing CancellationException inside generic catch (e: Exception).
- Using GlobalScope.launch or main-thread runBlocking.
- Exposing MutableStateFlow or MutableList publicly.

## Worked Example
- **scenario:** Cancellation-safe suspend repo fetch.
- **code:** suspend fun fetchProfile(id: UserId) = withContext(ioDispatcher) { try { Success(api.get(id.value)) } catch (e: CancellationException) { throw e } catch (e: IOException) { NetError(e.message.orEmpty()) } }

## Auto-Switch Triggers (Load Next Skill When)
- If Modeling rich aggregates and invariants -> load `domain-modeling`
- If Testing suspend functions and Flows -> load `android-testing`

## Verification Checklist
- [ ] Zero !! assertions, GlobalScope, or main-thread runBlocking.
- [ ] Every suspend catch rethrows CancellationException.
- [ ] Public state exposes immutable types / read-only StateFlow.
- [ ] Sealed types use exhaustive when.
