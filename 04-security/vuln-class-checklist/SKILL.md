---
name: "vuln-class-checklist"
description: "Audit apps systematically across 7 parent vulnerability classes (Access Control, Injection, Auth/Session, Crypto/Secrets, Config, Business Logic/Race, Supply Chain) and sweep sibling routes to close whole bug classes."
license: "Apache-2.0"
---

# Vulnerability Class Sweep & Sibling Audit

## When to Use
- Running a broad defensive security review of a PR, feature, mobile app, or API with zero blind spots.
- After finding ONE bug, sweeping all sibling endpoints/handlers so the entire class is closed at once.

## When Not to Use
- Unauthorized external targets (confirm scope via authorized-scope-evidence).

## Purpose
Prevent tunnel vision in security reviews by sweeping all 7 parent classes and expanding every confirmed flaw to sibling code paths.

## Decision Rules
- **If** Starting a feature or code security review -> **Then** Sweep all 7 classes: (1) Access Control/IDOR, (2) Injection/Traversal/SSRF, (3) Auth/Session, (4) Crypto/Secrets, (5) Config/Headers/Exposure, (6) Business Logic/State/Race, (7) Supply Chain/Deserialization.
- **If** ONE bug is confirmed in a route (e.g., missing owner check on GET /orders/{id}) -> **Then** IMMEDIATELY sweep EVERY sibling route (PUT/DELETE /orders/{id}, /invoices/{id}, /exports/{id}) for the same gap.
- **If** Auditing business logic and concurrency -> **Then** Explicitly test negative/zero amounts, skipped workflow steps, coupon/balance TOCTOU races, and mass assignment of privileged fields (`role`, `isAdmin`, `balance`).
- **If** A class does not apply (e.g., no SQL DB in a static CLI) -> **Then** Mark N/A with 1-line reason instead of padding the report.

## Workflow
1. 1. Confirm Scope via authorized-scope-evidence.
2. 2. Execute the 7-Class Sweep across target code and configs.
3. 3. Expand Siblings: Grep all sibling handlers/sinks sharing any confirmed anti-pattern.
4. 4. Prioritize by Exploitability x Blast Radius and attach minimal fixes + regression tests.

## Output Contract
- **class_sweep_report:**
  - 7-Class Coverage Summary (Class | Checked/N/A | Count)
  - Confirmed Findings (Severity | Class | file:line | Siblings | Fix)
  - Regression Tests

## Failure Recovery
- **Failure:** Scope is too large for full repo sweep in one session -> **Recovery:** Prioritize internet-facing, auth, payment/export, and file-handling modules first; mark unchecked modules explicitly as Not Checked.

## Anti-Patterns
- Looking only for SQLi/XSS while missing IDOR, mass assignment, or race conditions.
- Patching one endpoint while leaving 4 sibling routes vulnerable.
- Skipping business-logic abuse tests (negative amounts, double-spend races).

## Worked Example
- **scenario:** 7-Class sweep of a Wallet Transfer API.
- **finding:** Class 6 (Business Logic/Race): [CRITICAL] `WalletService.kt:64` reads balance then updates in two non-transactional queries (double-spend TOCTOU); sibling `redeemVoucher()` had same bug. Fix: atomic SQL `UPDATE wallets SET balance = balance - ? WHERE id = ? AND balance >= ?` inside transaction.

## Auto-Switch Triggers (Load Next Skill When)
- If Deep Source->Sink taint tracing for Class 2 flaws -> load `taint-analysis-code-audit`
- If Scoring and prioritizing multi-system remediation backlogs -> load `vulnerability-assessment`

## Verification Checklist
- [ ] All 7 parent vulnerability classes evaluated or marked N/A with reason.
- [ ] Every confirmed bug triggered a sibling-endpoint sweep.
- [ ] Business-logic and concurrency race abuse cases explicitly checked.
- [ ] Findings cite file:line, severity, minimal fix, and regression check.
