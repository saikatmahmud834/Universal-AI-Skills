---
name: "startup-validation"
description: "Test riskiest startup assumptions before writing heavy code using non-leading problem interviews, smoke/concierge/prepaid-pilot experiments, pre-set Pass/Pivot/Stop thresholds, and behavioral evidence."
license: "MIT"
---

# Lean Startup & Pre-Build Demand Validation

## When to Use
- Validating a new startup, indie app, SaaS, or paid product idea BEFORE investing months building full software.
- Designing smallest-viable experiments to prove real problem pain and willingness to pay.

## When Not to Use
- Scaling an already proven repeatable channel (use business-growth-scaling).

## Purpose
Save months of wasted building by proving real problem frequency, reachable distribution, and real commitment (time/money) through fast honest experiments.

## Decision Rules
- **If** Conducting customer discovery interviews (Mom Test Rule) -> **Then** Ask strictly about PAST concrete behavior ('Walk me through the last time X happened; what did you pay or build to fix it?')—NEVER pitch your idea and ask 'Would you use/buy this?'
- **If** Evaluating validation strength (Evidence Hierarchy) -> **Then** Prepaid pilot / real purchase > Signed LOI / active concierge usage > Time commitment (upload real data) > Specific past-pain interview >>> Polite survey 'yes' or social likes (zero weight).
- **If** Running ANY smoke test, landing page, or concierge MVP -> **Then** Lock exact PASS, ITERATE, PIVOT, and STOP thresholds BEFORE launching—never move goalposts afterward to justify weak results.
- **If** Testing riskiest assumptions first -> **Then** Validate Demand & Problem BEFORE building automated backend infrastructure—deliver manually (Concierge/Wizard-of-Oz) for the first 5-10 users.

## Workflow
1. 1. State Crisp Hypothesis (Customer + Urgent Problem + Solution + Price).
2. 2. Rank Riskiest Assumptions (Demand -> Problem -> Distribution -> Economics -> Tech).
3. 3. Run Non-Leading Past-Behavior Discovery Interviews.
4. 4. Run Smallest Behavioral Experiment (Concierge / Clickable Prototype / Smoke Test / Prepaid Pilot) with pre-set Pass/Stop thresholds.
5. 5. Decide Honestly: Continue | Iterate | Pivot | Stop (with exact sample size & limits).

## Output Contract
- **validation_pack:**
  - Startup Hypothesis & Ranked Assumption Register
  - Non-Leading Interview Guide
  - Experiment Card (Method | Sample | Duration | Pre-Set Pass/Pivot/Stop Threshold)
  - Evidence-Based Verdict

## Failure Recovery
- **Failure:** Experiment misses pass threshold cleanly (e.g., 0/50 paid commits) -> **Recovery:** Honor the threshold—interview the non-converters to diagnose Wrong Pain vs Wrong Price vs Wrong Audience, then pivot cleanly instead of coding blindly.

## Anti-Patterns
- Spending 6 months coding before talking to 10 real target buyers.
- Asking friends 'Do you like my app idea?' and counting compliments as validation.
- Lowering pass criteria after a failed test to stay optimistic.
- Faking traction, testimonials, or waitlists.

## Worked Example
- **scenario:** Validating a B2B WhatsApp invoice-reminder tool before coding.
- **experiment:** Reach 50 local shop owners -> offer 1-month manual concierge service at 500 BDT/mo. Pre-set Pass: >=5 owners pay upfront and hand over real invoice lists within 14 days (0 likes counted).

## Auto-Switch Triggers (Load Next Skill When)
- If Sizing the broader market after initial demand validates -> load `market-research-analysis`
- If Stress-testing unit economics and pricing tiers -> load `business-model-design`

## Verification Checklist
- [ ] Riskiest assumptions ranked and tested before heavy engineering.
- [ ] Discovery questions target real past behavior (zero leading pitches).
- [ ] Pass/Pivot/Stop thresholds locked BEFORE running experiment.
- [ ] Verdict relies on real behavioral commitment with zero fabricated traction.
