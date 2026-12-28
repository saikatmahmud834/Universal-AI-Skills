---
name: performance-load-testing
description: Evaluate application performance, scalability, throughput, latency, resource consumption, and behavior under realistic load.
---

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
