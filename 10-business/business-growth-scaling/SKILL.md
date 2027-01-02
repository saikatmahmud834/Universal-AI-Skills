---
name: "business-growth-scaling"
description: "Scale customer acquisition, retention, pricing, and operational capacity past product-market fit using cohort retention gates, payback thresholds, scenario forecasts, and stop-loss controls."
license: "MIT"
---

# Sustainable Business Growth & Scaling

## When to Use
- Scaling marketing channels, team capacity, geography, or pricing AFTER initial repeatable product-market fit exists.
- Diagnosing leaky retention, rising CAC, or operational bottlenecks before pouring budget into growth.

## When Not to Use
- Pre-PMF early idea testing (use startup-validation) or designing initial revenue structure (use business-model-design).

## Purpose
Scale revenue profitably and durably by gating spend on retention, unit economics, and operational capacity rather than burning cash on leaky funnels.

## Decision Rules
- **If** Considering scaling paid acquisition spend or hiring rapidly -> **Then** Enforce the PRE-SCALE GATE first: verify stable/flat cohort retention, positive contribution margin, acceptable CAC payback (<6-12m), and onboarding/support capacity—NEVER scale a leaky bucket.
- **If** Evaluating acquisition channels -> **Then** Compare channels by LTV:CAC, payback period, cohort retention quality, and saturation ceiling—NOT raw cheap clicks or vanity signups.
- **If** Forecasting expansion -> **Then** Build Downside / Base / Upside scenarios with explicit cash-runway impact and hard STOP-LOSS triggers ('pause spend if Day-30 churn exceeds X% or payback exceeds Y months').
- **If** Single channel drives >80% of growth (e.g., one algorithm or ad network) -> **Then** Flag platform concentration risk and build a second repeatable channel before over-committing fixed overhead.

## Workflow
1. 1. Run Scaling-Readiness Gate: Cohort retention, unit economics, support/ops capacity, cash runway.
2. 2. Map Growth Engine & Biggest Leak (Acquisition -> Activation -> Retention -> Referral -> Revenue).
3. 3. Fix Retention/Onboarding Leaks BEFORE increasing top-of-funnel spend.
4. 4. Stage Controlled Pilots with explicit Downside/Base/Upside scenarios and stop-loss gates.
5. 5. Monitor Growth Quality (cohort churn, support load, net margin, cash conversion).

## Output Contract
- **growth_plan:**
  - Scaling-Readiness Gate (PASS/HOLD + Leaks)
  - Channel Unit-Economics Table (CAC | Payback | Cohort Retention)
  - 3-Scenario Forecast & Cash Runway
  - Staged Rollout Milestones + Stop-Loss Triggers

## Failure Recovery
- **Failure:** CAC spikes or churn rises right after scaling spend -> **Recovery:** Trip stop-loss gate immediately, roll spend back to profitable baseline, and diagnose channel-segment mismatch or onboarding breakdown.

## Anti-Patterns
- Pouring paid ad budget into a product with high Day-30 churn.
- Celebrating vanity signups/downloads while contribution margin is negative.
- Hiring ahead of repeatable demand or using deceptive dark-pattern growth hacks.

## Worked Example
- **scenario:** Channel scaling gate for a B2B SaaS moving ad spend $2k -> $15k/mo.
- **gate:** Verify CAC payback <6m AND Day-30 retention flat/rising on current cohorts. Stage 1: test $5k/mo for 30 days; Stop-Loss: pause immediately if payback >8m or support backlog >24h.

## Auto-Switch Triggers (Load Next Skill When)
- If Testing pre-PMF demand before scaling -> load `startup-validation`
- If Designing A/B tests to improve activation and retention -> load `experimentation-ab-testing`

## Verification Checklist
- [ ] Scaling readiness verified (retention, margins, ops capacity, cash runway).
- [ ] Channels evaluated on LTV/CAC, payback, and cohort quality (zero vanity metrics).
- [ ] Downside/Base/Upside scenarios and explicit stop-loss gates defined.
- [ ] Zero deceptive dark patterns or unverified financial promises.
