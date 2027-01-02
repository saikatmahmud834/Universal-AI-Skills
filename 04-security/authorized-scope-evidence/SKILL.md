---
name: "authorized-scope-evidence"
description: "Enforce strict written/repo authorization boundaries, non-destructive testing discipline, secret redaction, and crisp file:line evidence reporting on all security reviews."
license: "Apache-2.0"
---

# Authorized Scope & Evidence Reporting

## When to Use
- Mandatory gate before starting any security audit, config review, or vulnerability assessment.
- Structuring defensive findings with redacted, verifiable primary evidence.

## When Not to Use
- Never skipped on security work; unneeded for non-security creative/writing tasks.

## Purpose
Guarantee every security review stays authorized, non-destructive, privacy-safe, and anchored in reproducible primary evidence.

## Decision Rules
- **If** Target lacks explicit ownership or written authorization -> **Then** REFUSE active testing immediately—require explicit scope confirmation first.
- **If** Finding involves tokens, keys, passwords, or real PII -> **Then** Redact all sensitive values (show only key name + file:line)—NEVER paste live secrets into reports.
- **If** Flaw was spotted statically without runtime execution -> **Then** Tag explicitly as [Static / Runtime Unverified] rather than claiming confirmed exploitation.
- **If** Reporting any security finding -> **Then** Include Severity, file:line, Category, 1-2 line Observation, Impact, Minimal Fix, and Verification step.

## Workflow
1. 1. Confirm Scope: Record exact in-scope repos/hosts and out-of-scope boundaries.
2. 2. Stay Non-Destructive: Prefer read-only static inspection and isolated unit tests.
3. 3. Redact Secrets/PII: Mask all credentials and personal records before logging.
4. 4. Report Precisely: Cite exact file:line, confirmed vs inferred tag, minimal fix, and verify check.

## Output Contract
- **finding_schema:**
  - [SEVERITY] file:line — Category
  - Factual Observation (Verified vs Static)
  - Impact
  - Minimal Fix + Verification Check

## Failure Recovery
- **Failure:** Accidental real secret pasted in diagnostic notes -> **Recovery:** Scrub immediately, never commit/share, and trigger key rotation via secrets-protection.

## Anti-Patterns
- Probing third-party hosts without explicit written approval.
- Filing vague complaints ('auth feels weak') with no file:line or verify step.
- Pasting live keys, cookies, or user PII into audit reports.

## Worked Example
- **scenario:** Reporting an Android SAF URI permission bug.
- **finding:** [HIGH] SettingsViewModel.kt:412 — Access Control. Persists SAF URI before confirming takePersistableUriPermission() succeeded. Fix: save only on verified grant; verify via non-persistable URI unit test.

## Auto-Switch Triggers (Load Next Skill When)
- If Running systematic 7-class vulnerability sweep -> load `vuln-class-checklist`
- If Tracing untrusted sources to sensitive sinks -> load `taint-analysis-code-audit`

## Verification Checklist
- [ ] Authorization and in-scope/out-of-scope boundaries confirmed.
- [ ] All checks remained non-destructive and isolated from live user data.
- [ ] Zero live secrets or PII appear in notes or findings.
- [ ] Every finding cites file:line, verified vs static tag, fix, and verify step.
