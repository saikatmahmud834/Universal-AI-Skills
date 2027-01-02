---
name: "performance-load-testing"
description: "Design and run realistic load, stress, soak, and spike tests against isolated non-production environments to verify p95/p99 latency, error budgets, saturation points, and memory stability."
license: "MIT"
---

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
