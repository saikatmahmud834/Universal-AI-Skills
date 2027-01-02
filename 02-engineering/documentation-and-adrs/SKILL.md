---
name: "documentation-and-adrs"
description: "Write durable, low-rot engineering docs, Architecture Decision Records (ADRs), and operational runbooks that capture 'why', contracts, and verified commands."
license: "MIT"
---

# Engineering Documentation & ADRs

## When to Use
- Recording an irreversible or high-impact technical decision as an Architecture Decision Record (ADR).
- Writing or updating developer READMEs, architecture overviews, API contracts, or incident runbooks.

## When Not to Use
- End-user marketing guides, tutorials, or help-center prose (use documentation-writing or technical-writing).
- Documenting trivial local refactors that carry zero lasting architectural tradeoff.

## Purpose
Preserve critical engineering context ('why we chose X over Y') and exact operational truth without creating bloated docs that rot the moment code changes.

## Decision Rules
- **If** A decision affects DB schemas, auth, public APIs, dependencies, or cross-module boundaries -> **Then** Write a numbered ADR (docs/adr/000N-title.md) capturing Context, Options Considered, Decision, and Consequences.
- **If** An earlier ADR is later reversed or replaced -> **Then** Never silently edit history—mark the old ADR 'Superseded by 000M' and create a new ADR explaining what changed.
- **If** Documenting rapidly changing code internals -> **Then** Document stable invariants, module boundaries, and pointers to authoritative source/CI files instead of copying volatile implementation code.
- **If** Writing a setup README or runbook command -> **Then** Verify every command and env var against live repo/CI files; mark unrun steps explicitly.

## Workflow
1. Identify exact audience (new developer, on-call engineer, or AI coding agent) and the 1-2 questions the doc must answer fast.
2. Inspect authoritative code, manifests, and CI configs before writing a single command or diagram.
3. Structure ADRs strictly as: Status | Context | Options Compared | Decision | Consequences | Revisit Trigger.
4. Keep docs concise, scannable, and free of hardcoded secrets or stale line-number references.
5. Update README/index links in the same commit as the code change so docs never lag behind reality.

## Output Contract
- **adr_template_fields:**
  - Title & Date & Status (Proposed | Accepted | Superseded by NNNN)
  - Context & Constraints
  - Options Considered (with concrete tradeoffs)
  - Decision & Rationale
  - Consequences, Risks & Revisit Trigger

## Failure Recovery
- **Failure:** Existing docs contradict the actual codebase -> **Recovery:** Trust live code/CI as ground truth, update the doc in the same PR, and delete obsolete sections instead of piling disclaimers on top.

## Anti-Patterns
- Writing ADRs after the fact that omit rejected alternatives and pretend the chosen path had no downsides.
- Copying large code snippets into READMEs where they silently rot within weeks.
- Silently overwriting an old Accepted ADR instead of superseding it.
- Including real API keys, internal credentials, or unverified commands in runbooks.

## Worked Example
- **scenario:** ADR-0001 for Universal-AI-Skills dual-format JSON sync.
- **adr:**
  - Status: Accepted.
  - Context: Web AIs need <=23KB strict JSON bundles with auto-switch triggers, while GitHub quality.yml requires SKILL.md with YAML frontmatter.
  - Options: (A) Replace SKILL.md with JSON (breaks CI/Claude Code); (B) Single-source skill.json -> auto-generated SKILL.md + bundles-json/*.json.
  - Decision: Option B via scripts/sync_json_skills.py.
  - Consequences: Zero CI breakage and unified editing; contributors run sync_json_skills.py after editing skill.json.

## Auto-Switch Triggers (Load Next Skill When)
- If Designing the architecture choices before documenting them -> load `architecture`
- If Writing user-facing product docs or onboarding guides -> load `documentation-writing`
- If Setting up root AGENTS.md repo rules -> load `ai-coding-project-setup`

## Verification Checklist
- [ ] ADR includes rejected alternatives, honest tradeoffs, and revisit triggers.
- [ ] Every command, path, and env var was verified against live repo files.
- [ ] Superseded decisions preserve history cleanly rather than silently rewriting it.
- [ ] Zero secrets or volatile duplicated code blocks appear in docs.
