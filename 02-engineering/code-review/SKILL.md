---
name: "code-review"
description: "Review diffs systematically for correctness, security, concurrency, regressions, and maintainability using prioritized severity labels and actionable fixes."
license: "MIT"
---

# High-Signal Code Review

## When to Use
- Reviewing a pull request, git diff, or AI-generated patch before merging or committing.
- Auditing code changes for subtle logic bugs, security flaws, or missing edge-case tests.

## When Not to Use
- Applying fixes directly without review (use surgical-code-repair).
- Deep specialized penetration or taint audits (load taint-analysis-code-audit or vuln-class-checklist).

## Purpose
Catch real defects, security holes, and regressions early while avoiding nitpick noise—every finding cites exact file:line evidence and a concrete fix.

## Decision Rules
- **If** Issue causes data loss, security vulnerability, crash, race condition, or broken contract -> **Then** Flag as [BLOCKER] and require fix before merge.
- **If** Issue risks future bugs, poor error handling, missing edge-case test, or measurable slowdown -> **Then** Flag as [MAJOR] with exact reproduction/fix guidance.
- **If** Issue is minor naming/readability polish with no behavioral risk -> **Then** Flag as [NIT] clearly so it never blocks delivery.
- **If** An automated linter/formatter handles a style rule -> **Then** Do not spam manual review comments about formatting; focus human/AI review on logic, state, and security.

## Workflow
1. Read the PR intent/requirements first, then inspect git diff --stat and changed files in full context.
2. Pass 1 (Correctness & Edge Cases): Check null/empty/boundary inputs, state transitions, error paths, and off-by-one bugs.
3. Pass 2 (Security & Data Safety): Check authz/ownership, input validation, injection, secret leaks, and destructive defaults.
4. Pass 3 (Concurrency, Performance & Compatibility): Check race conditions, main-thread blocking, N+1 queries, and public API breakage.
5. Pass 4 (Tests & Diff Hygiene): Verify tests assert real behavior (not mocked tautologies) and diff contains zero stray debug edits.

## Output Contract
- **review_report_format:**
  - Summary Verdict: APPROVE | REQUEST CHANGES | COMMENT
  - Findings grouped by [BLOCKER], [MAJOR], [NIT] — each with file:line, impact, and concrete fix
  - Test Coverage Assessment (what is verified vs missing)
  - Unchecked Scope (anything not inspected or not executed)

## Failure Recovery
- **Failure:** Diff is too huge (>800 lines) to review reliably in one pass -> **Recovery:** Prioritize security, data/schema, and public API files first; recommend splitting refactor from behavior changes.

## Anti-Patterns
- Rubber-stamping 'LGTM' without checking callers, error paths, or test assertions.
- Nitpicking variable names while missing an IDOR, race condition, or null crash.
- Criticizing code without explaining impact or offering a concrete fix.
- Demanding unrelated refactors outside the PR's scope.

## Worked Example
- **scenario:** Reviewing a payment webhook handler diff.
- **findings:**
  - [BLOCKER] api/webhook.py:48 — Signature compared with `==` instead of `hmac.compare_digest()` and runs after JSON parse; vulnerable to timing/forged payload issues. Fix: verify raw body HMAC with `compare_digest` first.
  - [MAJOR] api/webhook.py:72 — Missing idempotency check on `event.id`; retries will double-credit users. Fix: persist processed `event_id` with unique constraint.
  - [NIT] api/webhook.py:15 — Rename `d` to `payload` for clarity.

## Auto-Switch Triggers (Load Next Skill When)
- If Diff touches auth, crypto, SQL, file paths, or untrusted input -> load `secure-coding`
- If Review uncovered a complex bug needing root-cause trace -> load `root-cause-analysis`
- If Ready to verify fixes after author updates the diff -> load `verification`

## Verification Checklist
- [ ] Correctness, edge cases, error paths, and security boundaries were checked in context.
- [ ] Every finding has a severity label ([BLOCKER]/[MAJOR]/[NIT]), file:line pointer, and concrete fix.
- [ ] Tests were checked for real behavioral assertions rather than hollow mocks.
- [ ] Unverified areas or unrun checks are stated explicitly.
