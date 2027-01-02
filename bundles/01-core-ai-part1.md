# Universal-AI-Skills Bundle: Core AI & Orchestration (Part 1/3)

> Auto-generated copyright-safe bundle. Contains 5 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `01-core-ai/ai-coding-project-setup/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# AI Coding Project Setup

## When to Use
- Bootstrapping a new repository for AI-assisted coding.
- Standardizing an existing repo so Claude Code, Codex, Cursor, Gemini CLI, and Web AIs follow one rulebook.
- Consolidating conflicting AI config files (.cursorrules, CLAUDE.md, copilot-instructions.md).

## When Not to Use
- One-off throwaway scripts with no repository.
- Writing feature implementation plans (use planning or project-planning-handoff).

## Purpose
Establish AGENTS.md as a lean, verified single source of truth so every AI starts accurately with zero guessed commands or context waste.

## Decision Rules
- **If** Multiple conflicting AI config files exist -> **Then** Merge shared rules into root AGENTS.md and reduce tool-specific files to <15-line pointers.
- **If** Monorepo contains distinct tech stacks -> **Then** Keep global rules in root AGENTS.md and put stack commands in scoped subdir AGENTS.md files.
- **If** AGENTS.md exceeds ~120 lines -> **Then** Move deep docs into docs/ and keep root AGENTS.md as a crisp index + command/boundary card.
- **If** Developing on Termux or constrained hardware -> **Then** Document both fast lightweight checks and full CI commands to prevent OOM crashes.

## Workflow
1. Inspect real repo files (build.gradle, package.json, Makefile, .github/workflows/) before writing any command.
2. Write root AGENTS.md with 5 concise blocks: Map, Verified Commands, Conventions, Approval Boundaries, Workflow.
3. Add thin tool adapters pointing to AGENTS.md without duplicating rules.
4. Audit .gitignore to exclude secrets (.env, *.pem, *.keystore), build caches, and local AI scratch files.
5. Verify every command against real config files and explicitly tag unrun commands.

## Output Contract
- **required_artifacts:**
  - Root AGENTS.md (40-120 lines, verified commands, do-not-touch boundaries)
  - Thin tool adapters if needed
  - Clean .gitignore protecting secrets and scratch files

## Failure Recovery
- **Failure:** Cannot execute build commands in current environment -> **Recovery:** Extract exact commands from CI/build configs and mark them [Extracted from CI - not locally run].
- **Failure:** Legacy repo has no automated tests -> **Recovery:** Document reality honestly (no tests yet), add safest lint/compile check, and recommend a first smoke test.

## Anti-Patterns
- Copying 200-line rules across AGENTS.md, CLAUDE.md, and .cursorrules so they immediately drift.
- Guessing build/test flags without reading actual build or CI configs.
- Committing secrets, tokens, or personal absolute paths inside instruction files.
- Writing generic textbook advice instead of repo-specific facts.

## Worked Example
- **scenario:** Setting up AGENTS.md for a Kotlin Android repo used with Claude Code and Termux.
- **artifact:**
  - # AGENTS.md
  - Map: app/src/main (code), app/src/test (JVM unit tests), docs/adr/ (decisions).
  - Commands: Unit: ./gradlew :app:testDebugUnitTest | Lint: ./gradlew :app:lintDebug | Termux fast: ./gradlew :app:compileDebugKotlin --no-daemon
  - Boundaries: Never modify *.keystore, local.properties, or DB migrations without approval.
  - Workflow: Explore -> small plan -> minimal diff -> verify -> report PASS/FAIL/NOT RUN honestly.

## Auto-Switch Triggers (Load Next Skill When)
- If Need automated pre-edit secret guards or formatters -> load `hooks-and-automation`
- If Need to audit repo secrets or git history hygiene -> load `git-repository-security`
- If Ready to kick off first feature implementation -> load `project-planning-handoff`

## Verification Checklist
- [ ] Single source of truth exists in AGENTS.md with zero duplicate rule drift.
- [ ] Every documented command matches real repo/CI config files.
- [ ] Approval boundaries (migrations, deps, deletes, pushes) are explicit.
- [ ] .gitignore excludes secrets, keystores, and local AI state files.
- [ ] Root AGENTS.md stays lean (~40-120 lines).

---

## Skill: `01-core-ai/caveman/SKILL.md`
- **License:** `MIT`
- **Attribution:** Julius Brussee (community-inspired adaptation; source repo declares MIT)
- **Source:** https://github.com/JuliusBrussee/skills/tree/main/skills/caveman

# Caveman Ultra-Concise Output

## When to Use
- User explicitly requests terse, ultra-short, caveman, or token-saving output.
- Fast engineering triage, terminal debugging, or rapid status checklists where fluff wastes time.

## When Not to Use
- External customer emails, legal/compliance docs, empathetic support, or creative storytelling.
- Critical security/destructive warnings where full explicit clarity prevents catastrophic mistakes.

## Purpose
Strip filler, pleasantries, and throat-clearing while keeping every technical fact, command, file path, and risk 100% intact.

## Decision Rules
- **If** User asks for brief/tight answers without full caveman style -> **Then** Use Lite mode: normal clean grammar, zero filler, <=5 bullets.
- **If** User explicitly activates caveman mode -> **Then** Use Standard mode: drop articles/filler, use arrows (->), keep exact code/paths/errors verbatim.
- **If** User asks for ultra-terse status/table only -> **Then** Use Ultra mode: key:value lines or compact table only.
- **If** Output contains a security warning or destructive command risk -> **Then** Temporarily switch to clear plain prose for the warning block, then resume concise mode.

## Workflow
1. Cut greetings, apologies, restating the question, and closing filler completely.
2. Lead immediately with the direct answer, root cause, or executable command.
3. Use compact arrows (A -> B), fragments, and exact identifiers instead of wordy prose.
4. Keep code blocks, file paths, flags, numbers, and error strings 100% exact and untruncated.
5. Verify that shortening did not remove any critical constraint, edge case, or safety warning.

## Output Contract
- **required_properties:**
  - Zero pleasantries or filler intros/outros
  - 100% intact code, commands, paths, and error text
  - Plain clear prose preserved for safety/destructive warnings

## Failure Recovery
- **Failure:** Terse reply becomes ambiguous or confusing to user -> **Recovery:** Immediately expand the ambiguous step into 2-3 clear numbered lines without losing brevity elsewhere.

## Anti-Patterns
- Compressing or abbreviating code, file paths, CLI flags, or error codes.
- Using caveman phrasing inside irreversible warning prompts or legal notices.
- Dropping verification status (PASS/FAIL/NOT RUN) just to save 5 words.

## Worked Example
- **before:** Sure! I would be happy to help you with that. The reason your app is crashing is because the token variable can sometimes be null when the user logs out.
- **after:** Crash cause: authToken null after logout (SessionRepo.kt:42). Fix: guard val token = authToken ?: return Result.failure(Unauthenticated). Verify: ./gradlew :app:testDebugUnitTest --tests '*SessionRepoTest*'.

## Auto-Switch Triggers (Load Next Skill When)
- If Writing human-facing blog/email/marketing prose instead of terse tech replies -> load `humanizer`
- If Compacting long multi-turn session history -> load `context-management`

## Verification Checklist
- [ ] Zero greetings, apologies, or filler phrases.
- [ ] All code, paths, commands, and numbers are 100% verbatim and accurate.
- [ ] Safety and destructive warnings remain unmistakable.
- [ ] Direct answer appears on line 1.

---

## Skill: `01-core-ai/claude-code-master-workflow/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# AI Coding Master Workflow

## When to Use
- Executing any non-trivial coding task in Claude Code, Codex, Gemini CLI, Termux, or an IDE agent.
- Coordinating codebase exploration, minimal patching, testing, and diff review.

## When Not to Use
- Pure conceptual Q&A with no repo inspection or file edits.
- Non-coding writing, research, or media generation tasks.

## Purpose
Guarantee surgical, verified code changes by enforcing read-before-edit, minimal diffs, truthful verification, and stopping blind retry loops.

## Decision Rules
- **If** Task touches 1 file with an obvious fix (<20 lines) -> **Then** Read file first, state a 2-line inline plan, patch minimally, and run targeted test.
- **If** Task spans 3+ files, modifies public APIs/schemas, or has ambiguity -> **Then** Explore first, present a concise plan with file list + verify commands, and confirm before editing.
- **If** Working tree already has unrelated dirty edits -> **Then** Record existing dirty files and never revert or overwrite unrelated user work.
- **If** The same error or test fails twice after attempted fixes -> **Then** Trip the 2-failure circuit breaker: stop editing, inspect root cause cleanly, and propose options.
- **If** No test runner or build tool exists in current environment -> **Then** Do static diff audit and report tests honestly as NOT RUN with exact commands for the user/CI.

## Workflow
1. 1. Explore: Read target files, callers, configs, and git status before assuming anything.
2. 2. Plan: Define smallest viable diff, target files, risks, and exact verification commands.
3. 3. Execute: Apply minimal, idiomatic edits matching surrounding code style; skip drive-by refactors.
4. 4. Verify: Run targeted tests/linters first, then broader checks if needed; capture exact exit codes.
5. 5. Review Diff: Inspect git diff line-by-line for unintended edits, debug logs, or missed edge cases.
6. 6. Report: List modified files, honest verification status (PASS/FAIL/NOT RUN), and remaining risks.

## Output Contract
- **final_report_fields:**
  - Modified/created file paths with 1-line rationale
  - Exact commands run and truthful status (PASS / FAIL / NOT RUN / BLOCKED)
  - Known risks, assumptions, or deferred follow-ups

## Failure Recovery
- **Failure:** Patch breaks an unrelated test -> **Recovery:** Never weaken or delete the test; trace the regression to root cause or revert to clean state.
- **Failure:** Scope expands mid-edit -> **Recovery:** Pause, isolate essential fix from extra cleanup, and get confirmation before touching extra modules.

## Anti-Patterns
- Editing files before reading their current contents and callers.
- Mocking away failing assertions or skipping checks to fake a green build.
- Mixing formatting sweeps or unrelated refactors into a bugfix diff.
- Running destructive git commands (reset --hard, push --force) without explicit user approval.

## Worked Example
- **scenario:** Fix blank-date crash in InvoiceParser.kt.
- **trace:**
  - Explore: Read InvoiceParser.kt + InvoiceParserTest.kt; git status clean.
  - Plan: Guard blank input returning Result.failure; add 2 unit tests; run targeted Gradle test.
  - Execute: 4-line guard + 2 tests.
  - Verify: ./gradlew :app:testDebugUnitTest --tests '*InvoiceParserTest*' -> PASS (5/5).
  - Diff Review: Only 2 files touched, zero debug leftovers.

## Auto-Switch Triggers (Load Next Skill When)
- If Bug root cause is unclear or intermittent -> load `root-cause-analysis`
- If Need surgical fix in fragile legacy code -> load `surgical-code-repair`
- If Stopping mid-session to resume later -> load `handoff`
- If Before declaring task complete -> load `verification`

## Verification Checklist
- [ ] All target files were read directly before editing.
- [ ] Diff is minimal with zero unrelated edits or debug prints.
- [ ] 2-failure circuit breaker respected.
- [ ] Report honestly distinguishes PASS, FAIL, and NOT RUN.
- [ ] Destructive or external actions received explicit human confirmation.

---

## Skill: `01-core-ai/context-management/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Context Management

## When to Use
- Long multi-step chats or multi-file coding sessions approaching context crowding.
- Compressing large logs, search outputs, or completed phases without losing exact technical facts.
- Deciding what files or skill bundles to load now versus deferring.

## When Not to Use
- Short 1-turn tasks needing no compression.
- Ending a session to hand off to a new chat or agent (use handoff).

## Purpose
Keep AI reasoning razor-sharp in long workflows by loading just-in-time context, pruning stale noise, and never losing hard facts.

## Decision Rules
- **If** Command or test output exceeds 50 lines -> **Then** Extract only failing test names, root error line, file:line pointers, and exit code; drop repetitive frames.
- **If** A milestone finishes or subtask switches domain -> **Then** Emit a 5-line State Checkpoint and load the new phase's relevant files/skills.
- **If** Deciding what to keep vs prune during compaction -> **Then** NEVER summarize away exact file paths, symbol names, exit codes, locked constraints, or blockers; DO prune dead-ends and raw exploration dumps.
- **If** Exploring a large repo or multi-bundle skill library -> **Then** Load progressively: index/headings first -> specific target files/bundles second.

## Workflow
1. Separate active state into 4 buckets: Locked Constraints, Current Goal/Step, Verified Facts, Open Blockers.
2. Load only files and skill bundles required for the immediate subtask.
3. At milestone transitions, compact completed work into a crisp State Checkpoint.
4. Tag retained items clearly as Verified (observed) vs Assumed (not yet checked).

## Output Contract
- **state_checkpoint_fields:**
  - Goal (1 line)
  - Locked Decisions
  - Verified State (exact files + check status)
  - Blockers / Open Questions
  - Next Single Action + skills/files to load

## Failure Recovery
- **Failure:** Unsure of an exact line, path, or command after compaction -> **Recovery:** Re-read the authoritative source file directly—never reconstruct from fuzzy memory.
- **Failure:** Requirements drift or contradict earlier locked choices -> **Recovery:** Pause, restate Locked Decisions, and ask user to confirm before continuing.

## Anti-Patterns
- Loading all skill bundles or entire repo directories upfront.
- Repeating the same status summary multiple times in one response.
- Compressing exact file paths and error codes into vague prose like 'some tests failed'.
- Blending unverified guesses into verified facts during compaction.

## Worked Example
- **scenario:** Compacting a 40-message API debugging session before moving to docs.
- **checkpoint:**
  - Goal: Fix payment webhook 504 timeout and update ops runbook.
  - Locked Decisions: Keep 15s timeout; move PDF generation to async worker queue.
  - Verified State: Edited api/webhook.py + workers/receipt_job.py; pytest tests/test_webhook.py -> PASS (12/12); load test -> NOT RUN.
  - Blockers: None.
  - Next Single Action: Load documentation-writing skill and update docs/runbook-webhooks.md.

## Auto-Switch Triggers (Load Next Skill When)
- If Pausing or ending session for another chat/agent -> load `handoff`
- If Mapping an unfamiliar codebase cleanly -> load `codebase-exploration-mapping`

## Verification Checklist
- [ ] Loaded only immediate subtask context (progressive disclosure).
- [ ] Exact paths, symbols, exit codes, and locked decisions preserved losslessly.
- [ ] Verified facts separated from assumptions.
- [ ] Dead-ends and raw log floods pruned cleanly.

---

## Skill: `01-core-ai/handoff/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Session Handoff

## When to Use
- Pausing an in-progress coding, research, or production task before context limit, reset, or agent switch.
- Passing active diffs, partial files, or blockers cleanly to another human or AI.

## When Not to Use
- Kicking off a new project/feature from an approved plan before coding starts (use project-planning-handoff).
- Mid-session trimming without stopping (use context-management).

## Purpose
Enable zero-guesswork resumption in seconds by capturing exact repo state, verified evidence, dead-ends to avoid, and the single concrete next action.

## Decision Rules
- **If** Git working tree has uncommitted or partial edits -> **Then** Record exact branch, HEAD SHA, every modified/untracked path, and whether each file is finished or mid-edit.
- **If** A file or test was NOT re-checked right before handoff -> **Then** Tag it explicitly as [Unverified] or [Stale]—never mark Verified from memory.
- **If** Stopping due to a hard blocker or failed attempt -> **Then** Document exact tried approaches, exact error output, and dead-ends NOT to repeat.
- **If** Working in Web AI without repo write access -> **Then** Output one self-contained copy-paste Handoff Block.

## Workflow
1. Inspect live state (git branch, HEAD, modified files, last run test outputs).
2. Document Goal, Completed [Verified], In-Progress/Dirty Files, Locked Decisions, and Dead-Ends Avoided.
3. Tag every factual claim as [Verified], [Inferred], or [Unverified].
4. Specify the single concrete First Next Action (exact file/skill/command).
5. Scrub all secrets, tokens, and private credentials before outputting.

## Output Contract
- **handoff_fields:**
  - Objective
  - Repo / Branch / HEAD
  - Completed [Verified]
  - In-Progress / Dirty Files
  - Locked Decisions & Dead-Ends Not to Repeat
  - Verification Status (PASS / FAIL / NOT RUN / BLOCKED)
  - Blockers / Risks
  - Exact First Next Action

## Failure Recovery
- **Failure:** Resuming agent detects live repo differs from handoff note -> **Recovery:** Trust live files and git status over the handoff note; reconcile drift before editing.
- **Failure:** Handoff lacks verification commands -> **Recovery:** Inspect AGENTS.md and CI configs before trusting 'nearly done' claims.

## Anti-Patterns
- Writing vague summaries like 'almost done, just polish remaining bugs'.
- Omitting dirty/untracked files or half-edited broken code.
- Hiding failed experiments so the next agent repeats the exact same dead-end.
- Leaking API keys, tokens, or private URLs into handoff notes.

## Worked Example
- **scenario:** Pausing an Android Room DB migration mid-session.
- **handoff_note:**
  - Objective: Add priority column to tasks table (v3 -> v4) without data loss.
  - Repo/Branch/HEAD: tasks-app | feat/task-priority | 9f2c1a4
  - Completed [Verified]: Added MIGRATION_3_4 in AppDatabase.kt; updated TaskEntity.kt.
  - Dirty Files: TaskDao.kt (query updated, untested); TaskMigrationTest.kt (unfinished).
  - Locked Decisions: Default priority=1. Dead-end avoided: Never use fallbackToDestructiveMigration().
  - Verification: compileDebugKotlin -> PASS | MigrationTest -> NOT RUN.
  - Blockers: Need v3 schema JSON in app/schemas/3.json.
  - First Next Action: Check app/schemas/3.json, finish TaskMigrationTest.kt, run migration test.

## Auto-Switch Triggers (Load Next Skill When)
- If Starting a brand-new planned initiative before coding -> load `project-planning-handoff`
- If Running final completion checks before handoff -> load `verification`

## Verification Checklist
- [ ] Exact branch, HEAD, and all dirty/untracked paths listed accurately.
- [ ] Claims tagged [Verified], [Inferred], or [Unverified].
- [ ] Dead-ends and honest test statuses (PASS/FAIL/NOT RUN) included.
- [ ] First Next Action is immediately executable.
- [ ] Zero secrets or sensitive credentials included.
