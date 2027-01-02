---
name: "end-to-end-testing"
description: "Design focused, resilient end-to-end user-journey tests covering critical revenue/safety flows using semantic selectors, deterministic wait conditions, and zero sleep()-based flakiness."
license: "MIT"
---

# Lean, Flake-Free End-to-End (E2E) Testing

## When to Use
- Verifying critical full-stack user journeys (signup/login, core create-edit-export flow, checkout, permissions) across real UI + API + DB.
- Fixing slow, brittle, flaky Playwright/Cypress/Espresso/Compose E2E suites.

## When Not to Use
- Testing exhaustive permutations, math edge cases, or error codes (push those down to fast unit-testing and api-testing).

## Purpose
Catch real cross-layer integration and UI wiring failures on critical user journeys without creating a slow, flaky E2E maintenance nightmare.

## Decision Rules
- **If** Deciding what belongs in E2E vs Unit/API tests -> **Then** Keep E2E strictly to the top 5-15 highest-value user journeys (the 'smoke & critical path' tip of the pyramid)—NEVER duplicate 50 input-validation permutations in slow E2E browsers/emulators.
- **If** Selecting UI elements in E2E tests -> **Then** Use user-visible accessible locators first (role, label, text, contentDescription), then stable explicit `data-testid`/`testTag`—NEVER brittle CSS classes, deep XPaths, or nth-child indexes.
- **If** Waiting for async UI or network updates -> **Then** Use deterministic condition waits (element visible, network response completed, idling resource)—FORBID hardcoded `sleep(3000)` waits.
- **If** An E2E test fails in CI -> **Then** Capture screenshot, DOM/accessibility trace, console errors, and network logs automatically on failure so diagnosis takes seconds.

## Workflow
1. 1. Pick Critical Journeys Only: Auth, core user value flow, critical write/export, and key error recovery.
2. 2. Isolate Clean State: Seed fresh synthetic test account/data via API/fixture before each test (skip slow UI login setup when testing downstream flows).
3. 3. Use Resilient Selectors & Waits: Accessible role/label selectors + explicit condition waits (zero arbitrary sleeps).
4. 4. Assert Real User Outcomes: Visible confirmation, persisted state after reload, and zero uncaught console/crash errors.
5. 5. Quarantine & Fix Flakes Immediately: Never leave a flaky E2E test silently eroding CI trust.

## Output Contract
- **e2e_suite_spec:**
  - Critical User Journeys Covered (5-15 max)
  - Locator & Deterministic Wait Standards
  - Failure Artifacts Enabled (Trace/Screenshot/Logs)
  - Exact Runner Command & Status

## Failure Recovery
- **Failure:** E2E test passes locally but flakes intermittently in CI -> **Recovery:** Inspect failure trace/screenshot for race between animation/network response and click; replace blind wait with explicit readiness assertion and verify 5 consecutive runs pass.

## Anti-Patterns
- Writing 200 slow E2E tests for edge cases that belong in millisecond unit tests (inverted ice-cream cone).
- Using fragile XPaths (`div > div:nth-child(3) > span`) or hardcoded `sleep(5000)`.
- Sharing one mutable test user across parallel E2E workers.
- Ignoring flaky E2E retries instead of fixing the underlying race condition.

## Worked Example
- **scenario:** Playwright E2E critical journey: Create -> Export -> Reload verification.
- **flow:** Seed clean user via API -> `page.getByRole('button', { name: 'New Note' }).click()` -> fill title -> click `Save` -> wait for POST 201 + toast visible -> `page.reload()` -> assert note persists.

## Auto-Switch Triggers (Load Next Skill When)
- If Pushing exhaustive logic/API checks down into faster layers -> load `api-testing`
- If Writing Android Compose/Espresso UI tests specifically -> load `android-testing`

## Verification Checklist
- [ ] E2E scope stays focused on high-value critical user journeys (not unit-level permutations).
- [ ] Zero hardcoded sleep() waits or brittle CSS/XPath selectors exist.
- [ ] Each test owns isolated state and verifies persisted user-visible outcomes.
- [ ] Failure traces/screenshots/logs are captured automatically.
