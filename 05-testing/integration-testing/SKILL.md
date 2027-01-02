---
name: "integration-testing"
description: "Verify real interactions between code and databases, queues, file systems, caches, and HTTP boundaries using realistic ephemeral test doubles/containers without mocking away the seam being tested."
license: "MIT"
---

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
