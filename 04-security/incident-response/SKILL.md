---
name: "incident-response"
description: "Lead calm, ordered incident response—Triage, Contain Blast Radius, Preserve Forensic Evidence, Rotate Compromised Keys, Eradicate, Recover, and run Blameless Postmortems."
license: "MIT"
---

# Security & Production Incident Response

## When to Use
- Active security breach, leaked production secret/signing key, unauthorized access, or severe live outage.
- Coordinating containment, forensic preservation, recovery, and incident comms under pressure.

## When Not to Use
- Routine local bugs (use debugging) or routine pre-release reviews (use application-security-testing).

## Purpose
Stop active harm fast without destroying forensic evidence, making panicky irreversible errors, or leaving attacker persistence behind.

## Decision Rules
- **If** A credential, API token, session secret, or signing key is leaked -> **Then** Revoke and rotate IMMEDIATELY as Priority 1—verify old credential fails before cosmetic cleanup.
- **If** About to restart, wipe, or redeploy a compromised host/container -> **Then** Preserve access logs, audit trails, process/network state, and UTC timestamps FIRST so forensic proof is not destroyed.
- **If** Communicating during an active incident -> **Then** Share ONLY verified facts, known impact, active containment, and next update time—never speculate or leak raw exploits/secrets.
- **If** Service stabilizes after containment -> **Then** Audit persistence vectors (rogue SSH keys, OAuth apps, webhooks, admin roles, cron jobs) before closing.

## Workflow
1. 1. Triage: Assign SEV1-SEV3, confirm blast radius, appoint single Incident Commander.
2. 2. Contain Safely: Revoke keys, isolate host/account, roll back bad deploy without destroying logs.
3. 3. Preserve Evidence: Export immutable UTC timeline, logs, commit SHAs, indicators.
4. 4. Eradicate & Rotate: Fix root flaw, purge persistence vectors, rotate all exposed secrets.
5. 5. Recover & Monitor: Restore from verified clean state and watch anomalies.
6. 6. Blameless Postmortem: Factual timeline, root cause, and automated preventive actions.

## Output Contract
- **incident_log:**
  - Severity, Status & Blast Radius
  - UTC Verified Timeline
  - Containment & Rotation Actions
  - Preserved Evidence & Persistence Audit
  - Preventive Follow-Ups

## Failure Recovery
- **Failure:** Initial containment fails to stop unauthorized activity -> **Recovery:** Broaden token/session revocation immediately, disable affected integration/endpoint, and audit secondary paths (OAuth/CI/deploy keys).

## Anti-Patterns
- Wiping compromised servers before capturing logs and forensic snapshots.
- Patching the entry bug while forgetting stolen tokens or rogue webhooks.
- Speculating wildly in public status updates or skipping the postmortem.

## Worked Example
- **scenario:** Production API key detected in public GitHub commit.
- **steps:** T+2m revoke & issue fresh key in secret manager -> T+5m verify old key returns 401 + export provider usage/IP logs -> T+15m scrub history + add Gitleaks CI -> T+24h postmortem confirming 0 unauthorized calls.

## Auto-Switch Triggers (Load Next Skill When)
- If Deep systemic investigation after stabilization -> load `root-cause-analysis`
- If Writing runtime alerts for the observed attack behavior -> load `purple-team-detection`

## Verification Checklist
- [ ] Active harm contained and all compromised credentials revoked + verified dead.
- [ ] Forensic logs and UTC timeline preserved before destructive cleanup.
- [ ] Persistence vectors (rogue tokens, webhooks, SSH/deploy keys, admin accounts) audited.
- [ ] Blameless postmortem with automated preventive checks scheduled.
