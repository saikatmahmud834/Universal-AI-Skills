---
name: "cicd-pipeline-security"
description: "Harden GitHub Actions and CI YAMLs against pull_request_target hijacking, script injection, unpinned third-party Actions, overbroad GITHUB_TOKEN scopes, and secret leaks."
license: "MIT"
---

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
