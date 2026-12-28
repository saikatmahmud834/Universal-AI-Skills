---
name: codebase-exploration-mapping
description: Systematically explore and map unfamiliar or large repositories to locate entry points, architecture boundaries, data flows, test suites, and change-risk hotspots before editing code.
---

# Codebase Exploration and Mapping

## When to Use
When onboarding to an unfamiliar repo to map entrypoints, dependencies, build/test cmds, and risky files.

## Purpose

Build an accurate mental and written map of an unfamiliar codebase quickly using minimal context, so changes target the right modules without breaking hidden dependencies.

## 1. Top-Down Reconnaissance

1. **Root inventory:** Check directory structure (`ls`, `find -maxdepth 2`), `README`, `AGENTS.md`, package manifests, build files, and CI configs.
2. **Entry points:** Locate executables, CLI handlers, HTTP routes, app launchers, background workers, or library exports.
3. **Runtime & tooling:** Note language versions, package managers, test commands, linters, and environment requirements.
4. **Git history signal:** Scan recent commits (`git log -n 20 --oneline`) to see active areas, conventions, and churn hotspots.

## 2. Targeted Tracing (Not Full Reads)

- Search symbols and call sites with fast text/code search (`rg`/`grep`) before opening full files.
- Trace **one concrete flow end-to-end** (e.g., request -> validation -> service -> persistence -> response) rather than reading files alphabetically.
- Read existing tests alongside implementation files—tests often reveal intended contracts and edge cases faster than docs.
- Skip generated directories, lockfiles, vendored dependencies, and build artifacts unless investigating them specifically.

## 3. Producing a Repo Map

Capture a concise map (under ~100 lines) containing:
- **Core directories** and single-sentence responsibilities.
- **Key entry points & critical flows.**
- **Shared utilities / boundary contracts** (APIs, schemas, events).
- **Test & verification commands** (fast unit vs slow integration).
- **High-risk zones** (auth, billing, migrations, concurrency, public APIs, legacy code without tests).
- **Open unknowns** requiring human confirmation or deeper tracing.

## 4. Safety and Accuracy Rules

- Mark inferred behavior clearly vs behavior confirmed directly in code or tests.
- Never assume docs or comments match current code—verify against executable paths.
- Avoid making code edits during exploration unless explicitly requested.

## 5. Mobile / Termux Tips

- Use `find . -maxdepth 3 -not -path './.git/*'` and `rg -n` to keep output small and memory usage low.
- For very large repos, map only the relevant subsystem instead of the entire monorepo.

## Anti-Patterns & Common Mistakes
- Editing files before locating callers and existing tests.
- Guessing architecture from folder names without opening code.

## Worked Example
Map: `src/index.ts -> router -> orderService -> db/orders.sql`; tests: `npm test`; risk: raw SQL in `legacy/report.js`.

## Verification Checklist
- [ ] Scope, assumptions, and constraints are stated clearly.
- [ ] Changes or recommendations stay minimal, safe, and reversible.
- [ ] Verification reports exact evidence and labels unverified checks honestly.
