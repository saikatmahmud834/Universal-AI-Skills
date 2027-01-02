---
name: "multi-file-code-editing"
description: "Execute cross-file symbol renames, API contract updates, and feature wiring safely in strict dependency order with caller audits and atomic checkpoints."
license: "MIT"
---

# Coordinated Multi-File Code Editing

## When to Use
- Updating an interface, function signature, schema, or shared type that ripples across 3+ files.
- Wiring a new feature across data, domain, UI, config, and test layers cleanly.

## When Not to Use
- Isolated single-file bugfixes (use surgical-code-repair).
- Unplanned exploratory rewrites without knowing all callers first (use codebase-exploration-mapping).

## Purpose
Eliminate half-migrated states, missed callers, broken imports, and tangled diffs by editing in strict dependency order with verified checkpoints.

## Decision Rules
- **If** Renaming or changing the signature of a shared symbol/API -> **Then** Run an exhaustive repo-wide search (including tests, configs, DI modules, scripts, and docs) BEFORE editing a single line.
- **If** Editing across architectural layers -> **Then** Follow strict dependency order: (1) Contract/Types/Schema -> (2) Core Implementation -> (3) Callers/Adapters -> (4) Tests -> (5) Docs.
- **If** Change touches >10 files or spans multiple modules -> **Then** Prefer backward-compatible expand-and-contract steps (add new -> migrate callers -> delete old) so the build stays green at every checkpoint.
- **If** Build or compile check fails halfway through a multi-file change -> **Then** Fix the current layer cleanly before touching more files; never pile edits on top of a broken compile state.

## Workflow
1. 1. Exhaustive Impact Map: Find every definition, caller, test, DI binding, and config reference for all target symbols.
2. 2. Order the Edits: Sequence files strictly bottom-up by dependency (contracts -> implementation -> callers -> tests).
3. 3. Apply Minimal Consistent Edits: Keep edits uniform and avoid unrelated style reformatting in touched files.
4. 4. Checkpoint Verify: Run compile/typecheck + targeted tests covering every modified module.
5. 5. Full Diff Audit: Run git diff --stat and inspect every file for orphaned imports, dead references, or missed callers.

## Output Contract
- **change_manifest_fields:**
  - Ordered File Touch List (Contract -> Impl -> Callers -> Tests)
  - Search Query proving zero leftover stale references
  - Compile/Test Verification Status per affected module

## Failure Recovery
- **Failure:** Unexpected dynamic/reflection/string-based reference breaks at runtime -> **Recovery:** Search raw string literals, XML/JSON configs, and serialization names—not just typed symbol references—then add an integration test.

## Anti-Patterns
- Editing callers before finalizing the core interface/contract, causing repeated rework.
- Forgetting tests, DI wiring, serialization keys, or CI scripts during a rename.
- Leaving half the codebase on old API and half on new API without an intentional expand-contract plan.
- Mixing formatting cleanup across 15 files into a behavioral multi-file change.

## Worked Example
- **scenario:** Changing UserRepo.getUser(id: Int) to getUser(id: UserId) across 6 files.
- **sequence:**
  - Impact Search: rg 'getUser\(' -> found 1 interface, 1 impl, 2 ViewModels, 2 tests.
  - Edit Order: (1) UserId value class + UserRepo.kt -> (2) UserRepoImpl.kt -> (3) ProfileViewModel.kt & SettingsViewModel.kt -> (4) UserRepoTest.kt & ProfileVmTest.kt.
  - Verify: rg 'getUser\([0-9]' returns 0 matches; ./gradlew :app:testDebugUnitTest -> PASS.

## Auto-Switch Triggers (Load Next Skill When)
- If Need to locate all callers and module dependencies first -> load `codebase-exploration-mapping`
- If Restructuring code purely for clarity without changing behavior -> load `refactoring`
- If Auditing the complete multi-file diff before commit -> load `code-review`

## Verification Checklist
- [ ] Repo-wide search (including tests, configs, strings) completed before editing.
- [ ] Edits applied in dependency order with zero half-migrated leftovers.
- [ ] No orphaned imports, dead symbols, or unrelated formatting noise in git diff.
- [ ] Compile/typecheck and tests pass across all affected modules (or honestly marked NOT RUN).
