---
name: ai-coding-project-setup
description: Prepare any new or existing repository for reliable AI coding agent collaboration using AGENTS.md, thin tool adapters, verification commands, secret hygiene, and lightweight handoff structure.
---

# AI Coding Project Setup

## Purpose

Make a repository predictable, safe, and easy for any AI coding agent (and human collaborator) to understand, edit, and verify—without bloating the repo with tool-specific boilerplate or fragile setup scripts.

## 1. Establish a Single Source of Truth

Create a concise root `AGENTS.md` (aim for under 150–200 lines) containing:
- **Project purpose** (2–3 sentences).
- **Repository map** (top-level directories and what belongs where).
- **Exact commands** to install, build, test, lint, and verify.
- **Coding & commit conventions** (style, naming, branch policy).
- **Security boundaries** (files never to touch, secrets policy, confirmation rules).
- **Out-of-scope / known gotchas** (prevent repeated agent mistakes).

Keep instructions concrete and verifiable; move deep guides or specs into separate docs referenced by path instead of dumping everything into `AGENTS.md`.

## 2. Add Thin Tool Adapters (Only If Needed)

- If you use Claude Code, add a short `CLAUDE.md` that references `AGENTS.md` and lists only Claude-specific preferences.
- Do not duplicate full rules across multiple tool files (`CLAUDE.md`, `.cursorrules`, etc.)—drift causes contradictory agent behavior.

## 3. Baseline Security and Git Hygiene

- Add or verify `.gitignore` blocks secrets and junk: `.env`, `.env.*`, `*.jks`, `*.keystore`, `*.pem`, `*.key`, `google-services.json`, `__pycache__/`, `node_modules/`, temp/editor files.
- Ensure a clear root `LICENSE` exists before importing or publishing code.
- Maintain a `SOURCES.md` (or sidecar `SOURCE.md` files) when reusing external code, skills, templates, or datasets.

## 4. Verification and Quality Gates

Provide at least one fast, reproducible verification path an agent can run without guessing:
- Unit/smoke tests or schema/link validation.
- Formatter/linter check.
- Secret pattern check before commits.
- Document which checks run on mobile/Termux vs desktop/CI if resource requirements differ.

## 5. Lightweight Planning and Handoff Files

For ongoing multi-session projects, maintain a clean workspace structure (for example `docs/` or root Markdown files):
- Active task plan / milestone checklist
- Architecture Decision Records (ADRs) for important technical choices
- Current handoff note (what changed, what is verified, what is next, known blockers)

Keep temporary scratch plans out of git history if they are purely ephemeral, or clearly mark their status.

## 6. Setup Checklist

- [ ] `AGENTS.md` created and concise
- [ ] Repo map & exact verify commands tested once
- [ ] `.gitignore` covers secrets & keystores
- [ ] Root `LICENSE` verified
- [ ] Thin adapter files point to `AGENTS.md` (no duplicated rulebooks)
- [ ] Mobile/Termux & Codespaces compatibility noted
- [ ] Clean initial commit verified with `git status`
