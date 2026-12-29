---
name: taint-analysis-code-audit
description: Trace untrusted inputs from entry points to sensitive sinks through read-only code review, eliminate false positives, and prioritize remediations.
---

# Taint Analysis Code Audit

## When to Use
When auditing source code (backend, Android/Kotlin, CLI, or AI apps) to verify whether untrusted data can reach sensitive operations without effective validation or authorization.

## 1. Enumerate Untrusted Sources
- List external entry points: HTTP params/headers/bodies, deep links, Intent extras, ContentResolver/SAF URIs, IPC boundaries, webhooks, and LLM user prompts.
- Mark third-party API responses and persisted user-generated fields as untrusted when reused in privileged contexts.

## 2. Trace Data Propagation
- Follow assignments, wrapper helpers, DTO mappers, serialization, background workers, and local caches.
- Note transformations that preserve risk (string formatting, partial filtering, lossy decoding).

## 3. Inspect Sensitive Sinks
- Review database queries, filesystem path joins, outbound HTTP clients, dynamic code/shell execution, crypto routines, WebView/HTML renderers, and privilege-bearing state changes.

## 4. Verify Boundary Controls
- Confirm allowlists, parameterized bindings, canonical path checks, authz enforcement, or context-aware encoding execute on *every* code branch reaching the sink.
- Check fail-closed behavior when validation errors or returns null/empty.

## 5. Eliminate False Positives
- Discard or downgrade findings when input is strictly constant, unreachable, gated by an unbypassable upstream check, or lacks realistic impact in context.
- Separate real control gaps from stylistic warnings.

## 6. Calibrate Severity
- Classify findings at a high level (Critical / High / Medium / Low / Informational) based on exposure, required privileges, and confidentiality/integrity/availability impact.

## Anti-Patterns & Common Mistakes
- Flagging every sink keyword via regex without tracing whether untrusted data actually reaches it.
- Treating regex blocklists or client-side checks as sufficient sanitization.
- Reporting theoretical issues without checking authorization and deployment context.

## Worked Example
During an Android review, trace `intent.getStringExtra("name")` → helper `buildTarget(baseDir, name)` → file write sink. If `buildTarget` lacks canonical root-directory verification, report a Path Boundary flaw with exact `file:line`, and fix it using filename sanitization plus `canonicalPath.startsWith(baseDir.canonicalPath)`.

## Core Rule
Trace source to sink across every branch, verify real boundary controls, eliminate false positives, and recommend minimal root-cause fixes.
