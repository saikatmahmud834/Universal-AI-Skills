---
name: "evidence-based-decision-making"
description: "Make transparent, high-quality choices under uncertainty by weighing evidence strength, quantifying tradeoffs, checking 1-way vs 2-way reversibility, and setting kill/revisit criteria."
license: "MIT"
---

# Evidence-Based Decision Making

## When to Use
- Selecting among competing strategies, tools, vendors, product bets, or policy paths when evidence is mixed or stakes are high.
- Preventing gut-feel bias, sunk-cost fallacy, or hype-driven choices.

## When Not to Use
- Gathering raw background facts before options exist (use deep-research) or daily personal task sorting (use prioritization-planning).

## Purpose
Connect verified evidence directly to decision criteria, reversibility, pre-mortem risks, and measurable revisit triggers.

## Decision Rules
- **If** Comparing a 1-way irreversible choice vs a 2-way reversible choice -> **Then** Move fast on reversible 2-way bets; demand strong primary evidence, small pilots, and downside caps on irreversible 1-way bets.
- **If** Evidence is weak or conflicting -> **Then** Design the cheapest fast pilot/experiment that resolves the biggest uncertainty instead of guessing blind.
- **If** Using a weighted decision matrix -> **Then** Lock weights and dealbreakers BEFORE scoring options so math isn't rigged for a favorite.
- **If** Finalizing any major recommendation -> **Then** Attach explicit Success Metrics AND Kill/Revisit Triggers ('If X has not occurred by Day 30, switch to Option B').

## Workflow
1. 1. Frame Decision: Choice, constraints, dealbreakers, and 1-way vs 2-way reversibility.
2. 2. Grade Evidence: Separate Hard Primary Evidence, Proxy Signals, and Explicit Assumptions.
3. 3. Compare >=2 Realistic Options (including Status Quo / Small Pilot) across upside, cost, risk, effort.
4. 4. Pre-Mortem Check: Assume failure 6 months out -> list top cause -> add mitigation.
5. 5. Recommend & Set Review Trigger: Clear pick, rationale, confidence, and revisit date/metric.

## Output Contract
- **decision_memo:**
  - Decision, Constraints & Reversibility
  - Evidence Quality (Verified vs Assumed)
  - Options Comparison Table
  - Recommendation, Pre-Mortem & Revisit Trigger

## Failure Recovery
- **Failure:** Post-launch evidence contradicts the chosen path -> **Recovery:** Honor the pre-set revisit trigger without sunk-cost ego—log the lesson and pivot cleanly.

## Anti-Patterns
- Cherry-picking data after picking a favorite option.
- Equating anecdotes or loud opinions with controlled evidence.
- Omitting status-quo cost or revisit/kill triggers.

## Worked Example
- **scenario:** Cloud Video API vs Local GPU pipeline for a new YouTube channel.
- **decision:** 2-way door -> Start with Cloud API for first 5 videos to validate audience retention first; Revisit Trigger: if API spend exceeds $120/mo for 2 months, migrate core B-roll to local pipeline.

## Auto-Switch Triggers (Load Next Skill When)
- If Applying structured reasoning modes and falsification checks -> load `reasoning`
- If Generating causal proof via controlled A/B tests -> load `experimentation-ab-testing`

## Verification Checklist
- [ ] Constraints, dealbreakers, and 1-way vs 2-way reversibility locked upfront.
- [ ] Verified evidence cleanly separated from weak proxies and assumptions.
- [ ] At least 2 serious options plus status quo/pilot compared honestly.
- [ ] Pre-mortem mitigations and concrete revisit/kill triggers attached.
