---
name: "ai-coding-project-setup"
description: "Bootstrap or standardize a repository with a single source of truth (AGENTS.md), verified commands, safety boundaries, and thin tool adapters for all AI coding tools."
license: "MIT"
---

# AI Coding Project Setup

## When to Use
- Bootstrapping a new repository for AI-assisted coding.
- Standardizing an existing repo so Claude Code, Codex, Cursor, Gemini CLI, and Web AIs follow one rulebook.
- Consolidating conflicting AI config files (.cursorrules, CLAUDE.md, copilot-instructions.md).

## When Not to Use
- One-off throwaway scripts with no repository.
- Writing feature implementation plans (use planning or project-planning-handoff).

## Purpose
Establish AGENTS.md as a lean, verified single source of truth so every AI starts accurately with zero guessed commands or context waste.

## Decision Rules
- **If** Multiple conflicting AI config files exist -> **Then** Merge shared rules into root AGENTS.md and reduce tool-specific files to <15-line pointers.
- **If** Monorepo contains distinct tech stacks -> **Then** Keep global rules in root AGENTS.md and put stack commands in scoped subdir AGENTS.md files.
- **If** AGENTS.md exceeds ~120 lines -> **Then** Move deep docs into docs/ and keep root AGENTS.md as a crisp index + command/boundary card.
- **If** Developing on Termux or constrained hardware -> **Then** Document both fast lightweight checks and full CI commands to prevent OOM crashes.

## Workflow
1. Inspect real repo files (build.gradle, package.json, Makefile, .github/workflows/) before writing any command.
2. Write root AGENTS.md with 5 concise blocks: Map, Verified Commands, Conventions, Approval Boundaries, Workflow.
3. Add thin tool adapters pointing to AGENTS.md without duplicating rules.
4. Audit .gitignore to exclude secrets (.env, *.pem, *.keystore), build caches, and local AI scratch files.
5. Verify every command against real config files and explicitly tag unrun commands.

## Output Contract
- **required_artifacts:**
  - Root AGENTS.md (40-120 lines, verified commands, do-not-touch boundaries)
  - Thin tool adapters if needed
  - Clean .gitignore protecting secrets and scratch files

## Failure Recovery
- **Failure:** Cannot execute build commands in current environment -> **Recovery:** Extract exact commands from CI/build configs and mark them [Extracted from CI - not locally run].
- **Failure:** Legacy repo has no automated tests -> **Recovery:** Document reality honestly (no tests yet), add safest lint/compile check, and recommend a first smoke test.

## Anti-Patterns
- Copying 200-line rules across AGENTS.md, CLAUDE.md, and .cursorrules so they immediately drift.
- Guessing build/test flags without reading actual build or CI configs.
- Committing secrets, tokens, or personal absolute paths inside instruction files.
- Writing generic textbook advice instead of repo-specific facts.

## Worked Example
- **scenario:** Setting up AGENTS.md for a Kotlin Android repo used with Claude Code and Termux.
- **artifact:**
  - # AGENTS.md
  - Map: app/src/main (code), app/src/test (JVM unit tests), docs/adr/ (decisions).
  - Commands: Unit: ./gradlew :app:testDebugUnitTest | Lint: ./gradlew :app:lintDebug | Termux fast: ./gradlew :app:compileDebugKotlin --no-daemon
  - Boundaries: Never modify *.keystore, local.properties, or DB migrations without approval.
  - Workflow: Explore -> small plan -> minimal diff -> verify -> report PASS/FAIL/NOT RUN honestly.

## Auto-Switch Triggers (Load Next Skill When)
- If Need automated pre-edit secret guards or formatters -> load `hooks-and-automation`
- If Need to audit repo secrets or git history hygiene -> load `git-repository-security`
- If Ready to kick off first feature implementation -> load `project-planning-handoff`

## Verification Checklist
- [ ] Single source of truth exists in AGENTS.md with zero duplicate rule drift.
- [ ] Every documented command matches real repo/CI config files.
- [ ] Approval boundaries (migrations, deps, deletes, pushes) are explicit.
- [ ] .gitignore excludes secrets, keystores, and local AI state files.
- [ ] Root AGENTS.md stays lean (~40-120 lines).
