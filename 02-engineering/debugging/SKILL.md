---
name: "debugging"
description: "Reproduce, isolate, diagnose, and verify software defects efficiently using binary-search narrowing, single-variable tests, and minimal evidence-backed fixes."
license: "MIT"
---

# Systematic Live Debugging

## When to Use
- Triage and fixing active crashes, test failures, build errors, UI glitches, or wrong runtime outputs.
- Narrowing down where and why code misbehaves right now.

## When Not to Use
- Deep post-incident systemic analysis across teams/infrastructure (use root-cause-analysis).
- Pure performance profiling of slow-but-correct code (use performance-optimization).

## Purpose
Move from vague symptom to minimal verified fix quickly without shotgun guessing, wasted retries, or hiding errors.

## Decision Rules
- **If** Error log contains multiple cascading failures -> **Then** Always diagnose the FIRST meaningful error in the stack/log—later errors are usually downstream noise.
- **If** Bug is reproducible locally -> **Then** Capture a minimal deterministic reproduction (failing unit test or exact CLI command) BEFORE editing production code.
- **If** Bug is intermittent or flaky -> **Then** Inspect statefulness, concurrency/race conditions, clocks/timezones, ordering, network timeouts, or dirty caches—never slap on arbitrary sleep().
- **If** First 2 fix attempts fail to resolve the exact symptom -> **Then** STOP editing (circuit breaker); re-verify your core assumption and switch to root-cause-analysis.

## Workflow
1. 1. Capture Exact Evidence: Read full error message, stack trace, environment/versions, and exact expected vs actual behavior.
2. 2. Reproduce Minimally: Isolate the smallest failing test or input.
3. 3. Narrow by Bisection: Cut the search space in half (input -> boundary -> logic -> storage/external call; or git bisect on regressions).
4. 4. Form & Test 1 Hypothesis: Change one variable or add targeted non-secret diagnostics to confirm the exact failing invariant.
5. 5. Apply Minimal Fix + Regression Test: Fix the root defect, remove temporary debug logs, and keep the new failing-turned-passing test.
6. 6. Verify & Check Siblings: Run focused test + regression suite and check nearby code for the same bug pattern.

## Output Contract
- **debug_report_fields:**
  - Observed Symptom & First Meaningful Error
  - Exact Root Cause (file:line + broken invariant)
  - Minimal Fix & Regression Test Added
  - Verification Commands Run (PASS / FAIL / NOT RUN)

## Failure Recovery
- **Failure:** Cannot reproduce locally because bug only occurs in CI or production -> **Recovery:** Compare env vars, dependency versions, OS/locale, data size, and permissions; add safe structured diagnostics (zero secrets) to narrow the divergence.

## Anti-Patterns
- Shotgun debugging (editing 5 things at once hoping something sticks).
- Catching and swallowing exceptions, adding arbitrary sleep(), or deleting failing tests.
- Leaving console.log / println / temporary bypass flags in the final diff.
- Debugging by guessing without reading the actual failing line and inputs.

## Worked Example
- **scenario:** build_bundles.py command never ran in `sync && jq empty ... && build_bundles.py` on Termux.
- **diagnosis:**
  - First error observed: 'The program jq is not installed' (exit 127).
  - Root cause: `&&` short-circuited after missing `jq`, so `build_bundles.py` was never executed—sync itself already passed.
  - Minimal fix: Validate JSON with Python stdlib (already in sync_json_skills.py) and run `python3 scripts/build_bundles.py` directly.

## Auto-Switch Triggers (Load Next Skill When)
- If 2 fix attempts failed or systemic multi-component failure suspected -> load `root-cause-analysis`
- If Root cause confirmed in fragile code needing minimal-diff patch -> load `surgical-code-repair`
- If Need to lock in fix with Red-Green-Refactor test cycle -> load `tdd`

## Verification Checklist
- [ ] First meaningful error and reproduction were verified directly.
- [ ] Root cause (not just symptom) was fixed with a minimal diff.
- [ ] Regression test proves failure before fix and pass after fix (or marked NOT RUN honestly).
- [ ] All temporary debug logs/hacks were removed before completion.
