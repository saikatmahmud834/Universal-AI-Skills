---
name: "application-security-testing"
description: "Execute authorized, non-destructive security testing across SAST, dependency checks, auth/IDOR boundaries, and input validation with reproducible redacted evidence."
license: "MIT"
---

# Application Security Testing (SAST / DAST / AuthZ)

## When to Use
- Testing web apps, APIs, or mobile backends for broken access control, injection, session flaws, or misconfigurations within authorized scope.
- Combining static checks (SAST), dependency audits (SCA), and safe dynamic checks (DAST) before release.

## When Not to Use
- Unauthorized third-party targets (strictly forbidden—verify scope first via authorized-scope-evidence).
- Pure functional QA without security focus (use api-testing or end-to-end-testing).

## Purpose
Uncover real exploitable application vulnerabilities safely in controlled environments and pair every confirmed flaw with a minimal fix and regression test.

## Decision Rules
- **If** Scope or written authorization is unclear or target is live production -> **Then** STOP immediately—confirm scope via authorized-scope-evidence and test only against isolated staging/local targets.
- **If** Automated scanner emits 30 warnings -> **Then** Verify reachability, auth preconditions, and real impact before reporting—never dump unverified noise as confirmed flaws.
- **If** Testing authorization boundaries -> **Then** Explicitly test horizontal (User A -> User B IDOR/BOLA) and vertical (regular user -> admin) privilege boundaries.
- **If** A vulnerability is confirmed -> **Then** Add an automated security regression test proving fail-closed behavior; redact all real secrets/PII from PoCs.

## Workflow
1. 1. Lock Scope & Safety: Confirm authorized targets, synthetic test accounts, and non-destructive boundaries.
2. 2. Static & Dependency Pass: Run SAST, secret, and dependency scans first.
3. 3. Boundary & AuthZ Verification: Test unauthenticated access, tampered tokens, IDOR/BOLA, mass assignment, SSRF, traversal, and injection safely.
4. 4. Triage & Prioritize: Separate confirmed exploitable flaws from false positives by blast radius.
5. 5. Patch & Sweep Siblings: Fix root issue plus sibling routes and verify regression tests pass.

## Output Contract
- **appsec_report:**
  - Authorized Scope & Env
  - Confirmed Findings (Severity | file:line | Safe Repro | Fix)
  - Unverified Warnings Separated
  - Post-Fix Regression Status

## Failure Recovery
- **Failure:** No staging server or DAST runner available locally -> **Recovery:** Run static code/config/taint checks and unit security tests; mark live DAST explicitly as NOT RUN.

## Anti-Patterns
- Running destructive payloads against live production or unauthorized hosts.
- Reporting raw scanner alerts without verifying reachability.
- Testing happy-path login while skipping cross-user IDOR and role checks.

## Worked Example
- **scenario:** Safe IDOR check on GET /api/v1/invoices/{id}.
- **check:** Synthetic User A hits User B invoice #102 in test DB -> returned 200 -> Confirmed [HIGH] IDOR. Fix: scope query by `WHERE id=? AND owner_id=?` + regression test asserting 404.

## Auto-Switch Triggers (Load Next Skill When)
- If Confirming authorization scope and evidence format -> load `authorized-scope-evidence`
- If Tracing untrusted inputs to dangerous code sinks -> load `taint-analysis-code-audit`

## Verification Checklist
- [ ] Authorization and non-destructive isolated environment confirmed.
- [ ] Horizontal (IDOR) and vertical privilege boundaries explicitly tested.
- [ ] Confirmed flaws separated from unverified scanner alerts.
- [ ] Zero real secrets or production PII in PoCs.
