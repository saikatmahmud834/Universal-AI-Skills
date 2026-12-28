---
name: incident-response
description: Respond to security incidents through safe containment, evidence preservation, credential rotation, recovery, and verified lessons learned.
---

# Security Incident Response

## When to Use
When containing active breaches, leaked keys, outages, or suspicious access with calm evidence preservation.

## 1. Recognize and Classify
- Identify the suspected incident and affected systems.
- Distinguish confirmed facts from unverified reports.
- Assess confidentiality, integrity, and availability impact.
- Determine whether credentials, personal data, source code, or release artifacts are affected.
- Escalate high-impact incidents promptly.

## 2. Preserve Evidence
- Record relevant timestamps, system identifiers, and observed events.
- Preserve logs and forensic evidence securely.
- Maintain chain of custody where necessary.
- Avoid modifying evidence unnecessarily.
- Never copy exposed secrets into reports or chat.

## 3. Containment
- Stop ongoing unauthorized access where possible.
- Restrict affected accounts, tokens, services, or workflows.
- Isolate compromised systems when appropriate.
- Prevent further publication or distribution of affected artifacts.
- Consider service availability before disruptive actions.

## 4. Credential Exposure
If a credential may have been exposed:
- Treat it as compromised.
- Revoke or rotate it immediately through an authorized process.
- Replace dependent credentials where necessary.
- Review access logs for suspicious use.
- Check repository history, build logs, artifacts, and backups.
- Do not assume deleting the latest copy makes the credential safe.

## 5. Investigation
- Establish the likely entry point and timeline.
- Identify affected assets and accounts.
- Determine the scope of unauthorized activity.
- Inspect relevant logs, commits, workflows, and configuration.
- Avoid unsupported attribution or speculation.

## 6. Eradication
- Remove unauthorized access and malicious changes.
- Patch the verified underlying weakness.
- Rebuild compromised artifacts from trusted source.
- Verify dependencies and build inputs.
- Preserve unrelated working code.

## 7. Recovery
- Restore from trusted backups or known-good source.
- Validate integrity before returning services to operation.
- Monitor for recurrence.
- Verify credentials and access controls.
- Confirm release artifacts are built from trusted commits.

## 8. Communication
- Communicate verified facts and known impact.
- Avoid sharing secrets or personal information.
- Follow organizational and applicable legal notification requirements.
- Do not make unsupported claims about attacker identity or damage.

## 9. Lessons Learned
- Identify root causes and contributing factors.
- Add proportionate preventive controls.
- Create regression tests and monitoring.
- Update incident procedures.
- Track corrective actions to completion.

## 10. Final Incident Report
Include incident summary, timeline, scope, containment, impact, remediation, recovery evidence, outstanding risks, and follow-up actions.

## Core Rule
Contain safely, preserve evidence, rotate exposed credentials, recover from trusted sources, and verify every remediation.

## Anti-Patterns & Common Mistakes
- Deleting compromised logs before capturing evidence.
- Rotating keys without checking if attackers minted persistence tokens.

## Worked Example
Leak triage: 1) Revoke/rotate key first 2) Preserve audit logs 3) Scope blast radius 4) Patch root cause 5) Post-mortem.

## Verification Checklist
- [ ] Scope, threat/runtime constraints, and verification method are explicit.
- [ ] High-risk failure paths, auth/edge cases, and rollback notes are covered.
- [ ] Claims distinguish inspected/tested proof from unverified assumptions.
