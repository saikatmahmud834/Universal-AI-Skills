---
name: technical-spec-template
description: "Technical specification and RFC template for designing features, APIs, architectures, or migrations, covering goals, non-goals, interfaces, data models, edge cases, security, testing, and rollout plans."
---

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
