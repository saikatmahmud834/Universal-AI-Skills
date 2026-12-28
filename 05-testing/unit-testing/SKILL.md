---
name: unit-testing
description: Design reliable unit tests for isolated functions, classes, and business logic with meaningful assertions and deterministic execution.
---

# Unit Testing

## When to Use
When writing fast, isolated tests for pure logic, edge cases, errors, and state transitions.

## 1. Objective
Verify individual units of behavior independently and detect defects early.

## 2. Understand the Target
- Inspect the function, class, or module being tested.
- Identify expected inputs, outputs, side effects, and error conditions.
- Review existing test frameworks and project conventions.
- Understand dependencies and isolation requirements.

## 3. Test Design
- Cover normal, boundary, and invalid inputs.
- Test empty, null, and unexpected values where applicable.
- Verify error handling and state transitions.
- Use descriptive test names.
- Make assertions specific to observable behavior.

## 4. Test Isolation
- Keep tests independent and repeatable.
- Avoid shared mutable state.
- Reset temporary resources after execution.
- Mock only external dependencies that genuinely require isolation.
- Avoid mocking the behavior being tested.

## 5. Determinism
- Avoid arbitrary sleeps and timing assumptions.
- Control clocks, random values, and external responses when needed.
- Avoid dependence on network services or production data.
- Ensure test order does not affect results.

## Anti-Patterns & Common Mistakes
- Testing private implementation details instead of behavior.
- Over-mocking pure helpers so tests pass even when broken.

## Worked Example
`test('discount caps at 100%')`: Arrange price=50, pct=120 -> Act `applyDiscount(50,120)` -> Assert `0` (not `-10`).

## 6. Test Quality
- Prefer meaningful assertions over superficial coverage.
- Avoid testing private implementation details unnecessarily.
- Do not write tests that merely repeat the implementation.
- Do not delete failing tests to obtain a passing result.

## 7. Failure Diagnosis
- Identify the first failing assertion or exception.
- Distinguish product defects from test defects.
- Reproduce failures with focused execution.
- Fix only the actual cause.

## 8. Verification
- Run the focused test.
- Run related tests after implementation changes.
- Run the project's broader test suite where practical.
- Record commands and actual results.

## 9. Safe Maintenance
- Preserve unrelated tests and production code.
- Avoid weakening assertions without evidence.
- Keep fixtures and helpers simple.
- Update tests when requirements genuinely change.

## Core Rule
Test one meaningful unit of behavior at a time with deterministic, independent, and verifiable assertions.
