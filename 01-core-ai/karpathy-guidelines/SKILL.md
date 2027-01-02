---
name: "karpathy-guidelines"
description: "Four high-leverage coding disciplines—Think Before Coding, Simplicity First, Surgical Changes, and Goal-Driven Execution—to prevent overengineering and silent assumptions."
license: "MIT"
---

# Karpathy Disciplined Coding Guidelines

## When to Use
- Writing, editing, reviewing, or debugging code where scope creep, speculative abstractions, or silent assumptions cause bugs.
- Keeping AI coding patches minimal, clean, and directly verified against success criteria.

## When Not to Use
- When the user explicitly requests a broad architectural redesign or dedicated codebase-wide refactoring (load architecture or refactoring instead).

## Purpose
Force explicit assumptions, minimal complexity, surgical diffs, and verifiable success criteria on every coding task.

## Decision Rules
- **If** A requirement has 2+ plausible interpretations -> **Then** State your assumptions and tradeoffs explicitly before coding; ask when ambiguity changes behavior or data.
- **If** Tempted to add helper classes, pluggable layers, or config flags for hypothetical future needs -> **Then** Delete the speculation and write the simplest code that solves today's requirement cleanly.
- **If** Editing an existing file with messy unrelated code nearby -> **Then** Touch ONLY lines strictly required by the task; never reformat or refactor adjacent unrelated code.
- **If** No explicit verification condition is given -> **Then** Convert the goal into concrete checkable criteria (failing test -> green test, exact CLI exit code, or edge-case table) before writing code.

## Workflow
1. 1. Think Before Coding: List assumptions, check edge cases, and push back if a simpler path exists.
2. 2. Simplicity First: Pick the smallest, clearest design with zero speculative hooks or dead options.
3. 3. Surgical Changes: Restrict edits strictly to task scope; remove only dead code created by your own edit.
4. 4. Goal-Driven Execution: Define step-by-step verification checks and run them before claiming success.

## Output Contract
- **coding_output_guarantees:**
  - Explicit assumptions stated upfront
  - Minimal diff strictly scoped to requested behavior
  - Concrete verification criteria checked after edit

## Failure Recovery
- **Failure:** A 'simple' fix reveals a deeper structural bug across modules -> **Recovery:** Stop patching symptoms; report the structural root cause and switch to architecture or refactoring with user approval.

## Anti-Patterns
- Building 3 abstraction layers for a single-use function.
- Silently guessing user intent on ambiguous requirements and writing 300 lines in the wrong direction.
- Reformatting an entire file during a 3-line bugfix, polluting git blame and diff review.
- Declaring 'fixed' after reading code without executing a real check.

## Worked Example
- **scenario:** User asks: 'Add retry to fetchUser().'
- **disciplined_approach:**
  - State assumptions: retry only network/5xx errors (not 401/404), max 2 retries, exponential backoff 200ms/400ms.
  - Keep it simple: 10-line loop inside fetchUser() instead of building a generic RetryPolicyFactory framework.
  - Surgical diff: touch only UserApi.kt and UserApiTest.kt.
  - Verify: unit test passes for 503->200 recovery and stops immediately on 404.

## Auto-Switch Triggers (Load Next Skill When)
- If User explicitly asks for large structural cleanup -> load `refactoring`
- If Fixing fragile legacy code under tight risk -> load `surgical-code-repair`
- If Running final proof checks -> load `verification`

## Verification Checklist
- [ ] All non-obvious assumptions were surfaced before implementation.
- [ ] Zero speculative abstractions, unused flags, or extra files added.
- [ ] Every changed line in git diff traces directly to the user request.
- [ ] Goal-driven checks were executed and reported truthfully.
