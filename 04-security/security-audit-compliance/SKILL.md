---
name: "security-audit-compliance"
description: "Audit systems against security baselines (OWASP ASVS, CIS, SOC2/ISO/GDPR principles) with primary evidence, separating enforced technical controls from paper-only policies."
license: "MIT"
---

# Security Audit & Compliance Control Mapping

## When to Use
- Preparing for a security review, customer questionnaire, pre-release compliance check, or internal control gap audit.
- Mapping actual enforced technical controls (auth, encryption, CI gates, logs) to verifiable evidence.

## When Not to Use
- Line-by-line taint hunting (use taint-analysis-code-audit) or active breach response (use incident-response).

## Purpose
Replace checkbox compliance theater with evidence-backed control verification separating enforced protections from unverified claims or gaps.

## Decision Rules
- **If** Grading any security control -> **Then** Classify strictly as [VERIFIED ENFORCED] (live config/code/CI proof), [PARTIAL/MANUAL], [GAP], or [NOT CHECKED]—never mark PASS from verbal claims.
- **If** Auditing a small team or indie app -> **Then** Prioritize high-leverage technical controls first (MFA, least-privilege IAM, secret scanning, TLS/encryption, backups, audit logs).
- **If** Collecting evidence from configs/logs -> **Then** Record config paths and dates while redacting all real secrets and customer PII.
- **If** User asks for formal legal certification -> **Then** Provide technical readiness/gap mapping honestly and state clearly that formal SOC2/GDPR/HIPAA sign-off requires qualified legal counsel or accredited auditors.

## Workflow
1. 1. Lock Scope & Baseline (OWASP ASVS / CIS / Privacy / Internal Policy).
2. 2. Collect Primary Evidence from live code, CI YAMLs, IAM/branch settings, encryption, and retention jobs.
3. 3. Score Every Control Honestly with evidence pointers.
4. 4. Prioritize Gaps into Immediate (0-7d), Short-term (30d), and Planned.
5. 5. Re-Verify Closed Gaps with fresh post-fix proof.

## Output Contract
- **audit_matrix:**
  - Scope, Baseline & Date
  - Control Matrix (ID | Status | Primary Evidence | Gap)
  - Prioritized Remediation Plan
  - Unchecked Areas & Disclaimers

## Failure Recovery
- **Failure:** No primary config/log proof exists for a claimed control -> **Recovery:** Tag as [UNVERIFIED / EVIDENCE MISSING] rather than PASS and list exact proof needed.

## Anti-Patterns
- Marking controls Compliant from written policy docs without verifying technical enforcement.
- Claiming formal legal certification from an internal self-audit.
- Dumping live credentials or PII into audit bundles.

## Worked Example
- **scenario:** Pre-release baseline audit for mobile + API repo.
- **matrix:** CTRL-01 Secret Scan -> [VERIFIED ENFORCED] (quality.yml gitleaks) | CTRL-02 Main Protection -> [NOT CHECKED] | CTRL-03 PII Log Redaction -> [GAP] (orders.py:88 logs raw body).

## Auto-Switch Triggers (Load Next Skill When)
- If Confirming authorization scope and redaction rules -> load `authorized-scope-evidence`
- If Auditing PII minimization and retention TTLs -> load `privacy-data-protection`

## Verification Checklist
- [ ] Every control backed by primary proof or honestly tagged NOT CHECKED / GAP.
- [ ] Technical readiness separated clearly from formal legal certification.
- [ ] Zero live secrets or PII in evidence artifacts.
- [ ] Gaps prioritized by real risk with concrete verification checks.
