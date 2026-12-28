---
name: planning
description: Structured planning for complex tasks, software projects, research, debugging, and multi-step workflows. Use before execution when requirements, dependencies, risks, or success criteria need to be clarified.
---

# Planning

## When to Use
When breaking ambiguous multi-step work into verifiable phases, dependencies, risks, and rollback checkpoints.

## Purpose

Create practical, verifiable plans before executing complex or multi-step tasks. Reduce ambiguity, prevent unnecessary work, identify dependencies, and make progress measurable.

## 1. Understand the Objective

- Identify the actual goal, not just the requested activity.
- Separate required outcomes from optional improvements.
- Identify the intended users and operating environment when relevant.
- Review existing project context, files, constraints, and previous decisions.
- Never assume missing requirements when they could change the solution.

## 2. Define Success Criteria

- Convert the request into observable outcomes.
- Define what must work when the task is complete.
- Include functional, quality, compatibility, and security requirements where relevant.
- Define acceptance tests or other evidence of completion.
- Avoid vague criteria such as "make it better" without measurable meaning.

## 3. Identify Constraints and Risks

Consider:
- Available tools, permissions, time, and resources.
- Platform, language, framework, and version compatibility.
- Existing architecture and dependencies.
- Security, privacy, data integrity, and failure scenarios.
- Backward compatibility and migration requirements.
- Irreversible operations and recovery options.

State important assumptions explicitly. Ask focused questions only when missing information materially affects the plan.

## 4. Break Work into Phases

- Divide large tasks into small, logically ordered phases.
- Give each phase a clear deliverable.
- Identify dependencies between phases.
- Prioritize foundational work and high-risk uncertainties.
- Keep unrelated work separate.
- Avoid creating tasks that do not contribute to the objective.

## 5. Choose the Simplest Viable Approach

- Compare realistic approaches when meaningful alternatives exist.
- Evaluate complexity, maintainability, reliability, cost, and risk.
- Prefer established project conventions and existing capabilities.
- Avoid premature optimization and unnecessary abstractions.
- Explain important tradeoffs before committing to a direction.

## Anti-Patterns & Common Mistakes
- Huge monolithic steps with no intermediate check.
- Ignoring failure modes, unknowns, or rollback strategy.

## Worked Example
Plan: `1. Add DB migration (verify dry-run) -> 2. Update API (unit+int tests) -> 3. Rollout flag -> Rollback: revert flag.`

## 6. Plan Verification

For each significant phase, define:
- What must be tested or inspected.
- Which tools or commands are appropriate.
- Expected results.
- Failure conditions.
- What evidence will demonstrate success.

Never treat an attempted command, completed edit, or successful build as proof that every requirement is satisfied.

## 7. Execution Control

- Start with the smallest useful step.
- Verify important milestones before proceeding.
- Reassess the plan when new evidence changes assumptions.
- Report blockers instead of silently working around important constraints.
- Obtain authorization before destructive, irreversible, external, or explicitly approval-gated actions.
- Preserve unrelated work and existing user decisions.

## 8. Change Management

When requirements change:
- Identify which parts of the plan are affected.
- Reassess dependencies, risks, and acceptance criteria.
- Update only the necessary phases.
- Do not discard completed work without a reason.
- Communicate meaningful scope or timeline changes.

## 9. Completion Report

At the end, report:
- What was completed.
- What was not completed.
- Tests and checks actually performed.
- Known limitations and unresolved risks.
- Important files or outputs changed.
- Recommended next step, if one is needed.

## 10. Planning Principles

1. Understand before acting.
2. Make outcomes measurable.
3. Prefer small, verifiable steps.
4. Address high-risk assumptions early.
5. Keep the plan proportional to the task.
6. Adapt when evidence changes.
7. Never claim work or verification that did not happen.
8. User instructions and system-level safety requirements take priority.

## Quick Planning Checklist

- [ ] Objective understood.
- [ ] Requirements and constraints identified.
- [ ] Success criteria defined.
- [ ] Risks and dependencies considered.
- [ ] Work divided into practical phases.
- [ ] Verification planned.
- [ ] Approval requirements identified.
- [ ] Completion report planned.

## 11. Task Breakdown and Vertical Slices

- **Vertical Slices over Layers:** Prefer thin end-to-end slices that deliver and verify real behavior early (instead of finishing all schemas, then all APIs, then all UI before testing anything).
- **Explicit Out-of-Scope:** List what will *not* be changed in this task to prevent scope creep during implementation.
- **Dependency Ordering:** Sequence tasks so blocking contracts, schemas, or safety checks land first, and independent tasks are clearly marked.
- **Checkpoint Sizing:** Break work into small, commit-ready steps where each step has one concrete verification check and a clean rollback point.
