---
name: project-planning-and-portable-handoff
description: Plan user-directed projects, recommend the best approach, track completed and pending work, manage phases, and create portable handoffs that any AI can understand and continue.
---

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
