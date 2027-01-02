---
name: "technical-spec-template"
description: "Concise, implementation-ready technical design spec / RFC template covering problem, non-goals, architecture & data/API contracts, security/failure modes, migration/rollback, and concrete test plan."
license: "MIT"
---

# Reusable Engineering & Technical Specification Template

## When to Use
- Drafting a pre-implementation engineering design doc, RFC, API/schema contract, or system-change specification for review before coding.

## When Not to Use
- Product user-story PRDs (use product-management) or post-decision 1-page ADRs (use decision-record-template).

## Purpose
Surface edge cases, schema/API contracts, security boundaries, failure modes, and rollback plans on paper BEFORE writing costly code.

## Decision Rules
- **If** Populating Interfaces, Data Models, or Schemas -> **Then** Specify EXACT types, nullability, bounds, units, encodings, defaults, and error codes—zero vague hand-waving ('returns error object').
- **If** Spec modifies persistent storage, auth, or public APIs -> **Then** Require explicit Backward Compatibility, Migration Steps, Security/AuthZ Boundary, and Deterministic Rollback Plan—block approval if omitted.

## Workflow
1. 1. Fill Context, Goals & Explicit Non-Goals.
2. 2. Define Architecture, Data Model & Exact Interface/Error Contracts.
3. 3. Detail Security/Privacy Boundaries, Failure Modes, Performance/Scale Targets & Observability.
4. 4. Specify Migration, Staged Rollout, Rollback & Concrete Test/Verification Matrix.
5. 5. List Open Questions & Sign-Off Owners before coding.

## Output Contract
- **template_markdown:**
  - # Technical Spec / RFC: <Feature or System Change>
  - - **Author:** <name> | **Status:** Draft / In Review / Approved | **Target Version:** <ver>
  - ## 1. Problem, Goals & Explicit Non-Goals
  - ## 2. Proposed Architecture & Data Flow (Modules, Ownership, Alternatives Considered)
  - ## 3. Exact Contracts (Data Schema | API/CLI Signatures | Types, Bounds & Error Codes)
  - ## 4. Security, Privacy, Failure Modes & Performance Budgets
  - ## 5. Migration, Rollout & Deterministic Rollback Plan
  - ## 6. Verification & Test Matrix (Unit | Integration | Security | Monitoring)
  - ## 7. Open Questions & Sign-Off

## Failure Recovery
- **Failure:** Spec turns into a 25-page unread novel delaying implementation -> **Recovery:** Cut prose repetition down to 2-4 crisp pages anchored by exact schema/API tables, failure matrix, and verification commands.

## Anti-Patterns
- Writing happy-path architecture diagrams while omitting error codes, retries, security, and rollback.
- Leaving ambiguous types/units ('timeout: fast', 'payload: json').
- Skipping Alternatives Considered or Open Questions.

## Worked Example
- **scenario:** Mini Tech Spec for `bundles-json/` Dual-Sync Pipeline.
- **filled:** Goals: Deterministic `skill.json -> SKILL.md + <=23KB bundles-json/*.json`. Non-Goals: Do not break YAML frontmatter CI. Contract: 16 required UTF-8 keys; hard fail-closed exit !=0 if any bundle >23,000B or duplicate ID. Rollback: pure git revert on feature branch. Verify: `sync_json_skills.py` + `build_bundles.py` + `quality.yml` parity.

## Auto-Switch Triggers (Load Next Skill When)
- If Designing underlying module boundaries and tradeoffs -> load `architecture`
- If Writing precise normative API documentation -> load `technical-writing`

## Verification Checklist
- [ ] Goals, Non-Goals, and exact typed data/API/error contracts defined.
- [ ] Security boundaries, failure modes, and performance budgets covered.
- [ ] Backward compatibility, migration, and rollback steps specified.
- [ ] Concrete test/verification matrix and sign-off owners included.
