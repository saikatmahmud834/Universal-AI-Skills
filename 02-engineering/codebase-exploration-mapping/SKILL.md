---
name: "codebase-exploration-mapping"
description: "Map an unfamiliar repository rapidly and accurately using top-down progressive search (manifests -> entry points -> data flows -> tests) without blowing context."
license: "MIT"
---

# Codebase Exploration & Architecture Mapping

## When to Use
- Entering an unfamiliar repository or module before planning, debugging, or refactoring.
- Tracing where a feature, API endpoint, UI screen, or background job lives end-to-end.

## When Not to Use
- When you already know the exact 1-2 target files to edit (read them directly).

## Purpose
Build a verified, low-token mental map of repo structure, entry points, contracts, and test commands so subsequent edits never miss callers or break conventions.

## Decision Rules
- **If** Entering a brand-new repo -> **Then** Read root directory, manifests (package.json/build.gradle/pyproject.toml), README/AGENTS.md, and .github/workflows/ first—never dump whole source trees.
- **If** Tracing a specific feature or bug -> **Then** Anchor on one concrete symbol, route, UI string, or error message via targeted grep/ripgrep, then follow callers and callees 1-2 hops.
- **If** Naming looks misleading or legacy folders exist -> **Then** Verify which paths are actually wired into entry points/build scripts instead of guessing from folder names.

## Workflow
1. 1. Macro Scan: List top-level directories, build/dependency manifests, and CI workflows to identify stack, modules, and real commands.
2. 2. Entry-Point Trace: Locate main entry points (routes, Activities, CLI commands, workers, DB schemas).
3. 3. Targeted Symbol Search: Use exact search to trace the requested feature across layers (UI -> service/domain -> storage/API -> tests).
4. 4. Convention Check: Note naming, error handling, state patterns, and test frameworks already used.
5. 5. Output Compact Map: Produce a verified file map marking read files vs unread areas.

## Output Contract
- **repo_map_fields:**
  - Stack, Build & Verified CI/Test Commands
  - Key Directories & Entry Points
  - End-to-End Trace for Target Feature (exact file:symbol hops)
  - Observed Conventions, Constraints & Uninspected Areas

## Failure Recovery
- **Failure:** Repository is massive with thousands of files -> **Recovery:** Scope search strictly to the relevant package/module and ignore generated/vendor/build directories.

## Anti-Patterns
- Reading dozens of unrelated files randomly and flooding the context window.
- Guessing architecture or file paths from folder names without opening entry points.
- Ignoring .github/workflows/ and missing mandatory CI checks or linters.

## Worked Example
- **scenario:** Mapping Universal-AI-Skills before adding JSON skills.
- **map:**
  - Stack: Python 3.11+ stdlib scripts + Markdown skills across domain dirs.
  - CI Gates (.github/workflows/quality.yml): Requires valid YAML frontmatter (name+description) in every SKILL.md, SKILL-INDEX.md parity, and gitleaks pass.
  - Bundle Builder (scripts/build_bundles.py): Packs <=23KB bundles using scripts/license-allowlist.json.
  - Next Action: Preserve SKILL.md + frontmatter via sync script so CI stays 100% green.

## Auto-Switch Triggers (Load Next Skill When)
- If Map is clear and ready to break work into steps -> load `planning`
- If Found a bug location and need live triage -> load `debugging`
- If Need to change symbols safely across many mapped files -> load `multi-file-code-editing`

## Verification Checklist
- [ ] Manifests, CI workflows, and entry points were inspected directly.
- [ ] Every cited file path and symbol was verified (zero guessed paths).
- [ ] Observed repo conventions and test commands are documented.
- [ ] Unexplored modules are explicitly marked rather than assumed.
