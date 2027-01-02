# Universal-AI-Skills Bundle: Engineering, Android, Security & Testing (Part 7/8)

> Auto-generated copyright-safe bundle. Contains 5 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `04-security/vuln-class-checklist/SKILL.md`
- **License:** `Apache-2.0`
- **Attribution:** Conceptual adaptation for defensive vulnerability checklist reviews (inspired by BitterSecurity/Decepticon, Apache-2.0)
- **Source:** https://github.com/BitterSecurity/Decepticon

# Vulnerability Class Sweep & Sibling Audit

## When to Use
- Running a broad defensive security review of a PR, feature, mobile app, or API with zero blind spots.
- After finding ONE bug, sweeping all sibling endpoints/handlers so the entire class is closed at once.

## When Not to Use
- Unauthorized external targets (confirm scope via authorized-scope-evidence).

## Purpose
Prevent tunnel vision in security reviews by sweeping all 7 parent classes and expanding every confirmed flaw to sibling code paths.

## Decision Rules
- **If** Starting a feature or code security review -> **Then** Sweep all 7 classes: (1) Access Control/IDOR, (2) Injection/Traversal/SSRF, (3) Auth/Session, (4) Crypto/Secrets, (5) Config/Headers/Exposure, (6) Business Logic/State/Race, (7) Supply Chain/Deserialization.
- **If** ONE bug is confirmed in a route (e.g., missing owner check on GET /orders/{id}) -> **Then** IMMEDIATELY sweep EVERY sibling route (PUT/DELETE /orders/{id}, /invoices/{id}, /exports/{id}) for the same gap.
- **If** Auditing business logic and concurrency -> **Then** Explicitly test negative/zero amounts, skipped workflow steps, coupon/balance TOCTOU races, and mass assignment of privileged fields (`role`, `isAdmin`, `balance`).
- **If** A class does not apply (e.g., no SQL DB in a static CLI) -> **Then** Mark N/A with 1-line reason instead of padding the report.

## Workflow
1. 1. Confirm Scope via authorized-scope-evidence.
2. 2. Execute the 7-Class Sweep across target code and configs.
3. 3. Expand Siblings: Grep all sibling handlers/sinks sharing any confirmed anti-pattern.
4. 4. Prioritize by Exploitability x Blast Radius and attach minimal fixes + regression tests.

## Output Contract
- **class_sweep_report:**
  - 7-Class Coverage Summary (Class | Checked/N/A | Count)
  - Confirmed Findings (Severity | Class | file:line | Siblings | Fix)
  - Regression Tests

## Failure Recovery
- **Failure:** Scope is too large for full repo sweep in one session -> **Recovery:** Prioritize internet-facing, auth, payment/export, and file-handling modules first; mark unchecked modules explicitly as Not Checked.

## Anti-Patterns
- Looking only for SQLi/XSS while missing IDOR, mass assignment, or race conditions.
- Patching one endpoint while leaving 4 sibling routes vulnerable.
- Skipping business-logic abuse tests (negative amounts, double-spend races).

## Worked Example
- **scenario:** 7-Class sweep of a Wallet Transfer API.
- **finding:** Class 6 (Business Logic/Race): [CRITICAL] `WalletService.kt:64` reads balance then updates in two non-transactional queries (double-spend TOCTOU); sibling `redeemVoucher()` had same bug. Fix: atomic SQL `UPDATE wallets SET balance = balance - ? WHERE id = ? AND balance >= ?` inside transaction.

## Auto-Switch Triggers (Load Next Skill When)
- If Deep Source->Sink taint tracing for Class 2 flaws -> load `taint-analysis-code-audit`
- If Scoring and prioritizing multi-system remediation backlogs -> load `vulnerability-assessment`

## Verification Checklist
- [ ] All 7 parent vulnerability classes evaluated or marked N/A with reason.
- [ ] Every confirmed bug triggered a sibling-endpoint sweep.
- [ ] Business-logic and concurrency race abuse cases explicitly checked.
- [ ] Findings cite file:line, severity, minimal fix, and regression check.

---

## Skill: `04-security/vulnerability-assessment/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Risk-Based Vulnerability Assessment & Triage

## When to Use
- Consolidating findings from SAST, SCA/Dependabot, config audits, and manual reviews into one prioritized remediation plan.
- Deciding which security issues must block release immediately versus scheduled patching.

## When Not to Use
- Active breach containment (use incident-response) or unauthorized external scanning (confirm scope via authorized-scope-evidence).

## Purpose
Turn noisy raw vulnerability lists into accurate, reachability-verified risk priorities so engineering fixes the flaws that truly threaten users first.

## Decision Rules
- **If** A scanner assigns CVSS 9.8 Critical to a library CVE -> **Then** Do NOT blindly panic or ignore—adjust effective priority by ACTUAL context: internet exposure, auth required, code reachability, data sensitivity, and active compensating controls.
- **If** Multiple tools flag the same underlying root issue in 12 places -> **Then** Deduplicate into ONE parent finding listing all 12 affected locations and ONE systemic fix.
- **If** Assigning remediation windows -> **Then** P0/Critical (actively exploitable / exposed secret / auth bypass) = Immediate block; P1/High = 7-14 days; P2/Medium = 30 days; P3/Low = next maintenance cycle.
- **If** An issue cannot be patched immediately (upstream fix pending) -> **Then** Document concrete temporary compensating controls (WAF/rate-limit/feature-disable/network isolation) plus a fixed re-check date.

## Workflow
1. 1. Lock Authorized Scope & Asset Criticality (crown jewels, internet-facing vs internal).
2. 2. Collect & Deduplicate findings across code, dependencies, configs, and CI.
3. 3. Verify Reachability & Context: Separate Confirmed Exploitable from Theoretical/Dev-Only/False Positive.
4. 4. Rank & Assign Ownership: Output risk-scored backlog with minimal fixes, compensating controls, and verification checks.
5. 5. Track Closure: Require fresh post-fix re-test evidence before closing any Critical/High item.

## Output Contract
- **risk_register:**
  - Scope & Asset Criticality
  - Deduplicated Prioritized Table (ID | Effective Risk | Raw vs Contextual Rationale | Locations | Fix | SLA | Verify Check)
  - Compensating Controls & Accepted Risks

## Failure Recovery
- **Failure:** Backlog has 100+ legacy low/medium alerts overwhelming the team -> **Recovery:** Freeze new regressions via CI gate first, fix all reachable Critical/High items immediately, and burn down legacy debt by highest-exposure module.

## Anti-Patterns
- Sorting remediation strictly by raw CVSS score without checking exposure or reachability.
- Handing engineers an undeduplicated 200-row scanner dump with zero fix guidance.
- Closing vulnerabilities as 'fixed' without verifying a post-patch re-scan or regression test.

## Worked Example
- **scenario:** Triaging 3 pre-release findings on an Android + API project.
- **triage:** 1. Exposed IDOR on `/api/invoices/{id}` -> Effective [CRITICAL / Release Blocker]. 2. Dev-only linter ReDoS CVE (CVSS 7.5) -> Downgraded to [LOW / Next Sprint] (unreachable in prod). 3. Missing HSTS header -> [MEDIUM / 14d].

## Auto-Switch Triggers (Load Next Skill When)
- If Confirming authorization scope and reporting hygiene -> load `authorized-scope-evidence`
- If Auditing dependency lockfiles and transitive CVEs -> load `dependency-supply-chain`

## Verification Checklist
- [ ] Findings deduplicated and adjusted for real reachability, exposure, and data impact.
- [ ] Confirmed flaws clearly separated from false positives and dev-only alerts.
- [ ] Every P0/P1 item has concrete fix, SLA/blocker status, and post-fix verification check.
- [ ] Any unpatched risk has documented compensating controls and owner.

---

## Skill: `05-testing/api-testing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# API Contract, Negative & Reliability Testing

## When to Use
- Writing or auditing automated HTTP/REST/GraphQL API test suites before shipping backend changes.
- Verifying response contracts, error envelopes, auth boundaries, and retry/idempotency safety.

## When Not to Use
- Pure in-memory single-function logic tests (use unit-testing) or high-concurrency stress tests (use performance-load-testing).

## Purpose
Catch breaking API contracts, missing authz checks, inconsistent error formats, and duplicate-write bugs automatically without brittle test data.

## Decision Rules
- **If** Testing any API endpoint -> **Then** Cover ALL 5 categories: (1) Happy path + schema/type check, (2) Validation errors (400/422 missing/wrong/boundary fields), (3) Auth & AuthZ (no token -> 401, non-owner/wrong role -> 403/404), (4) Missing resource -> 404, (5) Idempotency/duplicate write safety.
- **If** Testing endpoints with side effects (POST/PUT/PATCH/DELETE) -> **Then** Assert BOTH HTTP response body/headers AND actual persisted DB/state change (and verify invalid writes leave state unchanged).
- **If** Tests depend on pre-existing shared database rows or execution order -> **Then** Refactor immediately—each API test must seed its own isolated fixture data and clean up or run inside a rolled-back transaction/fresh test DB.
- **If** Checking error responses -> **Then** Assert consistent machine-readable error envelope AND confirm zero raw SQL errors or stack traces leak to clients.

## Workflow
1. 1. Lock Contract Matrix: Enumerate endpoints, HTTP methods, schemas, status codes, auth rules, and pagination/filter params.
2. 2. Isolate Test Fixtures: Seed deterministic synthetic data per test; mock/stub unstable external third-party APIs at HTTP boundary.
3. 3. Implement Positive & Negative Suites: Happy path, boundary values, malformed JSON, 401/403/IDOR, 404, 409/idempotency, and pagination edges.
4. 4. Assert Full Invariants: Verify status, Content-Type, schema fields, side-effect persistence, and zero leaked internals.
5. 5. Run Independently & Twice: Confirm tests pass in random order and across repeated runs with zero state leakage.

## Output Contract
- **api_test_matrix:**
  - Endpoint | Positive Contract | Validation 400/422 | Auth/IDOR 401/403 | Idempotency/Edge
  - Exact Runner Command & PASS/FAIL/NOT RUN

## Failure Recovery
- **Failure:** API test flakes intermittently when run in parallel -> **Recovery:** Eliminate shared hardcoded emails/IDs/ports—generate unique per-test IDs and isolate DB schemas/transactions.

## Anti-Patterns
- Asserting only `assert response.status_code == 200` without verifying response schema or DB state.
- Testing only happy paths while skipping 401, 403/IDOR, malformed payloads, and duplicate retries.
- Hitting live third-party paid/production APIs inside automated test runs.
- Chaining tests where Test 2 silently relies on a record created by Test 1.

## Worked Example
- **scenario:** API test matrix for POST /api/v1/orders.
- **cases:** 201 valid order (persisted + exact JSON schema) | 400 negative qty (0 rows written) | 401 missing JWT | 403 using another user's cartId | 200/201 replay with same Idempotency-Key returns original order without double-charging.

## Auto-Switch Triggers (Load Next Skill When)
- If Hardening auth/JWT/RBAC logic uncovered during negative tests -> load `authentication-authorization`
- If Stress-testing API throughput and latency under load -> load `performance-load-testing`

## Verification Checklist
- [ ] Positive schema, validation errors, 401/403/IDOR, 404, and idempotency cases covered.
- [ ] Tests verify both HTTP response AND persisted state changes.
- [ ] Error responses contain zero raw stack traces or SQL leaks.
- [ ] Each test owns isolated fixtures and passes cleanly in any order.

---

## Skill: `05-testing/end-to-end-testing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Lean, Flake-Free End-to-End (E2E) Testing

## When to Use
- Verifying critical full-stack user journeys (signup/login, core create-edit-export flow, checkout, permissions) across real UI + API + DB.
- Fixing slow, brittle, flaky Playwright/Cypress/Espresso/Compose E2E suites.

## When Not to Use
- Testing exhaustive permutations, math edge cases, or error codes (push those down to fast unit-testing and api-testing).

## Purpose
Catch real cross-layer integration and UI wiring failures on critical user journeys without creating a slow, flaky E2E maintenance nightmare.

## Decision Rules
- **If** Deciding what belongs in E2E vs Unit/API tests -> **Then** Keep E2E strictly to the top 5-15 highest-value user journeys (the 'smoke & critical path' tip of the pyramid)—NEVER duplicate 50 input-validation permutations in slow E2E browsers/emulators.
- **If** Selecting UI elements in E2E tests -> **Then** Use user-visible accessible locators first (role, label, text, contentDescription), then stable explicit `data-testid`/`testTag`—NEVER brittle CSS classes, deep XPaths, or nth-child indexes.
- **If** Waiting for async UI or network updates -> **Then** Use deterministic condition waits (element visible, network response completed, idling resource)—FORBID hardcoded `sleep(3000)` waits.
- **If** An E2E test fails in CI -> **Then** Capture screenshot, DOM/accessibility trace, console errors, and network logs automatically on failure so diagnosis takes seconds.

## Workflow
1. 1. Pick Critical Journeys Only: Auth, core user value flow, critical write/export, and key error recovery.
2. 2. Isolate Clean State: Seed fresh synthetic test account/data via API/fixture before each test (skip slow UI login setup when testing downstream flows).
3. 3. Use Resilient Selectors & Waits: Accessible role/label selectors + explicit condition waits (zero arbitrary sleeps).
4. 4. Assert Real User Outcomes: Visible confirmation, persisted state after reload, and zero uncaught console/crash errors.
5. 5. Quarantine & Fix Flakes Immediately: Never leave a flaky E2E test silently eroding CI trust.

## Output Contract
- **e2e_suite_spec:**
  - Critical User Journeys Covered (5-15 max)
  - Locator & Deterministic Wait Standards
  - Failure Artifacts Enabled (Trace/Screenshot/Logs)
  - Exact Runner Command & Status

## Failure Recovery
- **Failure:** E2E test passes locally but flakes intermittently in CI -> **Recovery:** Inspect failure trace/screenshot for race between animation/network response and click; replace blind wait with explicit readiness assertion and verify 5 consecutive runs pass.

## Anti-Patterns
- Writing 200 slow E2E tests for edge cases that belong in millisecond unit tests (inverted ice-cream cone).
- Using fragile XPaths (`div > div:nth-child(3) > span`) or hardcoded `sleep(5000)`.
- Sharing one mutable test user across parallel E2E workers.
- Ignoring flaky E2E retries instead of fixing the underlying race condition.

## Worked Example
- **scenario:** Playwright E2E critical journey: Create -> Export -> Reload verification.
- **flow:** Seed clean user via API -> `page.getByRole('button', { name: 'New Note' }).click()` -> fill title -> click `Save` -> wait for POST 201 + toast visible -> `page.reload()` -> assert note persists.

## Auto-Switch Triggers (Load Next Skill When)
- If Pushing exhaustive logic/API checks down into faster layers -> load `api-testing`
- If Writing Android Compose/Espresso UI tests specifically -> load `android-testing`

## Verification Checklist
- [ ] E2E scope stays focused on high-value critical user journeys (not unit-level permutations).
- [ ] Zero hardcoded sleep() waits or brittle CSS/XPath selectors exist.
- [ ] Each test owns isolated state and verifies persisted user-visible outcomes.
- [ ] Failure traces/screenshots/logs are captured automatically.

---

## Skill: `05-testing/integration-testing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Boundary & Service Integration Testing

## When to Use
- Testing repositories against real SQL/SQLite/Room schemas, migrations, transactions, serialization, file I/O, queues, or external HTTP client adapters.
- Catching seam bugs (SQL syntax, constraint errors, JSON mapping, timeout handling) that unit mocks hide.

## When Not to Use
- Pure algorithmic logic with no external boundary (use unit-testing) or full browser clicks (use end-to-end-testing).

## Purpose
Prove that real components wire together accurately across storage, serialization, network, and transaction boundaries—catching bugs mocks always miss.

## Decision Rules
- **If** Testing a DB repository, SQL query, or migration -> **Then** Run against the REAL database engine (in-memory SQLite/Room or ephemeral Testcontainers Postgres)—NEVER mock the DB cursor/ORM and call it an integration test.
- **If** Testing an outbound third-party HTTP/API client -> **Then** Use a local HTTP mock server (MockWebServer/WireMock/respx) to verify real serialization, headers, 4xx/5xx errors, retries, and timeouts without hitting live internet.
- **If** Integration test mutates DB or filesystem -> **Then** Isolate every test with a fresh temp dir (`tmp_path`) or rolled-back DB transaction/clean schema so parallel or repeated runs never collide.
- **If** Integration suite slows down local inner-loop feedback -> **Then** Tag/separate fast unit tests from heavier integration tests so developers run targeted checks fast locally and full integration in CI.

## Workflow
1. 1. Identify High-Risk Seams: DB queries/constraints/migrations, JSON/YAML serialization, file I/O, auth middleware, queue workers, and outbound HTTP adapters.
2. 2. Provision Ephemeral Real Dependencies: Real SQLite/Testcontainers DB, temp directories, and local HTTP stub servers.
3. 3. Test Seam Failures Too: Unique constraint conflicts, rollback on mid-transaction error, corrupt JSON, HTTP 429/500/timeout, and missing files.
4. 4. Guarantee Teardown Isolation: Every test cleans up state cleanly and passes in any order.
5. 5. Report Explicitly: Distinguish unit vs integration pass/not-run clearly.

## Output Contract
- **integration_test_plan:**
  - Seams & Real Engines Verified
  - Happy + Failure Seam Cases (constraints, rollbacks, timeouts)
  - Isolation & Teardown Strategy
  - Runner Command & Status

## Failure Recovery
- **Failure:** Docker/Testcontainers is unavailable in constrained environment (e.g., Termux) -> **Recovery:** Run real local SQLite/filesystem/MockWebServer integration tests directly and mark container-dependent DB tests honestly as NOT RUN (CI-only).

## Anti-Patterns
- Mocking out the exact database or HTTP client whose wiring you claim to be integration-testing.
- Testing against a shared staging database where concurrent runs corrupt each other.
- Ignoring transaction rollbacks, unique constraints, and network timeout paths.

## Worked Example
- **scenario:** Integration test for `scripts/sync_json_skills.py`.
- **test:** Create temp repo in `tmp_path` with valid + oversized (>23KB) `skill.json` -> run script -> assert valid generates parseable YAML frontmatter `SKILL.md` + `bundles-json/` and oversized exits non-zero (fail-closed).

## Auto-Switch Triggers (Load Next Skill When)
- If Testing HTTP API routes, status codes, and authz contracts -> load `api-testing`
- If Testing Room migrations and SQLite schemas on Android -> load `room-database`

## Verification Checklist
- [ ] Real boundary engines/parsers (real SQLite/DB, temp FS, local HTTP server) were exercised.
- [ ] Failure paths (constraints, rollbacks, timeouts, malformed payloads) are tested alongside happy paths.
- [ ] Every test is fully isolated with deterministic teardown.
- [ ] Environment-blocked container tests are marked NOT RUN honestly.
