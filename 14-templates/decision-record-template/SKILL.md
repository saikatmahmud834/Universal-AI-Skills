---
name: "decision-record-template"
description: "Concise, durable ADR/Decision Record template capturing context, constraints, >=2 compared alternatives, chosen decision, consequences, and revisit triggers for version-controlled engineering or business decisions."
license: "MIT"
---

# Reusable Architecture & Decision Record (ADR) Template

## When to Use
- Recording an irreversible or high-impact technical, product, security, or operational decision permanently in `docs/adr/NNNN-slug.md`.

## When Not to Use
- Trivial reversible choices or deep tradeoff exploration prior to deciding (use reasoning or architecture first).

## Purpose
Preserve the exact 'WHY' behind important decisions so future teammates and AI agents never waste weeks re-debating settled choices or repeating rejected mistakes.

## Decision Rules
- **If** Populating an ADR -> **Then** Keep it <=1 page, record at least 2 real alternatives with honest pros/cons, state both positive AND negative consequences candidly, and lock explicit Status (`Proposed | Accepted | Superseded by ADR-XXXX`).
- **If** A past Accepted ADR is later reversed -> **Then** NEVER silently edit history—mark the old file `Superseded by ADR-NNNN` and create a new numbered ADR explaining what new evidence triggered the change.

## Workflow
1. 1. Assign next sequential ID (`ADR-0001-<slug>.md`) and Status.
2. 2. Fill Context, Constraints & Driving Forces factually.
3. 3. Record Decision + Rationale + Alternatives Rejected (fairly).
4. 4. State Positive/Negative Consequences, Security/Migration Impacts & Revisit Trigger.

## Output Contract
- **template_markdown:**
  - # ADR-NNNN: <Short Decision Title>
  - - **Date:** YYYY-MM-DD | **Status:** Proposed / Accepted / Superseded by ADR-XXXX | **Owner:** <Name>
  - ## Context & Constraints: <facts, requirements, hard limits>
  - ## Decision: <1-3 crisp sentences stating what we will do>
  - ## Alternatives Considered: Option A (pros/cons/why rejected) | Option B (pros/cons/why rejected)
  - ## Consequences: Positive (+) | Trade-offs & Negative (-) | Risks & Mitigations
  - ## Verification & Revisit Trigger: <how we confirm success + exact condition to reopen>

## Failure Recovery
- **Failure:** Decision has major open unknowns blocking acceptance -> **Recovery:** Save with Status `Proposed`, list exact blocking questions + spike owner, and freeze as `Accepted` only once resolved.

## Anti-Patterns
- Writing post-hoc PR fluff pretending the chosen option has zero downsides.
- Omitting rejected alternatives so future devs propose them all over again.
- Silently overwriting old Accepted ADRs instead of superseding cleanly.

## Worked Example
- **scenario:** ADR-0001: Dual-Sync JSON Single Source of Truth.
- **filled:** Status: Accepted | Context: CI quality.yml mandates SKILL.md YAML frontmatter while Web AIs need <=23KB JSON bundles. Decision: Author skill.json as SSoT and generate SKILL.md + bundles-json via scripts/sync_json_skills.py. Tradeoff: Requires running sync script before commit. Revisit: Only if CI & CLI tools natively adopt JSON.

## Auto-Switch Triggers (Load Next Skill When)
- If Evaluating deeper architectural options before freezing ADR -> load `architecture`
- If Managing ADR lifecycle and repo docs -> load `documentation-and-adrs`

## Verification Checklist
- [ ] Status, date, owner, and factual constraints recorded.
- [ ] At least 2 realistic alternatives evaluated honestly.
- [ ] Both positive gains and negative trade-offs documented.
- [ ] Clear revisit trigger included; old ADRs superseded rather than overwritten.
