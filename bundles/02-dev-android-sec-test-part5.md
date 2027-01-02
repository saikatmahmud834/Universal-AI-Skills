# Universal-AI-Skills Bundle: Engineering, Android, Security & Testing (Part 5/8)

> Auto-generated copyright-safe bundle. Contains 6 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `04-security/cicd-pipeline-security/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# CI/CD Pipeline & Workflow YAML Hardening

## When to Use
- Writing, reviewing, or hardening .github/workflows/*.yml or CI pipeline configs.
- Securing PR triggers, third-party Actions, GITHUB_TOKEN scopes, and CI secrets.

## When Not to Use
- Release promotion gates, artifact signing, and SHA-256 provenance (use cicd-security).
- Local developer pre-commit or agent hooks (use hooks-and-automation).

## Purpose
Prevent untrusted PR code or compromised third-party CI Actions from stealing secrets, poisoning builds, or hijacking repository write permissions.

## Decision Rules
- **If** Workflow uses pull_request_target -> **Then** NEVER check out or execute untrusted PR head code inside a privileged job with secrets/write token.
- **If** Using any third-party GitHub Action -> **Then** Pin to full 40-char commit SHA with version comment (`@<sha> # v4.2.0`)—never float on `@main` or mutable tags.
- **If** Setting GITHUB_TOKEN permissions -> **Then** Declare top-level `permissions: { contents: read }` and elevate individual job scopes strictly to minimum needed.
- **If** Using PR title, branch name, commit msg, or issue body in `run:` shell steps -> **Then** NEVER interpolate `${{ github.event.* }}` directly in shell—pass via `env:` and quote safely to block injection.
- **If** Security or quality job fails -> **Then** Fail closed—never use `continue-on-error: true` to mask failures.

## Workflow
1. 1. Trigger Audit: Check `pull_request_target`, `workflow_run`, `issue_comment` for untrusted fork code.
2. 2. Least-Privilege Token: Top-level `contents: read`, minimal per-job scopes.
3. 3. SHA Pinning: Pin third-party Actions to audited 40-char SHAs.
4. 4. Injection & Secret Isolation: Move `${{ github.event.* }}` to `env:`, isolate secrets from untrusted PRs.
5. 5. Guardrails: Add `timeout-minutes` and clean `concurrency` groups on every job.

## Output Contract
- **workflow_hardening_report:**
  - Trigger Trust Findings
  - Token & SHA-Pinning Fixes
  - Injection & Secret Fixes
  - Verified YAML Diff

## Failure Recovery
- **Failure:** Pinned third-party Action has a CVE -> **Recovery:** Audit upstream release commit diff, bump to verified new 40-char SHA, and confirm workflow passes.

## Anti-Patterns
- Checking out untrusted PR head SHA inside `pull_request_target` with secrets.
- Using `permissions: write-all` or floating `@master` Action refs.
- Interpolating `${{ github.head_ref }}` directly in bash `run:` strings.
- Setting `continue-on-error: true` on Gitleaks or test gates.

## Worked Example
- **scenario:** Hardening an unsafe PR workflow.
- **fix:** Switched `pull_request_target` -> `pull_request`, set `permissions: { contents: read }`, pinned checkout to 40-char SHA, moved PR title to `env: PR_TITLE` with quoted `printf`.

## Auto-Switch Triggers (Load Next Skill When)
- If Hardening release promotion gates, signing, and checksums -> load `cicd-security`
- If Auditing dependencies and Action provenance -> load `dependency-supply-chain`

## Verification Checklist
- [ ] No untrusted PR code executes with privileged secrets or write tokens.
- [ ] Top-level GITHUB_TOKEN defaults to read-only; job scopes minimized.
- [ ] Third-party Actions pinned to 40-char SHAs.
- [ ] Zero raw `${{ github.event.* }}` shell interpolations; timeouts set.

---

## Skill: `04-security/cicd-security/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# CI/CD Release Integrity & Artifact Provenance

## When to Use
- Designing or auditing release pipelines, production promotion gates, APK/package signing, artifact checksums, and provenance.
- Ensuring shipped artifacts trace cleanly to audited commits on protected tags/main.

## When Not to Use
- Hardening PR trigger YAMLs and Action SHA pinning (use cicd-pipeline-security).
- Local pre-commit or agent hooks (use hooks-and-automation).

## Purpose
Guarantee only verified, reproducible, signed artifacts built from approved commits reach production with a tested rollback path.

## Decision Rules
- **If** Publishing a release (Play Store, npm, PyPI, GitHub Release) -> **Then** Build ONLY from protected main or signed tags inside a protected Deployment Environment with required human approval.
- **If** Shipping downloadable binaries, APKs, or bundles -> **Then** Emit verified SHA-256 checksums and cryptographic signatures directly from clean CI—never upload hand-built laptop binaries.
- **If** Handling release signing keys or publish tokens -> **Then** Prefer short-lived OIDC Trusted Publishing; isolate keystores strictly to the release environment and shred temp files in `if: always()`.
- **If** Any release quality, test, license, or secret gate fails -> **Then** Fail closed and block promotion.

## Workflow
1. 1. Lock Release Source: Restrict release builds to protected tags/main with passing checks.
2. 2. Isolate Release Secrets: Bind signing keys/OIDC strictly to protected Environment with reviewers.
3. 3. Build & Sign Cleanly: Deterministic build from lockfiles, sign artifact, emit SHA256SUMS.txt.
4. 4. Verify Before Upload: Confirm signature (`apksigner verify` / cosign) and checksums match.
5. 5. Confirm Rollback: Document exact staged-rollout halt, version revert, or package yank command.

## Output Contract
- **release_gate:**
  - Protected Source & Approval Check
  - Signing/OIDC Isolation
  - SHA-256 & Signature Proof
  - Rollback Procedure

## Failure Recovery
- **Failure:** Shipped release has critical bug or bad artifact -> **Recovery:** Halt staged rollout immediately, ship patched higher version or yank broken artifact, preserve logs, run root-cause-analysis.

## Anti-Patterns
- Uploading manually built laptop release APKs/packages.
- Using debug keys in production or sharing release secrets with PR jobs.
- Static forever-lived publish tokens when OIDC Trusted Publishing exists.

## Worked Example
- **scenario:** Android Release AAB/APK GitHub Release pipeline.
- **controls:** Triggers strictly on tag `v*` inside `production` env (human reviewer), decodes keystore to temp runner path, signs, verifies `apksigner verify`, shreds temp keystore in `if: always()`, publishes `SHA256SUMS.txt`.

## Auto-Switch Triggers (Load Next Skill When)
- If Hardening CI workflow YAMLs and PR triggers -> load `cicd-pipeline-security`
- If Auditing lockfiles and third-party package supply chain -> load `dependency-supply-chain`

## Verification Checklist
- [ ] Releases build strictly from protected branches/tags with human environment approval.
- [ ] Signing secrets/OIDC isolated from PR and non-release jobs.
- [ ] Every shipped artifact carries verified SHA-256 checksums and signatures.
- [ ] Release gates fail closed with a clear rollback procedure.

---

## Skill: `04-security/dependency-supply-chain/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Dependency & Software Supply-Chain Security

## When to Use
- Adding, upgrading, or auditing third-party libraries, Gradle/npm/PyPI packages, container base images, or CI Actions.
- Triaging CVE alerts (Dependabot/SCA) or checking open-source license compatibility.

## When Not to Use
- Auditing custom first-party code logic (use taint-analysis-code-audit or secure-coding).

## Purpose
Keep the dependency surface minimal, reproducible, copyright-safe, and resilient against malicious packages or reachable CVEs.

## Decision Rules
- **If** Adding a library for a trivial <30-line helper -> **Then** Write the clean small helper yourself instead of pulling a deep transitive tree.
- **If** Installing packages in CI or builds -> **Then** Enforce frozen lockfiles (`npm ci`, `pip --require-hashes`, Gradle lockfiles) and pin Docker base images by `@sha256:...` digest.
- **If** SCA flags multiple CVEs -> **Then** Triage by production REACHABILITY first—patch reachable Critical/High immediately; group dev-only updates cleanly without blind breakage.
- **If** Evaluating a new package -> **Then** Verify exact spelling (typosquatting check), maintainer health, install scripts, and license compatibility (MIT/Apache vs GPL/unknown) before adding.

## Workflow
1. 1. Minimize & Vet: Confirm necessity, exact spelling, maintenance, and compatible license.
2. 2. Lock & Pin: Commit lockfiles, enforce frozen CI installs, pin Actions/containers by SHA/digest.
3. 3. Scan Transitives & Licenses: Run SCA/audit tools and license allowlists.
4. 4. Triage by Reachability: Prioritize reachable production Critical/High CVEs and test upgrades.
5. 5. Automate Safely: Enable Dependabot/Renovate PRs gated by CI tests.

## Output Contract
- **supply_chain_audit:**
  - Lockfile & Digest Pin Status
  - Reachable vs Dev-Only CVE Triage
  - License Compatibility Check
  - Upgrade Plan + Verify Cmds

## Failure Recovery
- **Failure:** Critical CVE sits in transitive dep with no upstream fix -> **Recovery:** Apply safe version override if compatible; otherwise disable/isolate affected path, add compensating control, and replace abandoned parent library.

## Anti-Patterns
- Running unpinned `pip install pkg` or `npm install` without lockfiles in CI.
- Pulling massive frameworks for a 10-line helper.
- Ignoring typosquatting or `postinstall` scripts on unfamiliar packages.

## Worked Example
- **scenario:** Triaging 2 Dependabot alerts in Python + CI repo.
- **triage:** Alert 1: PyYAML unsafe load CVE -> repo uses `yaml.safe_load` only, still bump pinned version + hash. Alert 2: Dev linter ReDoS -> zero prod exposure, batch in weekly test-gated bump.

## Auto-Switch Triggers (Load Next Skill When)
- If Pinning GitHub Actions SHAs in workflows -> load `cicd-pipeline-security`
- If Auditing AI/media asset copyright licenses -> load `ai-media-copyright-license-and-disclosure`

## Verification Checklist
- [ ] Lockfiles committed and enforced in CI; Actions/base images digest-pinned.
- [ ] New deps vetted for necessity, exact spelling, maintenance, and license.
- [ ] CVEs triaged by production reachability.
- [ ] Full tests pass after dependency upgrades.

---

## Skill: `04-security/git-repository-security/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Git Repository Security & Branch Hygiene

## When to Use
- Configuring or auditing Git/GitHub repo security, branch protection, .gitignore, auth hygiene, or untrusted fork workflows.
- Responding safely when a secret or keystore was accidentally staged or pushed.

## When Not to Use
- App-level secret vaults and dual-key rotation architecture (use secrets-protection).
- GitHub Actions YAML hardening (use cicd-pipeline-security).

## Purpose
Keep git history clean and free of credentials while preventing accidental direct pushes or destructive rewrites to main.

## Decision Rules
- **If** A real secret or keystore was pushed to ANY remote Git repo (even briefly) -> **Then** Assume COMPROMISED—revoke and rotate the credential FIRST, then scrub history via git filter-repo if also required.
- **If** Working on a shared or production repo -> **Then** Protect main against direct push, force-push, and deletion; require PR reviews + CI checks; work on feature branches.
- **If** Authenticating Git locally (Termux/PC) -> **Then** Use `gh auth login` or SSH keys—NEVER embed PAT tokens inside `.git/config` remote URLs.
- **If** Staging files before commit -> **Then** Inspect `git status` and `git diff --cached` first—never blind-stage untracked `.env`, keystores, or local exports.

## Workflow
1. 1. Harden .gitignore: Ignore .env*, *.pem, *.key, *.jks, *.keystore, local.properties, google-services.json, dumps, local AI scratch.
2. 2. Protect Branches: Require PR/CI gates on main; block force-push/deletion.
3. 3. Scan Staged Diffs: Run gitleaks in pre-commit + CI before every push.
4. 4. Clean Auth: Use `gh auth login`/SSH and optional privacy-safe GitHub noreply email.
5. 5. Safe Remediation: On leak -> rotate immediately -> confirm old key fails -> scrub history if needed.

## Output Contract
- **git_security_checklist:**
  - .gitignore Secret Coverage
  - Branch Protection Status
  - Clean Remote Auth (zero PATs)
  - Secret Scan Result

## Failure Recovery
- **Failure:** Committed a secret locally BEFORE pushing -> **Recovery:** Run `git reset --soft HEAD~1`, scrub secret, update .gitignore, verify `git log -p -n 2` clean before pushing; if unsure whether leaked, rotate anyway.

## Anti-Patterns
- Deleting a secret in a follow-up commit and thinking history is safe.
- Embedding GitHub PATs inside `https://<token>@github.com/...` remote URLs.
- Force-pushing `main` or bypassing secret hooks with `--no-verify`.

## Worked Example
- **scenario:** `.env` with live API key pushed accidentally to GitHub.
- **fix:** 1. Revoke & rotate API key immediately -> 2. Add `.env*` to `.gitignore`, keep `.env.example` -> 3. Scrub via `git filter-repo --invert-paths --path .env` + confirm Gitleaks passes.

## Auto-Switch Triggers (Load Next Skill When)
- If Rotating credentials and configuring secret managers -> load `secrets-protection`
- If Adding local pre-commit secret guard hooks -> load `hooks-and-automation`

## Verification Checklist
- [ ] .gitignore covers all secret, keystore, and private config patterns.
- [ ] `git remote -v` has zero embedded tokens.
- [ ] Staged diffs and CI Gitleaks pass cleanly.
- [ ] Work happens on feature branches with main protected.

---

## Skill: `04-security/incident-response/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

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

---

## Skill: `04-security/privacy-data-protection/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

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
