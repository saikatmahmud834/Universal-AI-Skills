---
name: purple-team-detection
description: Translate conceptual threat behaviors into focused, high-signal defensive detections, telemetry hygiene checks, and preventive hardening controls.
---

# Purple-Team Detection Engineering

## When to Use
When designing alerts, audit logs, anomaly checks, or defensive validation tests alongside security hardening fixes.

## 1. Focus on High-Signal Behaviors
- Derive detections from observable abuse behaviors rather than brittle static strings or noisy raw dumps.
- Cap mappings to 2–3 high-level parent tactics or categories per behavior to stay actionable.

## 2. Core Defensive Focus Areas
- Identity & Access Abuse: monitor anomalous auth failures, unexpected session changes, or token reuse; pair with MFA and rate limiting.
- Privilege & Configuration Drift: alert on unexpected changes to authz policies, exported interfaces, CI secrets, or scheduled tasks.
- Data Access & Egress: watch for abnormal bulk reads, unexpected outbound hosts, or temp-storage spikes; enforce allowlists and encryption.

## 3. Keep Telemetry Safe and Actionable
- Never log passwords, session tokens, private keys, or decrypted sensitive payloads.
- Attach every detection rule to a clear triage step and a preventive code/config fix.

## 4. Validate Safely
- Test detections with synthetic unit tests, mocked events, or isolated staging scenarios.

## Anti-Patterns & Common Mistakes
- Building sprawling alert matrices with no clear triage ownership.
- Logging sensitive user payloads in telemetry.
- Using monitoring as a substitute for fixing the root vulnerability.

## Worked Example
For temporary link sharing: emit non-sensitive metadata (`file_category`, `expiry_hours`, `vault_flag`), alert on repeated Vault-share confirmations or abnormal bulk exports, and enforce user confirmation plus short expiry defaults.

## Core Rule
Pair preventive hardening with focused, privacy-safe behavioral detections mapped to clear triage actions.
