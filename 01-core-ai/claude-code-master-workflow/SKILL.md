---
name: claude-code-master-workflow
description: End-to-end master workflow for AI coding agents covering session setup, explore-plan-execute-verify loops, context discipline, safety gates, and handoff. Claude Code features are isolated as an optional adapter so the core workflow stays universal.
---

# Claude Code Master Workflow

## When to Use
When running disciplined AI coding loops: inspect repo, plan, edit minimally, verify with real cmds, summarize diffs.

## Purpose

Provide a disciplined, repeatable end-to-end workflow for AI-assisted software development. The core rules apply to every coding agent (CLI, IDE, web, or mobile/Termux). Tool-specific commands, hooks, and sub-agents live exclusively inside the adapter section at the end.

## 1. Session Start Protocol

- Confirm the repository root, active branch, and clean/dirty `git status` before making changes.
- Read the project's instruction file (`AGENTS.md`, or tool adapter such as `CLAUDE.md`) and any active task plan.
- Identify available build, test, lint, and type-check commands before editing code.
- Clarify the goal, constraints, out-of-scope items, and definition of done.
- Do not start editing if requirements conflict or a destructive action is ambiguous.

## 2. The Core Execution Loop

1. **Explore:** Read only the files relevant to the task. Trace entry points, callers, tests, and config before forming conclusions.
2. **Plan:** For non-trivial changes (more than 1–2 files or architectural risk), write a short, verifiable plan with steps, affected files, and test strategy.
3. **Execute Incrementally:** Apply minimal, scoped changes aligned with existing repository conventions. Avoid unrelated refactors.
4. **Verify:** Run the narrowest relevant test/check first, then broader validation before concluding. Never claim a test passed unless it actually ran and succeeded.
5. **Review Diff:** Inspect `git diff` for stray files, debug logs, accidental rewrites, or hardcoded secrets.
6. **Summarize / Handoff:** Report exact changes, verification results, remaining risks, and the next concrete step.

## 3. Context and Scope Discipline

- Load files on demand instead of pasting entire directories into context.
- Keep session notes, decisions, and pending steps in durable Markdown files for long tasks (pair with `01-core-ai/project-planning-handoff`).
- Reset or summarize context after finishing a major milestone so stale assumptions do not leak into the next task.
- Prefer one clear task per session; split large migrations into checkpointed commits.

## Anti-Patterns & Common Mistakes
- Editing files blindly from memory without reading them.
- Claiming tests passed when no command was executed.

## Worked Example
Loop: read target files -> confirm plan -> smallest patch -> run tests -> report `pass/fail/unverified` honestly.

## 4. Safety and Permission Gates

Require explicit human confirmation before:
- Deleting files, rewriting git history, force-pushing, or modifying production branches.
- Installing new third-party dependencies or running uninspected scripts from external sources.
- Accessing or transmitting secrets, tokens, keystores (`.jks`/`.keystore`), `.env`, or SSH keys.
- Performing network mutations (deployments, API writes, PR merges, or external messages).

## 5. Failure Recovery

- When a fix fails twice for the same reason, stop patching blindly and switch to root-cause analysis (`02-engineering/root-cause-analysis`).
- Roll back or isolate failed experiments rather than layering speculative fixes.
- Record dead ends briefly so the next iteration does not repeat them.

## 6. Agent-Specific Adapters (Optional)

### Claude Code Adapter
- Use a concise `CLAUDE.md` that points to `AGENTS.md` (single source of truth) plus Claude-only preferences.
- Use Plan Mode before large refactors or ambiguous feature work.
- Use sub-agents only for independent exploration, review, or parallel read-only checks.
- Keep custom slash commands and hooks minimal and version-controlled; never depend on undocumented flags.

### Other Agents Adapter (Codex, Gemini, Cursor, CLI/Termux)
- Place universal repository rules in `AGENTS.md` so multiple agents share identical conventions.
- When sub-agents or plan modes are unavailable, perform the same Explore -> Plan -> Execute -> Verify stages sequentially in a single session.
- On mobile/Termux environments, prefer pure-CLI, low-memory verification checks and shallow git operations.

## Verification Checklist
- [ ] Scope, assumptions, and constraints are stated clearly.
- [ ] Changes or recommendations stay minimal, safe, and reversible.
- [ ] Verification reports exact evidence and labels unverified checks honestly.
