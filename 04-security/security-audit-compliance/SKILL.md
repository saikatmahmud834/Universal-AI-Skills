---
name: security-audit-compliance
description: Assess security controls, policies, technical evidence, and compliance gaps without inventing certifications or overstating assurance.
---

# Security Audit and Compliance

## When to Use
When executing structured control reviews, mapping evidence to requirements, and tracking remediation owners.

## 1. Define Audit Scope
- Identify systems, repositories, applications, and environments.
- Establish the applicable policies and requirements.
- Define assessment boundaries and exclusions.
- Confirm authorization for all audit activities.

## 2. Identify Applicable Standards
Consider relevant frameworks when appropriate:
- OWASP guidance.
- NIST Cybersecurity Framework.
- ISO/IEC 27001.
- CIS Controls.
- Platform-specific security guidance.
- Applicable privacy and regulatory requirements.

Do not claim compliance merely because a checklist was reviewed.

## 3. Review Security Controls
Inspect:
- Identity and access management.
- Secrets and key management.
- Secure development practices.
- Dependency and supply-chain security.
- CI/CD and release controls.
- Logging and monitoring.
- Backup and recovery.
- Vulnerability management.
- Privacy and data handling.

## 4. Collect Evidence
- Use actual configuration, logs, policies, and test results.
- Record evidence sources and review dates.
- Redact secrets and personal information.
- Distinguish implemented controls from documented intentions.
- Mark missing evidence as unverified.

## 5. Assess Gaps
For each gap:
- Describe the requirement.
- Describe the observed implementation.
- Explain the evidence.
- Identify potential impact.
- Recommend proportionate remediation.

## 6. Risk-Based Prioritization
Prioritize findings by likelihood, impact, exposure, and existing safeguards.
Use recognized severity models when suitable.
Do not inflate severity without evidence.

## 7. Remediation Tracking
- Assign a responsible owner where known.
- Define a practical corrective action.
- Track status and verification evidence.
- Preserve audit history.
- Reassess material changes.

## 8. Compliance Integrity
- Never fabricate audit evidence.
- Never claim a certification without valid independent confirmation.
- Never mark a control implemented merely because a policy document exists.
- Disclose scope limitations and exceptions.

## 9. Final Audit Report
Include scope, criteria, methodology, evidence, findings, risk ratings, remediation status, limitations, and review date.

## Core Rule
Audit actual controls, preserve evidence, report gaps honestly, and never overstate compliance.

## 10. Structured Multi-Phase Audit Workflow

*(Conceptual workflow informed by `cloudflare/security-audit-skill`, MIT, commit `ff8913ca9000` — pure Markdown, no scripts required.)*

For deep repository security audits, track work explicitly across six phases:
1. **Scope & Threat Surface:** Inventory entry points, trust boundaries, auth flows, data stores, external integrations, and secret handling.
2. **Coverage Ledger:** Maintain a simple table (`Component / Flow | Checked | Finding Count | Notes`) so high-risk areas are not silently skipped.
3. **Structured Discovery:** Inspect authentication/authorization, input/query handling, file/URL access, deserialization, crypto, dependencies, and CI/CD configs.
4. **Evidence Validation:** Verify each candidate issue against real code paths and reachability—separate confirmed vulnerabilities from theoretical concerns.
5. **Impact & Remediation:** Rank findings by exploitability and blast radius, and propose the minimal safe fix plus a regression check.
6. **Fresh Verification:** Re-check patched code and update the coverage ledger before signing off.

**Environment Safety:**
- Run dynamic inspection or untrusted-repository tooling only inside an isolated container or VM—never directly on a host holding personal keys or credentials.
- On single-agent or constrained environments (e.g., Termux), execute the six phases sequentially instead of spawning large parallel sub-agent fleets.

## Anti-Patterns & Common Mistakes
- Marking controls 'Compliant' without inspected evidence.
- Hiding unresolved Critical items behind summary scores.

## Worked Example
Finding row: `ID | Severity | Control | Evidence (file:line) | Owner | Due | Status (Open/Verified/Accepted Risk)`.
