---
name: "surgical-code-repair"
description: "Fix confirmed defects in fragile, legacy, or production code with the tightest localized diff, zero drive-by edits, caller safety checks, and a targeted regression test."
license: "MIT"
---

# Surgical Minimal-Diff Code Repair

## When to Use
- Hotfixes, regressions, or repairs in fragile/legacy/production code where wide refactors carry high risk.
- When minimal blast radius and clean instant reversibility are top priorities.

## When Not to Use
- Structural cleanup with no active defect (use refactoring).
- Greenfield feature architecture (use architecture or superpowers).

## Purpose
Repair confirmed bugs cleanly and reversibly with minimal lines changed, zero collateral noise, and proof that neighbors remain unbroken.

## Decision Rules
- **If** Root cause is NOT yet verified with primary evidence -> **Then** STOP—load debugging or root-cause-analysis first.
- **If** Messy unrelated code sits next to the bug -> **Then** Leave unrelated lines untouched—zero drive-by formatting or renames.
- **If** Fix touches a shared utility called by multiple modules -> **Then** Audit ALL callers before editing so fixing Caller A never breaks Caller B.
- **If** Patch exceeds ~40 lines or touches schemas -> **Then** Pause and confirm—it is no longer a simple surgical patch.

## Workflow
1. 1. Confirm Exact Fault: Read failing lines, broken invariant, and all direct callers.
2. 2. Lock Reproduction: Run tightest failing test proving the bug.
3. 3. Apply Minimal Patch: Edit only lines strictly needed, matching surrounding style.
4. 4. Verify Target & Neighbors: Run new regression test + sibling tests.
5. 5. Line-by-Line Diff Audit: Confirm every changed line is essential and cleanly reversible.

## Output Contract
- **repair_summary:**
  - Confirmed Fault (file:line)
  - Minimal Diff Rationale
  - Regression & Neighbor Test Results

## Failure Recovery
- **Failure:** Minimal edit breaks another caller's contract -> **Recovery:** Revert shared-helper change; guard at the true boundary or escalate to planned multi-file fix.

## Anti-Patterns
- Reformatting whole files or renaming unrelated variables during a hotfix.
- Slapping on a catch-all try/catch that swallows errors instead of restoring the invariant.
- Modifying shared helpers without checking callers.

## Worked Example
- **scenario:** NullPointerException in DiscountCalc.kt when promoCode is null.
- **repair:** Added failing testNullPromoCodeReturnsZero() -> 1-line guard `val code = promoCode?.trim().orEmpty(); if (code.isEmpty()) return Money.ZERO` -> 2 lines changed, 18/18 tests PASS.

## Auto-Switch Triggers (Load Next Skill When)
- If Fault location is still unknown -> load `debugging`
- If Repair reveals deeper debt needing separate cleanup -> load `refactoring`
- If Final pre-commit proof check -> load `verification`

## Verification Checklist
- [ ] Exact fault and all direct callers verified before patching.
- [ ] Zero unrelated formatting, refactors, or debug prints in diff.
- [ ] Regression test proves fix and neighbor tests remain green.
- [ ] Patch is cleanly reversible in one revert.
