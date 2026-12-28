---
name: documentation-and-adrs
description: Manage technical documentation and Architecture Decision Records (ADRs) as living engineering artifacts synchronized with code changes, PRs, migrations, and deprecation workflows.
---

# Documentation and ADRs

## Scope & Disambiguation
- **Use this skill for:** Engineering Architecture Decision Records (ADRs), system design trade-offs, and technical debt/constraint records.
- **Do not confuse with / See also:** `07-writing/documentation-writing` (reader-friendly user guides/API prose) or `14-templates/documentation-template` (blank fill-in skeleton).

## Purpose

Keep engineering decisions and technical docs accurate, searchable, and tied directly to code changes so future humans and AI agents understand **why** the system works the way it does. Pair prose craft with `07-writing/documentation-writing` and reuse `14-templates/decision-record-template` for formatting.

## 1. What Deserves an ADR

Write a short ADR when a decision:
- Is costly or hard to reverse (database engine, auth model, module boundaries, API versioning).
- Introduces a major dependency, protocol, or cross-repo convention.
- Resolves a serious trade-off where future readers might otherwise ask *"why didn't they just do X?"*

Skip ADRs for routine, easily reversible implementation details.

## 2. ADR Lifecycle

- Store numbered records in a consistent directory (e.g., `docs/adr/0001-short-title.md`).
- Use clear statuses: `Proposed` -> `Accepted` -> `Deprecated` or `Superseded by ADR-XXXX`.
- Never silently rewrite history in an accepted ADR to hide old rationale; write a new ADR and cross-link both.
- Include: **Context**, **Decision**, **Options Considered**, **Consequences (positive & negative)**, and **Verification / Review Trigger**.

## 3. Keeping Documentation Synchronized with Code

- Update docs in the **same commit or PR** as behavior, config, API, CLI flag, or setup changes.
- Reference exact source-of-truth files or commands instead of copying large code blocks that go stale.
- Clearly distinguish **verified current behavior** from **planned/experimental features**.
- Remove or clearly label deprecated guides and link to their replacements.

## 4. Minimum Engineering Doc Set

Keep documentation lean and navigable:
- `README.md` — What it is, quick start, verified commands, links to deeper docs.
- `AGENTS.md` — Concise AI agent rules & repo map (if using coding agents).
- `docs/adr/` — Key architectural decisions.
- Operational runbooks — Only for failure recovery, release, or rollback procedures that actually occur.

## Anti-Patterns & Common Mistakes
- Rewriting old accepted ADRs silently instead of superseding.
- Recording only the winner without rejected alternatives.

## Worked Example
ADR-004: `Accepted | Context: sync webhook timeouts -> Choice: queue + retry -> Rejected: long HTTP poll -> Cost: eventual consistency.`

## 5. Review Checklist

- [ ] Every command/path in the doc was verified to exist
- [ ] New significant trade-off has an ADR (using `14-templates/decision-record-template` if helpful)
- [ ] Superseded docs/ADRs point cleanly to their replacement
- [ ] No secrets, private URLs, or personal tokens in docs
