---
name: jetpack-compose
description: Build maintainable, accessible, performant Android interfaces using Jetpack Compose and modern declarative UI principles.
---

# Jetpack Compose

## When to Use
When building reactive Compose UIs with clean state hoisting, stable keys, accessibility, and side-effect hygiene.

## 1. Project Inspection
- Inspect Compose, Kotlin, AGP, and dependency versions.
- Follow the existing UI architecture and design system.
- Check existing navigation, state management, and theme conventions.
- Do not introduce incompatible APIs.

## 2. Composable Design
- Keep composables focused and reusable.
- Separate UI rendering from business logic.
- Use meaningful names and stable parameters.
- Avoid oversized composables with unrelated responsibilities.
- Use previews where practical.

## 3. State Management
- Keep state as close as practical to where it is used.
- Hoist state when multiple components need to share it.
- Use remember and rememberSaveable appropriately.
- Avoid unnecessary mutable global state.
- Handle configuration changes and process recreation.

## 4. Recomposition and Performance
- Understand Compose stability and recomposition.
- Avoid unnecessary state reads and unstable parameters.
- Use stable keys in lazy lists.
- Avoid expensive calculations inside frequently recomposed UI.
- Use derivedStateOf only when it provides a real benefit.
- Measure before applying complex optimizations.

## 5. Side Effects
- Use LaunchedEffect, DisposableEffect, and SideEffect according to their intended lifecycle.
- Choose effect keys carefully.
- Cancel obsolete work.
- Avoid launching uncontrolled coroutines from composables.
- Never perform blocking operations on the main thread.

## 6. Navigation
- Follow the existing navigation architecture.
- Pass minimal navigation arguments.
- Handle back navigation and restored state.
- Avoid placing sensitive data in navigation routes.

## 7. Accessibility
- Provide meaningful descriptions for important interactive elements.
- Support screen readers and appropriate touch targets.
- Preserve contrast and readable text.
- Avoid communicating information through color alone.

## 8. UI Testing
- Test important user interactions and visible states.
- Verify loading, empty, error, and success states.
- Use semantic selectors where possible.
- Avoid brittle tests based on screen coordinates.

## 9. Safe Changes
- Preserve existing visual behavior unless redesign is requested.
- Avoid rewriting unrelated screens.
- Maintain compatibility with existing themes and components.
- Test affected screens after changes.

## 10. Core Rule
Build declarative, accessible, lifecycle-aware interfaces with predictable state and measured performance.

## Anti-Patterns & Common Mistakes
- Mutating state or firing network calls directly inside composable body.
- Passing mutable unstable collections causing full-screen recomposition.

## Worked Example
Pattern: hoist `state` + callbacks to stateless composable; pass `key = { it.id }` in `LazyColumn`; run events in `LaunchedEffect`.

## Verification Checklist
- [ ] Scope, threat/runtime constraints, and verification method are explicit.
- [ ] High-risk failure paths, auth/edge cases, and rollback notes are covered.
- [ ] Claims distinguish inspected/tested proof from unverified assumptions.
