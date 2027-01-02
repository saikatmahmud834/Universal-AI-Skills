---
name: "decision-making-frameworks"
description: "Cut through indecision and cognitive bias cleanly using 1-way vs 2-way door triage, pre-mortems, weighted criteria matrices, expected-value/regret framing, and explicit decision logs."
license: "MIT"
---

# Structured Decision-Making Frameworks

## When to Use
- Making important career, personal, technical, or team choices under ambiguity when pros/cons feel tangled.
- Choosing the right lightweight mental model without falling into analysis paralysis.

## When Not to Use
- Deep statistical/A/B evidence evaluation (use evidence-based-decision-making) or corporate competitive positioning (use business-strategy).

## Purpose
Convert messy dilemmas into fast, high-conviction, bias-checked decisions with clear accountability and revisit triggers.

## Decision Rules
- **If** Classifying decision stakes (Bezos 1-Way vs 2-Way Door) -> **Then** Reversible 2-Way Door (easy to undo) -> decide fast at ~70% info and learn by doing; Irreversible 1-Way Door (high cost to undo) -> slow down, gather disconfirming proof, run a Pre-Mortem, and cap downside.
- **If** Choosing a framework -> **Then** Pick STRICTLY ONE tool that fits: Multiple criteria -> Weighted Matrix (lock weights BEFORE scoring); Risk anxiety -> Pre-Mortem ('Assume it failed 6 months from now—why?'); Long-term career/life choice -> Regret Minimization + 10-10-10 (10 days / 10 months / 10 years).
- **If** Stuck between two nearly tied options for days -> **Then** Set a hard decision deadline + pick the option with HIGHER LEARNING/REVERSIBILITY VALUE—indecision itself is a hidden default choice.
- **If** Finalizing a significant choice -> **Then** Write a 5-line Decision Log (Date | Options | Key Assumptions | Why Chosen | Revisit Trigger) so you learn from process quality, not hindsight luck.

## Workflow
1. 1. State Exact Decision, Deadline & Reversibility (1-Way vs 2-Way).
2. 2. Surface Top 2-3 Real Options (always include Status Quo / Small Test).
3. 3. Apply ONE Matching Framework + Check Top Bias (sunk cost, status quo, optimism).
4. 4. Run 2-Minute Pre-Mortem & Downside Cap.
5. 5. Decide, Assign Next Action & Log Revisit Trigger.

## Output Contract
- **decision_card:**
  - Decision & 1-Way vs 2-Way Classification
  - Options Compared (Criteria/Tradeoffs)
  - Pre-Mortem Risk + Mitigation
  - Final Pick, Next Action & Revisit Trigger

## Failure Recovery
- **Failure:** Gathering endless extra info without making progress (analysis paralysis) -> **Recovery:** Ask 'What SINGLE missing fact would actually change my pick?'—if none exists, decide now and execute.

## Anti-Patterns
- Spending 2 weeks agonizing over a reversible 2-way door.
- Rigging weighted scores afterward to justify an emotional preference.
- Using 4 overlapping frameworks at once or never logging assumptions.

## Worked Example
- **scenario:** Should a solo dev quit job now vs validate app part-time for 90 days?
- **card:** Quitting immediately = 1-Way high-regret door; 90-day part-time validation = 2-Way door preserving runway. Pick: 90-day part-time sprint with pre-set quit trigger ($X stable MRR + 6m emergency fund).

## Auto-Switch Triggers (Load Next Skill When)
- If Evaluating complex technical tradeoffs with falsification tests -> load `reasoning`
- If Converting the chosen path into concrete execution milestones -> load `goal-setting-execution`

## Verification Checklist
- [ ] Reversibility (1-way vs 2-way) explicitly classified.
- [ ] At least 2 realistic options plus status quo/test compared fairly.
- [ ] Pre-mortem and cognitive-bias check applied.
- [ ] Concrete next step and revisit trigger logged.
