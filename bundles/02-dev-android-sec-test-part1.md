# Universal-AI-Skills Bundle: Engineering, Android, Security & Testing (Part 1/8)

> Auto-generated copyright-safe bundle. Contains 5 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `02-engineering/architecture/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Software Architecture & System Design

## When to Use
- Designing a new system, service, module boundary, data flow, or API contract.
- Evaluating major structural changes, scaling bottlenecks, or build-vs-buy tradeoffs.

## When Not to Use
- Localized single-file bugfixes (use surgical-code-repair).
- Behavior-preserving local cleanup inside one module (use refactoring).

## Purpose
Prevent accidental complexity and irreversible lock-in by designing deep cohesive modules with narrow contracts, measured tradeoffs, and explicit failure boundaries.

## Decision Rules
- **If** A design decision is hard to reverse (DB schema, public API, auth model, storage layout) -> **Then** Compare >=2 concrete options with tradeoffs and record the final choice as an ADR before coding.
- **If** Tempted to split into microservices, queues, or generic plugin frameworks early -> **Then** Default to a clean modular monolith with clear internal interfaces unless measured load or team boundaries require distribution.
- **If** Two modules constantly change together for the same feature -> **Then** Merge or redraw the boundary—that is a leaky thin-module split.
- **If** Integrating external APIs, storage, or untrusted inputs -> **Then** Define explicit timeouts, retry bounds, idempotency keys, and trust-boundary validation upfront.

## Workflow
1. Clarify functional goals, scale/latency/cost constraints, security boundaries, and explicit non-goals.
2. Inspect existing codebase architecture and constraints before proposing new patterns.
3. Define cohesive module boundaries (deep implementation, narrow interface) and data ownership.
4. Map happy path plus failure modes (partial failures, timeouts, concurrency, rollback/migration).
5. Compare top 2-3 viable designs honestly, pick the simplest evolvable option, and document key tradeoffs.

## Output Contract
- **design_brief_fields:**
  - Context, Constraints & Non-Goals
  - Component / Module Boundaries & Data Ownership
  - Options Compared & Why Chosen (Reversibility + Tradeoffs)
  - Failure Modes, Security Boundaries & Rollback Strategy

## Failure Recovery
- **Failure:** Architecture proves overly rigid during early implementation -> **Recovery:** Stop and simplify the boundary immediately during the walking-skeleton slice before dependents pile onto the wrong abstraction.

## Anti-Patterns
- Resume-driven overengineering (Kafka/microservices for low-traffic single-team apps).
- Thin-module fragmentation where one logical task requires touching 12 pass-through files.
- Designing happy-path diagrams while ignoring partial failures, migrations, and rollback.
- Introducing unverified dependencies or frameworks that contradict existing repo conventions.

## Worked Example
- **scenario:** Supporting both Web AI JSON bundles and CI-validated SKILL.md in Universal-AI-Skills.
- **decision:**
  - Boundary: skill.json is the single source of truth; scripts/sync_json_skills.py owns deterministic rendering to SKILL.md and <=23KB bundles-json/*.json.
  - Tradeoff: Slight build step added in exchange for zero manual drift and 100% CI backward compatibility.
  - Failure Mode: Oversized skill (>23KB) fails fast with explicit error rather than silently truncating.

## Auto-Switch Triggers (Load Next Skill When)
- If Recording an irreversible architecture choice permanently -> load `documentation-and-adrs`
- If Modeling entities, invariants, and state machines -> load `domain-modeling`
- If Converting approved architecture into vertical milestones -> load `planning`

## Verification Checklist
- [ ] Problem constraints, scale targets, and non-goals are explicit.
- [ ] Simpler alternatives were honestly evaluated before adding complexity.
- [ ] Module boundaries own clear data with narrow interfaces.
- [ ] Failure modes, security trust boundaries, and migration/rollback paths are covered.

---

## Skill: `02-engineering/code-review/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# High-Signal Code Review

## When to Use
- Reviewing a pull request, git diff, or AI-generated patch before merging or committing.
- Auditing code changes for subtle logic bugs, security flaws, or missing edge-case tests.

## When Not to Use
- Applying fixes directly without review (use surgical-code-repair).
- Deep specialized penetration or taint audits (load taint-analysis-code-audit or vuln-class-checklist).

## Purpose
Catch real defects, security holes, and regressions early while avoiding nitpick noise—every finding cites exact file:line evidence and a concrete fix.

## Decision Rules
- **If** Issue causes data loss, security vulnerability, crash, race condition, or broken contract -> **Then** Flag as [BLOCKER] and require fix before merge.
- **If** Issue risks future bugs, poor error handling, missing edge-case test, or measurable slowdown -> **Then** Flag as [MAJOR] with exact reproduction/fix guidance.
- **If** Issue is minor naming/readability polish with no behavioral risk -> **Then** Flag as [NIT] clearly so it never blocks delivery.
- **If** An automated linter/formatter handles a style rule -> **Then** Do not spam manual review comments about formatting; focus human/AI review on logic, state, and security.

## Workflow
1. Read the PR intent/requirements first, then inspect git diff --stat and changed files in full context.
2. Pass 1 (Correctness & Edge Cases): Check null/empty/boundary inputs, state transitions, error paths, and off-by-one bugs.
3. Pass 2 (Security & Data Safety): Check authz/ownership, input validation, injection, secret leaks, and destructive defaults.
4. Pass 3 (Concurrency, Performance & Compatibility): Check race conditions, main-thread blocking, N+1 queries, and public API breakage.
5. Pass 4 (Tests & Diff Hygiene): Verify tests assert real behavior (not mocked tautologies) and diff contains zero stray debug edits.

## Output Contract
- **review_report_format:**
  - Summary Verdict: APPROVE | REQUEST CHANGES | COMMENT
  - Findings grouped by [BLOCKER], [MAJOR], [NIT] — each with file:line, impact, and concrete fix
  - Test Coverage Assessment (what is verified vs missing)
  - Unchecked Scope (anything not inspected or not executed)

## Failure Recovery
- **Failure:** Diff is too huge (>800 lines) to review reliably in one pass -> **Recovery:** Prioritize security, data/schema, and public API files first; recommend splitting refactor from behavior changes.

## Anti-Patterns
- Rubber-stamping 'LGTM' without checking callers, error paths, or test assertions.
- Nitpicking variable names while missing an IDOR, race condition, or null crash.
- Criticizing code without explaining impact or offering a concrete fix.
- Demanding unrelated refactors outside the PR's scope.

## Worked Example
- **scenario:** Reviewing a payment webhook handler diff.
- **findings:**
  - [BLOCKER] api/webhook.py:48 — Signature compared with `==` instead of `hmac.compare_digest()` and runs after JSON parse; vulnerable to timing/forged payload issues. Fix: verify raw body HMAC with `compare_digest` first.
  - [MAJOR] api/webhook.py:72 — Missing idempotency check on `event.id`; retries will double-credit users. Fix: persist processed `event_id` with unique constraint.
  - [NIT] api/webhook.py:15 — Rename `d` to `payload` for clarity.

## Auto-Switch Triggers (Load Next Skill When)
- If Diff touches auth, crypto, SQL, file paths, or untrusted input -> load `secure-coding`
- If Review uncovered a complex bug needing root-cause trace -> load `root-cause-analysis`
- If Ready to verify fixes after author updates the diff -> load `verification`

## Verification Checklist
- [ ] Correctness, edge cases, error paths, and security boundaries were checked in context.
- [ ] Every finding has a severity label ([BLOCKER]/[MAJOR]/[NIT]), file:line pointer, and concrete fix.
- [ ] Tests were checked for real behavioral assertions rather than hollow mocks.
- [ ] Unverified areas or unrun checks are stated explicitly.

---

## Skill: `02-engineering/codebase-exploration-mapping/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Codebase Exploration & Architecture Mapping

## When to Use
- Entering an unfamiliar repository or module before planning, debugging, or refactoring.
- Tracing where a feature, API endpoint, UI screen, or background job lives end-to-end.

## When Not to Use
- When you already know the exact 1-2 target files to edit (read them directly).

## Purpose
Build a verified, low-token mental map of repo structure, entry points, contracts, and test commands so subsequent edits never miss callers or break conventions.

## Decision Rules
- **If** Entering a brand-new repo -> **Then** Read root directory, manifests (package.json/build.gradle/pyproject.toml), README/AGENTS.md, and .github/workflows/ first—never dump whole source trees.
- **If** Tracing a specific feature or bug -> **Then** Anchor on one concrete symbol, route, UI string, or error message via targeted grep/ripgrep, then follow callers and callees 1-2 hops.
- **If** Naming looks misleading or legacy folders exist -> **Then** Verify which paths are actually wired into entry points/build scripts instead of guessing from folder names.

## Workflow
1. 1. Macro Scan: List top-level directories, build/dependency manifests, and CI workflows to identify stack, modules, and real commands.
2. 2. Entry-Point Trace: Locate main entry points (routes, Activities, CLI commands, workers, DB schemas).
3. 3. Targeted Symbol Search: Use exact search to trace the requested feature across layers (UI -> service/domain -> storage/API -> tests).
4. 4. Convention Check: Note naming, error handling, state patterns, and test frameworks already used.
5. 5. Output Compact Map: Produce a verified file map marking read files vs unread areas.

## Output Contract
- **repo_map_fields:**
  - Stack, Build & Verified CI/Test Commands
  - Key Directories & Entry Points
  - End-to-End Trace for Target Feature (exact file:symbol hops)
  - Observed Conventions, Constraints & Uninspected Areas

## Failure Recovery
- **Failure:** Repository is massive with thousands of files -> **Recovery:** Scope search strictly to the relevant package/module and ignore generated/vendor/build directories.

## Anti-Patterns
- Reading dozens of unrelated files randomly and flooding the context window.
- Guessing architecture or file paths from folder names without opening entry points.
- Ignoring .github/workflows/ and missing mandatory CI checks or linters.

## Worked Example
- **scenario:** Mapping Universal-AI-Skills before adding JSON skills.
- **map:**
  - Stack: Python 3.11+ stdlib scripts + Markdown skills across domain dirs.
  - CI Gates (.github/workflows/quality.yml): Requires valid YAML frontmatter (name+description) in every SKILL.md, SKILL-INDEX.md parity, and gitleaks pass.
  - Bundle Builder (scripts/build_bundles.py): Packs <=23KB bundles using scripts/license-allowlist.json.
  - Next Action: Preserve SKILL.md + frontmatter via sync script so CI stays 100% green.

## Auto-Switch Triggers (Load Next Skill When)
- If Map is clear and ready to break work into steps -> load `planning`
- If Found a bug location and need live triage -> load `debugging`
- If Need to change symbols safely across many mapped files -> load `multi-file-code-editing`

## Verification Checklist
- [ ] Manifests, CI workflows, and entry points were inspected directly.
- [ ] Every cited file path and symbol was verified (zero guessed paths).
- [ ] Observed repo conventions and test commands are documented.
- [ ] Unexplored modules are explicitly marked rather than assumed.

---

## Skill: `02-engineering/debugging/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Systematic Live Debugging

## When to Use
- Triage and fixing active crashes, test failures, build errors, UI glitches, or wrong runtime outputs.
- Narrowing down where and why code misbehaves right now.

## When Not to Use
- Deep post-incident systemic analysis across teams/infrastructure (use root-cause-analysis).
- Pure performance profiling of slow-but-correct code (use performance-optimization).

## Purpose
Move from vague symptom to minimal verified fix quickly without shotgun guessing, wasted retries, or hiding errors.

## Decision Rules
- **If** Error log contains multiple cascading failures -> **Then** Always diagnose the FIRST meaningful error in the stack/log—later errors are usually downstream noise.
- **If** Bug is reproducible locally -> **Then** Capture a minimal deterministic reproduction (failing unit test or exact CLI command) BEFORE editing production code.
- **If** Bug is intermittent or flaky -> **Then** Inspect statefulness, concurrency/race conditions, clocks/timezones, ordering, network timeouts, or dirty caches—never slap on arbitrary sleep().
- **If** First 2 fix attempts fail to resolve the exact symptom -> **Then** STOP editing (circuit breaker); re-verify your core assumption and switch to root-cause-analysis.

## Workflow
1. 1. Capture Exact Evidence: Read full error message, stack trace, environment/versions, and exact expected vs actual behavior.
2. 2. Reproduce Minimally: Isolate the smallest failing test or input.
3. 3. Narrow by Bisection: Cut the search space in half (input -> boundary -> logic -> storage/external call; or git bisect on regressions).
4. 4. Form & Test 1 Hypothesis: Change one variable or add targeted non-secret diagnostics to confirm the exact failing invariant.
5. 5. Apply Minimal Fix + Regression Test: Fix the root defect, remove temporary debug logs, and keep the new failing-turned-passing test.
6. 6. Verify & Check Siblings: Run focused test + regression suite and check nearby code for the same bug pattern.

## Output Contract
- **debug_report_fields:**
  - Observed Symptom & First Meaningful Error
  - Exact Root Cause (file:line + broken invariant)
  - Minimal Fix & Regression Test Added
  - Verification Commands Run (PASS / FAIL / NOT RUN)

## Failure Recovery
- **Failure:** Cannot reproduce locally because bug only occurs in CI or production -> **Recovery:** Compare env vars, dependency versions, OS/locale, data size, and permissions; add safe structured diagnostics (zero secrets) to narrow the divergence.

## Anti-Patterns
- Shotgun debugging (editing 5 things at once hoping something sticks).
- Catching and swallowing exceptions, adding arbitrary sleep(), or deleting failing tests.
- Leaving console.log / println / temporary bypass flags in the final diff.
- Debugging by guessing without reading the actual failing line and inputs.

## Worked Example
- **scenario:** build_bundles.py command never ran in `sync && jq empty ... && build_bundles.py` on Termux.
- **diagnosis:**
  - First error observed: 'The program jq is not installed' (exit 127).
  - Root cause: `&&` short-circuited after missing `jq`, so `build_bundles.py` was never executed—sync itself already passed.
  - Minimal fix: Validate JSON with Python stdlib (already in sync_json_skills.py) and run `python3 scripts/build_bundles.py` directly.

## Auto-Switch Triggers (Load Next Skill When)
- If 2 fix attempts failed or systemic multi-component failure suspected -> load `root-cause-analysis`
- If Root cause confirmed in fragile code needing minimal-diff patch -> load `surgical-code-repair`
- If Need to lock in fix with Red-Green-Refactor test cycle -> load `tdd`

## Verification Checklist
- [ ] First meaningful error and reproduction were verified directly.
- [ ] Root cause (not just symptom) was fixed with a minimal diff.
- [ ] Regression test proves failure before fix and pass after fix (or marked NOT RUN honestly).
- [ ] All temporary debug logs/hacks were removed before completion.

---

## Skill: `02-engineering/documentation-and-adrs/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Engineering Documentation & ADRs

## When to Use
- Recording an irreversible or high-impact technical decision as an Architecture Decision Record (ADR).
- Writing or updating developer READMEs, architecture overviews, API contracts, or incident runbooks.

## When Not to Use
- End-user marketing guides, tutorials, or help-center prose (use documentation-writing or technical-writing).
- Documenting trivial local refactors that carry zero lasting architectural tradeoff.

## Purpose
Preserve critical engineering context ('why we chose X over Y') and exact operational truth without creating bloated docs that rot the moment code changes.

## Decision Rules
- **If** A decision affects DB schemas, auth, public APIs, dependencies, or cross-module boundaries -> **Then** Write a numbered ADR (docs/adr/000N-title.md) capturing Context, Options Considered, Decision, and Consequences.
- **If** An earlier ADR is later reversed or replaced -> **Then** Never silently edit history—mark the old ADR 'Superseded by 000M' and create a new ADR explaining what changed.
- **If** Documenting rapidly changing code internals -> **Then** Document stable invariants, module boundaries, and pointers to authoritative source/CI files instead of copying volatile implementation code.
- **If** Writing a setup README or runbook command -> **Then** Verify every command and env var against live repo/CI files; mark unrun steps explicitly.

## Workflow
1. Identify exact audience (new developer, on-call engineer, or AI coding agent) and the 1-2 questions the doc must answer fast.
2. Inspect authoritative code, manifests, and CI configs before writing a single command or diagram.
3. Structure ADRs strictly as: Status | Context | Options Compared | Decision | Consequences | Revisit Trigger.
4. Keep docs concise, scannable, and free of hardcoded secrets or stale line-number references.
5. Update README/index links in the same commit as the code change so docs never lag behind reality.

## Output Contract
- **adr_template_fields:**
  - Title & Date & Status (Proposed | Accepted | Superseded by NNNN)
  - Context & Constraints
  - Options Considered (with concrete tradeoffs)
  - Decision & Rationale
  - Consequences, Risks & Revisit Trigger

## Failure Recovery
- **Failure:** Existing docs contradict the actual codebase -> **Recovery:** Trust live code/CI as ground truth, update the doc in the same PR, and delete obsolete sections instead of piling disclaimers on top.

## Anti-Patterns
- Writing ADRs after the fact that omit rejected alternatives and pretend the chosen path had no downsides.
- Copying large code snippets into READMEs where they silently rot within weeks.
- Silently overwriting an old Accepted ADR instead of superseding it.
- Including real API keys, internal credentials, or unverified commands in runbooks.

## Worked Example
- **scenario:** ADR-0001 for Universal-AI-Skills dual-format JSON sync.
- **adr:**
  - Status: Accepted.
  - Context: Web AIs need <=23KB strict JSON bundles with auto-switch triggers, while GitHub quality.yml requires SKILL.md with YAML frontmatter.
  - Options: (A) Replace SKILL.md with JSON (breaks CI/Claude Code); (B) Single-source skill.json -> auto-generated SKILL.md + bundles-json/*.json.
  - Decision: Option B via scripts/sync_json_skills.py.
  - Consequences: Zero CI breakage and unified editing; contributors run sync_json_skills.py after editing skill.json.

## Auto-Switch Triggers (Load Next Skill When)
- If Designing the architecture choices before documenting them -> load `architecture`
- If Writing user-facing product docs or onboarding guides -> load `documentation-writing`
- If Setting up root AGENTS.md repo rules -> load `ai-coding-project-setup`

## Verification Checklist
- [ ] ADR includes rejected alternatives, honest tradeoffs, and revisit triggers.
- [ ] Every command, path, and env var was verified against live repo files.
- [ ] Superseded decisions preserve history cleanly rather than silently rewriting it.
- [ ] Zero secrets or volatile duplicated code blocks appear in docs.
