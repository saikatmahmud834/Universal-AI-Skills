# Universal-AI-Skills Bundle: Business, Design, Data Science & Productivity (Part 8/8)

> Auto-generated copyright-safe bundle. Contains 1 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `13-productivity/workflow-automation/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Practical, Safe Workflow Automation

## When to Use
- Automating repeatable file, data, repo, notification, content, or business workflows across CLI/Termux, Python, GitHub Actions, or Zapier/Make/n8n.

## When Not to Use
- One-off tasks taking 3 minutes manually, or chaotic undefined processes (simplify first via operations-management).

## Purpose
Save recurring hours safely without building brittle silent-failure bots that send duplicate emails, corrupt files, or leak API tokens.

## Decision Rules
- **If** Deciding whether a task is worth automating (ROI Gate) -> **Then** Simplify the manual process FIRST; automate ONLY repeatable, rule-based tasks with clear ROI (recurring time saved OR fatal human-error risk eliminated like `sync_json_skills.py`).
- **If** Building ANY automation that writes files, sends messages, bills users, or calls external APIs -> **Then** Require 4 safety primitives: (1) `--dry-run` preview mode, (2) IDEMPOTENCY / deduplication key (re-running never doubles output), (3) Hard rate/retry cap, (4) Human approval gate on irreversible/public side effects.
- **If** An automated job fails silently at 3 AM -> **Then** Fail LOUDLY with concise structured alert (Step failed | Input ID | Exact error) and never swallow exceptions silently.
- **If** Storing credentials/webhooks for scripts or n8n/Actions -> **Then** Use environment variables or secret stores with least-privilege scopes—ZERO hardcoded tokens in scripts or git.

## Workflow
1. 1. Simplify & Document Manual Steps First (Trigger -> Inputs -> Rules -> Outputs -> Exceptions).
2. 2. Confirm ROI & Pick Simplest Reliable Tool (small stdlib script > bloated fragile chain).
3. 3. Build with Idempotency, Input Validation, `--dry-run`, Timeouts & Least-Privilege Env Secrets.
4. 4. Test Edge Cases (empty input, duplicate run, partial failure, rate limit) in Dry-Run/Staging first.
5. 5. Wire Failure Alerts, Simple Log & One-Command Kill Switch / Rollback.

## Output Contract
- **automation_spec:**
  - Trigger, Inputs, Rules & ROI Justification
  - Idempotency, Dry-Run & Human-Approval Guardrails
  - Failure Alerting, Secret Hygiene & Rollback/Disable Switch

## Failure Recovery
- **Failure:** Automation loops or misfires on malformed upstream payload -> **Recovery:** Trip circuit-breaker/kill switch immediately, quarantine malformed input, fix schema validator, and verify idempotent replay on dry-run before re-enabling.

## Anti-Patterns
- Automating a messy unstandardized workflow before simplifying it.
- Non-idempotent bots that send 50 duplicate customer emails on retry.
- Hardcoding API keys/webhooks in scripts or letting cron jobs fail silently for weeks.

## Worked Example
- **scenario:** Skill-repo dual-sync automation (`scripts/sync_json_skills.py`).
- **design:** Idempotent deterministic rebuild from `skill.json` -> validates all 16 keys + unique IDs + <=23KB cap fail-closed -> zero external network calls or secrets -> reversible via git.

## Auto-Switch Triggers (Load Next Skill When)
- If Adding local git or AI agent lifecycle guard hooks -> load `hooks-and-automation`
- If Standardizing broken manual team processes first -> load `operations-management`

## Verification Checklist
- [ ] Manual process simplified and ROI/error-reduction justified first.
- [ ] Idempotent on re-run with `--dry-run` / staging test passed.
- [ ] Irreversible side effects guarded; failures alert visibly (never silent).
- [ ] Secrets stored outside code with least-privilege scopes and easy kill switch.
