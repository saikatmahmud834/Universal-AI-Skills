---
name: "secrets-protection"
description: "Prevent credential leaks across source, APKs, CI, and logs using secret managers, short-lived OIDC/scoped tokens, automated scanning, and zero-downtime dual-key rotation."
license: "MIT"
---

# Secrets Protection & Credential Lifecycle

## When to Use
- Designing or auditing storage, injection, scanning, and rotation of API keys, DB passwords, JWT secrets, OAuth keys, or signing keystores.
- Responding to or preventing credential exposure.

## When Not to Use
- User personal data/PII retention and consent policies (use privacy-data-protection).

## Purpose
Ensure zero live credentials ever enter git, client binaries, logs, or AI prompts—and every secret is least-privilege, rotatable without downtime, and fast to revoke.

## Decision Rules
- **If** A mobile APK or web SPA needs a paid/privileged third-party API -> **Then** NEVER embed the private API key in client binaries—proxy through a backend or issue short-lived scoped tokens.
- **If** Authenticating CI/cloud services -> **Then** Prefer short-lived OIDC federation over static long-lived keys whenever supported.
- **If** Storing local dev secrets -> **Then** Keep real values strictly in gitignored `.env`/OS keychain; commit only `.env.example` with obvious non-secret placeholders.
- **If** Rotating a live secret with zero downtime -> **Then** Use dual-key overlap: add Key B -> migrate consumers to B -> verify zero traffic on A -> revoke A.
- **If** A live secret is exposed in git, logs, or chat -> **Then** Revoke and rotate IMMEDIATELY first—never assume deleting the line suffices.

## Workflow
1. 1. Eliminate Static Secrets: Prefer OIDC/IAM roles; narrow remaining keys to minimal scopes & TTL.
2. 2. Isolate Storage: Dedicated secret manager / protected CI env / Android Keystore+Tink.
3. 3. Automate Scanning: Pre-commit + CI gitleaks + log redaction.
4. 4. Verify Rotation: Confirm dual-key rotation and emergency revoke runbooks.
5. 5. Audit Exclusions: Verify `.env*`, `*.pem`, `*.key`, `*.keystore`, `google-services.json` are gitignored.

## Output Contract
- **secrets_audit:**
  - Secret Inventory (Name | Scope | Storage | Rotation — ZERO real values)
  - Leak Vectors Checked
  - Remediation & Rotation Plan

## Failure Recovery
- **Failure:** Scanner flags a synthetic test dummy string -> **Recovery:** Replace with obvious dummy (`test-dummy-not-a-secret`) or narrow path+rule allowlist—never disable secret scanning globally.

## Anti-Patterns
- Committing `.env`, `.keystore`, or service-account JSON keys to git.
- Reusing one wildcard admin key across dev, staging, and production.
- Printing `env` or config objects in CI logs or AI chat prompts.

## Worked Example
- **scenario:** Zero-downtime rotation of webhook HMAC secret.
- **steps:** Add `WEBHOOK_SECRET_NEXT` -> verify against EITHER current or next (constant-time) -> switch sender to `NEXT` -> confirm 0 traffic on `CURRENT` -> delete `CURRENT`.

## Auto-Switch Triggers (Load Next Skill When)
- If Hardening git .gitignore, branch protection, and history cleanup -> load `git-repository-security`
- If Handling an active production key leak -> load `incident-response`

## Verification Checklist
- [ ] Zero live secrets exist in source, git, client binaries, CI logs, or chat.
- [ ] Least-privilege scopes, external secret stores/OIDC, and `.env.example` used.
- [ ] Pre-commit and CI gitleaks pass cleanly.
- [ ] Rotation/revocation path documented for every critical credential.
