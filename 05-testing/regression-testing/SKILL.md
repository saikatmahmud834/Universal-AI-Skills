---
name: "regression-testing"
description: "Prevent previously fixed bugs and core features from breaking silently across changes using bug-locked regression tests, impact-based test selection, and clean release smoke gates."
license: "MIT"
---

# Risk-Targeted Regression Testing

## When to Use
- After any bugfix, refactor, dependency upgrade, schema migration, or before cutting a release.
- Choosing the smartest high-signal regression test set when running everything on every keystroke is too slow.

## When Not to Use
- Writing brand-new greenfield unit tests from scratch (use tdd or unit-testing).

## Purpose
Guarantee every fixed bug stays fixed forever and every high-risk change verifies its full blast radius without bloating CI into a slow swamp.

## Decision Rules
- **If** Fixing ANY real bug (local or production) -> **Then** Lock a minimal targeted regression test reproducing that exact bug BEFORE closing the fix—so the bug can never silently return.
- **If** Selecting regression scope for a PR vs a full release -> **Then** On PR: run affected module tests + impacted callers + fast core smoke suite; On Release/Dependency Bump: run full regression suite across critical paths and integrations.
- **If** A regression test starts failing after an intentional behavior change -> **Then** Verify whether the behavior change was genuinely approved—update the assertion explicitly to the new contract (never silently delete or skip the test).
- **If** Regression suite grows sluggish (>10 min on PR) -> **Then** Prune redundant duplicate tests and push slow UI checks down to fast unit/API tests rather than disabling regression checks.

## Workflow
1. 1. Map Blast Radius: Identify modified modules, shared utilities, callers, schemas, and upgraded dependencies.
2. 2. Lock New Bug Tests: Verify every bugfix has a failing-before -> passing-after regression test.
3. 3. Run Tiered Regression: Fast impacted unit/API tests -> cross-module integration -> release critical-path smoke.
4. 4. Triage Failures Cleanly: Distinguish genuine regression vs intentional contract update vs test flake.
5. 5. Record Coverage Honestly: Report exact regression suites run and any skipped/CI-only tiers.

## Output Contract
- **regression_report:**
  - Change Blast Radius Mapped
  - New Bug-Lock Regression Tests Added
  - Suites Executed (PASS/FAIL/NOT RUN)
  - Triage Notes on Any Updated Expectations

## Failure Recovery
- **Failure:** Regression appears only on older persisted data or upgrade path -> **Recovery:** Add an explicit fixture/migration regression test using the exact old-version data shape so future releases catch it automatically.

## Anti-Patterns
- Fixing production bugs without adding an automated regression test.
- Silently deleting or `@Ignore`-ing failing regression tests to make CI green.
- Running only one modified file's tests after changing a shared library or schema.

## Worked Example
- **scenario:** Upgrading `scripts/sync_json_skills.py` schema validation.
- **regression:** Ran full sync across all existing `skill.json` files + verified `scripts/build_bundles.py` passes with `0 skipped` + verified oversized test fixture fails closed.

## Auto-Switch Triggers (Load Next Skill When)
- If Fixing the confirmed regression with minimal diff -> load `surgical-code-repair`
- If Structuring fast automated CI test tiers -> load `test-automation`

## Verification Checklist
- [ ] Every fixed bug has a permanent minimal regression test.
- [ ] Shared dependency/schema changes ran tests across impacted callers.
- [ ] Zero failing regression tests were silently skipped or weakened.
- [ ] Exact PASS/FAIL/NOT RUN scope is reported transparently.
