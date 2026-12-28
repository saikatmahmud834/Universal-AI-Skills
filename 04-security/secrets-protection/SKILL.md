---
name: secrets-protection-and-release-gates
description: Prevent secret leakage, protect Git repositories and signing credentials, enforce security checks before main-branch integration, and require successful development validation before release builds.
---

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
