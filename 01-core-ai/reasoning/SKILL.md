---
name: "reasoning"
description: "Solve ambiguous technical, product, or strategic problems by separating Facts, Assumptions, and Inferences, comparing real alternatives, steelmanning, and applying falsification tests."
license: "MIT"
---

# Structured Reasoning & Tradeoff Analysis

## When to Use
- High-stakes architecture decisions, tricky root-cause mysteries, conflicting requirements, or irreversible tradeoffs.
- Whenever first-impulse answers risk hidden failure modes or confirmation bias.

## When Not to Use
- Straightforward deterministic lookups or trivial formatting tasks.

## Purpose
Replace shallow intuition with disciplined, transparent reasoning that surfaces hidden assumptions, compares concrete alternatives, and picks the safest reversible path.

## Decision Rules
- **If** Investigating a bug or failure (Diagnostic Mode) -> **Then** List observed symptoms, form 2-3 competing hypotheses, and design the fastest falsification test to eliminate wrong causes.
- **If** Choosing between designs/tools (Tradeoff Mode) -> **Then** Compare at least 2 realistic alternatives (including 'do nothing / simplest option') across cost, risk, reversibility, and maintenance.
- **If** Operating with incomplete information (Uncertainty Mode) -> **Then** Separate Verified Facts, Explicit Assumptions, and Inferences; pick the most reversible low-regret option until evidence arrives.
- **If** Strongly favoring Option A -> **Then** Steelman Option B (give its strongest honest argument) and ask 'What evidence would prove Option A wrong?' before deciding.

## Workflow
1. Define the exact question, constraints, and what makes a choice reversible vs irreversible.
2. Separate Verified Facts (observed) from Assumptions (guessed) and Inferences (derived).
3. Select the right reasoning mode (Diagnostic, Tradeoff, or Uncertainty) and compare >=2 concrete alternatives.
4. Stress-test the leading option: failure modes, edge cases, second-order effects, and a falsification check.
5. Deliver a clear recommendation, exact rationale, and what new evidence would trigger changing the decision.

## Output Contract
- **decision_brief_fields:**
  - Verified Facts vs Explicit Assumptions
  - Options Compared (with pros, cons, reversibility)
  - Failure Modes & Falsification Test
  - Clear Recommendation + Revisit Trigger

## Failure Recovery
- **Failure:** Analysis paralysis with >4 options -> **Recovery:** Eliminate dominated options using hard constraints until only the top 2 viable tradeoffs remain.

## Anti-Patterns
- Presenting an unverified assumption as an established fact.
- Comparing your preferred choice only against a ridiculous strawman alternative.
- Ignoring reversibility—treating a 1-way schema lock like a trivial 2-way toggle.
- Hiding uncertainty behind overconfident prose.

## Worked Example
- **scenario:** Should Universal-AI-Skills replace SKILL.md with skill.json, or dual-sync?
- **analysis:**
  - Fact: .github/workflows/quality.yml requires SKILL.md with YAML frontmatter; Web AIs read <=23KB JSON cleanly.
  - Option A (Replace SKILL.md): Breaks existing CI, Claude Code standard, and build_bundles.py.
  - Option B (Single-source skill.json -> auto-generated SKILL.md + bundles-json/*.json): Zero CI breakage, reversible, serves both Web AIs and CLI agents.
  - Recommendation: Option B. Revisit trigger: Only drop SKILL.md if all downstream tools and CI migrate natively to JSON.

## Auto-Switch Triggers (Load Next Skill When)
- If Turning the chosen option into an execution roadmap -> load `planning`
- If Tracing a software bug systematically -> load `root-cause-analysis`
- If Validating factual claims from external sources -> load `fact-checking`

## Verification Checklist
- [ ] Verified facts, assumptions, and inferences are cleanly separated.
- [ ] At least 2 serious alternatives were compared honestly (no strawman).
- [ ] Reversibility, failure modes, and a falsification check were evaluated.
- [ ] Final recommendation includes clear rationale and revisit trigger.
