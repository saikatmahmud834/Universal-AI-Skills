---
name: review-checklist-template
description: "Reusable review and checklist template for code reviews, pull requests, documentation audits, security checks, and release readiness. Use when verifying quality consistently before merging, publishing, or handing off work."
---

# Review & Checklist Template

## When to Use
- Reviewing a pull request, skill bundle, document, or repository phase.
- Performing pre-commit, pre-push, security, or release-readiness checks.
- Producing consistent review notes with explicit pass/fail/unverified status.

## Instructions for AI Assistants
- Mark every item accurately as `[x]` (verified pass), `[ ]` (not done/fail), `N/A` (with reason), or `UNVERIFIED` (not checked).
- Do not check off any box without inspecting actual files or command outputs.
- Prioritize findings by severity (`Blocker`, `Major`, `Minor`, `Nit`).
- Recommend concrete fixes with file/line references where possible.

## Template

```markdown
# Review Checklist: [Target / PR / Release / Phase]

**Reviewer:** [Name / AI]
**Date:** [YYYY-MM-DD]
**Scope:** [Files, branch, commit, or version]
**Recommendation:** [Approve / Approve with Nits / Changes Requested / Blocked]

## 1. Functional & Correctness
- [ ] Meets stated requirements and acceptance criteria.
- [ ] Edge cases and error states are handled safely.
- [ ] No unintended side effects or duplicate files/definitions.

## 2. Quality & Maintainability
- [ ] Structure is clear, consistent, and matches repo conventions.
- [ ] Naming, formatting, and links/paths are valid.
- [ ] No dead code, placeholder junk, or unnecessary complexity.

## 3. Security & Privacy
- [ ] No secrets, tokens, passwords, or signing keys in diff or history.
- [ ] Inputs are validated; unsafe defaults fail closed.
- [ ] External dependencies/sources have license and attribution recorded.

## 4. Tests & Verification
- [ ] Relevant automated checks ran and actual output confirmed.
- [ ] Skipped/unverified checks are explicitly documented.
- [ ] `git diff --check` shows no whitespace/conflict issues.

## 5. Documentation
- [ ] README, index, or handoff docs updated if structure or behavior changed.
- [ ] Examples use accurate commands and placeholder secrets only.

## 6. Findings Log
| Severity | Location | Issue | Suggested Fix |
|---|---|---|---|
| [Blocker/Major/Minor/Nit] | [path:line] | [Description] | [Fix] |

## 7. Verification Evidence
- [Command run + concise actual result]
```

## Anti-Patterns & Common Mistakes
- **Rubber-stamp ticking:** Marking `[x]` without actually inspecting the file or command output.
- **Flat severity:** Mixing style nits and security blockers with equal priority.
- **Hiding skipped checks:** Leaving unrun tests unmarked instead of labeling `UNVERIFIED`.

## Quality Checklist
- [ ] Every checked item is backed by real inspection or command output.
- [ ] Severity levels clearly separate blockers from minor style suggestions.
- [ ] Security and secret-exposure checks are explicitly reviewed.
- [ ] Unverified checks are labeled honestly.
