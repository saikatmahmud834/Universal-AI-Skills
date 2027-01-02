---
name: "unit-testing"
description: "Write crystal-clear, millisecond, isolated unit tests using Arrange-Act-Assert, boundary/equivalence partitioning, clean fakes over brittle mocks, and deterministic injected time/IO."
license: "MIT"
---

# Fast, Deterministic Unit Testing

## When to Use
- Testing pure functions, domain models, validators, parsers, state machines, view models, and business rules in isolation.
- Building the fast foundational base of any test pyramid.

## When Not to Use
- Testing real SQL/DB constraints or HTTP wiring (use integration-testing or api-testing).
- Full browser/device user journeys (use end-to-end-testing).

## Purpose
Deliver instant (<10ms per test), rock-solid, self-documenting unit tests that catch logic and boundary bugs immediately without breaking on harmless internal refactors.

## Decision Rules
- **If** Structuring any unit test -> **Then** Follow clean Arrange-Act-Assert (Given-When-Then) testing ONE clear behavior per test with a descriptive name (`rejectsNegativeQuantityWithValidationError`, never `test1`).
- **If** Choosing test inputs -> **Then** Always cover: (1) Happy path, (2) Boundaries (0, 1, empty, null, max, off-by-one), (3) Invalid/malformed inputs & Unicode/Bangla/special chars, (4) Error/exception paths.
- **If** Isolating collaborators -> **Then** Prefer pure functions and lightweight in-memory Fakes over heavy mock frameworks—NEVER assert private method calls or exact internal call order unless a side-effect contract strictly requires it.
- **If** Code depends on current time, UUID/random, env vars, or filesystem -> **Then** Inject Clock, ID generator, or temp path so tests run 100% deterministically in any timezone, OS, or order.

## Workflow
1. 1. Identify Pure Behavior & Boundaries: Map input partitions, edge cases, and expected observable outputs/errors.
2. 2. Isolate Cleanly: Inject external dependencies (Clock, RNG, Repo interface) with zero real network/DB/sleep.
3. 3. Write Crisp AAA Tests: One logical behavior per test, exact meaningful assertions (avoid loose `assertNotNull` only).
4. 4. Keep Tests Readable: Inline minimal test data near each test; use small factory helpers only to eliminate noisy setup.
5. 5. Run & Verify Determinism: Execute suite and confirm zero order-dependence or flakiness.

## Output Contract
- **unit_test_suite:**
  - Descriptive AAA Tests covering Happy + Boundaries + Invalid + Error paths
  - Deterministic Injected Clock/IO/Fakes
  - Exact Runner Command & PASS/FAIL Output

## Failure Recovery
- **Failure:** A unit test breaks every time internal code is refactored even though behavior is unchanged -> **Recovery:** Delete brittle internal-mock assertions and rewrite the test strictly against the public input->output contract.

## Anti-Patterns
- Testing private methods or asserting mock call counts that couple tests to implementation details.
- Calling real network, real wall-clock `Date.now()`, or `Thread.sleep()` inside unit tests.
- Giant 100-line test functions asserting 15 unrelated behaviors at once.
- Weak assertions like `assertTrue(result != null)` that pass even when computed values are completely wrong.

## Worked Example
- **scenario:** Unit tests for `split_bundle_chunks(skills, max_bytes=23000)`.
- **cases:**
  - 1. Packs 4 normal skills under 23,000B into 1 bundle.
  - 2. Splits cleanly at exact 23,000B vs 23,001B boundary into 2 bundles.
  - 3. Fails closed with ValueError when a single skill exceeds 23,000B.
  - 4. Handles Bangla UTF-8 multi-byte characters accurately using byte length (not char length).

## Auto-Switch Triggers (Load Next Skill When)
- If Driving design via strict Red-Green-Refactor before coding -> load `tdd`
- If Testing real DB/filesystem/HTTP boundaries -> load `integration-testing`

## Verification Checklist
- [ ] Tests run in milliseconds with zero real network, DB, or sleep calls.
- [ ] Happy path, boundaries (0/empty/max/UTF-8), invalid inputs, and error paths covered.
- [ ] Assertions verify observable outcomes (not brittle private internals).
- [ ] Tests are 100% deterministic across timezones, order, and repeated runs.
