---
name: "performance-optimization"
description: "Eliminate latency, throughput, memory, and query bottlenecks using measure-first profiling, targeted root fixes, and before/after benchmarks without breaking correctness."
license: "MIT"
---

# Evidence-Driven Performance Optimization

## When to Use
- Fixing measured slow latency, high CPU/RAM usage, N+1 DB queries, UI jank, or throughput ceilings.
- Meeting a concrete p95 latency, memory, or query-count SLA.

## When Not to Use
- Speculative micro-optimizations on cold paths with zero profiling evidence.
- Android startup/Compose/battery profiling (pair with android-performance).

## Purpose
Achieve real 2x-100x speedups by profiling first, fixing algorithmic/I/O/query bottlenecks before syntax tweaks, and proving gains numerically.

## Decision Rules
- **If** No baseline measurement or profiler trace exists -> **Then** STOP—measure baseline (p50/p95, RAM, query count) on a realistic workload before editing.
- **If** Bottleneck is algorithmic (O(n^2)) or I/O-bound (N+1 queries, unindexed scans, sequential calls) -> **Then** Fix algorithm/index/batching FIRST before micro-tuning code syntax.
- **If** Adding a cache -> **Then** Define cache key, TTL/invalidation rule, max size/eviction policy, and stampede handling upfront.
- **If** Optimization adds heavy complexity for <5% measured gain -> **Then** Revert it unless that 5% protects a hard SLA or major cost.

## Workflow
1. 1. Lock Target: Exact metric + goal (e.g., p95 < 150ms, <=2 SQL queries).
2. 2. Profile Baseline: Measure realistic data volume and concurrency.
3. 3. Fix #1 Hotspot: Optimize algorithm, DB index/join, streaming, or bounded caching.
4. 4. Prove Gain & Correctness: Re-run identical benchmark + full tests; record BEFORE vs AFTER.
5. 5. Add Regression Guard: Add query-count check or benchmark threshold for hot paths.

## Output Contract
- **optimization_report:**
  - Workload & Metric Target
  - BEFORE vs AFTER Numbers
  - Root Hotspot Fixed
  - Correctness & Cache-Bound Verification

## Failure Recovery
- **Failure:** Change yields no measurable speedup -> **Recovery:** Revert immediately and re-profile—the true bottleneck lies elsewhere.

## Anti-Patterns
- Guessing hotspots and micro-optimizing readable code with zero profiling data.
- Unbounded in-memory caches with no TTL or eviction cap (causes OOM).
- Benchmarking on tiny 10-row toy datasets that hide O(n^2) or full table scans.

## Worked Example
- **scenario:** GET /orders p95 takes 1.8s for 50 orders.
- **fix:** Baseline showed 1+50 N+1 queries and missing index on line_items(order_id). Added index + batch WHERE order_id IN (...) -> p95 dropped 1.8s to 42ms (42x faster), 2 queries total, 28 tests PASS.

## Auto-Switch Triggers (Load Next Skill When)
- If Profiling Android startup, Compose jank, or leaks -> load `android-performance`
- If Testing throughput under concurrent traffic -> load `performance-load-testing`

## Verification Checklist
- [ ] BEFORE and AFTER measured on identical realistic workload.
- [ ] Top algorithmic/I/O/query bottleneck fixed before micro-tuning.
- [ ] Any added cache has explicit max size, eviction, and invalidation rules.
- [ ] All correctness and regression tests pass.
