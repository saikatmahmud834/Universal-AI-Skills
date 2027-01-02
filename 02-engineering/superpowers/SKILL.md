---
name: "superpowers"
description: "Deliver medium-to-large features with zero drift via Clarify Spec -> Design -> Vertical Plan -> Strict TDD -> Two-Stage Review (Spec + Quality) -> Evidence Gate."
license: "MIT"
---

# Spec-Driven Disciplined Delivery

## When to Use
- Building complete non-trivial features or subsystems where zero requirement drift and high testability matter most.
- When maximum end-to-end engineering rigor is needed beyond quick hotfixes.

## When Not to Use
- Trivial 1-file fixes or urgent hotfixes (use claude-code-master-workflow or surgical-code-repair).

## Purpose
Unite crisp specs, vertical slices, Red-Green-Refactor TDD, and two-stage review (Spec Compliance + Code Quality) into one airtight delivery loop.

## Decision Rules
- **If** Requirements have ambiguity or unstated edge cases -> **Then** Resolve upfront with focused questions BEFORE designing or coding.
- **If** Implementing any planned slice -> **Then** Follow strict TDD: failing test FIRST (Red) -> minimal passing code (Green) -> clean Refactor.
- **If** Reviewing a completed slice -> **Then** Run Two-Stage Review: Stage 1 = Spec Compliance (all requirements built, zero unrequested extras); Stage 2 = Code Quality/Security/Perf.
- **If** Slice grows past one clean reviewable unit -> **Then** Split into smaller vertical checkpoints rather than shipping one unverified mega-diff.

## Workflow
1. 1. Lock Spec & Non-Goals -> 2. Concise Design & Tradeoffs -> 3. Vertical Slice Plan with verify commands.
2. 4. Execute each slice via strict Red-Green-Refactor TDD.
3. 5. Run Stage 1 Spec Review, then Stage 2 Code Quality/Security Review.
4. 6. Run fresh post-edit verification gate and report PASS/FAIL/NOT RUN honestly.

## Output Contract
- **delivery_gates:**
  - Locked Spec & Non-Goals
  - Vertical Slice Plan
  - TDD Red->Green Proof
  - Two-Stage Review Sign-Off
  - Final Verification Report

## Failure Recovery
- **Failure:** Stage 1 Spec Review detects missing requirement or scope creep -> **Recovery:** Fix spec mismatch BEFORE Stage 2 polish to prevent wasted rework.

## Anti-Patterns
- Jumping into code before locking edge cases and non-goals.
- Writing production code first and adding hollow afterthought tests.
- Skipping Spec Compliance check and only reviewing code style.

## Worked Example
- **scenario:** Offline CSV Note Exporter feature.
- **pipeline:** Locked RFC-4180 + Bangla UTF-8 + SAF spec -> Slice 1 TDD pure writer -> Slice 2 TDD SAF launcher -> Stage 1 verified zero extra permissions, Stage 2 verified IO streaming OOM safety -> PASS.

## Auto-Switch Triggers (Load Next Skill When)
- If Running Red-Green-Refactor test steps -> load `tdd`
- If Executing Stage 2 code/security review -> load `code-review`
- If Final post-edit truth gate -> load `verification`

## Verification Checklist
- [ ] Spec, edge cases, and non-goals locked before implementation.
- [ ] Every slice followed Red-Green-Refactor TDD.
- [ ] Both Stage 1 (Spec) and Stage 2 (Quality/Security) reviews passed.
- [ ] Fresh post-edit verification backs completion.
