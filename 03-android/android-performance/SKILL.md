---
name: "android-performance"
description: "Eliminate Android cold-start lag, UI jank, Compose recomposition storms, main-thread I/O, memory leaks, and battery drain using release profiling and Baseline Profiles."
license: "MIT"
---

# Android Performance & Smoothness Optimization

## When to Use
- Fixing slow cold/warm app startup, dropped frames/jank, ANRs, high RAM/OOM crashes, or excess battery drain.
- Optimizing Compose lists, image loading, Room queries, or release build performance.

## When Not to Use
- Pure backend/server SQL tuning (use performance-optimization).

## Purpose
Keep Android apps smooth within frame budgets (16.6ms @ 60Hz / 8.3ms @ 120Hz), fast to start, lean in RAM, and battery-friendly.

## Decision Rules
- **If** Measuring startup or scroll jank -> **Then** ALWAYS profile a minified Release/Profileable build (R8 enabled)—never trust Debug build timings.
- **If** Disk, Room, SharedPrefs, JSON parse, or bitmap decode runs on main thread -> **Then** Move immediately to Dispatchers.IO/Default and verify with StrictMode in debug.
- **If** Compose LazyColumn/LazyRow drops frames -> **Then** Add stable keys (key={it.id}), contentType, @Immutable models, derivedStateOf, and viewport-sized Coil/Glide requests.
- **If** Cold startup exceeds ~500ms-1s -> **Then** Defer non-critical Application.onCreate() init, ship Baseline Profiles, enable R8 + resource shrinking.

## Workflow
1. 1. Measure First: Perfetto/Profiler/Macrobenchmark baseline in profileable release build.
2. 2. Kill Main-Thread I/O: Move DB, disk, crypto, and heavy parse off Main.
3. 3. Fix UI & Leaks: Stabilize Compose recompositions, size bitmaps, check Activity/Context leaks with LeakCanary.
4. 4. Tune Startup & Battery: Trim Application.onCreate(), ship Baseline Profiles, batch sync with WorkManager constraints.
5. 5. Re-Measure: Compare BEFORE vs AFTER startup ms, frame p95, and heap MB.

## Output Contract
- **android_perf_report:**
  - Profileable Build & Device
  - BEFORE vs AFTER (startup ms, frame p95, heap MB)
  - Hotspots Fixed
  - Regression Guard

## Failure Recovery
- **Failure:** No physical device/emulator locally (e.g., Termux) -> **Recovery:** Run static audit for main-thread I/O, missing Lazy keys, unstable params, and large bitmaps; mark runtime profiling NOT RUN.

## Anti-Patterns
- Benchmarking on Debug builds.
- Running Room, SharedPrefs commit(), or heavy JSON parsing on Dispatchers.Main.
- Omitting stable keys or passing unstable mutable collections to Compose Lazy lists.
- Static references to Activity/View/Context causing memory leaks.

## Worked Example
- **scenario:** Compose feed janks at 29ms p95 frame time.
- **fix:** Added key={it.id}, contentType, @Immutable model, derivedStateOf for scroll FAB, and viewport-sized Coil requests -> p95 dropped 29ms to 7.4ms on profileable release build.

## Auto-Switch Triggers (Load Next Skill When)
- If Fixing Compose state hoisting or recomposition design -> load `jetpack-compose`
- If Indexing slow Room SQLite queries -> load `room-database`
- If Batching battery-friendly background sync -> load `workmanager`

## Verification Checklist
- [ ] Measured on profileable/release build with R8 (or marked NOT RUN honestly).
- [ ] Zero blocking disk/DB/compute calls on Dispatchers.Main.
- [ ] Lazy lists use stable keys, immutable models, and sized image requests.
- [ ] Zero Activity/Context leaks or unnecessary background wakeups.
