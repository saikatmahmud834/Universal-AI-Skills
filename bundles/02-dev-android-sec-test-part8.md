# Universal-AI-Skills Bundle: Engineering, Android, Security & Testing (Part 8/8)

> Auto-generated copyright-safe bundle. Contains 5 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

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
