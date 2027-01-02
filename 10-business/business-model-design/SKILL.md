---
name: "business-model-design"
description: "Design and stress-test customer value creation, transparent pricing/revenue models, cost structure, and consistent unit economics (ARPU, contribution margin, CAC, LTV, payback) with validation tests."
license: "MIT"
---

# Business Model & Unit Economics Design

## When to Use
- Designing a new business model, pricing structure, monetization mix, or stress-testing margin sustainability.
- Mapping Business Model / Lean Canvas and unit-economics assumptions.

## When Not to Use
- Multi-year competitive moat positioning (use business-strategy) or detailed operational SOPs (use operations-management).

## Purpose
Turn a product idea into a financially plausible, customer-aligned value engine with transparent unit economics and clear tests for riskiest pricing assumptions.

## Decision Rules
- **If** Choosing a pricing/revenue model (one-time, subscription, usage-based, freemium, licensing, services) -> **Then** Align pricing metric directly with how customers experience value AND match their cash-flow/purchasing habits (e.g., local mobile affordability vs B2B annual invoicing).
- **If** Calculating unit economics (ARPU, gross/contribution margin, CAC, LTV, payback) -> **Then** Use strictly CONSISTENT time periods, include ALL variable costs (AI API/GPU tokens, payment fees, hosting, support), and tag every unmeasured number explicitly as [Assumed].
- **If** A model relies on 'freemium + massive scale' with high variable AI/compute cost per user -> **Then** Cap free-tier variable cost strictly (rate limits, smaller models, BYOK, or local execution) so free users cannot bankrupt unit economics.
- **If** Willingness-to-pay is unverified -> **Then** Design a real pricing/pre-order/pilot test before building complex billing tiers—never treat hypothetical estimates as facts.

## Workflow
1. 1. Lock Specific Customer Segment, Urgent Problem & Current Paid Alternative.
2. 2. Map 9-Block Value Engine (Segments, Value Prop, Channels, Revenue, Variable/Fixed Costs, Key Ops/Partners).
3. 3. Build Transparent Unit-Economics Sheet (ARPU, Variable Cost, Contribution Margin, CAC, Payback, Sensitivity).
4. 4. Audit Operational Feasibility & Platform/Supplier Dependencies.
5. 5. Rank Top 3 Riskiest Assumptions + Concrete Validation Experiments.

## Output Contract
- **model_blueprint:**
  - Customer & Value Proposition Summary
  - Revenue & Pricing Architecture
  - Unit Economics Table (Verified vs [Assumed] + Variable Costs)
  - Top Risks & Pricing Validation Tests

## Failure Recovery
- **Failure:** Contribution margin turns negative under realistic variable API/support costs -> **Recovery:** Raise price tier, shift to usage/credit packs, cut variable compute cost per task, or refocus on higher-WTP segment BEFORE launching.

## Anti-Patterns
- Confusing a cool product feature with a viable business model.
- Ignoring variable AI/hosting/payment/support costs in gross margin math.
- Calculating fantasy LTV with zero cohort retention evidence or using hidden-fee dark patterns.

## Worked Example
- **scenario:** Unit economics sanity check for a $10/mo AI Video Toolkit.
- **math:** ARPU $10/mo - $0.60 payment fee - $4.50 avg API render cost [Assumed] = $4.90 contribution/mo (49%). If CAC is $25 -> 5.1-month payback. Lever: cap heavy cloud renders by credit pack + offer local/BYOK mode to lift margin >75%.

## Auto-Switch Triggers (Load Next Skill When)
- If Testing willingness-to-pay before full build -> load `startup-validation`
- If Turning the validated model into a 90-day financial & execution plan -> load `business-planning`

## Verification Checklist
- [ ] Customer segment, problem, and differentiated value prop are specific.
- [ ] All variable costs (including compute/API/fees/support) included in margin math.
- [ ] Unit economics use consistent periods and tag assumptions transparently.
- [ ] Zero hidden fees, manipulative cancellations, or fabricated revenue claims.
