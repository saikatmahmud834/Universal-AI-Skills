# Universal-AI-Skills Bundle: Engineering, Android, Security & Testing (Part 8/8)

> Auto-generated copyright-safe bundle. Contains 5 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `05-testing/performance-load-testing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Performance, Load & Stress Testing

## When to Use
- Validating that an API, backend service, DB, or batch pipeline meets throughput and p95/p99 latency SLAs under expected or peak traffic.
- Detecting memory leaks, connection-pool exhaustion, lock contention, or graceful degradation limits before launch.

## When Not to Use
- Running unauthorized traffic floods against third-party or live production hosts (STRICTLY FORBIDDEN—confirm isolated staging target first).
- Single-user code micro-profiling (use performance-optimization).

## Purpose
Measure true system breaking points, tail latency (p95/p99), and long-running stability under realistic traffic profiles BEFORE real users trigger outages.

## Decision Rules
- **If** Planning any load/stress test -> **Then** Target ONLY an isolated staging/test environment with realistic data volume and explicit abort/kill-switch thresholds—NEVER flood production without formal canary/capacity authorization.
- **If** Reporting latency results -> **Then** ALWAYS report p50, p95, p99 latency, throughput (RPS), error rate %, and resource utilization (CPU/RAM/DB connections)—NEVER report only average latency (averages hide catastrophic tail spikes).
- **If** Selecting test profile -> **Then** Match profile to goal: Load Test (expected peak), Stress Test (ramp until breaking point), Spike Test (sudden burst), Soak/Endurance Test (sustained load to catch memory/connection leaks).
- **If** Synthetic requests hit the exact same 1 cached URL or 10-row DB -> **Then** Fix the workload immediately—parameterize realistic user mix, read/write ratios, think time, and production-like DB row counts.

## Workflow
1. 1. Lock SLAs & Safety: Define target RPS, p95/p99 latency caps, max error rate (e.g., <0.5%), target staging env, and emergency abort criteria.
2. 2. Build Realistic Workload: Match real endpoint ratios (reads vs writes), varied payload IDs, warm-up phase, and realistic DB size.
3. 3. Instrument System: Capture server CPU, RAM, GC, DB query latency, pool wait times, and client generator health (ensure load generator itself isn't the bottleneck).
4. 4. Execute & Analyze: Run baseline -> target load -> ramp/soak; identify exact saturation bottleneck (DB pool, CPU, lock, GC, external API).
5. 5. Re-Test After Fix: Verify improvements on the identical script and record BEFORE vs AFTER p95/p99.

## Output Contract
- **load_test_report:**
  - Target Env, Data Volume & Traffic Profile
  - Metrics Table (RPS | p50 | p95 | p99 | Error % | Peak CPU/RAM/DB Pool)
  - Saturation Bottleneck Identified
  - Pass/Fail Against SLA

## Failure Recovery
- **Failure:** Load generator hits OS socket/CPU limit and fakes high latency -> **Recovery:** Monitor generator CPU/open-file limits separately; scale/tune generator before trusting measured server latency.

## Anti-Patterns
- Reporting only mean/average latency while p99 sits at 8 seconds.
- Load-testing against an empty 20-row DB or hitting one hot cached endpoint repeatedly.
- Running stress tests against live production without authorization or abort gates.
- Forgetting warm-up period so cold-start JIT/cache fills distort steady-state numbers.

## Worked Example
- **scenario:** k6 load test on /api/v1/search before launch.
- **result:** Profile: 500k DB rows, 2m warmup -> 10m @ 200 RPS (80% search / 20% write). Run 1 failed SLA: p95=920ms, DB connections saturated at 20/20 -> added composite index + pool size tuning -> Run 2 PASS: p95=68ms, p99=140ms, 0.0% errors.

## Auto-Switch Triggers (Load Next Skill When)
- If Profiling and fixing the discovered code/query bottleneck -> load `performance-optimization`
- If Verifying functional API contracts before load testing -> load `api-testing`

## Verification Checklist
- [ ] Executed strictly against authorized isolated staging with realistic data volume.
- [ ] Reports p50, p95, p99, RPS, error rate, and resource saturation (not just averages).
- [ ] Workload uses realistic parameterized traffic mix and warm-up window.
- [ ] Load generator health checked so client limits did not skew results.

---

## Skill: `05-testing/regression-testing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Risk-Targeted Regression Testing

## When to Use
- After any bugfix, refactor, dependency upgrade, schema migration, or before cutting a release.
- Choosing the smartest high-signal regression test set when running everything on every keystroke is too slow.

## When Not to Use
- Writing brand-new greenfield unit tests from scratch (use tdd or unit-testing).

## Purpose
Guarantee every fixed bug stays fixed forever and every high-risk change verifies its full blast radius without bloating CI into a slow swamp.

## Decision Rules
- **If** Fixing ANY real bug (local or production) -> **Then** Lock a minimal targeted regression test reproducing that exact bug BEFORE closing the fix—so the bug can never silently return.
- **If** Selecting regression scope for a PR vs a full release -> **Then** On PR: run affected module tests + impacted callers + fast core smoke suite; On Release/Dependency Bump: run full regression suite across critical paths and integrations.
- **If** A regression test starts failing after an intentional behavior change -> **Then** Verify whether the behavior change was genuinely approved—update the assertion explicitly to the new contract (never silently delete or skip the test).
- **If** Regression suite grows sluggish (>10 min on PR) -> **Then** Prune redundant duplicate tests and push slow UI checks down to fast unit/API tests rather than disabling regression checks.

## Workflow
1. 1. Map Blast Radius: Identify modified modules, shared utilities, callers, schemas, and upgraded dependencies.
2. 2. Lock New Bug Tests: Verify every bugfix has a failing-before -> passing-after regression test.
3. 3. Run Tiered Regression: Fast impacted unit/API tests -> cross-module integration -> release critical-path smoke.
4. 4. Triage Failures Cleanly: Distinguish genuine regression vs intentional contract update vs test flake.
5. 5. Record Coverage Honestly: Report exact regression suites run and any skipped/CI-only tiers.

## Output Contract
- **regression_report:**
  - Change Blast Radius Mapped
  - New Bug-Lock Regression Tests Added
  - Suites Executed (PASS/FAIL/NOT RUN)
  - Triage Notes on Any Updated Expectations

## Failure Recovery
- **Failure:** Regression appears only on older persisted data or upgrade path -> **Recovery:** Add an explicit fixture/migration regression test using the exact old-version data shape so future releases catch it automatically.

## Anti-Patterns
- Fixing production bugs without adding an automated regression test.
- Silently deleting or `@Ignore`-ing failing regression tests to make CI green.
- Running only one modified file's tests after changing a shared library or schema.

## Worked Example
- **scenario:** Upgrading `scripts/sync_json_skills.py` schema validation.
- **regression:** Ran full sync across all existing `skill.json` files + verified `scripts/build_bundles.py` passes with `0 skipped` + verified oversized test fixture fails closed.

## Auto-Switch Triggers (Load Next Skill When)
- If Fixing the confirmed regression with minimal diff -> load `surgical-code-repair`
- If Structuring fast automated CI test tiers -> load `test-automation`

## Verification Checklist
- [ ] Every fixed bug has a permanent minimal regression test.
- [ ] Shared dependency/schema changes ran tests across impacted callers.
- [ ] Zero failing regression tests were silently skipped or weakened.
- [ ] Exact PASS/FAIL/NOT RUN scope is reported transparently.

---

## Skill: `05-testing/test-automation/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Reliable CI Test Automation Architecture

## When to Use
- Setting up or fixing automated test runners in GitHub Actions/CI, local pre-push workflows, or multi-tier test suites.
- Eliminating chronic CI flakiness, 30-minute slow pipelines, or unmaintainable test scripts.

## When Not to Use
- Writing a single isolated unit test file (use unit-testing).

## Purpose
Keep automated tests fast enough that developers trust and run them constantly, deterministic enough that red means real bug, and clear enough to debug in seconds.

## Decision Rules
- **If** Designing CI test tiers -> **Then** Split into Tier 1 PR Gate (<3-5 min: lint, typecheck, unit, fast API/contract tests) and Tier 2 Pre-Merge/Nightly (heavier integration, E2E, load/soak) so developers get fast feedback without sacrificing depth.
- **If** A test fails intermittently (flaky) across runs -> **Then** Treat flake as a high-priority bug: quarantine with a tracked ticket + fix root cause (race, shared state, clock, network)—NEVER normalize 'just click Re-run 3 times'.
- **If** Parallelizing test execution -> **Then** Enforce strict per-worker isolation (unique temp dirs, isolated DB schemas/ports, zero shared mutable globals) before turning on concurrency.
- **If** A test fails in headless CI -> **Then** Emit exact failing test name, assertion diff, and minimal artifacts (logs/traces/screenshots) automatically—never force blind guessing.

## Workflow
1. 1. Enforce Healthy Pyramid: ~70% fast unit -> ~20% boundary integration/API -> ~10% critical E2E.
2. 2. Make Runners Deterministic: Pin tool/runtime versions, lock dependencies, inject clocks/seeds, stub external internet.
3. 3. Tier & Parallelize Cleanly: Fast PR gate (<5m) with caching + clean per-test state isolation.
4. 4. Wire Clear Diagnostics & Fail-Closed Gates: Upload concise failure traces, enforce timeouts, zero `continue-on-error` on core gates.
5. 5. Maintain Actively: Track runtime creep and flake rate; delete obsolete redundant tests cleanly.

## Output Contract
- **automation_blueprint:**
  - Tiered CI Matrix (PR Fast Gate vs Nightly/Release)
  - Determinism & Isolation Rules
  - Flake Quarantine Policy
  - Failure Artifact & Timeout Config

## Failure Recovery
- **Failure:** CI suite becomes painfully slow and devs start bypassing tests -> **Recovery:** Profile top 10 slowest tests, replace unnecessary browser/DB setups with unit tests, enable safe parallel sharding, and restore <5m PR feedback.

## Anti-Patterns
- Normalizing flaky CI with automatic 5x retries instead of fixing race conditions.
- Running unpinned live external API calls inside automated CI pipelines.
- Putting 30-minute E2E suites as the only check on every tiny PR.
- Using `continue-on-error: true` on failing test jobs.

## Worked Example
- **scenario:** Automated quality pipeline for Universal-AI-Skills.
- **tiers:** Local/Termux fast gate (<2s): `python3 scripts/sync_json_skills.py` (validates schema, unique IDs, <=23KB caps). CI PR gate (<1m): YAML frontmatter + SKILL-INDEX parity + Gitleaks secret scan.

## Auto-Switch Triggers (Load Next Skill When)
- If Hardening GitHub Actions workflow YAMLs and permissions -> load `cicd-pipeline-security`
- If Defining meaningful coverage and merge quality gates -> load `test-coverage-quality-gates`

## Verification Checklist
- [ ] Test pyramid stays fast (PR feedback <5 min) with clear tier separation.
- [ ] Zero live external internet dependencies or shared mutable state across parallel tests.
- [ ] Flaky tests are tracked and fixed rather than masked by infinite retries.
- [ ] CI failures produce clear actionable diagnostics and fail closed.

---

## Skill: `05-testing/test-coverage-quality-gates/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Meaningful Coverage & Merge Quality Gates

## When to Use
- Setting CI merge gates (diff coverage, branch coverage, lint, static analysis, security scans) for a repo.
- Auditing whether high test-coverage numbers actually protect critical code or hide assertion-free 'smoke-run' tests.

## When Not to Use
- Writing individual unit tests (use unit-testing or tdd).

## Purpose
Enforce realistic, high-signal quality gates that catch real defects on changed code without incentivizing useless boilerplate tests.

## Decision Rules
- **If** Setting coverage thresholds on an existing repo -> **Then** Enforce DIFF COVERAGE on newly added/modified critical logic (e.g., >=80% branch/line on domain/auth/payment/parser code) instead of demanding instant 100% on legacy glue code.
- **If** Reviewing high coverage (90%+) that still ships production bugs -> **Then** Audit ASSERTION QUALITY and BRANCH/MUTATION coverage—tests that merely execute lines without asserting outputs, error paths, or boundary conditions give false safety.
- **If** Designing a repo's merge quality gate -> **Then** Combine 4 fast fail-closed signals: (1) Build/Typecheck, (2) Lint/Format, (3) Targeted Unit/Diff Coverage on critical modules, (4) Secret/Security Scan (e.g., Gitleaks).
- **If** A trivial getter/generated DTO lowers coverage score -> **Then** Exclude pure generated/boilerplate files explicitly in config rather than writing pointless `testGetName()` tests.

## Workflow
1. 1. Classify Risk Zones: High-risk (auth, money, migrations, parsers, security) vs low-risk (thin UI glue, generated boilerplate).
2. 2. Define Multi-Signal Gate: Typecheck + Lint + Branch/Diff Coverage on critical paths + Security/Secret scan.
3. 3. Audit Test Meaningfulness: Spot-check critical functions for real behavioral assertions, negative/error branches, and boundary inputs.
4. 4. Enforce Fail-Closed in CI: Block merge on gate failure; require explicit documented justification for any temporary waiver.
5. 5. Review Periodically: Tighten ratchet gradually as legacy debt is cleaned.

## Output Contract
- **quality_gate_spec:**
  - Risk-Zone Coverage Targets (Diff & Branch)
  - Fail-Closed CI Gate Checks
  - Explicit Boilerplate Exclusions
  - Assertion-Quality Spot-Check Findings

## Failure Recovery
- **Failure:** Team games a strict 95% global coverage rule by writing assertion-free tests -> **Recovery:** Lower global vanity cap, enforce branch/diff coverage strictly on core logic + code-review assertion checks (or mutation testing on critical modules).

## Anti-Patterns
- Chasing 100% line coverage across trivial getters/DTOs while leaving auth error branches untested.
- Writing assertion-free tests solely to execute lines and satisfy a coverage bar.
- Treating line coverage as proof of zero bugs (ignoring missing requirements, concurrency, and security).

## Worked Example
- **scenario:** Quality gate policy for an Android + Python tooling repo.
- **policy:** Merge blocks on: (1) compile + lint PASS, (2) >=85% branch diff coverage on domain/data/migration/scripts modules (generated R/BuildConfig excluded), (3) Gitleaks 0 secrets, (4) `sync_json_skills.py` <=23KB pass.

## Auto-Switch Triggers (Load Next Skill When)
- If Wiring quality gates into fast CI tiers -> load `test-automation`
- If Final claim-to-evidence sign-off before shipping -> load `verification`

## Verification Checklist
- [ ] Coverage focuses on critical business/security logic and branch/diff coverage (not vanity 100% global line count).
- [ ] Merge gate combines build, lint, tests, and security/secret checks fail-closed.
- [ ] Tests contain real behavioral assertions covering both happy and error branches.
- [ ] Generated boilerplate is cleanly excluded so zero pointless tests are written.

---

## Skill: `05-testing/unit-testing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Fast, Deterministic Unit Testing

## When to Use
- Testing pure functions, domain models, validators, parsers, state machines, view models, and business rules in isolation.
- Building the fast foundational base of any test pyramid.

## When Not to Use
- Testing real SQL/DB constraints or HTTP wiring (use integration-testing or api-testing).
- Full browser/device user journeys (use end-to-end-testing).

## Purpose
Deliver instant (<10ms per test), rock-solid, self-documenting unit tests that catch logic and boundary bugs immediately without breaking on harmless internal refactors.

## Decision Rules
- **If** Structuring any unit test -> **Then** Follow clean Arrange-Act-Assert (Given-When-Then) testing ONE clear behavior per test with a descriptive name (`rejectsNegativeQuantityWithValidationError`, never `test1`).
- **If** Choosing test inputs -> **Then** Always cover: (1) Happy path, (2) Boundaries (0, 1, empty, null, max, off-by-one), (3) Invalid/malformed inputs & Unicode/Bangla/special chars, (4) Error/exception paths.
- **If** Isolating collaborators -> **Then** Prefer pure functions and lightweight in-memory Fakes over heavy mock frameworks—NEVER assert private method calls or exact internal call order unless a side-effect contract strictly requires it.
- **If** Code depends on current time, UUID/random, env vars, or filesystem -> **Then** Inject Clock, ID generator, or temp path so tests run 100% deterministically in any timezone, OS, or order.

## Workflow
1. 1. Identify Pure Behavior & Boundaries: Map input partitions, edge cases, and expected observable outputs/errors.
2. 2. Isolate Cleanly: Inject external dependencies (Clock, RNG, Repo interface) with zero real network/DB/sleep.
3. 3. Write Crisp AAA Tests: One logical behavior per test, exact meaningful assertions (avoid loose `assertNotNull` only).
4. 4. Keep Tests Readable: Inline minimal test data near each test; use small factory helpers only to eliminate noisy setup.
5. 5. Run & Verify Determinism: Execute suite and confirm zero order-dependence or flakiness.

## Output Contract
- **unit_test_suite:**
  - Descriptive AAA Tests covering Happy + Boundaries + Invalid + Error paths
  - Deterministic Injected Clock/IO/Fakes
  - Exact Runner Command & PASS/FAIL Output

## Failure Recovery
- **Failure:** A unit test breaks every time internal code is refactored even though behavior is unchanged -> **Recovery:** Delete brittle internal-mock assertions and rewrite the test strictly against the public input->output contract.

## Anti-Patterns
- Testing private methods or asserting mock call counts that couple tests to implementation details.
- Calling real network, real wall-clock `Date.now()`, or `Thread.sleep()` inside unit tests.
- Giant 100-line test functions asserting 15 unrelated behaviors at once.
- Weak assertions like `assertTrue(result != null)` that pass even when computed values are completely wrong.

## Worked Example
- **scenario:** Unit tests for `split_bundle_chunks(skills, max_bytes=23000)`.
- **cases:**
  - 1. Packs 4 normal skills under 23,000B into 1 bundle.
  - 2. Splits cleanly at exact 23,000B vs 23,001B boundary into 2 bundles.
  - 3. Fails closed with ValueError when a single skill exceeds 23,000B.
  - 4. Handles Bangla UTF-8 multi-byte characters accurately using byte length (not char length).

## Auto-Switch Triggers (Load Next Skill When)
- If Driving design via strict Red-Green-Refactor before coding -> load `tdd`
- If Testing real DB/filesystem/HTTP boundaries -> load `integration-testing`

## Verification Checklist
- [ ] Tests run in milliseconds with zero real network, DB, or sleep calls.
- [ ] Happy path, boundaries (0/empty/max/UTF-8), invalid inputs, and error paths covered.
- [ ] Assertions verify observable outcomes (not brittle private internals).
- [ ] Tests are 100% deterministic across timezones, order, and repeated runs.
