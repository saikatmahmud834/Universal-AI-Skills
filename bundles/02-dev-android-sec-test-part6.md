# Universal-AI-Skills Bundle: Engineering, Android, Security & Testing (Part 6/7)

> Auto-generated copyright-safe bundle. Contains 5 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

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

---

## Skill: `04-security/threat-modeling/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Threat Modeling

## When to Use
When mapping trust boundaries, assets, attacker paths (STRIDE), abuse cases, and mitigations before coding.

## 1. Define the System
- Identify system boundaries and major components.
- Map users, services, external systems, and data flows.
- Identify deployment and execution environments.
- Record assumptions and exclusions.

## 2. Identify Assets
Consider:
- Credentials and cryptographic keys.
- Personal and confidential data.
- User accounts and authorization state.
- Source code and build pipelines.
- Release artifacts.
- Critical business operations.

## 3. Identify Trust Boundaries
- Locate transitions between trusted and untrusted components.
- Identify external inputs and outputs.
- Examine client-server boundaries.
- Review privileged operations and administrative interfaces.
- Identify where data changes trust level.

## 4. Identify Threat Actors and Capabilities
Consider realistic capabilities and access:
- Unauthenticated external users.
- Authenticated but malicious users.
- Compromised dependencies or services.
- Malicious insiders.
- Compromised automation credentials.

Avoid speculative assumptions about specific individuals.

## 5. Analyze Threats
Use suitable frameworks such as STRIDE:
- Spoofing.
- Tampering.
- Repudiation.
- Information disclosure.
- Denial of service.
- Elevation of privilege.

Also consider abuse cases and business-specific threats.

## 6. Evaluate Risk
Assess:
- Likelihood.
- Impact.
- Exploit prerequisites.
- Exposure.
- Existing mitigations.
- Potential consequences to users and systems.

Explain uncertainty instead of inventing precise risk values.

## 7. Select Mitigations
- Apply least privilege.
- Validate untrusted input.
- Enforce authorization at trusted boundaries.
- Protect secrets and sensitive data.
- Add monitoring and safe failure behavior.
- Prefer established security mechanisms.

## 8. Validate Mitigations
- Create tests for important threats.
- Review whether controls actually enforce the intended boundary.
- Test failure and abuse scenarios safely.
- Reassess residual risk.

## 9. Maintain the Model
Update the threat model when architecture, dependencies, permissions, data flows, or deployment environments change.

## 10. Final Report
Document system scope, assets, trust boundaries, threats, mitigations, residual risks, and validation evidence.

## Core Rule
Model realistic threats around valuable assets and trust boundaries, then verify that mitigations actually work.

## Anti-Patterns & Common Mistakes
- Drawing pretty diagrams with no trust boundaries or abuse cases.
- Treating threat modeling as a post-launch paperwork checkbox.

## Worked Example
Boundary: Mobile client -> Public API (untrusted). Threat: token theft/IDOR -> Control: short TTL JWT + server ownership check.

## Verification Checklist
- [ ] Scope, threat/runtime constraints, and verification method are explicit.
- [ ] High-risk failure paths, auth/edge cases, and rollback notes are covered.
- [ ] Claims distinguish inspected/tested proof from unverified assumptions.

---

## Skill: `04-security/vulnerability-assessment/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Vulnerability Assessment

## When to Use
When triaging CVEs/findings by real exploitability, exposure, asset criticality, and remediation priority.

## 1. Authorization and Scope
- Assess only systems within the user's authorized scope.
- Identify assets, environments, and exclusions.
- Avoid destructive or disruptive testing.
- Protect personal data and confidential information.

## 2. Asset and Attack Surface Review
- Inventory exposed interfaces and components.
- Identify dependencies and external services.
- Review authentication, authorization, storage, and network boundaries.
- Identify sensitive data and privileged operations.

## 3. Vulnerability Discovery
- Review source code and configuration.
- Use appropriate static and dependency scanners.
- Inspect platform permissions and exposed services.
- Review relevant security advisories.
- Record evidence without exposing secrets.

## 4. Validate Findings
- Reproduce suspected issues safely where authorized.
- Distinguish confirmed vulnerabilities from scanner warnings.
- Identify affected versions and configurations.
- Determine realistic exploitability and impact.
- Do not claim a vulnerability is confirmed without sufficient evidence.

## 5. Risk Prioritization
Evaluate:
- Potential confidentiality impact.
- Potential integrity impact.
- Potential availability impact.
- Exploitability and attack prerequisites.
- Exposure and affected users.
- Existing mitigations.

Use a recognized severity framework such as CVSS when appropriate. Explain contextual adjustments.

## 6. Remediation
- Prioritize critical and high-risk verified issues.
- Apply the smallest effective correction.
- Preserve unrelated working functionality.
- Avoid disabling security checks or features to hide findings.
- Coordinate disruptive changes with the system owner.

## Anti-Patterns & Common Mistakes
- Panicking over raw CVSS scores while ignoring reachability.
- Claiming 'fixed' without verifying patched version + repro test.

## Worked Example
Triage: Critical RCE on public endpoint = P0 patch now; low CVE in dev-only unused test helper = P3 tracked upgrade.

## 7. Verification
- Re-test the original vulnerability.
- Run relevant regression tests.
- Confirm the correction does not create new weaknesses.
- Document remaining exposure and limitations.

## 8. Reporting
For each finding include:
- Identifier and title.
- Affected component and version.
- Severity and rationale.
- Evidence and impact.
- Recommended remediation.
- Verification status.
- Remaining uncertainty.

Never include working credentials or sensitive personal data in reports.

## Core Rule
Assess within authorization, validate before classifying, prioritize by evidence, and verify remediation.
