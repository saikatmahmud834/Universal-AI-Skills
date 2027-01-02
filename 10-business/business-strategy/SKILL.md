---
name: "business-strategy"
description: "Define winning strategic choices—Where to Play, How to Win, Explicit Non-Goals, Capabilities, Resource Allocation, and Downside Stress Tests—grounded in customer value and execution reality."
license: "MIT"
---

# Business Strategy & Trade-Off Architecture

## When to Use
- Choosing target markets, core differentiation, multi-quarter bets, resource trade-offs, and explicit 'what we will NOT pursue' boundaries.
- Evaluating strategic pivots, expansion bets, or focus conflicts.

## When Not to Use
- Raw competitor web scraping (use 06-research/competitive-analysis) or sprint task tracking (use project-management).

## Purpose
Replace vague aspirational slogans ('be the #1 leader!') with sharp, falsifiable strategic choices that concentrate limited resources where you can genuinely win.

## Decision Rules
- **If** Testing whether a document is a real STRATEGY vs a wishlist -> **Then** Run the Opposite-Choice Test: if the opposite of your choice sounds ridiculous ('deliver bad quality'), it is NOT strategy. Real strategy makes painful explicit TRADE-OFFS ('Serve B2B clinics with 10-min setup; explicitly DECLINE enterprise custom ERP').
- **If** Evaluating strategic options -> **Then** Compare 2-3 genuinely distinct strategic paths across Customer Value, Defensibility, Required Capabilities, Resource Cost, and Downside Risk before choosing.
- **If** Applying SWOT / PESTLE / Five Forces / Ansoff -> **Then** Use ONLY the 1 framework that sharpens the actual decision—never dump generic textbook matrices that change nothing.
- **If** Finalizing a strategy -> **Then** Pair every strategic pillar with concrete resource reallocation, accountable owners, outcome KPIs, and an explicit 'what would invalidate this strategy' check.

## Workflow
1. 1. Frame Strategic Diagnosis (the single hardest obstacle or highest-leverage opportunity right now).
2. 2. Assess Internal Capabilities & External Dynamics honestly (Facts vs Assumptions).
3. 3. Generate 2-3 Mutually Exclusive Strategic Options (Where to Play + How to Win + Explicit Non-Goals).
4. 4. Stress-Test Downside: Competitor response, execution bottlenecks, assumption breaks.
5. 5. Lock Chosen Strategy + Resource Shifts + Outcome KPIs + Quarterly Review Trigger.

## Output Contract
- **strategy_memo:**
  - Core Diagnosis (The Crux)
  - Where to Play / How to Win / Explicit Non-Goals
  - Alternatives Considered & Trade-Offs
  - Resource Allocation, Outcome KPIs & Invalidation Triggers

## Failure Recovery
- **Failure:** Team refuses to pick non-goals and tries to chase 5 segments at once -> **Recovery:** Force resource-capacity math explicitly (hours/budget available vs required per bet) to prove focus is mandatory.

## Anti-Patterns
- Confusing a vision statement or wishful revenue goal with an actual strategy.
- Zero explicit non-goals (trying to serve everyone equally poorly).
- Copying a market leader's playbook without their budget or distribution moat.

## Worked Example
- **scenario:** Strategic trade-off for a regional delivery startup.
- **choice:** Where to Play: Scheduled same-day B2B pharmacy/clinic drops (high reliability SLA, predictable routes). Explicit Non-Goal: Decline on-demand consumer food delivery (thin margin, peak volatility). How to Win: 99.2% on-time chain-of-custody tracking.

## Auto-Switch Triggers (Load Next Skill When)
- If Crafting specific positioning and moat counter-moves against rivals -> load `competitive-strategy`
- If Translating chosen strategy into 90-day budgets and milestones -> load `business-planning`

## Verification Checklist
- [ ] Includes clear diagnosis, Where to Play, How to Win, and explicit Non-Goals.
- [ ] Passes Opposite-Choice Test (real trade-offs, not vague slogans).
- [ ] Supported by evidence with realistic capability/resource checks.
- [ ] Downside stress-test, outcome KPIs, and invalidation triggers defined.
