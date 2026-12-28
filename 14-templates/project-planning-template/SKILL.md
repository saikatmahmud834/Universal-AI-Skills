---
name: project-planning-template
description: "Reusable project planning template for defining scope, goals, milestones, tasks, dependencies, risks, owners, and status tracking. Use when starting or structuring any software, research, business, or personal project."
---

# Project Planning Template

## When to Use
- Starting a new project, feature, campaign, or multi-phase initiative.
- Turning a vague goal into clear milestones, deliverables, and owners.
- Tracking execution status, blockers, and scope changes.

## Instructions for AI Assistants
- Fill only confirmed facts. Mark unknown dates, budgets, or owners as `TBD`.
- Clearly separate in-scope items from out-of-scope items to prevent scope creep.
- Break work into small, verifiable deliverables with explicit "Done when" criteria.
- Keep milestones sequential where dependencies exist.

## Template

```markdown
# Project Plan: [Project Name]

**Owner:** [Name / TBD]
**Date:** [YYYY-MM-DD]
**Status:** [Draft / Planned / Active / Blocked / Complete]
**Target Completion:** [YYYY-MM-DD / TBD]

## 1. Objective & Success Criteria
- **Problem / Opportunity:** [What problem are we solving and why now?]
- **Goal:** [Clear outcome statement]
- **Success Metrics:**
  - [Metric 1 + target]
  - [Metric 2 + target]

## 2. Scope
### In Scope
- [Deliverable or capability]

### Out of Scope
- [Explicitly excluded item]

## 3. Milestones & Phases
| Phase | Milestone | Deliverable | Dependencies | Target Date | Status |
|---|---|---|---|---|---|
| 01 | [Name] | [Output] | [None / Phase XX] | [Date / TBD] | [Not started] |

## 4. Work Breakdown
### Phase 01 — [Name]
- [ ] **Task:** [Actionable description] | **Owner:** [Name / TBD] | **Done when:** [Verifiable condition]

## 5. Risks & Mitigations
| Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|
| [Risk] | [L/M/H] | [L/M/H] | [Preventive/fallback step] | [Name / TBD] |

## 6. Assumptions & Open Questions
- **Assumptions:** [List]
- **Open Questions:** [Question — Owner — Needed by]

## 7. Status Log
- **[YYYY-MM-DD]:** [Completed / Next / Blocked]
```

## Anti-Patterns & Common Mistakes
- **Missing out-of-scope list:** Leaving boundaries unstated so scope quietly doubles mid-phase.
- **Fake precision:** Inventing target dates or budgets instead of marking unknowns `TBD`.
- **Unverifiable tasks:** Writing "work on backend" without an objective "Done when" condition.

## Quality Checklist
- [ ] Objective has measurable or verifiable success criteria.
- [ ] In-scope and out-of-scope items are both listed.
- [ ] Every milestone has a clear deliverable and dependency check.
- [ ] Unknown values are marked `TBD`, not fabricated.
