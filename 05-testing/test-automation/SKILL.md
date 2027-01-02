---
name: "test-automation"
description: "Design fast, deterministic, low-maintenance automated test pipelines with clean tiered execution (PR fast gate vs nightly full), flake quarantine, parallel isolation, and rich failure diagnostics."
license: "MIT"
---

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
