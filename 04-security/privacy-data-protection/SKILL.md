---
name: "privacy-data-protection"
description: "Enforce data minimization, PII classification, explicit consent, bounded retention/deletion, log/telemetry scrubbing, and safe AI-prompt handling across apps and APIs."
license: "MIT"
---

# Privacy & Personal Data Protection

## When to Use
- Designing or auditing registration, analytics, logging, crash reporting, backups, exports, or AI features touching personal data (PII).
- Ensuring data minimization, retention TTLs, and complete user deletion/export flows.

## When Not to Use
- Cryptographic secret/API-key lifecycle unrelated to user PII (use secrets-protection).

## Purpose
Collect only strictly necessary personal data, prevent silent leaks into logs/analytics/AI prompts, and guarantee clean user deletion on request.

## Decision Rules
- **If** Collecting a personal field (phone, DOB, precise GPS, contacts, IP, device ID) -> **Then** Require explicit product justification—if not strictly needed for core function, DO NOT collect it.
- **If** Writing logs, crash reports, analytics, or external LLM prompts -> **Then** Use allowlist-based structured logging and scrub/tokenize PII (emails, phones, tokens, raw request bodies) before emission.
- **If** Storing personal data in DBs, backups, or object storage -> **Then** Define explicit retention TTL and automated purge/anonymization jobs upfront—never retain PII forever by default.
- **If** User requests account deletion or data export -> **Then** Cascade delete or irreversibly anonymize across primary DB, caches, search indexes, and export buckets.

## Workflow
1. 1. Inventory PII: Map Field -> Purpose -> Storage -> Third-Party SDKs -> Logs -> Deletion.
2. 2. Minimize & Separate Consent: Drop unnecessary fields/permissions; separate optional analytics consent.
3. 3. Protect Storage & Transit: Enforce TLS, encryption at rest, and least-privilege queries.
4. 4. Scrub Telemetry & AI Flows: Allowlist log fields and redact PII before external APIs.
5. 5. Verify TTL & Deletion: Test retention purges and end-to-end user deletion/export.

## Output Contract
- **privacy_audit:**
  - PII Flow Table (Field | Purpose | Storage | TTL)
  - Log/Telemetry/AI Redaction Check
  - Deletion & Export Gaps

## Failure Recovery
- **Failure:** PII leaked into centralized logs or crash tracker -> **Recovery:** Deploy log-redaction filter immediately, purge affected telemetry window, and add automated PII-in-logs unit test.

## Anti-Patterns
- Logging full HTTP request/response JSON bodies containing emails, phones, or addresses.
- Requesting broad mobile permissions unrelated to the active feature.
- Soft-deleting accounts forever (`is_deleted=true`) while retaining raw PII indefinitely.

## Worked Example
- **scenario:** Fixing PII leakage in checkout error logs.
- **fix:** Replaced `logger.info('Checkout failed', req.body)` with allowlisted `{orderId, errorCode, latencyMs}` and set a 30-day log retention TTL.

## Auto-Switch Triggers (Load Next Skill When)
- If Protecting app API keys and tokens -> load `secrets-protection`
- If Mapping controls to formal compliance baselines -> load `security-audit-compliance`

## Verification Checklist
- [ ] Every personal field has justified purpose and explicit retention TTL.
- [ ] Logs, crash reports, analytics, and AI calls are verified free of raw PII.
- [ ] Optional tracking requires explicit opt-in consent.
- [ ] Account deletion/anonymization covers DB, caches, and backups cleanly.
