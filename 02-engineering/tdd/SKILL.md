---
name: test-driven-development
description: Apply disciplined test-driven development using red-green-refactor cycles, meaningful tests, and verified behavior.
---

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
