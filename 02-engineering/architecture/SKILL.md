---
name: "architecture"
description: "Design modular, evolvable software boundaries with deep modules, narrow interfaces, explicit tradeoffs, failure modes, and reversibility-first decisions."
license: "MIT"
---

# Software Architecture & System Design

## When to Use
- Designing a new system, service, module boundary, data flow, or API contract.
- Evaluating major structural changes, scaling bottlenecks, or build-vs-buy tradeoffs.

## When Not to Use
- Localized single-file bugfixes (use surgical-code-repair).
- Behavior-preserving local cleanup inside one module (use refactoring).

## Purpose
Prevent accidental complexity and irreversible lock-in by designing deep cohesive modules with narrow contracts, measured tradeoffs, and explicit failure boundaries.

## Decision Rules
- **If** A design decision is hard to reverse (DB schema, public API, auth model, storage layout) -> **Then** Compare >=2 concrete options with tradeoffs and record the final choice as an ADR before coding.
- **If** Tempted to split into microservices, queues, or generic plugin frameworks early -> **Then** Default to a clean modular monolith with clear internal interfaces unless measured load or team boundaries require distribution.
- **If** Two modules constantly change together for the same feature -> **Then** Merge or redraw the boundary—that is a leaky thin-module split.
- **If** Integrating external APIs, storage, or untrusted inputs -> **Then** Define explicit timeouts, retry bounds, idempotency keys, and trust-boundary validation upfront.

## Workflow
1. Clarify functional goals, scale/latency/cost constraints, security boundaries, and explicit non-goals.
2. Inspect existing codebase architecture and constraints before proposing new patterns.
3. Define cohesive module boundaries (deep implementation, narrow interface) and data ownership.
4. Map happy path plus failure modes (partial failures, timeouts, concurrency, rollback/migration).
5. Compare top 2-3 viable designs honestly, pick the simplest evolvable option, and document key tradeoffs.

## Output Contract
- **design_brief_fields:**
  - Context, Constraints & Non-Goals
  - Component / Module Boundaries & Data Ownership
  - Options Compared & Why Chosen (Reversibility + Tradeoffs)
  - Failure Modes, Security Boundaries & Rollback Strategy

## Failure Recovery
- **Failure:** Architecture proves overly rigid during early implementation -> **Recovery:** Stop and simplify the boundary immediately during the walking-skeleton slice before dependents pile onto the wrong abstraction.

## Anti-Patterns
- Resume-driven overengineering (Kafka/microservices for low-traffic single-team apps).
- Thin-module fragmentation where one logical task requires touching 12 pass-through files.
- Designing happy-path diagrams while ignoring partial failures, migrations, and rollback.
- Introducing unverified dependencies or frameworks that contradict existing repo conventions.

## Worked Example
- **scenario:** Supporting both Web AI JSON bundles and CI-validated SKILL.md in Universal-AI-Skills.
- **decision:**
  - Boundary: skill.json is the single source of truth; scripts/sync_json_skills.py owns deterministic rendering to SKILL.md and <=23KB bundles-json/*.json.
  - Tradeoff: Slight build step added in exchange for zero manual drift and 100% CI backward compatibility.
  - Failure Mode: Oversized skill (>23KB) fails fast with explicit error rather than silently truncating.

## Auto-Switch Triggers (Load Next Skill When)
- If Recording an irreversible architecture choice permanently -> load `documentation-and-adrs`
- If Modeling entities, invariants, and state machines -> load `domain-modeling`
- If Converting approved architecture into vertical milestones -> load `planning`

## Verification Checklist
- [ ] Problem constraints, scale targets, and non-goals are explicit.
- [ ] Simpler alternatives were honestly evaluated before adding complexity.
- [ ] Module boundaries own clear data with narrow interfaces.
- [ ] Failure modes, security trust boundaries, and migration/rollback paths are covered.
