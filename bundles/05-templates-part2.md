# Universal-AI-Skills Bundle: Templates (Part 2/2)

> Auto-generated copyright-safe bundle. Contains 2 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `14-templates/review-checklist-template/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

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

---

## Skill: `14-templates/technical-spec-template/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Technical Specification Template

## When to Use
- Designing a non-trivial feature, service, API, schema change, or migration.
- Aligning engineering decisions before writing production code.
- Documenting failure modes, security boundaries, and rollback steps.

## Instructions for AI Assistants
- Define **Non-Goals** explicitly to constrain complexity.
- Document interfaces, schemas, invariants, and error behavior concretely.
- Address security, privacy, backward compatibility, and rollback for every design.
- List viable alternatives considered and why they were not chosen.

## Template

```markdown
# Technical Spec: [Feature / System Name]

**Author:** [Name]
**Date:** [YYYY-MM-DD]
**Status:** [Draft / In Review / Approved / Superseded]
**Related Docs / Issues:** [Links]

## 1. Context & Problem Statement
[What problem exists today? What evidence motivates this change?]

## 2. Goals & Non-Goals
### Goals
- [Measurable goal]

### Non-Goals
- [Explicitly excluded behavior]

## 3. Proposed Design
### Architecture / Data Flow
[High-level flow diagram in text/mermaid or concise component breakdown.]

### Data Model / Schema
```text
[Fields, types, constraints, defaults, migration notes]
```

### Interfaces / API Contract
- **Input:** [Schema, validation rules]
- **Output:** [Success response]
- **Errors:** [Status/error codes and failure behavior]

## 4. Edge Cases & Failure Modes
| Case | Expected Behavior | Recovery / Fallback |
|---|---|---|
| [Edge case or dependency failure] | [Behavior] | [Retry/degrade/fail-closed] |

## 5. Security, Privacy & Performance
- **Auth / Permissions:** [Rules]
- **Data Protection / Secrets:** [Handling outside repo/logs]
- **Input Validation / Abuse:** [Protections]
- **Performance / Limits:** [Budgets, scaling limits, timeouts]

## 6. Testing Strategy
- **Unit:** [What is covered]
- **Integration / E2E:** [Key flows]
- **Security / Regression:** [Checks required]

## 7. Rollout & Rollback Plan
- **Rollout:** [Feature flag, staged release, migration order]
- **Rollback:** [Safe reversal steps + data safety note]

## 8. Alternatives Considered
| Option | Pros | Cons | Why Rejected |
|---|---|---|---|
| [Alt A] | [Pros] | [Cons] | [Reason] |

## 9. Open Questions
- [Question — Owner — Target resolution date]
```

## Anti-Patterns & Common Mistakes
- **No non-goals:** Omitting explicit exclusions and letting architecture balloon mid-build.
- **Happy-path only:** Leaving timeouts, partial failures, and fail-closed defaults unspecified.
- **No rollback plan:** Shipping destructive migrations with zero safe reversal path.

## Quality Checklist
- [ ] Goals and non-goals are clearly bounded.
- [ ] Error handling and edge cases are specified (including fail-closed defaults where security applies).
- [ ] Rollout and rollback steps are realistic and safe.
- [ ] Alternatives and open questions are captured honestly.
