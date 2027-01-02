---
name: "business-planning"
description: "Build realistic, evidence-based business plans connecting objectives, market realities, operational capacity, cash-flow/break-even projections (3 scenarios), risk registers, and accountable 90-day milestones."
license: "MIT"
---

# Practical Business Planning & 90-Day Roadmaps

## When to Use
- Writing a structured business plan, annual operating plan, funding/budget brief, or 90-day execution roadmap.
- Connecting revenue/cost assumptions directly to cash runway, break-even math, and owners.

## When Not to Use
- Single software/feature sprint scheduling (use project-management) or high-level moat strategy alone (use business-strategy).

## Purpose
Create grounded, living execution plans where every objective ties to realistic cash flow, verified assumptions, risk owners, and concrete 30/60/90-day deliverables.

## Decision Rules
- **If** Building financial projections -> **Then** Separate Revenue, Gross Profit, Operating Profit, and Cash Flow explicitly; model Downside / Base / Upside scenarios, calculate break-even, and label ALL forecasts `[Estimate]`—never guaranteed returns.
- **If** Linking goals to execution -> **Then** Every major milestone MUST have 4 fields: Measurable Outcome, Single Accountable Owner, Budget/Resource Cap, and Exact Review Date.
- **If** Legal structure, registrations, market stats, or customer commitments are unknown -> **Then** Leave explicit `[INSERT VERIFIED DATA]` slots—NEVER fabricate licenses, partnerships, or market numbers.
- **If** Cash-flow timing lags revenue (B2B invoicing, inventory, upfront build costs) -> **Then** Model working capital and runway trough explicitly so a 'profitable on paper' plan does not run out of cash.

## Workflow
1. 1. Lock Stage, Planning Horizon, Core Objectives & Audience (founder, bank, investor, team).
2. 2. Ground Market, Customer & Offering in dated evidence (verified vs assumed).
3. 3. Map Go-to-Market, Operations, Staffing & Key Dependencies.
4. 4. Build 3-Scenario Financial Plan (startup costs, COGS, OpEx, cash flow, break-even, runway).
5. 5. Attach Risk Register + Accountable 30/60/90-Day Milestone Table.

## Output Contract
- **business_plan_pack:**
  - Executive Summary & Measurable Objectives
  - Market, Offering & GTM/Ops Overview
  - 3-Scenario Financial & Cash-Flow Summary (Assumptions Explicit)
  - Risk Register (Owner + Mitigation) & 30/60/90-Day Roadmap

## Failure Recovery
- **Failure:** Downside scenario hits cash exhaustion before break-even -> **Recovery:** Trim fixed overhead, narrow launch scope to faster-payback wedge, or quantify exact minimum funding gap before committing.

## Anti-Patterns
- Hockey-stick 'optimistic only' revenue charts with zero downside cash-flow check.
- Confusing gross revenue with profit or ignoring working-capital timing.
- Goals with zero owners, zero budgets, or fabricated customer traction.

## Worked Example
- **scenario:** 90-Day Launch Plan for a solo SaaS tool.
- **roadmap:** Days 1-30: Ship MVP + onboard 10 pilot teams (Metric: >=6 weekly active; Risk: slow setup) | Days 31-60: Launch paid tier (Metric: 3 paying teams, verify margin; Risk: price objection) | Days 61-90: Cut churn & optimize 1 organic channel (Break-even check at $X MRR).

## Auto-Switch Triggers (Load Next Skill When)
- If Stress-testing revenue model and unit economics first -> load `business-model-design`
- If Breaking quarterly plans into tracked project schedules -> load `project-management`

## Verification Checklist
- [ ] Facts, verified sources, and `[Estimate]` assumptions cleanly separated.
- [ ] Revenue, profit, cash flow, and break-even modeled across scenarios.
- [ ] Zero fabricated traction, partnerships, or market numbers.
- [ ] Every milestone and top risk has an accountable owner and metric.
