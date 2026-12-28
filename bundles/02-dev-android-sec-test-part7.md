# Universal-AI-Skills Bundle: Engineering, Android, Security & Testing (Part 7/7)

> Auto-generated copyright-safe bundle. Contains 8 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `05-testing/api-testing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# API Testing

## When to Use
When testing REST/GraphQL endpoints for status codes, schemas, authz, edge inputs, and error contracts.

## 1. Understand the Contract
- Inspect API documentation and schemas.
- Identify methods, paths, parameters, headers, and response formats.
- Understand authentication and authorization requirements.
- Identify versioning and compatibility expectations.

## 2. Positive Testing
- Verify valid requests.
- Check response status codes and schemas.
- Validate returned data and side effects.
- Confirm expected persistence and state transitions.

## 3. Negative Testing
- Test missing and malformed parameters.
- Test invalid data types and boundary values.
- Test unsupported methods and content types.
- Verify consistent and safe error responses.
- Ensure internal secrets and stack traces are not exposed.

## 4. Authentication and Authorization
- Test missing, invalid, expired, and revoked credentials.
- Verify role and resource ownership restrictions.
- Test unauthorized access to protected operations.
- Confirm authorization is enforced by the trusted service.

## 5. Security Testing
- Test input validation and injection defenses.
- Check rate limiting and abuse controls.
- Validate redirect and URL handling.
- Ensure sensitive fields are not leaked.
- Never use real credentials in test fixtures.

## 6. Reliability
- Test timeouts and unavailable services.
- Verify retry and idempotency behavior.
- Test duplicate requests where relevant.
- Check pagination and large responses.
- Verify appropriate error handling for partial failures.

## 7. Compatibility
- Validate documented API versions.
- Check backward compatibility for existing clients.
- Review schema changes.
- Verify serialization and date/time formats.
- Do not silently break established contracts.

## 8. Automation
- Use repeatable test collections or contract tests.
- Keep environments and test data isolated.
- Avoid arbitrary sleeps.
- Store test credentials securely.
- Redact tokens and personal information from logs.

## 9. Diagnosis and Repair
- Locate the failing request-response boundary.
- Separate server defects, client defects, and environment issues.
- Fix only the verified cause.
- Preserve unrelated code and API behavior.

## 10. Reporting
Record endpoint, scenario, expected response, actual response, evidence, security impact, and verification status.

## Core Rule
Test API contracts, access boundaries, errors, and compatibility with repeatable requests and evidence.

## Anti-Patterns & Common Mistakes
- Testing only HTTP 200 happy paths.
- Skipping negative authz, pagination, and rate-limit cases.

## Worked Example
Assert `POST /orders` without auth -> `401`; with user A token on user B ID -> `403/404`; invalid qty `-1` -> `400` + schema check.

## Verification Checklist
- [ ] Scope, inputs, and pass/fail criteria are explicit.
- [ ] Edge cases and failure paths are verified.
- [ ] Output/test evidence is reported honestly (never claim unrun checks passed).

---

## Skill: `05-testing/end-to-end-testing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# End-to-End Testing

## When to Use
When verifying critical user journeys across UI, API, and DB in a browser/device harness.

## 1. Objective
Verify that complete user workflows behave as expected from entry point to final outcome.

## 2. Define User Journeys
- Identify critical user workflows.
- Define expected starting conditions and final states.
- Include important success and failure paths.
- Prioritize workflows based on user impact.

## 3. Environment Preparation
- Use dedicated test environments.
- Use synthetic accounts and data.
- Control external dependencies where possible.
- Avoid production credentials and personal data.
- Ensure test environments can be reset safely.

## 4. Test Execution
- Exercise workflows through realistic interfaces.
- Verify visible state and persisted outcomes.
- Validate navigation and transitions.
- Check loading, empty, error, and success states.
- Verify permissions and authentication boundaries.

## 5. Reliability
- Avoid arbitrary timing delays.
- Prefer explicit state and condition waits.
- Make test setup and cleanup repeatable.
- Prevent tests from depending on execution order.
- Handle external service instability explicitly.

## 6. Coverage
Prioritize:
- Registration and authentication.
- Critical transactions.
- Data creation and retrieval.
- File upload and download.
- Background processing.
- Recovery and cancellation.
- Logout and access revocation.

Use only workflows relevant to the application.

## 7. Failure Diagnosis
- Identify the first failed user action or assertion.
- Capture safe diagnostic logs and screenshots where useful.
- Trace the failure across application and service boundaries.
- Separate environment failures from product defects.

## 8. Safe Repair
- Fix only the verified defect.
- Preserve unrelated working functionality.
- Do not weaken user-journey assertions to force a pass.
- Re-run the original scenario after correction.

## Anti-Patterns & Common Mistakes
- Hard `sleep(5000)` waits causing flaky CI runs.
- Duplicating 100 unit checks as slow brittle E2E specs.

## Worked Example
Flow: signup -> add item -> mock payment success -> verify order row + confirmation email state; use `data-testid` selectors.

## 9. Verification Report
Record test environment, user journey, steps, expected and actual results, evidence, and unresolved limitations.

## Core Rule
Validate complete user-visible workflows, not just isolated functions, and report only observed outcomes.

---

## Skill: `05-testing/integration-testing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Integration Testing

## When to Use
When verifying real boundaries across services, repositories, queues, migrations, and DB constraints.

## 1. Objective
Find defects at boundaries between components that isolated unit tests cannot detect.

## 2. Identify Integration Boundaries
- Map the components involved.
- Identify databases, APIs, message queues, storage, and platform services.
- Understand data formats and interface contracts.
- Identify configuration and environment dependencies.

## 3. Test Environment
- Use controlled test infrastructure.
- Isolate test databases and external resources.
- Avoid production credentials and user data.
- Keep test configuration reproducible.
- Document required services and setup.

## 4. Integration Scenarios
Test:
- Successful communication between components.
- Invalid and unexpected responses.
- Timeouts and connection failures.
- Partial failures and retries.
- Transaction consistency.
- Duplicate and out-of-order events where relevant.

## 5. Data Integrity
- Verify persisted data and relationships.
- Check transaction boundaries.
- Confirm serialization and deserialization.
- Test migration and schema compatibility.
- Clean up temporary test data safely.

## 6. External Services
- Use provider sandboxes or controlled test doubles where practical.
- Verify request and response contracts.
- Test rate limits and unavailable services.
- Avoid uncontrolled calls to production systems.

## 7. Reliability
- Test cancellation and resource cleanup.
- Verify retry behavior is bounded.
- Check duplicate processing and idempotency.
- Ensure failures do not silently corrupt data.

## 8. Diagnosis
- Locate the first broken component boundary.
- Inspect request, response, and state transitions.
- Separate configuration failures from application defects.
- Apply minimal corrections.

## Anti-Patterns & Common Mistakes
- Mocking the very database/adapter you claim to integrate.
- Shared mutable test DB state leaking order-dependent flakes.

## Worked Example
Test `OrderRepo.create()` against real temp Postgres/SQLite container verifying unique constraint rollback & transaction atomicity.

## 9. Verification
- Run focused integration tests.
- Run relevant unit and regression tests.
- Record environment and service versions.
- Report unavailable external dependencies honestly.

## Core Rule
Verify real component interactions, data integrity, and failure handling in a controlled environment.

---

## Skill: `05-testing/performance-load-testing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Performance and Load Testing

## When to Use
When measuring latency percentiles (p50/p95/p99), throughput, saturation, and bottlenecks under realistic load.

## 1. Define Performance Objectives
- Identify critical user operations and system endpoints.
- Establish measurable latency, throughput, and resource targets.
- Define expected normal, peak, and stress workloads.
- Record environment, hardware, and software versions.

## 2. Establish a Baseline
- Measure performance before optimization.
- Use representative workloads and realistic data.
- Record response times, throughput, CPU, memory, and error rates.
- Repeat measurements to identify variability.

## 3. Test Types
Use appropriate methods:
- Load testing for expected traffic.
- Stress testing for behavior beyond expected capacity.
- Spike testing for sudden traffic increases.
- Endurance testing for long-running stability.
- Scalability testing for changing resource capacity.

## 4. Test Design
- Model realistic user behavior.
- Use controlled concurrency and request rates.
- Include warm-up and cooldown periods where appropriate.
- Avoid generating uncontrolled traffic against production systems.
- Obtain authorization before testing shared infrastructure.

## 5. Metrics
Measure:
- Average and percentile latency.
- Throughput and completed operations.
- Error and timeout rates.
- CPU and memory consumption.
- Database and network bottlenecks.
- Queue depth and resource saturation.

Do not rely on averages alone.

## 6. Bottleneck Analysis
- Correlate latency with resource utilization.
- Identify the slowest component in the execution path.
- Inspect database queries, locks, network calls, and allocations.
- Distinguish application bottlenecks from infrastructure limits.

## 7. Safe Optimization
- Change only the verified bottleneck.
- Preserve correctness and security.
- Make one measurable optimization at a time.
- Compare results against the baseline.
- Avoid speculative micro-optimizations.

## Anti-Patterns & Common Mistakes
- Looking only at average latency while p99 times out.
- Running load tests against prod without permission or caps.

## Worked Example
Baseline 50 RPS -> ramp 200 RPS 5m -> soak; pass gate: p95 < 250ms, error rate < 0.5%, zero steady memory climb.

## 8. Verification
- Repeat the same workload after changes.
- Compare equivalent environments and conditions.
- Check for regressions and resource leaks.
- Report measurement uncertainty.

## 9. Reporting
Include workload, environment, baseline, measurements, bottlenecks, changes, results, and limitations.

## Core Rule
Measure realistic workloads, locate bottlenecks with evidence, and prove improvements through repeatable tests.

---

## Skill: `05-testing/regression-testing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Regression Testing

## When to Use
When preventing fixed bugs from returning via minimal repro tests and targeted risk-based suites.

## 1. Objective
Ensure new changes do not break previously working behavior.

## 2. Identify Regression Risk
- Inspect the changed files and affected dependencies.
- Identify callers, shared components, and public interfaces.
- Review recent defects and related historical failures.
- Prioritize critical user workflows.

## 3. Select Tests
- Re-run tests related to the modified behavior.
- Test adjacent features that share the affected code.
- Include boundary and error scenarios.
- Run broader suites when risk justifies them.

## 4. Preserve Baseline Behavior
- Compare expected behavior before and after changes.
- Preserve data formats and compatibility.
- Verify existing interfaces and integrations.
- Check platform and dependency compatibility.

## Anti-Patterns & Common Mistakes
- Claiming 'no regression' without naming exact re-run tests.
- Blindly skipping old failing assertions without root cause.

## Worked Example
Bug #412 (leap-year billing crash) -> add failing test for `2024-02-29` first -> fix -> verify red-to-green in CI.

## 5. Regression Test Quality
- Convert confirmed bugs into repeatable regression tests.
- Ensure tests fail when the original defect is reintroduced.
- Avoid fragile implementation-specific assertions.
- Do not remove or weaken existing tests merely to obtain success.

## 6. Failure Analysis
- Identify the first newly failing test.
- Determine whether the failure is caused by the change or environment.
- Compare relevant diffs and execution conditions.
- Avoid unrelated edits while investigating.

## 7. Minimal Repair
- Correct the smallest affected code area.
- Preserve working features and user modifications.
- Do not rewrite entire modules for localized regressions.
- Re-run the original failing regression test.

## 8. Verification
- Run focused regression tests.
- Run relevant full suites and builds.
- Record skipped tests and environment blockers.
- Distinguish confirmed success from partial verification.

## 9. Reporting
Describe the change, regression risks, tests executed, actual results, and any remaining untested behavior.

## Core Rule
Every meaningful change must preserve established behavior or document an intentional behavior change with appropriate tests.

---

## Skill: `05-testing/test-automation/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Test Automation

## When to Use
When building reliable, deterministic CI test runners, fixtures, retries policy, and artifact reporting.

## 1. Automation Strategy
- Identify repetitive and high-value test scenarios.
- Choose suitable tools for the application and test layer.
- Prefer automation that provides reliable feedback.
- Avoid automating unstable workflows prematurely.

## 2. Framework Design
- Follow established project conventions.
- Separate test logic, fixtures, and configuration.
- Reuse helpers without creating unnecessary abstractions.
- Keep tests readable and independently understandable.

## 3. Test Data
- Use synthetic or dedicated test data.
- Avoid production credentials and personal information.
- Isolate test accounts and databases.
- Clean up temporary resources safely.
- Make test setup repeatable.

## 4. Deterministic Execution
- Avoid arbitrary sleeps.
- Control clocks, randomness, and external responses when necessary.
- Isolate shared state.
- Make tests independent of execution order.
- Investigate flaky tests instead of repeatedly rerunning them without diagnosis.

## 5. CI Integration
- Run appropriate tests on pull requests.
- Separate fast feedback checks from longer test suites.
- Preserve failure logs without exposing secrets.
- Use explicit timeouts and controlled concurrency.
- Fail required checks when mandatory tests fail or are skipped.

## 6. Failure Handling
- Identify the first meaningful failure.
- Distinguish test defects from application defects.
- Preserve diagnostic evidence.
- Fix the root cause with minimal changes.
- Never suppress failures to make automation appear successful.

## 7. Maintenance
- Remove obsolete tests only with justification.
- Update tests when requirements change.
- Review test dependencies and framework versions.
- Keep automation compatible with supported environments.

## 8. Security
- Restrict CI permissions.
- Store test credentials securely.
- Avoid executing untrusted scripts with privileged credentials.
- Redact secrets from reports and artifacts.

## 9. Reporting
Report automated scenarios, environment, execution status, failures, flaky behavior, and unverified areas.

## Core Rule
Automate valuable checks without sacrificing determinism, security, or diagnostic quality.

## Anti-Patterns & Common Mistakes
- Masking real failures with blanket `retry: 5`.
- Hardcoded wall-clock dates, live API calls, or shared ports.

## Worked Example
CI job: isolated seed -> parallel shards -> upload screenshot/trace on failure -> quarantine flaky tests with tracked issue.

## Verification Checklist
- [ ] Scope, inputs, and pass/fail criteria are explicit.
- [ ] Edge cases and failure paths are verified.
- [ ] Output/test evidence is reported honestly (never claim unrun checks passed).

---

## Skill: `05-testing/test-coverage-quality-gates/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Test Coverage and Quality Gates

## When to Use
When setting meaningful coverage thresholds, mutation/branch checks, and fail-closed merge gates.

## 1. Coverage Purpose
- Use coverage to identify untested code.
- Treat coverage as a diagnostic measure, not proof of correctness.
- Review important behavior and risk areas beyond percentages.
- Consider branch and condition coverage where appropriate.

## 2. Coverage Measurement
- Use maintained tools compatible with the project.
- Measure the relevant modules and source sets.
- Exclude generated code only with documented justification.
- Keep baseline and new-change coverage distinguishable.
- Report the tool and measurement scope.

## 3. Meaningful Tests
- Test critical business behavior.
- Include error paths and boundary conditions.
- Test security-sensitive decisions.
- Verify regression scenarios.
- Avoid tests written solely to increase coverage.

## Anti-Patterns & Common Mistakes
- Chasing 100% line coverage with assertion-free smoke tests.
- Allowing CI to pass green when test commands silently fail.

## Worked Example
Gate: changed-file branch coverage >= 80%, 100% critical auth/payment tests pass, zero unreviewed skipped tests.

## 4. Quality Gates
Define clear rules for:
- Required tests passing.
- Lint and static analysis.
- Type and build validation.
- Security scanning.
- Dependency vulnerability checks.
- Coverage thresholds where justified.

## 5. CI Enforcement
- Run mandatory checks on relevant changes.
- Protect main with required status checks.
- Fail closed when a required check fails or is skipped.
- Do not treat missing results as successful.
- Verify branch protection settings rather than assuming enforcement.

## 6. Threshold Management
- Set realistic thresholds based on project maturity.
- Avoid arbitrary high thresholds that encourage meaningless tests.
- Increase thresholds gradually when justified.
- Document approved exceptions and their review dates.

## 7. Failure Management
- Investigate the first failed gate.
- Fix the actual cause.
- Preserve existing tests and assertions.
- Do not disable or weaken gates merely to obtain a passing status.

## 8. Reporting
Include coverage scope, metric, threshold, actual result, failed gates, exceptions, and remaining risks.

## Core Rule
Use coverage to guide testing and quality gates to enforce verified engineering standards.

---

## Skill: `05-testing/unit-testing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Unit Testing

## When to Use
When writing fast, isolated tests for pure logic, edge cases, errors, and state transitions.

## 1. Objective
Verify individual units of behavior independently and detect defects early.

## 2. Understand the Target
- Inspect the function, class, or module being tested.
- Identify expected inputs, outputs, side effects, and error conditions.
- Review existing test frameworks and project conventions.
- Understand dependencies and isolation requirements.

## 3. Test Design
- Cover normal, boundary, and invalid inputs.
- Test empty, null, and unexpected values where applicable.
- Verify error handling and state transitions.
- Use descriptive test names.
- Make assertions specific to observable behavior.

## 4. Test Isolation
- Keep tests independent and repeatable.
- Avoid shared mutable state.
- Reset temporary resources after execution.
- Mock only external dependencies that genuinely require isolation.
- Avoid mocking the behavior being tested.

## 5. Determinism
- Avoid arbitrary sleeps and timing assumptions.
- Control clocks, random values, and external responses when needed.
- Avoid dependence on network services or production data.
- Ensure test order does not affect results.

## Anti-Patterns & Common Mistakes
- Testing private implementation details instead of behavior.
- Over-mocking pure helpers so tests pass even when broken.

## Worked Example
`test('discount caps at 100%')`: Arrange price=50, pct=120 -> Act `applyDiscount(50,120)` -> Assert `0` (not `-10`).

## 6. Test Quality
- Prefer meaningful assertions over superficial coverage.
- Avoid testing private implementation details unnecessarily.
- Do not write tests that merely repeat the implementation.
- Do not delete failing tests to obtain a passing result.

## 7. Failure Diagnosis
- Identify the first failing assertion or exception.
- Distinguish product defects from test defects.
- Reproduce failures with focused execution.
- Fix only the actual cause.

## 8. Verification
- Run the focused test.
- Run related tests after implementation changes.
- Run the project's broader test suite where practical.
- Record commands and actual results.

## 9. Safe Maintenance
- Preserve unrelated tests and production code.
- Avoid weakening assertions without evidence.
- Keep fixtures and helpers simple.
- Update tests when requirements genuinely change.

## Core Rule
Test one meaningful unit of behavior at a time with deterministic, independent, and verifiable assertions.
