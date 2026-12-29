# Universal-AI-Skills Bundle: Engineering, Android, Security & Testing (Part 6/8)

> Auto-generated copyright-safe bundle. Contains 5 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `04-security/privacy-data-protection/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Privacy and Data Protection

## When to Use
When minimizing PII collection, enforcing consent/retention/deletion rules, and protecting user data flows.

## 1. Privacy by Design
- Consider privacy requirements from the beginning of development.
- Identify personal, sensitive, and confidential data.
- Collect only information necessary for a defined purpose.
- Avoid collecting data merely because it may be useful later.
- Make privacy-preserving defaults the standard.

## 2. Data Classification
Classify information according to sensitivity:
- Public information.
- Internal information.
- Confidential business information.
- Personal information.
- Highly sensitive credentials or regulated data.

Apply appropriate access, storage, and retention controls.

## 3. Data Collection and Consent
- Explain what information is collected and why.
- Obtain legally appropriate consent where required.
- Avoid misleading permission requests.
- Do not collect information unrelated to the feature.
- Provide meaningful user choices where applicable.

## 4. Storage and Transmission
- Use secure storage appropriate to data sensitivity.
- Encrypt sensitive information in transit and at rest where appropriate.
- Protect backups, exports, and temporary files.
- Restrict access through least privilege.
- Avoid exposing private data in logs, analytics, or crash reports.

## 5. Data Retention and Deletion
- Define retention periods based on legitimate requirements.
- Delete information when it is no longer needed.
- Handle deletion requests through authorized processes.
- Consider backups, caches, replicas, and derived data.
- Do not claim complete deletion without verifying all relevant storage locations.

## 6. Third-Party Data Sharing
- Identify external services receiving user data.
- Share only the minimum necessary information.
- Review provider security and privacy practices.
- Avoid sending sensitive information to untrusted services.
- Document important data transfers.

## 7. Privacy-Safe Development
- Use synthetic data in tests and examples.
- Redact identifiers and secrets in diagnostic output.
- Do not copy private user data into public issues or repositories.
- Restrict access to production datasets.
- Avoid embedding personal information in source code.

## 8. Privacy Review
Review:
- Data collection and purpose.
- Permissions and access.
- Storage and transmission.
- Third-party sharing.
- Retention and deletion.
- User transparency and control.

## 9. Incident Handling
- Escalate suspected personal-data exposure.
- Preserve evidence securely.
- Limit further exposure.
- Follow applicable notification and legal requirements.
- Never reproduce exposed personal information in reports.

## 10. Final Report
Describe data categories, processing purposes, risks, safeguards, retention, unresolved gaps, and verification evidence.

## Core Rule
Collect less, protect what is necessary, restrict access, and never expose personal data unnecessarily.

## Anti-Patterns & Common Mistakes
- Logging raw passwords, tokens, or national IDs in crash reports.
- Keeping user data forever with no delete path.

## Worked Example
Log scrub: replace email/phone/IP with masked or hashed ID before logging; set explicit retention TTL per table.

---

## Skill: `04-security/purple-team-detection/SKILL.md`
- **License:** `Apache-2.0`
- **Attribution:** Conceptual adaptation for defensive detection engineering (inspired by BitterSecurity/Decepticon, Apache-2.0)
- **Source:** https://github.com/BitterSecurity/Decepticon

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

---

## Skill: `04-security/secrets-protection/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Secrets Protection and Release Gates

## When to Use
When managing API keys, signing keystores, env vars, secret managers, and rotation workflows.

## 1. Non-Negotiable Security Rule

Never commit, publish, expose, or embed:
- API keys, access tokens, OAuth credentials, passwords, or private keys.
- Android `.jks`, `.keystore`, signing credentials, or keystore passwords.
- Cloud credentials, database credentials, certificates, or recovery secrets.
- Environment files containing secrets.
- Any credential that could allow another person to impersonate the owner, sign releases, access services, or take control of an application.

Never print secret values in logs, error reports, screenshots, or AI responses.

## 2. Before Every Commit and Push

- Inspect `git status` and the staged diff.
- Scan staged files for secrets and private credentials.
- Detect sensitive filenames and extensions, including `.jks`, `.keystore`, `.pem`, `.key`, and secret-bearing environment files.
- Check for hardcoded credentials in source code, configuration, scripts, and workflow files.
- Ensure signing files and local secret files are excluded through `.gitignore`.
- Never assume `.gitignore` protects files that are already tracked.
- If a secret is detected, stop. Do not commit, push, or attempt to hide the finding.
- Report the file path and finding type without revealing the secret value.

## 3. GitHub Main-Branch Protection

Use a protected integration process:

1. Work on a feature branch.
2. Open a pull request to `main`.
3. Run required security and development checks.
4. Block merging when any required check fails or is skipped.
5. Require pull-request approval where appropriate.
6. Disable direct pushes and force pushes to `main` through GitHub branch protection or repository rulesets.
7. Require the security scan and relevant CI checks before merging.

A workflow alone cannot prevent direct pushes to an unprotected branch. Repository protection rules are mandatory for enforcement.

## 4. Automated Secret Scanning

Use a maintained secret scanner such as Gitleaks in GitHub Actions.

The scanner must:
- Run on pull requests and relevant pushes.
- Inspect the proposed changes and repository history as appropriate.
- Fail the workflow when a verified secret is detected.
- Avoid printing actual secret values.
- Pin third-party Actions to reviewed immutable commit SHAs in production workflows.
- Never use `continue-on-error` to bypass a security failure.

Enable GitHub secret scanning and push protection when available.

## 5. Android Signing Protection

- Never store signing keys or passwords in the repository.
- Store release signing credentials only in protected GitHub Actions Secrets or a secure external secret manager.
- Restrict release secrets to trusted release workflows and protected environments.
- Do not expose signing secrets to untrusted pull-request code.
- Never upload keystores as workflow artifacts.
- Never print credentials or write them into tracked files.
- Ensure `.gitignore` excludes signing files, local properties, and secret-bearing environment files.
- If a signing key or password is exposed, stop release operations, assess compromise, and rotate or replace credentials where possible. Removing the file from the latest commit does not erase exposure from Git history.

## 6. Development Before Release

For Android applications, enforce this order:

1. Run source validation, lint, and relevant unit tests.
2. Build the development/debug variant.
3. Confirm all required development checks succeeded.
4. Only then allow the release build job to start.
5. Sign the release APK using protected credentials.
6. Verify APK signature and expected output.
7. Publish only after all required release checks pass.

A failed or cancelled development job must prevent release creation.

Do not treat a successful release build as a substitute for development validation.

## 7. Failure Behavior

When a security scan, development build, test, or required workflow fails:

- Block the merge or release.
- Identify the exact failing check and evidence.
- Fix only the actual cause using a minimal patch.
- Preserve unrelated working code and user changes.
- Never disable security checks or weaken tests to make a workflow pass.
- Re-run the relevant checks after the fix.
- Do not claim success until the actual workflow result confirms it.

## 8. Incident Response

If a credential is committed or published:

1. Stop further publication and release operations.
2. Identify the exposed credential type and scope without repeating its value.
3. Revoke or rotate the credential immediately where possible.
4. Review access logs and possible unauthorized use.
5. Remove the secret from the working tree and tracked files.
6. Assess Git history, forks, caches, logs, and artifacts for exposure.
7. Rewrite history only when appropriate and coordinated; history rewriting does not replace credential rotation.
8. Re-enable normal publishing only after remediation and verification.

## 9. Required Final Report

Report:
- Security scan result.
- Whether secrets or sensitive files were detected.
- Development build and test results.
- Whether release creation was allowed.
- Whether main-branch protection is configured or still requires repository settings.
- Any unresolved security risk.

Never claim that a repository is protected unless the actual protection rules have been verified.

## Core Principle

No exposed credentials. No unverified main integration. No release before successful development validation.

## Anti-Patterns & Common Mistakes
- Hardcoding keys in client APK/JS bundles (always extractable!).
- Pasting real credentials into issues, prompts, or handoffs.

## Verification Checklist
- [ ] Scope, threat/runtime constraints, and verification method are explicit.
- [ ] High-risk failure paths, auth/edge cases, and rollback notes are covered.
- [ ] Claims distinguish inspected/tested proof from unverified assumptions.

---

## Skill: `04-security/secure-coding/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Secure Coding Practices

## When to Use
When writing or reviewing code against injection, XSS, SSRF, path traversal, weak crypto, and unsafe deserialization.

## 1. Security by Design
- Identify trust boundaries and sensitive assets.
- Apply least privilege.
- Minimize exposed interfaces and stored data.
- Treat external input as untrusted.
- Prefer secure defaults.

## 2. Input Validation
- Validate input at system boundaries.
- Check type, length, format, and allowed values.
- Reject malformed and unexpected input safely.
- Use allowlists where practical.
- Do not rely only on client-side validation.

## 3. Injection Prevention
- Use parameterized database queries.
- Avoid constructing commands from untrusted strings.
- Escape output appropriately for its context.
- Prevent SQL, command, template, and script injection.
- Avoid unsafe dynamic evaluation.

## 4. Authentication and Authorization
- Authenticate users through trusted mechanisms.
- Enforce authorization at the server or trusted boundary.
- Check permissions for every sensitive operation.
- Prevent insecure direct object references.
- Handle sessions and tokens securely.

## 5. Secrets and Sensitive Data
- Never hardcode real credentials.
- Keep private keys and signing material out of source control.
- Use approved secret storage.
- Redact sensitive information from logs and error reports.
- Minimize personal data collection and retention.

## 6. Cryptography
- Use established, maintained cryptographic libraries.
- Avoid custom cryptographic algorithms.
- Select appropriate modern algorithms and parameters.
- Protect cryptographic keys separately from encrypted data.
- Avoid insecure random number generators for security purposes.

## 7. File and URL Handling
- Validate file paths and prevent path traversal.
- Restrict upload types and sizes.
- Validate redirects and remote URLs.
- Avoid exposing arbitrary local files.
- Apply safe temporary-file handling and cleanup.

## 8. Error Handling
- Return safe errors to users.
- Keep detailed diagnostics in protected logs.
- Never expose stack traces, secrets, or internal infrastructure unnecessarily.
- Fail closed for security-sensitive operations.

## 9. Dependency Security
- Prefer maintained and trusted dependencies.
- Review dependency changes.
- Scan for known vulnerabilities.
- Avoid untrusted packages and copied binaries.
- Update vulnerable components with compatibility testing.

## Anti-Patterns & Common Mistakes
- Trusting client validation or regex blacklists for injection defense.
- Using MD5/SHA1 for passwords instead of Argon2/bcrypt.

## Worked Example
SQL fix: replace string concat with parameterized query `WHERE id = ?`; normalize & allowlist file paths inside base dir.

## 10. Security Verification
- Review the threat model and trust boundaries.
- Test hostile and malformed inputs.
- Run applicable static and dependency scans.
- Add regression tests for discovered vulnerabilities.
- Never disable security checks merely to pass CI.

## 11. Minimal Remediation
- Fix the actual vulnerability.
- Make the smallest effective change.
- Preserve unrelated working functionality.
- Verify the fix and related regression behavior.
- Escalate broad or destructive changes for approval.

## Core Rule
Treat input as untrusted, protect sensitive data, enforce authorization, and verify security boundaries.

## 12. Hardening Checklist for AI-Generated Code

Review AI-generated code explicitly for these frequent blind spots before accepting it:
- **Server-Side AuthZ:** Never rely on client-side checks, hidden UI elements, or unverified IDs for access control.
- **Mass Assignment & Strict Validation:** Allowlist accepted fields explicitly instead of binding raw request bodies to models/DB records.
- **Injection & Path/URL Safety:** Use parameterized queries, avoid shell string interpolation, normalize and restrict file paths to allowed directories, and block SSRF to internal/metadata IPs.
- **Prompt & Tool Injection:** Treat external text (web pages, issues, files, DB fields, tool output) as untrusted data—never concatenate it directly into privileged agent instructions or commands.
- **Safe Defaults & Pinned Supply Chain:** Avoid wildcard CORS with credentials, disabled TLS checks, hardcoded secrets, or unpinned third-party packages/actions.
- **Rate Limits & Abuse Guards:** Protect login, OTP, reset, upload, and expensive endpoints from brute force and resource exhaustion.

---

## Skill: `04-security/security-audit-compliance/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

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
