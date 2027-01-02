---
name: "git-repository-security"
description: "Protect Git repos against leaked secrets, unauthorized pushes, and unsafe merges using branch protection, .gitignore hygiene, secret scanning, and rotate-first remediation."
license: "MIT"
---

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
