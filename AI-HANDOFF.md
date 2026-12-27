# Universal AI Skills — Portable Project Handoff

Last updated: 2026-12-26

## 1. Project Identity

- Repository: https://github.com/saikatmahmud834/Universal-AI-Skills
- Local Termux directory: `~/Universal-AI-Skills`
- Branch: `main`
- Visibility: Public
- Working environment: Android phone and Termux.
- Purpose: Maintain a reusable library of practical AI skills across 14 domains.

## 2. Main Objective

Build a high-quality, secure, organized, and reusable AI Skills Library.

Skills should provide actionable instructions, procedures, safeguards, verification steps, and useful references. Avoid vague advice, empty content, duplicated skills, unsupported claims, and unsafe instructions.

## 3. User Requirements and Approval Boundaries

- Work only in this repository unless explicitly authorized otherwise.
- Give concise, exact, pasteable Termux commands.
- Start repository commands with `cd ~/Universal-AI-Skills`.
- Work sequentially and complete one phase before moving to the next.
- Explain the plan and recommended approach before substantial work.
- Preserve existing files, user changes, and uncommitted modifications.
- Do not repeat successful checks without a reason.
- Distinguish authored, imported, tested, verified, pending, failed, and blocked work.
- Never claim a command or test succeeded without user output or tool evidence.
- Never commit, push, reset, rewrite history, or perform destructive changes without explicit user approval.
- Do not expose secrets in repository files, output, logs, or handoffs.

## 4. Repository Domains

1. `01-core-ai/`
2. `02-engineering/`
3. `03-android/`
4. `04-security/`
5. `05-testing/`
6. `06-research/`
7. `07-writing/`
8. `08-storytelling/`
9. `09-scriptwriting/`
10. `10-business/`
11. `11-design/`
12. `12-data-science/`
13. `13-productivity/`
14. `14-templates/`

Foundation documentation:
- `README.md`
- `MASTER-PROMPT.md`
- `SKILL-INDEX.md`
- `SOURCES.md`
- `AI-HANDOFF.md`

## 5. Phase Roadmap

| Phase | Scope | Status |
|---|---|---|
| 1 | Foundation and repository structure | Completed; foundation commit recorded as `a362c07` |
| 2 | Core AI | Content created; library-wide audit pending |
| 3 | Engineering | Content created; library-wide audit pending |
| 4 | Android | Content created; library-wide audit pending |
| 5 | Security | Content created; security enforcement audit pending |
| 6 | Testing | Content created; library-wide audit pending |
| 7 | Research | Content created; source and index audit pending |
| 8 | Writing | Three batches of five skills documented; final audit pending |
| 9 | Storytelling | Two batches of five skills documented; final audit pending |
| 10 | Scriptwriting | Content phase recorded in project history; exact inventory audit pending |
| 11 | Business | 10 skills created and basic validation recorded |
| 12 | Design | 10 skills; UI/UX Pro Max imported and locally adapted; test limitations documented |
| 13 | Data Science | 10 AI Studio skills; basic validation recorded |
| 14 | Productivity | 10 AI Studio skills; basic validation recorded |
| 15 | Templates | 10 AI Studio skills; basic validation recorded |
| 16 | Full repository quality and security audit | In progress; local validation and secret scans passed; GitHub enforcement pending |

Important: Phase content creation does not mean the entire repository has passed final validation. Phase 16 must verify actual files, index references, sources, security, and CI.

## 6. Verified Historical Details

### Foundation
- Foundation commit: `a362c07`.
- Initial README, Skill Index, Master Prompt, source registry, and domain structure were created.

### Business
- Final directory: `10-business/`.
- Ten skills were created.
- The duplicate `12-business/` directory was removed after identical contents were verified.
- Basic frontmatter, name, description, and content-length validation passed.

### Design
- Final directory: `11-design/`.
- Ten skills: nine original skills and one imported UI/UX Pro Max toolkit.
- Upstream repository: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- Imported commit: `05005b894a4aea3a95158811623df70d3e7ce00d`
- MIT license retained with the imported package.
- Termux compatibility patch applied to `scripts/design_system.py`.
- Python syntax, data validation, search smoke tests, and five persistence tests passed.
- Design System focused tests: 62 successful; one import error due to an upstream-root-dependent test.
- Standalone test run: 283 tests discovered, five import errors and three skipped. Do not claim the complete suite passed.

### Data Science
- Final directory: `12-data-science/`.
- Ten AI Studio skills extracted and validated.
- Four older overlapping skills were moved outside the repository to `~/Universal-AI-Skills-backup/old-data-science-skills/`.
- Previous `data-visualization` file was backed up before replacement.

### Productivity
- Final directory: `13-productivity/`.
- Ten AI Studio skills extracted from `/storage/emulated/0/ai_studio_code.txt`.
- Basic frontmatter, name, description, and minimum content-length validation passed.

### Templates
- Final directory: `14-templates/`.
- Ten AI Studio skills extracted from `/storage/emulated/0/ai_studio_code.txt`.
- Basic frontmatter, name, description, and minimum content-length validation passed.
- README and Skill Index entries were added or verified.

### Writing and Storytelling
- Three Writing batches of five skills are recorded.
- Two Storytelling batches of five skills are recorded.
- Earlier handoff entries described some verification as pending. Confirm actual files and index references during Phase 16 before upgrading their status.

## 7. Security and Release Requirements

These are requirements, not proof that enforcement is implemented:

1. Scan for secrets locally and in CI.
2. Protect `main` with GitHub branch protection or rulesets.
3. Require mandatory checks; fail closed when checks are missing, skipped, or unsuccessful.
4. Ensure release workflows depend on successful development checks for the same commit.
5. Keep signing credentials outside the repository and protected from untrusted workflows.
6. Never print secrets in logs or publish them in artifacts.
7. Rotate any credential that has been exposed; deleting a file does not erase Git history.
8. Verify actual GitHub settings and workflow behavior before claiming enforcement.

## 8. Documentation Responsibilities

- `README.md`: project overview, 14 domains, usage, and licensing cautions.
- `MASTER-PROMPT.md`: initialization, skill selection, task workflow, security, verification, and handoff rules.
- `SKILL-INDEX.md`: navigation to actual skill files; entries must be checked against disk.
- `SOURCES.md`: attribution, source URLs, licenses, commits, adaptations, imports, and review limitations.
- `AI-HANDOFF.md`: current status, decisions, phase roadmap, evidence, blockers, and next action.

Do not treat a documentation entry as evidence that an implementation or test exists.

## 9. Phase 16 — Full Repository Audit

Status: In progress. Local audit evidence recorded on 2026-12-26.

### Completed and locally verified

1. Inventory: 14 domains and 148 actual `SKILL.md` files.
2. Frontmatter validation: 148 skills checked; no YAML/frontmatter issues.
3. Names: 148 unique normalized skill names; no duplicate names.
4. Index: 148 unique indexed paths; zero missing paths and zero invalid paths. Five duplicate path entries are intentional cross-references.
5. Documentation review: README, Master Prompt, Skill Index, Sources, and this handoff reviewed for consistency.
6. Workflow YAML syntax validated locally.
7. Dependabot GitHub Actions configuration recreated at `.github/dependabot.yml`; YAML syntax validated locally.
8. Gitleaks working-tree scan: no leaks found; exit code 0.
9. Gitleaks Git-history scan: two commits scanned; no leaks found; exit code 0.
10. `git diff --check` passed during local validation.

### Findings and unresolved items

1. Root repository LICENSE is absent. Only `11-design/ui-ux-pro-max/LICENSE` is tracked. Do not select or add a repository-wide license without the owner's decision.
2. Caveman source revision is unpinned; Karpathy source's standalone license was not verified. Do not assume redistribution rights.
3. GitHub `main` branch protection is not enabled (GitHub API returned 404: Branch not protected).
4. GitHub Actions workflow has not yet been executed on GitHub. Local YAML validation does not prove hosted workflow success.
5. Dependabot configuration has been recreated locally, but GitHub Dependabot operation is not yet verified.
6. Third-party Actions currently use version tags rather than verified full commit SHA pins.
7. Security scanning in CI and mandatory status-check enforcement remain unverified.
8. The untracked zero-byte root file `main` remains present. Do not delete without explicit approval.

### Remaining work

1. Decide whether and which root repository license to use.
2. Resolve or explicitly document third-party license and source-revision uncertainties.
3. Review and harden GitHub Actions dependencies, including full SHA pinning where appropriate.
4. Obtain approval before committing or pushing local changes.
5. After an approved push, verify the hosted Actions run and Dependabot behavior.
6. Configure branch protection/rulesets and required status checks with owner approval.
7. Re-run final validation and record exact results and limitations.
8. Preserve all uncommitted work; do not reset, force-push, or delete files without approval.

Local validation is not evidence that GitHub-hosted enforcement is active.

## 10. Next Action

Finish the remaining read-only review, resolve licensing decisions with the repository owner, and prepare the final local changes for review. Do not commit or push without explicit approval.

## 11. Git and Approval Rules

- Preserve all uncommitted work.
- No commit or push without explicit approval.
- No reset, force push, history rewrite, or deletion without explicit approval.
- Keep backups outside the repository when making substantial documentation edits.
- Never include credentials in this file.

## 12. Instructions for the Next AI

Read `README.md`, `MASTER-PROMPT.md`, `SKILL-INDEX.md`, `SOURCES.md`, and this handoff before continuing.

Inspect `git status --short`. Verify actual repository contents before trusting status claims. Follow the user's latest instruction, work one concrete step at a time, and keep the user informed with exact commands and evidence-based results.

The user works through Android and Termux. Do not assume access to a desktop environment. Do not claim to have run commands on the user's device.


## Phase 16 Final Local Audit Update (2026-12-26)

### Confirmed
- Root repository license decision: MIT.
- Root `LICENSE` created; copyright line uses `2026 saikatmahmud834`.
- Root MIT scope is limited to original materials the repository has rights to license.
- Third-party licenses and attribution remain separately applicable.
- Local repository validation passed: 14 domains, 148 skills, 148 unique names,
  148 unique index paths, zero missing paths, zero invalid paths,
  zero duplicate references, and zero frontmatter errors.
- Gitleaks working-tree scan passed with no leaks.
- Gitleaks Git-history scan passed with no leaks (2 commits scanned).
- `git diff --check` passed.
- GitHub branch protection is not enabled (API returned HTTP 404).
- The only observed Actions run was an older failed Dependabot run;
  the new quality workflow has not yet been confirmed running.

### Remaining external verification
- Run the updated workflow on GitHub after the user approves a push.
- Verify the quality job and Gitleaks job succeed.
- Verify Dependabot creates or updates GitHub Actions dependency PRs.
- Configure branch protection only after the required status-check name
  is confirmed from a successful run and the user explicitly approves.
- The zero-byte untracked file `main` remains untouched pending user decision.

### Current action references
- actions/checkout v7.0.1 pinned to
  `3d3c42e5aac5ba805825da76410c181273ba90b1`.
- actions/setup-python v7.1.0 pinned to
  `6d4fd22b20465ccc0f7354476588e8df7c9ca0e0`.
- gitleaks-action v3.0.0 pinned to
  `e0c47f4f8be36e29cdc102c57e68cb5cbf0e8d1e`.
- Gitleaks PR comments and artifact upload are disabled to avoid
  unnecessary write permissions and artifact side effects.

### Release status
Phase 16 local checks are substantially complete, but hosted GitHub
verification and branch protection remain pending. Do not mark the phase
fully complete until hosted checks pass.
## Update (2026-12-27): 10 New Clean-Room Skills + 20 Upgrades

- **Baseline Commit:** `595d2a9` (`origin/main`)
- **Inventory:** 158 indexed and verified `SKILL.md` files (`0` duplicates, `0` broken links, `0` unindexed)
- **New Skills (10, each with `SOURCE.md`):**
  - `01-core-ai/`: `claude-code-master-workflow`, `mcp-server-integration`, `hooks-and-automation`, `ai-coding-project-setup`
  - `02-engineering/`: `codebase-exploration-mapping`, `multi-file-code-editing`, `domain-modeling`, `performance-optimization`, `documentation-and-adrs`
  - `06-research/`: `multi-source-research-agent`
- **Upgrades (20 items across 18 existing files):** Applied to `01-core-ai/` (6 files), `02-engineering/` (7 files), `04-security/` (3 files), and `11-design/` (2 files), preserving all prior content.
- **License & Security Gate (7 audited repos):** Exact pinned SHAs recorded in `SOURCES.md`. `garrytan/gstack` (`34db7fa2473e`) excluded from copying (mixed Apache-2.0 notices in `NOTICE.md` and bundled scripts); `mksglu/context-mode` rejected (ELv2). Zero upstream scripts, hooks, fonts, images, or binaries imported.
- **Verification:** Frontmatter, sidecar `SOURCE.md`, index parity, risky-file check, and secret scan all returned `0` issues.
- **Security Hardening:** `.gitignore` expanded with `*.jks`, `*.keystore`, `*.pem`, `*.key`, `*.p12`, `*.pfx`, `google-services.json`, `service-account*.json`, `credentials*.json`, `id_rsa*`, `id_ed25519*`.
- **Open Notes:** `04-security/cicd-pipeline-security` and `04-security/cicd-security` overlap slightly and remain preserved intact pending any future consolidation decision. Hosted CI checks / branch protection remain separate follow-ups.
