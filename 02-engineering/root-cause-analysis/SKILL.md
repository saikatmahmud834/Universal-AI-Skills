---
name: root-cause-analysis
description: Identify and verify the underlying causes of technical failures instead of treating symptoms or applying speculative fixes.
---

# Root Cause Analysis

## 1. Define the Problem
- Describe the observed failure precisely.
- Identify expected versus actual behavior.
- Record the affected component, environment, and conditions.
- Separate confirmed facts from assumptions.

## 2. Collect Evidence
- Inspect relevant logs, error messages, stack traces, and test results.
- Identify the earliest meaningful failure.
- Review recent code, dependency, configuration, and environment changes.
- Inspect the failing execution path and its dependencies.
- Protect sensitive values; never expose credentials in evidence.

## 3. Trace Causal Dependencies
- Follow the failure through the relevant components.
- Identify which conditions must be true for the failure to occur.
- Distinguish direct causes, contributing factors, and unrelated symptoms.
- Check whether multiple failures share one underlying cause.
- Do not assume temporal sequence proves causation.

## 4. Test Root-Cause Hypotheses
- Form explicit hypotheses supported by evidence.
- Prefer the simplest explanation consistent with the observations.
- Test hypotheses with targeted, reversible checks.
- Change one relevant variable at a time where practical.
- Reject hypotheses that fail to explain the evidence.
- Do not invent certainty when evidence is incomplete.

## 5. Identify the Correct Fix
- Address the verified underlying cause, not merely its visible symptom.
- Prefer the smallest change that resolves the cause.
- Preserve working code, user modifications, interfaces, and architecture.
- Avoid broad rewrites for localized problems.
- Do not suppress errors, weaken tests, or disable safeguards.
- Request approval before destructive or irreversible remediation.

## Anti-Patterns & Common Mistakes
- Blaming individuals instead of fixing missing guardrails.
- Stopping at the first symptom ('restarted pod, closed').

## Worked Example
5-Whys: Job failed -> OOM -> loaded full CSV -> no stream limit -> missing batch test; Fix: streaming + memory alert.

## 6. Verify Causality
- Confirm the proposed cause explains the original failure.
- Apply the minimal correction.
- Re-run the failing test or reproduce the original scenario.
- Run relevant regression checks.
- Confirm that the fix does not introduce new failures.
- Distinguish verified outcomes from assumptions or untested scenarios.

## 7. Prevent Recurrence
When useful, recommend proportionate prevention:
- Regression tests.
- Input validation and error handling.
- Monitoring and diagnostic logging without secrets.
- Configuration or dependency safeguards.
- Documentation of important operational assumptions.

Do not add unnecessary systems or complexity.

## 8. Final Analysis
Report:
1. Observed symptoms.
2. Evidence collected.
3. Verified root cause or remaining uncertainty.
4. Contributing factors.
5. Minimal corrective change.
6. Verification results.
7. Practical prevention measures, if justified.

## Core Rule
Follow evidence from symptom to cause. Verify the cause before changing code. Fix only what is necessary and preserve what works.

## 9. Symptom, Trigger, and Blast-Radius Check

- **Distinguish Three Layers:** Clearly separate the *symptom* (what broke visually/in logs), the *trigger* (the input/sequence that activated it), and the *root cause* (the flawed invariant or assumption that allowed it).
- **Regression Proof First:** Capture a failing test or minimal deterministic reproduction before applying the fix whenever feasible.
- **Blast-Radius Sweep:** After finding the root cause, search for sibling locations sharing the same flawed pattern, helper, or assumption.
- **Preserve Falsified Hypotheses:** Note ruled-out causes briefly in the report so future engineers do not re-investigate dead ends.
