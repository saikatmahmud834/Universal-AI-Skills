---
name: "test-coverage-quality-gates"
description: "Design risk-based coverage and merge quality gates that verify critical logic, branches, and error paths rather than chasing hollow 100% line-coverage vanity numbers."
license: "MIT"
---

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
