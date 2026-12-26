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
| 16 | Full repository quality and security audit | Pending |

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

Pending work:

1. Inventory all 14 domains and count actual `SKILL.md` files.
2. Validate YAML frontmatter, `name`, `description`, and minimum content.
3. Detect duplicate skill names and duplicate index entries.
4. Verify every indexed path exists and every intended skill is indexed.
5. Review README, Master Prompt, Skill Index, Sources, and this handoff for consistency.
6. Verify third-party source attribution and license files.
7. Inspect `.github/workflows/` and any security scanning scripts.
8. Check for likely secret exposure without printing secret values.
9. Validate scripts and workflows where practical.
10. Run `git diff --check` and inspect final `git status --short`.
11. Record test limitations and anything that cannot be verified from Termux or the repository alone.

GitHub branch protection and repository settings may require separate verification through GitHub; do not infer them from local files.

## 10. Next Action

Complete the Documentation consolidation checks, then begin Phase 16 with a read-only inventory and validation audit.

Do not modify skill content during the initial audit. Report actual findings first and propose only necessary corrections.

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
