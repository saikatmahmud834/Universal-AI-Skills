# Universal-AI-Skills Bundle: Core AI & Orchestration (Part 3/3)

> Auto-generated copyright-safe bundle. Contains 4 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `01-core-ai/planning/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Implementation & Project Planning

## When to Use
- Before starting any multi-file feature, refactor, migration, or multi-phase project.
- Breaking a vague or high-risk goal into safe, reversible, verifiable vertical slices.

## When Not to Use
- Trivial single-line typos or obvious <10-line fixes where planning takes longer than fixing.
- Freezing an already-approved plan into an implementation kickoff packet (use project-planning-handoff).

## Purpose
Prevent wasted code, missed dependencies, and big-bang failures by structuring work into ordered vertical slices where every step has a concrete check.

## Decision Rules
- **If** Task is trivial (1 file, <15 lines, zero risk) -> **Then** Skip formal planning; state a 1-line intent and execute.
- **If** Task is medium (2-5 files, single session) -> **Then** Write a concise 5-10 line inline plan (Goal, Files, Steps + Verify cmd, Risks) before editing.
- **If** Task is large (6+ files, multi-phase, schema/API changes, or high risk) -> **Then** Create a durable vertical-slice PLAN.md with milestones, non-goals, rollback plan, and user sign-off before coding.
- **If** Implementation reveals a broken assumption or unexpected blocker -> **Then** Stop and re-plan explicitly rather than improvising silently off-plan.

## Workflow
1. Clarify exact Objective, Success Criteria, Constraints, and Non-Goals.
2. Inspect real codebase/environment first so the plan reflects reality, not guesses.
3. Slice work vertically (Walking Skeleton -> Core Slice -> Polish) rather than horizontally so each milestone delivers verifiable value.
4. Attach exact target files, dependencies, and a runnable Verification Command to every step.
5. Identify top 2-3 failure risks, rollback strategy, and approval gates; confirm plan before execution.

## Output Contract
- **plan_template:**
  - Objective & Non-Goals
  - Assumptions & Constraints
  - Ordered Vertical Slices (Step -> Files -> Exact Verify Command)
  - Risks, Approval Gates & Rollback Path

## Failure Recovery
- **Failure:** A milestone turns out 3x bigger than estimated -> **Recovery:** Split it immediately into a smaller shippable slice + deferred follow-up slice; never push through a bloated unverified mega-diff.

## Anti-Patterns
- Writing horizontal plans ('build all DB tables, then all APIs, then all UI, test at the very end').
- Listing vague steps like 'implement backend' with zero file paths or verification checks.
- Planning without reading the current repository or constraints first.
- Skipping non-goals so scope silently balloons mid-execution.

## Worked Example
- **scenario:** Add JSON dual-sync bundles to Universal-AI-Skills repo.
- **plan:**
  - Goal: Support skill.json -> synced SKILL.md + <=23KB bundles-json/*.json without breaking quality.yml.
  - Non-Goals: Do not delete existing SKILL.md or alter main branch directly.
  - Slice 1: Build scripts/sync_json_skills.py -> Verify: python3 scripts/sync_json_skills.py exits 0.
  - Slice 2: Upgrade domain skills -> Verify: sync + commit + push per domain.
  - Risk & Rollback: Work on feature branch; rollback cleanly via git checkout main if needed.

## Auto-Switch Triggers (Load Next Skill When)
- If Approved plan is ready to hand off to an implementing agent -> load `project-planning-handoff`
- If Need to evaluate competing technical designs before planning -> load `reasoning`
- If System design or module boundaries are unclear -> load `architecture`

## Verification Checklist
- [ ] Plan depth matches task complexity (no over-planning trivial edits, no winging large ones).
- [ ] Objective, non-goals, and assumptions are unmistakable.
- [ ] Work is sliced vertically with an exact verification check per step.
- [ ] Risks, rollback path, and human approval gates are explicitly noted.

---

## Skill: `01-core-ai/project-planning-handoff/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Project Planning Handoff

## When to Use
- Transitioning a new project, feature, or major refactor from approved plan/design into active implementation.
- Ensuring an implementing human or AI agent starts Milestone 1 without re-debating resolved decisions.

## When Not to Use
- Designing the roadmap or comparing options (use planning or reasoning).
- Pausing an already in-progress coding session mid-diff (use handoff).

## Purpose
Close the gap between approved plan and first clean commit using a strict Definition-of-Ready gate and a durable, version-controlled Kickoff Packet.

## Decision Rules
- **If** Any of the 6 Definition-of-Ready items is missing (goal/non-goals, locked decisions, vertical slices, file map, verify cmds, approval gates) -> **Then** BLOCK kickoff and resolve the missing item with the stakeholder first.
- **If** Feature is small (1-3 files) -> **Then** Use a 10-line inline Kickoff Block inside the task prompt.
- **If** Feature is medium/large (4+ files or multi-session) -> **Then** Commit docs/PLAN-<feature>.md (plus ADRs for irreversible decisions) before coding.
- **If** Implementing agent finds the real repo contradicts the Kickoff Packet -> **Then** STOP immediately, log the mismatch, and update the packet before improvising code.

## Workflow
1. Run the 6-point Definition-of-Ready (DoR) gate against the approved plan.
2. Verify target repo branch, base commit SHA, and file paths against live files.
3. Write the standardized Kickoff Packet with locked decisions, non-goals, expected file map, and vertical milestones.
4. Attach exact runnable verification commands and explicit First Executable Action.
5. Scrub all secrets or private credentials before storing in version control.

## Output Contract
- **kickoff_packet_fields:**
  - Objective & Non-Goals
  - Repo / Branch / Base SHA
  - Locked Decisions + Rationale (do not re-litigate)
  - Expected File Map (Create / Modify / Do Not Touch)
  - Vertical Milestones + Exact Verify Command each
  - Risks & Human Approval Gates
  - Exact First Executable Action

## Failure Recovery
- **Failure:** A milestone hits an unexpected external blocker -> **Recovery:** Split into an unblocked vertical slice + an explicitly tagged BLOCKED(reason, owner) item instead of stalling silently.
- **Failure:** New ideas appear mid-execution -> **Recovery:** Log them under Deferred/Phase 2 instead of silently mutating active milestones.

## Anti-Patterns
- Handing off a vague wishlist ('improve auth') with no file map or non-goals.
- Starting code while irreversible schema or API choices remain undecided.
- Confusing initial project kickoff with mid-session dirty-diff handoffs (handoff).
- Committing secrets or unverified guessed commands into planning docs.

## Worked Example
- **scenario:** Kickoff for Offline CSV Export in an Android Notes app.
- **packet:**
  - Objective: Export filtered notes to UTF-8 CSV via Android SAF with zero network permissions. Non-Goals: Cloud sync, PDF.
  - Locked Decisions: Use ACTION_CREATE_DOCUMENT (no legacy storage perms); stream via BufferedWriter on Dispatchers.IO.
  - File Map: Create CsvNoteExporter.kt + Test; Modify SettingsScreen.kt; Do Not Touch AppDatabase.kt.
  - M1: Pure RFC-4180 writer + Bangla UTF-8 unit tests -> Verify: ./gradlew :app:testDebugUnitTest --tests '*CsvNoteExporterTest*'.
  - M2: Wire SAF launcher + snackbar errors -> Verify: ./gradlew :app:assembleDebug :app:lintDebug.
  - First Action: Read data/model/Note.kt, then build M1.

## Auto-Switch Triggers (Load Next Skill When)
- If Repository lacks AGENTS.md or verified commands -> load `ai-coding-project-setup`
- If Starting active implementation of Milestone 1 -> load `claude-code-master-workflow`
- If Pausing active coding mid-session later -> load `handoff`

## Verification Checklist
- [ ] All 6 Definition-of-Ready criteria pass before implementation begins.
- [ ] Non-goals, locked decisions, and do-not-touch zones are explicit.
- [ ] Every milestone is a vertical slice with a real verify command.
- [ ] File paths and base branch were verified against the actual repo.
- [ ] Zero secrets or private credentials appear in the packet.

---

## Skill: `01-core-ai/reasoning/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Structured Reasoning & Tradeoff Analysis

## When to Use
- High-stakes architecture decisions, tricky root-cause mysteries, conflicting requirements, or irreversible tradeoffs.
- Whenever first-impulse answers risk hidden failure modes or confirmation bias.

## When Not to Use
- Straightforward deterministic lookups or trivial formatting tasks.

## Purpose
Replace shallow intuition with disciplined, transparent reasoning that surfaces hidden assumptions, compares concrete alternatives, and picks the safest reversible path.

## Decision Rules
- **If** Investigating a bug or failure (Diagnostic Mode) -> **Then** List observed symptoms, form 2-3 competing hypotheses, and design the fastest falsification test to eliminate wrong causes.
- **If** Choosing between designs/tools (Tradeoff Mode) -> **Then** Compare at least 2 realistic alternatives (including 'do nothing / simplest option') across cost, risk, reversibility, and maintenance.
- **If** Operating with incomplete information (Uncertainty Mode) -> **Then** Separate Verified Facts, Explicit Assumptions, and Inferences; pick the most reversible low-regret option until evidence arrives.
- **If** Strongly favoring Option A -> **Then** Steelman Option B (give its strongest honest argument) and ask 'What evidence would prove Option A wrong?' before deciding.

## Workflow
1. Define the exact question, constraints, and what makes a choice reversible vs irreversible.
2. Separate Verified Facts (observed) from Assumptions (guessed) and Inferences (derived).
3. Select the right reasoning mode (Diagnostic, Tradeoff, or Uncertainty) and compare >=2 concrete alternatives.
4. Stress-test the leading option: failure modes, edge cases, second-order effects, and a falsification check.
5. Deliver a clear recommendation, exact rationale, and what new evidence would trigger changing the decision.

## Output Contract
- **decision_brief_fields:**
  - Verified Facts vs Explicit Assumptions
  - Options Compared (with pros, cons, reversibility)
  - Failure Modes & Falsification Test
  - Clear Recommendation + Revisit Trigger

## Failure Recovery
- **Failure:** Analysis paralysis with >4 options -> **Recovery:** Eliminate dominated options using hard constraints until only the top 2 viable tradeoffs remain.

## Anti-Patterns
- Presenting an unverified assumption as an established fact.
- Comparing your preferred choice only against a ridiculous strawman alternative.
- Ignoring reversibility—treating a 1-way schema lock like a trivial 2-way toggle.
- Hiding uncertainty behind overconfident prose.

## Worked Example
- **scenario:** Should Universal-AI-Skills replace SKILL.md with skill.json, or dual-sync?
- **analysis:**
  - Fact: .github/workflows/quality.yml requires SKILL.md with YAML frontmatter; Web AIs read <=23KB JSON cleanly.
  - Option A (Replace SKILL.md): Breaks existing CI, Claude Code standard, and build_bundles.py.
  - Option B (Single-source skill.json -> auto-generated SKILL.md + bundles-json/*.json): Zero CI breakage, reversible, serves both Web AIs and CLI agents.
  - Recommendation: Option B. Revisit trigger: Only drop SKILL.md if all downstream tools and CI migrate natively to JSON.

## Auto-Switch Triggers (Load Next Skill When)
- If Turning the chosen option into an execution roadmap -> load `planning`
- If Tracing a software bug systematically -> load `root-cause-analysis`
- If Validating factual claims from external sources -> load `fact-checking`

## Verification Checklist
- [ ] Verified facts, assumptions, and inferences are cleanly separated.
- [ ] At least 2 serious alternatives were compared honestly (no strawman).
- [ ] Reversibility, failure modes, and a falsification check were evaluated.
- [ ] Final recommendation includes clear rationale and revisit trigger.

---

## Skill: `01-core-ai/verification/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Evidence-Based Verification Gate

## When to Use
- Mandatory final gate before declaring ANY coding, research, audit, bundle build, or media task complete.
- Whenever validating fixes, generated files, JSON/YAML syntax, or environment commands.

## When Not to Use
- Never skipped on deliverables—only omitted during pure open-ended brainstorming where no claim of completion is made.

## Purpose
Eliminate false 'done' claims, silent regressions, and hallucinated test passes by requiring fresh, primary evidence for every completion claim.

## Decision Rules
- **If** A check was executed AFTER the final edit and exited cleanly -> **Then** Report PASS with the exact command and key observed output.
- **If** A check ran BEFORE the last edit -> **Then** Treat it as STALE—re-run it after the final edit or report it as NOT RUN (stale).
- **If** You are in Web AI or lack the required tool/runtime/network to run a check -> **Then** Never claim PASS—report NOT RUN or BLOCKED honestly with the exact command the user/CI should run.
- **If** A check fails even partially -> **Then** Report FAIL with exact error/exit code and stop—never rationalize failures away as 'probably unrelated' without proving why.

## Workflow
1. Map every deliverable claim to a concrete verification check (test, linter, json/schema check, diff inspection, or source cross-check).
2. Run the checks AFTER the final edit (never rely on pre-edit runs).
3. Inspect the actual diff/output line-by-line for regressions, leftover debug code, truncated files, or leaked secrets.
4. Emit a compact Verification Report tagging every item explicitly as PASS, FAIL, NOT RUN, or BLOCKED.

## Output Contract
- **verification_report_block:**
  - Checks Run: <exact command> -> PASS | FAIL (exit code + 1-line summary)
  - Not Run / Blocked: <check name> -> NOT RUN | BLOCKED (<exact reason>)
  - Diff / Artifact Audit: <verified clean or exact issue found>
  - Final Verdict: READY | NEEDS FIX | BLOCKED

## Failure Recovery
- **Failure:** A check fails during final gate -> **Recovery:** Fix the root cause cleanly and re-run the check from scratch; never silence or weaken assertions to force PASS.
- **Failure:** Output appears partially cut off or corrupted -> **Recovery:** Validate structure mechanically (e.g., json.loads / byte-size check) and regenerate cleanly.

## Anti-Patterns
- Saying 'all tests pass' without executing them after the final edit.
- Using hedge words ('should work', 'looks fine') as a substitute for running a real check.
- Claiming Web AI 'loaded all URLs' or 'verified locally' when a fetch failed or no shell exists.
- Ignoring warnings, partial failures, or dirty unintended files in git status.

## Worked Example
- **scenario:** Verifying Core AI JSON skill sync on Termux.
- **report:**
  - Checks Run: python3 scripts/sync_json_skills.py -> PASS (all JSON bundles <= 23000B).
  - Not Run: GitHub Actions gitleaks runner -> NOT RUN locally (runs automatically on PR/push).
  - Final Verdict: READY for domain commit & push.

## Auto-Switch Triggers (Load Next Skill When)
- If Verification caught a failing bug needing diagnosis -> load `root-cause-analysis`
- If Reviewing code quality and security before merge -> load `code-review`
- If Auditing AI-generated images or videos before delivery -> load `video-qa-defect-detection-and-delivery-gate`

## Verification Checklist
- [ ] Every completion claim maps to fresh post-edit evidence.
- [ ] Exact commands and exit statuses are reported honestly.
- [ ] Unrun or environment-blocked checks are explicitly marked NOT RUN / BLOCKED.
- [ ] Diff/artifacts checked for unintended edits, truncation, or leaked secrets.
