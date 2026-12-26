---
name: decision-making-frameworks
description: "Make clearer, faster decisions using reversibility tiers, weighted criteria, opportunity cost checks, pre-mortems, and concise decision logs."
---

# Decision-Making Frameworks

Use this skill when comparing complex options, resolving tradeoffs or uncertainty, breaking analysis paralysis, auditing high-stakes choices, or documenting decisions so they remain understandable later.

## Core Principles

- **Match decision rigor to reversibility:** Move fast on reversible choices; slow down and scrutinize irreversible or high-blast-radius ones.
- **Always compare against the real alternative:** Include "do nothing / wait" and opportunity cost, not just competing shiny options.
- **Expose hidden assumptions:** Weak decisions usually fail from untested assumptions, not arithmetic errors.
- **Document *why*, not just *what*:** Future you needs the reasoning and tradeoffs, especially when conditions shift.

## Step-by-Step Workflow

### 1. Classify Decision Type & Speed
- **Type 2 (Reversible / Low cost to undo):** Decide with ~70% confidence, set a quick checkpoint, and learn from reality.
- **Type 1 (Hard to reverse / High blast radius):** Gather targeted evidence, seek disconfirming views, run a pre-mortem, and document criteria before deciding.

Define the **decision deadline** and the **exact decision owner**.

### 2. Frame the Decision & Real Options
State in 1–2 sentences:
- What problem must be solved now?
- What happens if we do nothing or wait?
- List **3–4 realistic options** (avoid false binary "Option A vs nothing" framing when a staged pilot or hybrid exists).

### 3. Evaluate Using Weighted Criteria
When options have competing tradeoffs:
1. Pick **3–6 decision criteria** that genuinely matter (e.g., correctness, cost, speed, maintainability, risk, security, user value).
2. Assign weights before scoring so you don't reverse-engineer the winner.
3. Score each option honestly with **evidence/reasoning**, noting high-uncertainty cells.
4. Highlight **deal-breakers (hard constraints)** separately—a high total score cannot override a security, legal, or safety violation.

### 4. Run a Quick Pre-Mortem (For Important Decisions)
Ask: *"Assume it is 6 months later and this decision failed badly. What are the 3 most plausible reasons?"*
For each serious failure mode, add:
- A cheap test/prototype to validate early, OR
- A concrete mitigation, OR
- A **kill/revisit trigger** (specific signal that prompts changing course).

### 5. Guard Against Common Biases
Pause briefly to check for:
- **Sunk-cost fallacy:** Would I choose this option fresh today with zero prior investment?
- **Confirmation bias:** What is the strongest argument *against* my preferred option?
- **Scope/optimism bias:** Are costs and timelines doubled safely against realistic history?
- **Analysis paralysis:** Will extra research actually change the choice, or only delay discomfort?

### 6. Record a Short Decision Log
Capture:
- Decision made, date, and owner
- Options considered & brief rationale
- Key assumptions, risks, and tradeoffs accepted
- Review date or condition that would trigger revisiting

## Common Pitfalls

- Spending days agonizing over trivial, easily reversible choices.
- Comparing ideal features of Option B against worst-case flaws of Option A.
- Ignoring opportunity cost (what this choice blocks you from doing).
- Failing to write down accepted risks, causing endless relitigation later.

## Output Template

```markdown
## Decision: [Short Title]
- **Date / Reversibility:** [Date] | [Reversible / Hard-to-reverse]
- **Options Considered:** [A, B, C, Do Nothing]
- **Chosen Option:** [Option]
- **Core Rationale:** [2–3 bullets grounded in criteria]
- **Tradeoffs & Risks Accepted:** [Key downsides + mitigations]
- **Revisit Trigger:** [Signal or date to re-evaluate]
```

## Completion Checklist

- [ ] Decision speed matches reversibility and blast radius.
- [ ] "Do nothing" and opportunity cost were considered.
- [ ] Hard constraints and tradeoffs are explicit.
- [ ] A pre-mortem and key bias checks were run for major choices.
- [ ] Reasoning and revisit triggers are recorded concisely.
