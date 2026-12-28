# Universal-AI-Skills Bundle: Engineering, Android, Security & Testing (Part 5/7)

> Auto-generated copyright-safe bundle. Contains 6 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `04-security/cicd-pipeline-security/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# CI/CD Pipeline Security

## Scope & Disambiguation
- **Use this skill for:** CI/CD workflow YAML hardening, GitHub Actions safety (`pull_request_target`, untrusted input injection), third-party Action SHA pinning, least-privilege `GITHUB_TOKEN`, and secret-exposure prevention.
- **Do not confuse with / See also:** `04-security/cicd-security` (use that for release-gate promotion policy, commit provenance, APK/package signature verification, and SHA-256 artifact checksums).

## 1. Workflow Inspection
- Identify triggers, jobs, dependencies, and permissions.
- Review every action and external script.
- Understand which branches and events can execute workflows.
- Identify which jobs can access secrets or publish artifacts.

## 2. Least-Privilege Permissions
- Set explicit workflow and job permissions.
- Grant only required repository scopes.
- Avoid unnecessary write access.
- Separate validation permissions from release permissions.
- Restrict privileged jobs to trusted events and branches.

## 3. Third-Party Actions
- Prefer trusted and maintained actions.
- Pin actions to verified full commit SHAs where practical.
- Review source code and release history.
- Avoid executing untrusted pull-request code with privileged secrets.
- Monitor action updates and vulnerabilities.

## 4. Secret Protection
- Use GitHub Actions secrets or approved secret managers.
- Never hardcode credentials in workflow files.
- Never print secret values.
- Prevent secrets from reaching untrusted jobs and artifacts.
- Rotate credentials after confirmed exposure.

## 5. Pull Request Safety
- Treat external pull-request content as untrusted.
- Avoid privileged pull_request_target patterns that execute untrusted code.
- Separate untrusted validation from trusted deployment.
- Require review for sensitive workflow modifications.

## Anti-Patterns & Common Mistakes
- Using `pull_request_target` with untrusted PR checkout.
- Floating `@main` Action tags or printing secrets in logs.

## Worked Example
Pin `uses: actions/checkout@<full-40-char-sha>` + top-level `permissions: { contents: read }` + never pass PR title raw to `run:`.

## 6. Development Validation Gate
Required development checks should include applicable:
- Secret scanning.
- Unit tests.
- Static analysis and lint.
- Debug build.
- Dependency security checks.

A failed, skipped, or missing required check must not be treated as success.

## 7. Release Gate
- Release must depend on successful development validation.
- Validate the exact source commit being released.
- Keep signing credentials restricted to trusted release jobs.
- Prevent unvalidated commits from producing publishable releases.
- Record source commit identity and build provenance.
- Verify release artifacts before publication.

## 8. Artifact Security
- Avoid uploading credentials, keystores, or sensitive temporary files.
- Restrict artifact access and retention.
- Verify artifact integrity.
- Generate checksums when appropriate.
- Avoid publishing debug or intermediate artifacts unintentionally.

## 9. Failure Handling
- Inspect the exact failed job and first meaningful error.
- Fix the actual cause with a minimal patch.
- Do not disable required checks to make workflows green.
- Rerun and verify the relevant workflow.
- Distinguish local success from remote CI success.

## 10. Final Report
Report workflow permissions, checks, secret handling, release dependencies, artifact controls, and verified enforcement status.

## Core Rule
Untrusted code must not gain privileged access. Development validation must succeed before release is permitted.

## Verification Checklist
- [ ] Scope, threat/runtime constraints, and verification method are explicit.
- [ ] High-risk failure paths, auth/edge cases, and rollback notes are covered.
- [ ] Claims distinguish inspected/tested proof from unverified assumptions.

---

## Skill: `04-security/cicd-security/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# CI/CD Release-Gate & Artifact Integrity

## Scope & Disambiguation
- **Use this skill for:** Release-gate & artifact integrity policy—dev-to-release promotion gates, commit provenance, APK/package signing verification, SHA-256 checksums, and fail-closed branch protection.
- **Do not confuse with / See also:** `04-security/cicd-pipeline-security` (use that for workflow YAML hardening, GitHub Actions permissions, PR triggers, and Action SHA pinning).
## 1. Pipeline Design
- Separate validation, testing, building, and publishing stages.
- Use explicit dependencies between stages.
- Apply least privilege to every workflow.
- Minimize external actions and executable scripts.
- Protect workflow configuration from unauthorized modification.

## Anti-Patterns & Common Mistakes
- Allowing manual prod deploys bypassing failed QA gates.
- Distributing unsigned artifacts or unverified commit builds.

## Worked Example
Release gate: build from protected tag -> verify `sha256sum -c` + APK/package signature -> block promote if any check fails.

## 2. Development Validation Gate
- Run secret scanning before sensitive build operations.
- Validate dependencies and build configuration.
- Run unit tests, lint, and required static checks.
- Build the development or debug target.
- Fail the workflow when any required check fails.
- Never treat skipped required checks as successful.

## 3. Release Gate
- Release generation must depend on successful development validation.
- Validate the exact source commit being released.
- Do not release from an unverified or failed commit.
- Require appropriate authorization for production publishing.
- Record source commit SHA and build provenance.

## 4. Secret Management
- Store signing passwords and private keys in secure secret storage.
- Never embed credentials in workflow YAML or repository files.
- Restrict secret access to trusted release jobs.
- Do not expose signing secrets to untrusted pull requests.
- Never print secrets or upload them as artifacts.

## 5. Workflow Permissions
- Set minimum required GITHUB_TOKEN permissions.
- Avoid broad write access.
- Pin sensitive third-party actions to verified immutable SHAs.
- Review external scripts and downloaded tools.
- Protect privileged workflow triggers.

## 6. Artifact Security
- Publish only artifacts from validated builds.
- Verify APK or package signatures.
- Generate SHA-256 checksums where appropriate.
- Avoid including debug symbols or sensitive configuration unintentionally.
- Preserve build metadata and provenance.

## 7. Failure Handling
- Stop release publication when validation fails.
- Inspect the first meaningful workflow error.
- Fix the actual cause with a minimal patch.
- Never disable mandatory checks to force a successful release.
- Distinguish local test success from remote CI success.

## 8. Verification
- Test workflow conditions and job dependencies.
- Confirm release jobs cannot bypass required validation.
- Review logs for secret exposure.
- Verify branch protection and required status checks.
- Report any enforcement that could not be confirmed.

## Core Rule
No unverified source reaches release. Protect credentials, restrict workflow permissions, and fail closed.

---

## Skill: `04-security/dependency-supply-chain/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Dependency and Supply Chain Security

## When to Use
When auditing lockfiles, CVEs, typosquatting, transitive packages, licenses, and upgrade safety.

## 1. Dependency Inventory
- Identify direct and transitive dependencies.
- Inspect package manifests, lockfiles, repositories, and versions.
- Identify abandoned, unmaintained, or suspicious packages.
- Prefer trusted and official package sources.

## 2. Vulnerability Monitoring
- Use maintained dependency scanning tools.
- Check known vulnerabilities and security advisories.
- Evaluate severity, exploitability, and actual project exposure.
- Do not assume every scanner finding is exploitable.

## 3. Version Management
- Pin or lock dependencies where appropriate.
- Review automated update pull requests.
- Test compatibility before upgrading.
- Avoid unnecessary major-version upgrades.
- Do not downgrade security-sensitive dependencies without justification.

## 4. Supply Chain Integrity
- Verify package provenance and publisher identity.
- Prefer signed releases and verified checksums when available.
- Avoid downloading executable dependencies from unknown sources.
- Investigate unexpected dependency changes.
- Generate software bills of materials (SBOMs) when appropriate.

## 5. Build System Protection
- Protect build scripts and dependency configuration.
- Review Gradle plugins, GitHub Actions, and external build tools.
- Pin high-risk CI actions to verified immutable commit SHAs where practical.
- Restrict unnecessary network and filesystem permissions.

## 6. Automated Controls
- Enable Dependabot or an equivalent update service.
- Run dependency scanning in CI.
- Fail required security checks for confirmed policy violations.
- Review exceptions and document their expiration.

## 7. Safe Remediation
- Identify the vulnerable dependency and affected usage.
- Upgrade to a supported secure version when compatible.
- Apply the smallest necessary dependency change.
- Run tests and builds after updates.
- Do not blindly update the entire dependency tree.

## 8. Reporting
Report affected packages, versions, advisory references, severity, remediation, and verification results.

## Core Rule
Trust dependencies only after reviewing their source, integrity, maintenance, and security impact.

## Anti-Patterns & Common Mistakes
- Blindly installing unmaintained or typo-named packages.
- Deleting lockfiles or skipping hash verification in CI.

## Worked Example
Upgrade check: pin exact lockfile -> inspect changelog/diff -> run `npm audit`/OSV check -> verify CI & smoke tests.

## Verification Checklist
- [ ] Scope, threat/runtime constraints, and verification method are explicit.
- [ ] High-risk failure paths, auth/edge cases, and rollback notes are covered.
- [ ] Claims distinguish inspected/tested proof from unverified assumptions.

---

## Skill: `04-security/git-repository-security/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Git and Repository Security

## When to Use
When protecting branches, commits, history, `.gitignore`, pre-commit secret scans, and repo permissions.

## 1. Repository Inspection
- Inspect repository visibility and access settings.
- Review branches, remotes, collaborators, and repository rules.
- Check .gitignore and sensitive file handling.
- Inspect staged, unstaged, and untracked changes before commits.

## 2. Secret Prevention
- Scan staged changes and commit diffs for credentials.
- Block private keys, keystores, passwords, tokens, and sensitive configuration.
- Use secret scanning tools such as Gitleaks.
- Redact detected values from all reports.
- Never rely on .gitignore alone to protect secrets.

## 3. Git History
- Understand that deleting a secret from the latest commit does not remove historical exposure.
- Investigate affected branches, tags, and history.
- Revoke or rotate exposed credentials immediately.
- Do not rewrite shared history without explicit authorization.
- Coordinate history cleanup with repository owners.

## 4. Branch Protection
- Protect main and release branches with repository rulesets.
- Require pull requests where appropriate.
- Require mandatory CI and security checks.
- Restrict force pushes and branch deletion.
- Limit administrative bypass permissions.
- Verify that protection is actually enabled.

## 5. Access Control
- Apply least privilege to collaborators and automation.
- Review GitHub tokens and permissions.
- Prefer short-lived credentials and narrowly scoped access.
- Remove obsolete access when authorized.
- Never share authentication tokens in chat or logs.

## 6. Safe Git Operations
- Inspect git status and diffs before committing.
- Never use destructive reset, clean, or force-push commands without understanding their impact and receiving approval.
- Preserve uncommitted user changes.
- Never commit or push without user authorization.

## 7. Repository Automation
- Protect workflow files and release configuration.
- Review third-party actions.
- Restrict secrets to trusted workflows.
- Prevent untrusted pull-request code from accessing privileged credentials.

## 8. Incident Response
- Treat exposed credentials as compromised.
- Rotate affected credentials.
- Review repository history and access logs.
- Remove exposed material where appropriate.
- Document the incident without reproducing secrets.

## Core Rule
Protect credentials, history, branch integrity, and user changes. Never assume repository security without verifying enforcement.

## Anti-Patterns & Common Mistakes
- Fixing leaked secrets only by deleting in a new commit (still in history!).
- Force-pushing shared protected branches.

## Worked Example
Guard: `.gitignore` blocks `.env`, `*.jks`, `*.pem` + secret scan pre-push + branch protection requiring passing checks.

## Verification Checklist
- [ ] Scope, threat/runtime constraints, and verification method are explicit.
- [ ] High-risk failure paths, auth/edge cases, and rollback notes are covered.
- [ ] Claims distinguish inspected/tested proof from unverified assumptions.

---

## Skill: `04-security/incident-response/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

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
