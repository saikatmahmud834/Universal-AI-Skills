# Universal-AI-Skills Bundle: Engineering, Android, Security & Testing (Part 2/8)

> Auto-generated copyright-safe bundle. Contains 6 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `02-engineering/domain-modeling/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Domain Modeling & Invariant Design

## When to Use
- Designing core business models, workflows, status lifecycles, or pricing/permission rules.
- Fixing 'anemic' or bug-prone models plagued by primitive obsession, invalid flag combos, or leaked DB/JSON schemas.

## When Not to Use
- Simple pass-through CRUD forms with zero invariants or state transitions.
- Low-level infrastructure plumbing unrelated to business rules.

## Purpose
Encode business rules and valid state transitions directly into types and aggregates so bugs become compile-time or boundary errors instead of silent data corruption.

## Decision Rules
- **If** A concept has no identity of its own and is defined purely by its value (Money, Email, DateRange, ShotId) -> **Then** Model it as an immutable Value Object validating invariants on construction—never pass raw String/Int/Double everywhere.
- **If** Two boolean flags can form an impossible state (e.g., isPaid=true AND isCancelled=true) -> **Then** Replace booleans with an explicit State Machine / Sealed Type (Pending | Paid | Cancelled | Refunded) carrying only state-valid fields.
- **If** Multiple entities must change atomically to preserve an invariant -> **Then** Group them inside one Aggregate with a single Aggregate Root enforcing all mutations; reference other aggregates by ID only.
- **If** External API JSON or SQL/Room table shape differs from clean business logic -> **Then** Keep explicit DTO/Entity mappers at the boundary—never leak persistence or third-party JSON quirks into core domain models.

## Workflow
1. Capture exact Ubiquitous Language (terms domain experts actually use) and list hard business invariants.
2. Separate Entities (stable ID over time), Value Objects (immutable validated values), and Domain Events (facts that happened).
3. Design explicit State Machines / Sealed Types so illegal states cannot be constructed.
4. Define Aggregate boundaries around strict transactional consistency; keep aggregates small.
5. Place DTO/DB mappers strictly at infrastructure boundaries and write pure unit tests proving every invariant rejects invalid inputs.

## Output Contract
- **model_spec_fields:**
  - Ubiquitous Terms & Hard Invariants
  - Entities, Value Objects & Sealed State Transitions
  - Aggregate Boundaries & Ownership
  - Boundary Mappers (Domain <-> DB/API DTO)

## Failure Recovery
- **Failure:** An Aggregate grows huge and causes lock contention or slow loads -> **Recovery:** Split along true transactional invariants; keep only what MUST change atomically together and synchronize the rest via IDs or domain events.

## Anti-Patterns
- Primitive obsession (using raw Double for currency or raw String for status/IDs everywhere).
- Boolean explosion (isDraft, isPublished, isArchived, isDeleted all independent).
- Letting Room/SQL annotations or third-party API JSON fields dictate core business types.
- Mega-aggregates that load entire object graphs for a single field update.

## Worked Example
- **scenario:** Modeling an Order lifecycle in Kotlin.
- **design:**
  - Value Objects: Money(minorUnits: Long, currency: CurrencyCode) prevents float rounding; OrderId(value: String).
  - Sealed State: sealed interface OrderState { data object Draft; data class Paid(val txId: String, val paidAt: Instant); data class Refunded(val txId: String, val reason: String) }.
  - Invariant: Cannot refund a Draft order—impossible to represent at compile time.

## Auto-Switch Triggers (Load Next Skill When)
- If Mapping modeled aggregates into SQLite/Room tables -> load `room-database`
- If Validating module boundaries around bounded contexts -> load `architecture`
- If Writing pure invariant unit tests first -> load `tdd`

## Verification Checklist
- [ ] Domain terms match real business language (not DB table jargon).
- [ ] Illegal flag combinations are eliminated via sealed types/state machines.
- [ ] Critical values (money, IDs, ranges) are validated immutable Value Objects.
- [ ] Persistence/API DTOs are cleanly separated from core domain types.

---

## Skill: `02-engineering/multi-file-code-editing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Coordinated Multi-File Code Editing

## When to Use
- Updating an interface, function signature, schema, or shared type that ripples across 3+ files.
- Wiring a new feature across data, domain, UI, config, and test layers cleanly.

## When Not to Use
- Isolated single-file bugfixes (use surgical-code-repair).
- Unplanned exploratory rewrites without knowing all callers first (use codebase-exploration-mapping).

## Purpose
Eliminate half-migrated states, missed callers, broken imports, and tangled diffs by editing in strict dependency order with verified checkpoints.

## Decision Rules
- **If** Renaming or changing the signature of a shared symbol/API -> **Then** Run an exhaustive repo-wide search (including tests, configs, DI modules, scripts, and docs) BEFORE editing a single line.
- **If** Editing across architectural layers -> **Then** Follow strict dependency order: (1) Contract/Types/Schema -> (2) Core Implementation -> (3) Callers/Adapters -> (4) Tests -> (5) Docs.
- **If** Change touches >10 files or spans multiple modules -> **Then** Prefer backward-compatible expand-and-contract steps (add new -> migrate callers -> delete old) so the build stays green at every checkpoint.
- **If** Build or compile check fails halfway through a multi-file change -> **Then** Fix the current layer cleanly before touching more files; never pile edits on top of a broken compile state.

## Workflow
1. 1. Exhaustive Impact Map: Find every definition, caller, test, DI binding, and config reference for all target symbols.
2. 2. Order the Edits: Sequence files strictly bottom-up by dependency (contracts -> implementation -> callers -> tests).
3. 3. Apply Minimal Consistent Edits: Keep edits uniform and avoid unrelated style reformatting in touched files.
4. 4. Checkpoint Verify: Run compile/typecheck + targeted tests covering every modified module.
5. 5. Full Diff Audit: Run git diff --stat and inspect every file for orphaned imports, dead references, or missed callers.

## Output Contract
- **change_manifest_fields:**
  - Ordered File Touch List (Contract -> Impl -> Callers -> Tests)
  - Search Query proving zero leftover stale references
  - Compile/Test Verification Status per affected module

## Failure Recovery
- **Failure:** Unexpected dynamic/reflection/string-based reference breaks at runtime -> **Recovery:** Search raw string literals, XML/JSON configs, and serialization names—not just typed symbol references—then add an integration test.

## Anti-Patterns
- Editing callers before finalizing the core interface/contract, causing repeated rework.
- Forgetting tests, DI wiring, serialization keys, or CI scripts during a rename.
- Leaving half the codebase on old API and half on new API without an intentional expand-contract plan.
- Mixing formatting cleanup across 15 files into a behavioral multi-file change.

## Worked Example
- **scenario:** Changing UserRepo.getUser(id: Int) to getUser(id: UserId) across 6 files.
- **sequence:**
  - Impact Search: rg 'getUser\(' -> found 1 interface, 1 impl, 2 ViewModels, 2 tests.
  - Edit Order: (1) UserId value class + UserRepo.kt -> (2) UserRepoImpl.kt -> (3) ProfileViewModel.kt & SettingsViewModel.kt -> (4) UserRepoTest.kt & ProfileVmTest.kt.
  - Verify: rg 'getUser\([0-9]' returns 0 matches; ./gradlew :app:testDebugUnitTest -> PASS.

## Auto-Switch Triggers (Load Next Skill When)
- If Need to locate all callers and module dependencies first -> load `codebase-exploration-mapping`
- If Restructuring code purely for clarity without changing behavior -> load `refactoring`
- If Auditing the complete multi-file diff before commit -> load `code-review`

## Verification Checklist
- [ ] Repo-wide search (including tests, configs, strings) completed before editing.
- [ ] Edits applied in dependency order with zero half-migrated leftovers.
- [ ] No orphaned imports, dead symbols, or unrelated formatting noise in git diff.
- [ ] Compile/typecheck and tests pass across all affected modules (or honestly marked NOT RUN).

---

## Skill: `02-engineering/performance-optimization/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Evidence-Driven Performance Optimization

## When to Use
- Fixing measured slow latency, high CPU/RAM usage, N+1 DB queries, UI jank, or throughput ceilings.
- Meeting a concrete p95 latency, memory, or query-count SLA.

## When Not to Use
- Speculative micro-optimizations on cold paths with zero profiling evidence.
- Android startup/Compose/battery profiling (pair with android-performance).

## Purpose
Achieve real 2x-100x speedups by profiling first, fixing algorithmic/I/O/query bottlenecks before syntax tweaks, and proving gains numerically.

## Decision Rules
- **If** No baseline measurement or profiler trace exists -> **Then** STOP—measure baseline (p50/p95, RAM, query count) on a realistic workload before editing.
- **If** Bottleneck is algorithmic (O(n^2)) or I/O-bound (N+1 queries, unindexed scans, sequential calls) -> **Then** Fix algorithm/index/batching FIRST before micro-tuning code syntax.
- **If** Adding a cache -> **Then** Define cache key, TTL/invalidation rule, max size/eviction policy, and stampede handling upfront.
- **If** Optimization adds heavy complexity for <5% measured gain -> **Then** Revert it unless that 5% protects a hard SLA or major cost.

## Workflow
1. 1. Lock Target: Exact metric + goal (e.g., p95 < 150ms, <=2 SQL queries).
2. 2. Profile Baseline: Measure realistic data volume and concurrency.
3. 3. Fix #1 Hotspot: Optimize algorithm, DB index/join, streaming, or bounded caching.
4. 4. Prove Gain & Correctness: Re-run identical benchmark + full tests; record BEFORE vs AFTER.
5. 5. Add Regression Guard: Add query-count check or benchmark threshold for hot paths.

## Output Contract
- **optimization_report:**
  - Workload & Metric Target
  - BEFORE vs AFTER Numbers
  - Root Hotspot Fixed
  - Correctness & Cache-Bound Verification

## Failure Recovery
- **Failure:** Change yields no measurable speedup -> **Recovery:** Revert immediately and re-profile—the true bottleneck lies elsewhere.

## Anti-Patterns
- Guessing hotspots and micro-optimizing readable code with zero profiling data.
- Unbounded in-memory caches with no TTL or eviction cap (causes OOM).
- Benchmarking on tiny 10-row toy datasets that hide O(n^2) or full table scans.

## Worked Example
- **scenario:** GET /orders p95 takes 1.8s for 50 orders.
- **fix:** Baseline showed 1+50 N+1 queries and missing index on line_items(order_id). Added index + batch WHERE order_id IN (...) -> p95 dropped 1.8s to 42ms (42x faster), 2 queries total, 28 tests PASS.

## Auto-Switch Triggers (Load Next Skill When)
- If Profiling Android startup, Compose jank, or leaks -> load `android-performance`
- If Testing throughput under concurrent traffic -> load `performance-load-testing`

## Verification Checklist
- [ ] BEFORE and AFTER measured on identical realistic workload.
- [ ] Top algorithmic/I/O/query bottleneck fixed before micro-tuning.
- [ ] Any added cache has explicit max size, eviction, and invalidation rules.
- [ ] All correctness and regression tests pass.

---

## Skill: `02-engineering/refactoring/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Behavior-Preserving Refactoring

## When to Use
- Simplifying tangled functions, removing harmful duplication, or preparing a module for an upcoming feature.
- Paying down targeted technical debt in active code.

## When Not to Use
- Fixing an active production bug with tightest diff (use surgical-code-repair).
- Mixing new features or API changes into the same commit.

## Purpose
Make code dramatically cleaner and easier to extend while keeping external behavior 100% identical and tests green at every small step.

## Decision Rules
- **If** Target code has missing or weak test coverage -> **Then** Write characterization tests locking current behavior BEFORE refactoring a single line.
- **If** Request needs both refactor and new feature -> **Then** Split into 2 separate green commits: (1) behavior-preserving refactor, (2) feature addition.
- **If** Code is repeated only twice with diverging futures -> **Then** Wait—premature wrong abstraction is worse than two clear copies.
- **If** A refactor step breaks tests or cascades -> **Then** Revert to last green checkpoint and break into smaller mechanical moves.

## Workflow
1. 1. Lock Safety Net: Run existing tests + add characterization tests for uncovered branches.
2. 2. Target One Smell: Isolate exact structural flaw (deep nesting, god function, mixed side-effects).
3. 3. Small Mechanical Steps: Guard clauses, extract pure helpers, clean naming—one move at a time.
4. 4. Green-to-Green Verify: Run tests after each step.
5. 5. Diff Audit: Confirm zero behavioral drift or leftover dead helpers.

## Output Contract
- **refactor_summary:**
  - Smell Addressed
  - Behavior-Preservation Test Proof
  - Small Steps Applied

## Failure Recovery
- **Failure:** Found a latent bug while refactoring -> **Recovery:** Do NOT fix it silently inside the refactor commit—finish clean refactor, then fix the bug in its own commit with a regression test.

## Anti-Patterns
- Bundling feature changes, bugfixes, and wide refactors into one mega-commit.
- Refactoring untested legacy code blindly.
- Splitting one clear 30-line function into 10 tiny unreadable pass-through wrappers.

## Worked Example
- **scenario:** Simplifying a 120-line nested checkout discount function.
- **steps:** Added 6 characterization tests -> replaced 5 nested ifs with early guard clauses -> extracted pure calculateTierDiscount() + applyCoupon() -> all 6 tests stayed green.

## Auto-Switch Triggers (Load Next Skill When)
- If Renaming shared symbols across 3+ files -> load `multi-file-code-editing`
- If Fixing a bug with minimal diff -> load `surgical-code-repair`

## Verification Checklist
- [ ] Tests ran green before and after refactoring.
- [ ] Zero observable behavior or feature changes mixed into refactor commit.
- [ ] Nesting/coupling visibly reduced with zero dead helpers remaining.

---

## Skill: `02-engineering/root-cause-analysis/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Deep Root Cause Analysis (RCA)

## When to Use
- When live debugging hits the 2-failure circuit breaker or a bug recurs after quick fixes.
- Post-incident investigations, outages, data corruption, or cross-service failures.

## When Not to Use
- Simple localized crash with an obvious immediate fix (use debugging or surgical-code-repair).

## Purpose
Uncover the true systemic technical and process causes so fixes eliminate the entire failure class permanently rather than patching symptoms.

## Decision Rules
- **If** Only one hypothesis is being considered -> **Then** Force 2-3 competing hypotheses and list evidence that would falsify each before concluding.
- **If** Analysis stops at 'human error' or 'bad config' -> **Then** Apply 5-Whys—ask why the system lacked validation, hooks, or rollback to stop that error causing harm.
- **If** Incident is still active and harming users -> **Then** Stabilize blast radius FIRST (rollback/kill-switch), preserve logs/evidence, THEN run full RCA.
- **If** Root cause is confirmed in one spot -> **Then** Sweep sibling modules/endpoints/scripts for the exact same failure pattern.

## Workflow
1. 1. Preserve Evidence & Timeline: Exact timestamps, logs, deploys, metrics, and blast radius.
2. 2. Separate Symptom -> Proximate Trigger -> Underlying Root Cause (5-Whys).
3. 3. Test Competing Hypotheses: Prove causal chain with primary evidence and rule out alternatives.
4. 4. Plan 3-Layer Fixes: Containment + permanent root fix + automated guardrail (test/hook/monitor).
5. 5. Blameless Report: Output factual timeline, proven cause, sibling audit, and owned preventions.

## Output Contract
- **rca_report:**
  - Impact & Blast Radius
  - UTC Timeline
  - Proximate vs Root Cause (Evidence)
  - Ruled-Out Hypotheses
  - Fix + Automated Guardrail + Sibling Audit

## Failure Recovery
- **Failure:** Logs lack proof for definitive root cause -> **Recovery:** Separate Proven vs Inferred clearly, add safe targeted logging, and mark cause provisional until confirmed.

## Anti-Patterns
- Stopping at surface symptom ('OOM crash') without asking why memory grew unbounded.
- Blaming a person instead of fixing missing guardrails.
- Writing vague follow-ups ('be careful') instead of concrete automated checks.

## Worked Example
- **scenario:** Recurring silent JSON truncation when Web AI fetched large skill bundles.
- **rca:** Symptom: missed QA checklists -> Proximate: 40KB bundle clipped mid-fetch -> Root: no hard byte cap in builder -> Guardrail: fail-closed MAX_BUNDLE_BYTES=23000 in sync_json_skills.py.

## Auto-Switch Triggers (Load Next Skill When)
- If Active security breach or live outage containment -> load `incident-response`
- If Applying minimal verified code patch once cause is proven -> load `surgical-code-repair`
- If Adding automated hook/CI prevention -> load `hooks-and-automation`

## Verification Checklist
- [ ] Timeline and root cause backed by primary evidence (zero speculation).
- [ ] At least 2 competing hypotheses evaluated honestly.
- [ ] Proximate trigger separated from systemic root cause.
- [ ] Automated preventive guardrail and sibling audit included.

---

## Skill: `02-engineering/superpowers/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Spec-Driven Disciplined Delivery

## When to Use
- Building complete non-trivial features or subsystems where zero requirement drift and high testability matter most.
- When maximum end-to-end engineering rigor is needed beyond quick hotfixes.

## When Not to Use
- Trivial 1-file fixes or urgent hotfixes (use claude-code-master-workflow or surgical-code-repair).

## Purpose
Unite crisp specs, vertical slices, Red-Green-Refactor TDD, and two-stage review (Spec Compliance + Code Quality) into one airtight delivery loop.

## Decision Rules
- **If** Requirements have ambiguity or unstated edge cases -> **Then** Resolve upfront with focused questions BEFORE designing or coding.
- **If** Implementing any planned slice -> **Then** Follow strict TDD: failing test FIRST (Red) -> minimal passing code (Green) -> clean Refactor.
- **If** Reviewing a completed slice -> **Then** Run Two-Stage Review: Stage 1 = Spec Compliance (all requirements built, zero unrequested extras); Stage 2 = Code Quality/Security/Perf.
- **If** Slice grows past one clean reviewable unit -> **Then** Split into smaller vertical checkpoints rather than shipping one unverified mega-diff.

## Workflow
1. 1. Lock Spec & Non-Goals -> 2. Concise Design & Tradeoffs -> 3. Vertical Slice Plan with verify commands.
2. 4. Execute each slice via strict Red-Green-Refactor TDD.
3. 5. Run Stage 1 Spec Review, then Stage 2 Code Quality/Security Review.
4. 6. Run fresh post-edit verification gate and report PASS/FAIL/NOT RUN honestly.

## Output Contract
- **delivery_gates:**
  - Locked Spec & Non-Goals
  - Vertical Slice Plan
  - TDD Red->Green Proof
  - Two-Stage Review Sign-Off
  - Final Verification Report

## Failure Recovery
- **Failure:** Stage 1 Spec Review detects missing requirement or scope creep -> **Recovery:** Fix spec mismatch BEFORE Stage 2 polish to prevent wasted rework.

## Anti-Patterns
- Jumping into code before locking edge cases and non-goals.
- Writing production code first and adding hollow afterthought tests.
- Skipping Spec Compliance check and only reviewing code style.

## Worked Example
- **scenario:** Offline CSV Note Exporter feature.
- **pipeline:** Locked RFC-4180 + Bangla UTF-8 + SAF spec -> Slice 1 TDD pure writer -> Slice 2 TDD SAF launcher -> Stage 1 verified zero extra permissions, Stage 2 verified IO streaming OOM safety -> PASS.

## Auto-Switch Triggers (Load Next Skill When)
- If Running Red-Green-Refactor test steps -> load `tdd`
- If Executing Stage 2 code/security review -> load `code-review`
- If Final post-edit truth gate -> load `verification`

## Verification Checklist
- [ ] Spec, edge cases, and non-goals locked before implementation.
- [ ] Every slice followed Red-Green-Refactor TDD.
- [ ] Both Stage 1 (Spec) and Stage 2 (Quality/Security) reviews passed.
- [ ] Fresh post-edit verification backs completion.
