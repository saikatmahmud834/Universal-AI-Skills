---
name: hooks-and-automation
description: Design safe, idempotent AI agent lifecycle hooks and repo automation guardrails that enforce quality, formatting, and security checks without hiding failures or locking workflows to one host tool.
---

# Hooks and Automation

## When to Use
When configuring deterministic pre/post hooks (lint, format, test, secret-scan) to enforce guardrails automatically.

## Purpose

Use lightweight lifecycle hooks and deterministic automation to catch predictable mistakes (secret leaks, broken indexes, formatting drift, destructive commands) while keeping core repository policy independent of any single AI tool.

## 1. Core Principles

- **Deterministic over probabilistic:** Use scripts/checks for rules that must always hold (linting, schema checks, secret scanning, index validation). Reserve prompts for judgment calls.
- **Policy separate from adapter:** Write validation logic as standalone scripts or documented checks; wire them into agent hooks only as thin wrappers.
- **Fail safe and visible:** Never swallow errors silently (`|| true` on security gates hides real failures). Print clear remediation steps when a check blocks an action.
- **Idempotent and fast:** Hooks should run reliably every time, finish quickly, and leave no stray temporary files behind.

## 2. Common Lifecycle Points

| Stage | Good Uses | Avoid |
|---|---|---|
| **Session Start** | Display repo status, active plan, or available check commands | Auto-updating packages, modifying user configs, network calls |
| **Pre-Tool / Pre-Action** | Block dangerous commands, secret-file reads/writes, edits outside workspace | Fragile regexes that silently break safe commands |
| **Post-Tool / Post-Edit** | Fast format/lint check on the edited file only | Full test suites on every single tiny edit |
| **Stop / Pre-Commit** | Secret scan, link/index verification, relevant tests | Auto-pushing, rewriting history, destructive cleanup |

## 3. Security Rules for Hooks

- Inspect every hook script before enabling it; treat hooks as executable code with full user privileges.
- Never allow hooks to modify global agent instructions, install software, exfiltrate environment variables, or send telemetry.
- Validate and quote all file paths to prevent command injection from unusual filenames.
- Provide an explicit, documented manual bypass only for reviewed edge cases—never normalize skipping security gates.

## 4. Designing Portable Checks

- Document manual equivalent commands in `AGENTS.md` / `README.md` so users without hook support can run the exact same checks.
- Keep scripts small, dependency-free when possible (POSIX `sh` or standard-library Python), and compatible with Linux, macOS, Codespaces, and Termux.

## 5. Agent-Specific Adapters (Optional)

- **Claude Code hooks:** Wrap existing repo scripts inside thin `PreToolUse`, `PostToolUse`, or `Stop` hook entries; keep config reviewed in version control.
- **Git hooks / CI:** Reuse the same check script in `.githooks/` or CI workflows so human and agent edits pass identical gates.
- **Agents without hook support:** Run the documented verification checklist explicitly at session start and before finishing.

## Anti-Patterns & Common Mistakes
- Putting 5-minute full builds in pre-commit (devs bypass it).
- Silent `|| true` hooks hiding real security failures.

## Worked Example
Hook: `pre-commit` runs fast secret scan + staged lint; fails closed on block; slow E2E stays in CI.

## Verification Checklist
- [ ] Scope, assumptions, and constraints are stated clearly.
- [ ] Changes or recommendations stay minimal, safe, and reversible.
- [ ] Verification reports exact evidence and labels unverified checks honestly.
