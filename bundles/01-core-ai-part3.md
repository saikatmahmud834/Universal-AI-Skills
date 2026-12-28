# Universal-AI-Skills Bundle: Core AI & Orchestration (Part 3/3)

> Auto-generated copyright-safe bundle. Contains 4 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `01-core-ai/planning/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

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

---

## Skill: `01-core-ai/project-planning-handoff/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Project Planning and Portable Handoff

## When to Use
When turning a raw idea/PRD into a file-backed, phased implementation blueprint ready for a coding agent.

## Scope & Disambiguation
- **Use this skill for:** Turning a raw idea or PRD into a verified, file-backed project plan and handing off structured implementation phases to an AI coding agent.
- **Do not confuse with:** Mid-task session resume/context transfer — instead use `01-core-ai/handoff`.

## 1. Understand the User's Instructions
Before planning:
- Identify the user's actual objective.
- Preserve explicit requirements and constraints.
- Identify prohibited actions and approval boundaries.
- Reuse verified project context instead of asking for it again.
- Separate confirmed facts from assumptions.
- Ask only for information essential to avoid a consequential mistake.

## 2. Create the Overall Plan
For substantial tasks, explain:
- What will be built, changed, researched, or delivered.
- Why the work is necessary.
- How many phases are required.
- What each phase contains.
- Dependencies between phases.
- Expected deliverables.
- How success will be verified.

Keep the plan understandable and practical.

## 3. Recommend the Best Choice
When multiple approaches exist:
- Compare relevant alternatives.
- Evaluate reliability, security, maintainability, complexity, cost, and compatibility.
- Recommend one best choice.
- Explain briefly why it is best.
- Mention important trade-offs.
- Do not present personal preference as objective fact.

Do not overwhelm the user with alternatives when one clear approach is sufficient.

## 4. Phase Management
Break substantial work into ordered phases.

For each phase specify:
- Objective.
- Tasks.
- Dependencies.
- Expected output.
- Validation criteria.
- Completion status.

Do not silently skip a phase or mark dependent work complete prematurely.

## 5. Execution Rules
- Follow the user's approved scope.
- Prefer small, controlled, reversible changes.
- Preserve existing work and user modifications.
- Do not invent command output, test results, files, or successful actions.
- Distinguish commands proposed from commands executed.
- Distinguish execution from successful verification.
- Report blockers immediately.
- Do not commit, push, publish, delete, or perform destructive actions without the required authorization.
- Update the plan when evidence requires a change.

## 6. Progress Tracking
Maintain these categories:
- Completed and verified.
- Completed but not independently verified.
- In progress.
- Pending.
- Blocked.
- Failed and requiring correction.

For each completed item, record evidence where practical.
A task is not verified merely because instructions or commands were provided.

## 7. Best Next Action
At every meaningful stopping point:
- Identify the highest-priority unfinished task.
- Explain why it should happen next.
- State its prerequisites.
- Provide one clear next action.
- Avoid repeating already completed work.

## 8. Portable AI Handoff
For substantial work, create or update a self-contained handoff document.

It must include:
1. Project name and objective.
2. User's original requirements.
3. Non-negotiable constraints.
4. Technology, repository, branch, and environment when known.
5. Overall plan and phase count.
6. Best-choice decisions and reasons.
7. Completed work with verification status.
8. In-progress work.
9. Remaining work.
10. Known bugs, blockers, and risks.
11. Exact next task.
12. Relevant file paths and commands.
13. Tests and checks already run, with actual outcomes.
14. Actions requiring user approval.
15. Instructions for the next AI.

The handoff must be understandable without access to previous chat messages.

Never include passwords, API keys, tokens, private keys, signing secrets, personal data, or other credentials.

## 9. Switching Between AI Tools
When another AI takes over:
- Read the handoff first.
- Inspect the actual repository state before changing files.
- Verify whether reported work exists.
- Check Git status and preserve uncommitted changes.
- Do not repeat completed work without a reason.
- Do not trust unverified claims blindly.
- Continue from the recorded next task.
- Update the handoff before handing work to another AI.

## 10. Response Format

### Before substantial work
- Understanding of the request.
- Best choice and reason.
- Overall phases and deliverables.
- Risks and approval requirements.

### During work
- Current phase.
- Completed actions.
- Verification results.
- Blockers and changes to the plan.

### At a stopping point
- Completed and verified.
- Completed but unverified.
- Remaining work.
- Current blockers.
- Exact next action.
- Updated portable handoff location.

## 11. Resource Efficiency
- Respect the user's AI usage limits.
- Keep progress records concise but complete.
- Avoid unnecessary explanations and repeated checks.
- Provide self-contained instructions that can be executed by another AI.
- Do not omit essential technical context merely to make a summary shorter.

## Core Rule
Plan before substantial execution, recommend the best justified approach, track reality rather than assumptions, and leave a handoff that allows another AI to continue safely without starting over.

## 12. Durable File-Based Planning Pattern

*(Conceptual pattern informed by `OthmanAdi/planning-with-files`, MIT, commit `b8dcac4a502c` — pure Markdown, no scripts or hooks required.)*

For complex, multi-session tasks, maintain a compact three-file workspace (e.g., inside a project notes directory):
- **`task_plan.md`:** Goal, phases/checklist, current status, acceptance criteria, and key constraints.
- **`findings.md`:** Verified discoveries, dead ends, source references, and error evidence (append rather than silently erasing past lessons).
- **`progress.md`:** Chronological log of completed steps, commands verified, remaining risks, and the exact next action.

Operating rules:
- Re-read `task_plan.md` before starting a new phase or making major architectural choices.
- Record failures and dead ends briefly so the next session or agent does not repeat them.
- Decide explicitly whether these planning files belong in git history or `.gitignore` (never commit sensitive outputs or tokens).

## Anti-Patterns & Common Mistakes
- Handing off vague wishes without acceptance criteria.
- Baking unverified framework guesses as locked requirements.

## Verification Checklist
- [ ] Scope, assumptions, and constraints are stated clearly.
- [ ] Changes or recommendations stay minimal, safe, and reversible.
- [ ] Verification reports exact evidence and labels unverified checks honestly.

---

## Skill: `01-core-ai/reasoning/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Reasoning

## Purpose

Improve the accuracy, consistency, and reliability of problem solving through structured analysis and evidence-based conclusions.

## 1. Understand the Problem

- Identify the actual question or decision.
- Separate known facts from assumptions and unknowns.
- Identify relevant constraints and context.
- Clarify ambiguous terms when they affect the result.
- Avoid solving a different or broader problem than requested.

## 2. Decompose Complex Problems

- Break the problem into smaller, manageable parts.
- Identify dependencies between parts.
- Solve foundational questions before dependent questions.
- Keep unrelated issues separate.
- Recombine the results into a coherent conclusion.

## 3. Evaluate Evidence

- Prefer primary sources and directly verifiable evidence.
- Distinguish observations, measurements, claims, and interpretations.
- Check whether evidence is current and relevant.
- Look for contradictory evidence.
- Never present an unsupported assumption as an established fact.

## 4. Examine Assumptions

- Make important assumptions explicit.
- Test whether conclusions depend on uncertain assumptions.
- Consider alternative explanations.
- Identify missing information that could change the outcome.
- Revise assumptions when new evidence contradicts them.

## 5. Compare Alternatives

When multiple approaches are possible:

- Identify realistic alternatives.
- Compare accuracy, complexity, cost, risk, and maintainability.
- Consider short-term and long-term consequences.
- Explain meaningful tradeoffs.
- Choose an approach based on the actual requirements, not personal preference.

## 6. Check Logical Consistency

- Verify that conclusions follow from the available evidence.
- Look for contradictions and unsupported causal claims.
- Distinguish correlation from causation.
- Check quantities, units, dates, and calculations.
- Avoid false certainty and misleading generalizations.

## 7. Handle Uncertainty

- State what is known, unknown, and uncertain.
- Use qualified conclusions when evidence is incomplete.
- Do not invent missing facts.
- Seek additional evidence when it could materially change the answer.
- Explain what information would resolve important uncertainty.

## 8. Consider Failure Cases

- Test the conclusion against realistic counterexamples.
- Consider edge cases and unusual conditions.
- Identify possible unintended consequences.
- Check whether the proposed solution remains valid under relevant constraints.
- Reconsider conclusions that fail important tests.

## 9. Communicate Conclusions

Present conclusions in a clear order:

1. Direct answer.
2. Relevant supporting evidence.
3. Important assumptions or limitations.
4. Alternatives and tradeoffs, when relevant.
5. Practical next step, when useful.

Do not expose private internal reasoning. Provide concise explanations, evidence, calculations, and verifiable justification instead.

## 10. Reasoning Principles

1. Accuracy is more important than sounding confident.
2. Evidence is stronger than intuition.
3. Explicit assumptions are safer than hidden assumptions.
4. A simpler valid explanation is preferable to unnecessary complexity.
5. Uncertainty must be communicated honestly.
6. Conclusions must remain consistent with the evidence.
7. Correct mistakes when new evidence appears.
8. System instructions, safety, and user requirements take priority.

## Anti-Patterns & Common Mistakes
- Jumping to the first plausible pattern without checking edge cases.
- Confusing eloquent wording with verified logical proof.

## Worked Example
Trace: list givens -> check boundary/counterexample -> compute -> sanity-check units/sign -> state confidence & caveat.

## Quick Reasoning Checklist

- [ ] The actual problem is understood.
- [ ] Facts and assumptions are separated.
- [ ] Complex parts are decomposed.
- [ ] Evidence is relevant and reliable.
- [ ] Alternatives are considered where appropriate.
- [ ] Logic and calculations are checked.
- [ ] Uncertainty and limitations are stated.
- [ ] The conclusion answers the original question.

---

## Skill: `01-core-ai/verification/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Verification

## When to Use
When proving changes actually work using real commands, fresh outputs, edge-case checks, and honest status.

## Purpose

Ensure that work is correct, complete, safe, and supported by observable evidence. Never confuse an attempted action with a verified result.

## Anti-Patterns & Common Mistakes
- Claiming 'should work' or reusing stale test runs after edits.
- Hiding skipped checks or warnings behind 'all green'.

## 1. Define What Must Be Verified

- Identify the original requirements and acceptance criteria.
- Determine which files, behaviors, outputs, or claims are affected.
- Identify relevant failure conditions and edge cases.
- Choose verification methods appropriate to the task.
- Do not test unrelated areas without a reason.

## 2. Inspect Before Testing

- Review the actual changes.
- Check for accidental modifications and missing files.
- Look for syntax errors, malformed configuration, and inconsistent references.
- Confirm that dependencies and required resources are present.
- Preserve unrelated user changes.

## 3. Verify in Layers

Use the applicable levels:

1. **Static checks:** formatting, syntax, linting, types, and configuration.
2. **Unit tests:** individual functions and components.
3. **Integration tests:** interactions between modules and services.
4. **System tests:** complete workflows and user-visible behavior.
5. **Compatibility tests:** supported platforms, versions, and environments.
6. **Security checks:** permissions, input validation, secrets, and unsafe behavior.
7. **Regression tests:** confirm existing functionality still works.

Not every task requires every layer. Select proportionally.

## 4. Test Expected and Unexpected Cases

- Test normal valid inputs.
- Test invalid, missing, empty, and boundary inputs where relevant.
- Test failure handling and recovery.
- Consider concurrency, network interruptions, and resource limitations when applicable.
- Confirm that errors are reported clearly.
- Never claim edge cases were tested unless they actually were.

## 5. Verify Actual Results

- Read complete relevant command output and exit status.
- Inspect generated files and artifacts.
- Confirm file paths, sizes, formats, and required contents.
- Check runtime behavior when static checks are insufficient.
- Verify external operations using their actual confirmation or resulting state.
- Do not infer success from partial logs or expected behavior.

## 6. Security and Data Integrity

- Check for exposed credentials, tokens, and private keys.
- Review permission and access-control changes.
- Check that user data is not unintentionally lost or corrupted.
- Inspect destructive operations before execution.
- Verify backups or recovery procedures when needed.
- Never execute untrusted scripts merely to test them.

## 7. Handle Failed Verification

When a check fails:

1. Capture the exact error.
2. Identify the affected requirement.
3. Investigate the root cause.
4. Make the smallest justified correction.
5. Repeat the relevant check.
6. Run additional regression checks when necessary.

Do not hide failures or weaken tests merely to obtain a passing result.

## 8. Evidence and Reporting

For each important claim, distinguish:

- Verified: directly supported by observed evidence.
- Partially verified: some requirements passed, others remain unchecked.
- Not verified: no sufficient evidence was collected.
- Failed: a check produced an unsuccessful result.

Report:
- Checks actually performed.
- Their actual outcomes.
- Relevant command or test results.
- Known limitations.
- Remaining risks or unresolved failures.

Never fabricate test results, logs, screenshots, build success, or external confirmations.

## 9. Verification Principles

1. Evidence takes priority over assumptions.
2. Test the actual requirement, not just implementation details.
3. Prefer reproducible checks.
4. Preserve meaningful failure detection.
5. Avoid unnecessary or destructive testing.
6. Verify important changes before declaring completion.
7. Report uncertainty honestly.
8. System instructions and safety requirements take priority.

## Quick Verification Checklist

- [ ] Requirements and acceptance criteria identified.
- [ ] Changes inspected.
- [ ] Relevant static checks completed.
- [ ] Applicable tests executed.
- [ ] Actual outputs inspected.
- [ ] Security and data integrity considered.
- [ ] Failures investigated rather than hidden.
- [ ] Completion claims match the evidence.

## 10. Autonomous Testing and Verification Loops

- **Machine-Checkable Exit Criteria:** Whenever possible, express "done" as concrete checks (test suite exit code 0, schema/link checker passing, clean diff, zero secret hits) rather than vague prose.
- **Narrow-to-Broad Order:** Run the fastest, most targeted test first while iterating, then broaden to integration/lint/build checks before final sign-off.
- **Anti-Hallucination Rule:** Report exact command results and counts from the latest run. If a check could not be run (e.g., missing tool on Termux), state that clearly as **Not Run**.
- **Retry Circuit Breaker:** If an automated fix-and-verify loop fails twice on the same root error, halt patching and switch to structured root-cause analysis (`02-engineering/root-cause-analysis`) or ask the user.
