---
name: authorized-scope-evidence
description: Enforce authorized security review boundaries and produce concise, reproducible, evidence-based audit findings without exposing secrets or live user data.
---

# Authorized Scope and Evidence Reporting

## When to Use
Before starting any security review, code audit, configuration assessment, or vulnerability remediation report.

## 1. Confirm Authorization and Scope
- Verify repository ownership or explicit written permission before reviewing or testing.
- Document in-scope repositories, environments, and explicit out-of-scope boundaries.

## 2. Operate Non-Destructively
- Prioritize static code inspection, configuration review, and isolated unit tests.
- Never alter production data, disrupt availability, or probe external systems outside authorized scope.

## 3. Protect Sensitive Evidence
- Redact tokens, passwords, signing material, private keys, and personal data from notes and reports.
- Reference only minimal code lines, configuration keys, and safe mock test data.

## 4. Structure Findings with Evidence
- Include Severity, `path/to/File.ext:line`, Category, Observation (1–2 sentences), Impact, Remediation, and Verification.
- Separate confirmed flaws from assumptions requiring runtime verification.

## Anti-Patterns & Common Mistakes
- Probing third-party hosts without explicit written approval.
- Writing vague findings with no file reference or verification step.
- Pasting real credentials or user payloads into reports.

## Worked Example
[HIGH] `app/.../ViewModel.kt:412` — Access Control / Error Handling. Default SAF URI is persisted without verifying `takePersistableUriPermission` succeeded, causing restart failures. Fix: save default only when grant succeeds; verify with a non-persistable URI test.

## Core Rule
Stay strictly within authorized scope, redact sensitive material, and ground every finding in concise, verifiable evidence.
