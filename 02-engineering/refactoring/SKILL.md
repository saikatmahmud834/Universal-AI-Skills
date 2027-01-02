---
name: "refactoring"
description: "Improve internal clarity, modularity, and maintainability in small green-to-green steps backed by characterization tests without altering observable behavior."
license: "MIT"
---

# Behavior-Preserving Refactoring

## When to Use
- Simplifying tangled functions, removing harmful duplication, or preparing a module for an upcoming feature.
- Paying down targeted technical debt in active code.

## When Not to Use
- Fixing an active production bug with tightest diff (use surgical-code-repair).
- Mixing new features or API changes into the same commit.

## Purpose
Make code dramatically cleaner and easier to extend while keeping external behavior 100% identical and tests green at every small step.

## Decision Rules
- **If** Target code has missing or weak test coverage -> **Then** Write characterization tests locking current behavior BEFORE refactoring a single line.
- **If** Request needs both refactor and new feature -> **Then** Split into 2 separate green commits: (1) behavior-preserving refactor, (2) feature addition.
- **If** Code is repeated only twice with diverging futures -> **Then** Wait—premature wrong abstraction is worse than two clear copies.
- **If** A refactor step breaks tests or cascades -> **Then** Revert to last green checkpoint and break into smaller mechanical moves.

## Workflow
1. 1. Lock Safety Net: Run existing tests + add characterization tests for uncovered branches.
2. 2. Target One Smell: Isolate exact structural flaw (deep nesting, god function, mixed side-effects).
3. 3. Small Mechanical Steps: Guard clauses, extract pure helpers, clean naming—one move at a time.
4. 4. Green-to-Green Verify: Run tests after each step.
5. 5. Diff Audit: Confirm zero behavioral drift or leftover dead helpers.

## Output Contract
- **refactor_summary:**
  - Smell Addressed
  - Behavior-Preservation Test Proof
  - Small Steps Applied

## Failure Recovery
- **Failure:** Found a latent bug while refactoring -> **Recovery:** Do NOT fix it silently inside the refactor commit—finish clean refactor, then fix the bug in its own commit with a regression test.

## Anti-Patterns
- Bundling feature changes, bugfixes, and wide refactors into one mega-commit.
- Refactoring untested legacy code blindly.
- Splitting one clear 30-line function into 10 tiny unreadable pass-through wrappers.

## Worked Example
- **scenario:** Simplifying a 120-line nested checkout discount function.
- **steps:** Added 6 characterization tests -> replaced 5 nested ifs with early guard clauses -> extracted pure calculateTierDiscount() + applyCoupon() -> all 6 tests stayed green.

## Auto-Switch Triggers (Load Next Skill When)
- If Renaming shared symbols across 3+ files -> load `multi-file-code-editing`
- If Fixing a bug with minimal diff -> load `surgical-code-repair`

## Verification Checklist
- [ ] Tests ran green before and after refactoring.
- [ ] Zero observable behavior or feature changes mixed into refactor commit.
- [ ] Nesting/coupling visibly reduced with zero dead helpers remaining.
