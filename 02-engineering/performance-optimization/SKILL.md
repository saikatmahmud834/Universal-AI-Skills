---
name: performance-optimization
description: Cross-stack performance optimization using baseline measurement, bottleneck profiling, targeted single-change improvements, regression guards, and memory/latency/cost trade-off analysis.
---

# General Performance Optimization

## When to Use
When diagnosing measured latency, CPU, memory, N+1 query, or bundle bottlenecks and verifying gains.

## Purpose

Improve speed, memory, battery, throughput, or cost based on **evidence rather than guesses**. Complements `03-android/android-performance` (Android-specific) and `05-testing/performance-load-testing` (load-testing methodology).

## 1. Golden Rule: Measure Before Changing

- Define the exact metric and target (e.g., p95 latency, startup time, peak RAM, bundle size, query count, build duration).
- Capture a reproducible **baseline** using realistic data volume and environment—never optimize purely on tiny toy inputs.
- Confirm the optimization actually matters to users or costs before adding complexity.

## 2. Locate the Real Bottleneck

Check the highest-leverage layers first:
- **Algorithmic / Work elimination:** Redundant loops, N+1 queries, repeated parsing, unnecessary serialization, missing early exits.
- **I/O & Network:** Chatty requests, missing batching, unbounded payloads, synchronous blocking on hot paths, unindexed DB queries.
- **Memory & Allocation:** Unbounded caches, huge full-file reads instead of streaming, object churn causing GC pauses.
- **Concurrency & Contention:** Lock contention, oversubscribed thread pools, uncancelled background work.
- **Frontend / Payload:** Oversized assets, unnecessary re-renders, blocking scripts, layout thrashing.

## 3. Apply One Targeted Change at a Time

1. Form a falsifiable hypothesis: *"Changing X should reduce Y because Z."*
2. Make **one isolated optimization** without mixing unrelated refactors.
3. Re-measure under identical conditions (watch out for cold vs warm cache bias).
4. Keep the change only if the measured gain justifies the added complexity and maintenance cost.
5. Verify correctness—faster wrong answers are regressions.

## 4. Guard Against Regressions

- Add a lightweight benchmark, query-count assertion, bundle-size budget, or CI check where practical.
- Document trade-offs clearly (e.g., memory used to buy latency, cache invalidation rules, TTL limits).
- Revisit optimizations when dependencies, hardware, or traffic patterns change.

## 5. Optimization Anti-Patterns

- Micro-optimizing cold paths while ignoring I/O or N+1 queries.
- Adding caching without defining invalidation, memory bounds, and staleness tolerance.
- Dropping validation, error handling, or security checks just to gain speed.

## Verification Checklist
- [ ] Scope, assumptions, and constraints are stated clearly.
- [ ] Changes or recommendations stay minimal, safe, and reversible.
- [ ] Verification reports exact evidence and labels unverified checks honestly.
