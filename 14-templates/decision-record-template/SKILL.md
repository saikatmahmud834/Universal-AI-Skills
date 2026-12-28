---
name: decision-record-template
description: "Architecture and Project Decision Record (ADR) template for documenting important decisions, context, evaluated options, trade-offs, and consequences. Use when choosing technologies, directory structures, standards, or workflows."
---

# Decision Record (ADR) Template

## When to Use
- Making a hard-to-reverse technical, structural, or process decision.
- Comparing two or more viable options with meaningful trade-offs.
- Preserving *why* a choice was made so future contributors or AI assistants do not revisit settled decisions blindly.

## Instructions for AI Assistants
- Describe the real constraints driving the decision.
- Include at least two realistic options (including "do nothing / keep status quo" when relevant).
- Document both positive and negative consequences honestly.
- Never alter historical ADRs silently; supersede them with a new record.

## Template

```markdown
# Decision Record [ADR-XXXX]: [Short Decision Title]

**Date:** [YYYY-MM-DD]
**Status:** [Proposed / Accepted / Rejected / Superseded by ADR-YYYY]
**Decision Makers:** [Names / Roles]

## 1. Context
[What situation, problem, or constraint forces a decision now?]

## 2. Decision
[State the exact choice clearly in 1–3 sentences.]

## 3. Options Considered
### Option A — [Name]
- **Pros:** [Key benefits]
- **Cons:** [Costs, risks, or limitations]

### Option B — [Name]
- **Pros:** [Key benefits]
- **Cons:** [Costs, risks, or limitations]

## 4. Rationale
[Why was the chosen option selected over the alternatives? Reference criteria.]

## 5. Consequences
- **Positive:** [Expected improvements]
- **Negative / Trade-offs:** [Accepted costs or complexity]
- **Follow-up Actions:** [Concrete tasks or docs to update]

## 6. Revisit Trigger
[What evidence or future change would justify revisiting this decision?]
```

## Anti-Patterns & Common Mistakes
- **Single-option rubber stamp:** Listing only the chosen path without real alternatives or status quo.
- **Hiding trade-offs:** Writing only pros and omitting maintenance cost, latency, or migration risks.
- **Silent rewrites:** Editing an old Accepted ADR instead of creating a new record that supersedes it.

## Quality Checklist
- [ ] Decision statement is unambiguous.
- [ ] Alternatives include fair pros and cons.
- [ ] Negative trade-offs are acknowledged, not hidden.
- [ ] Status and revisit triggers are clearly recorded.
