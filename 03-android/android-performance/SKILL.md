---
name: android-performance
description: Diagnose and optimize Android startup, rendering, memory, networking, storage, battery usage, and background execution using measurable evidence.
---

# Android Performance Optimization

## When to Use
When profiling startup time, frame jank, Compose recomposition, memory leaks, battery drain, or APK size.

## 1. Measure First
- Identify the actual performance complaint.
- Establish a baseline before changing code.
- Use Android Studio Profiler, Perfetto, Macrobenchmark, or appropriate tools.
- Record device, Android version, build type, and test conditions.
- Do not optimize based on guesses alone.

## 2. Startup Performance
- Minimize unnecessary application initialization.
- Defer nonessential work.
- Avoid blocking the main thread.
- Inspect dependency initialization and startup operations.
- Measure cold and warm startup separately.

## 3. UI and Rendering
- Investigate slow frames and jank.
- Avoid expensive main-thread operations.
- Reduce unnecessary layout and recomposition work.
- Optimize images and large lists.
- Use appropriate background processing.

## 4. Memory Management
- Inspect heap usage and allocation patterns.
- Detect activity, context, and listener leaks.
- Release resources appropriately.
- Avoid unnecessary object retention.
- Test large media and data workloads.

## 5. Networking
- Avoid duplicate requests.
- Use appropriate caching and connection reuse.
- Apply timeouts and cancellation.
- Handle poor connectivity gracefully.
- Avoid loading large responses unnecessarily.

## 6. Storage and Database
- Avoid synchronous disk operations on the main thread.
- Use efficient database queries.
- Avoid repeated unnecessary file reads and writes.
- Handle large files with streaming where appropriate.
- Check storage pressure and cleanup behavior.

## 7. Battery and Background Work
- Reduce unnecessary wakeups and polling.
- Use WorkManager for appropriate deferrable tasks.
- Respect platform background restrictions.
- Stop unnecessary work when it is no longer needed.

## 8. Build and App Size
- Inspect APK and App Bundle contents.
- Remove genuinely unused resources and dependencies.
- Use R8 and resource shrinking appropriately.
- Evaluate ABI splits and native library size.
- Verify release behavior after optimization.
- Never remove required functionality just to reduce size.

## 9. Optimization Safety
- Make one measurable change at a time.
- Preserve correctness, compatibility, and security.
- Compare results against the baseline.
- Avoid speculative micro-optimizations.
- Keep unrelated working code untouched.

## 10. Final Report
Report baseline, tools, measured improvements, changed files, test results, device conditions, and remaining bottlenecks.

## Core Rule
Measure, identify the bottleneck, make a targeted optimization, and measure again.

## Anti-Patterns & Common Mistakes
- Optimizing debug builds instead of minified R8 release builds.
- Doing DB/JSON/disk work directly on the UI main thread.

## Worked Example
Fix loop: capture Macrobenchmark/Profiler baseline -> isolate main-thread IO or unstable list keys -> re-measure on release build.

## Verification Checklist
- [ ] Scope, threat/runtime constraints, and verification method are explicit.
- [ ] High-risk failure paths, auth/edge cases, and rollback notes are covered.
- [ ] Claims distinguish inspected/tested proof from unverified assumptions.
