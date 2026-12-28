---
name: git-repository-security
description: Protect Git repositories, branches, commit history, credentials, and collaboration workflows against accidental exposure and unauthorized changes.
---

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
