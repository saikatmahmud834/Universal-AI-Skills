---
name: "api-testing"
description: "Test REST/GraphQL/RPC APIs thoroughly across schemas, status codes, authz/IDOR negative paths, pagination, idempotency, rate limits, and clean deterministic fixtures."
license: "MIT"
---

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
