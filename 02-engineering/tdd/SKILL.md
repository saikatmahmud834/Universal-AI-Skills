---
name: "tdd"
description: "Drive clean modular design and regression safety with strict Red-Green-Refactor cycles testing observable behavior and verifying every test fails before passing."
license: "MIT"
---

# Test-Driven Development (Red-Green-Refactor)

## When to Use
- Implementing business logic, parsers, state machines, APIs, or fixing any reproducible bug.
- Whenever high confidence and zero untested boundary cases matter.

## When Not to Use
- Throwaway exploratory spikes (convert proven logic to TDD before merge).

## Purpose
Ensure every behavior is verified before production code exists, preventing hollow tests, overengineering, and regressions.

## Decision Rules
- **If** Building a new behavior or fixing a bug -> **Then** Write the smallest failing test FIRST and confirm it fails for the EXPECTED behavioral reason (not a typo/compile error).
- **If** Test passes before writing production code -> **Then** STOP—fix the test so it genuinely reproduces the missing behavior.
- **If** Test needs 5 mocks of private internals -> **Then** Refactor design to inject clean interfaces/pure functions and test observable input->output with fakes.
- **If** In Refactor phase -> **Then** Clean duplication/naming ONLY while tests stay green—never add untested behavior.

## Workflow
1. 1. List Cases: Happy path, boundaries (0, empty, max), invalid inputs, errors.
2. 2. RED: Write ONE failing test -> run -> verify expected failure reason.
3. 3. GREEN: Write simplest code to pass -> run -> PASS.
4. 4. REFACTOR: Clean production + test code while green.
5. 5. Repeat one small case at a time.

## Output Contract
- **tdd_evidence:**
  - Behavior Case List
  - Confirmed RED -> GREEN Proof
  - Clean Refactored Suite

## Failure Recovery
- **Failure:** Legacy code is too coupled to unit-test directly -> **Recovery:** Add characterization test at nearest seam, extract pure core, then run strict TDD on core.

## Anti-Patterns
- Writing production code first and adding weak tests that never failed.
- Asserting private method call counts instead of observable outcomes.
- Leaving uninjected clocks, randoms, or real network calls in unit tests.

## Worked Example
- **scenario:** TDD for RFC-4180 CSV escaping with Bangla UTF-8.
- **cycle:** RED: testEscapesQuotes('a"b') failed -> GREEN: quote doubling + wrapping -> RED/GREEN: Bangla UTF-8 test -> REFACTOR: extracted pure needsQuoting() -> 6/6 PASS.

## Auto-Switch Triggers (Load Next Skill When)
- If Structuring unit test suites cleanly -> load `unit-testing`
- If Writing Android Coroutines/Compose/Room tests -> load `android-testing`

## Verification Checklist
- [ ] Every behavior/fix started with a verified RED failure for the right reason.
- [ ] Tests check observable outcomes and boundaries, not private internals.
- [ ] Time, randomness, I/O, and dispatchers are injected cleanly.
- [ ] Full suite stays green after Refactor.
