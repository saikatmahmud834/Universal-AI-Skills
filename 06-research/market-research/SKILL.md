---
name: "market-research"
description: "Research customer segments, revealed willingness-to-pay signals, demand trends, and bottom-up TAM/SAM/SOM sizing with transparent Low/Base/High assumptions and dated primary data."
license: "MIT"
---

# Market Research & Bottom-Up Demand Sizing

## When to Use
- Gathering primary and secondary market evidence on customer demand, segment sizing, pricing benchmarks, and trends.
- Building defensible bottom-up TAM/SAM/SOM estimates before launching an app, SaaS, or content niche.

## When Not to Use
- Converting research into GTM/positioning strategy (use 10-business/market-research-analysis).
- Deep competitor feature/pricing matrices (use competitive-analysis).

## Purpose
Ground product and business bets in verifiable demand and transparent bottom-up math rather than inflated top-down buzzwords.

## Decision Rules
- **If** Sizing a market (TAM/SAM/SOM) -> **Then** Build BOTTOM-UP math (Target Segment Count x Realistic Conversion % x Verified ARPU) FIRST; use top-down reports only as secondary sanity checks.
- **If** Weighing customer demand signals -> **Then** Prioritize revealed behavior (existing spend, workarounds, search volume, rival churn complaints) 5x over polite 'would you buy?' survey compliments.
- **If** Citing industry forecasts or growth rates -> **Then** Verify publisher authority, geography, currency, and year—reject SEO-farm forecast PDFs.
- **If** Key inputs are uncertain -> **Then** Present Low / Base / High sensitivity scenarios tagging every input [Verified] vs [Assumed].

## Workflow
1. 1. Define Boundary: Exact buyer/user segment, geography, problem, and current substitutes.
2. 2. Gather Demand Signals: Primary pain/spend evidence + credible public/trade datasets.
3. 3. Build Bottom-Up Math: TAM -> SAM -> realistic 12-24m SOM with Low/Base/High table.
4. 4. Map Buying Dynamics: Buyer vs user, switching costs, seasonality, adoption barriers.
5. 5. Recommend Next Validation: List top untested assumptions and fastest real-world test.

## Output Contract
- **market_brief:**
  - Target Segment & Geography
  - Bottom-Up TAM/SAM/SOM Table (Verified vs Assumed | Low/Base/High)
  - Revealed Demand Signals
  - Adoption Barriers & Next Validation Test

## Failure Recovery
- **Failure:** No public market report exists for a narrow local niche -> **Recovery:** Estimate bottom-up using observable proxies (registries, app install bands, job boards, community sizes) tagged [Proxy] until direct interviews run.

## Anti-Patterns
- Claiming 'just 1% of a $50B global market' with zero bottom-up channel math.
- Citing fabricated SEO-farm market-forecast PDFs.
- Confusing polite survey interest with genuine willingness to pay.

## Worked Example
- **scenario:** Bottom-up sizing for a Bangla indie creator AI workflow toolkit.
- **math:** 15,000 reachable active creators [Proxy] x 2% realistic paid conversion [Assumed] x $5/mo local ARPU = $1,500 MRR Base ($600 Low / $3,000 High) -> validate via pre-sell waitlist first.

## Auto-Switch Triggers (Load Next Skill When)
- If Turning market findings into GTM and positioning strategy -> load `market-research-analysis`
- If Validating demand with lean MVP experiments -> load `startup-validation`

## Verification Checklist
- [ ] Market sizing uses explicit bottom-up math with Low/Base/High sensitivity.
- [ ] Verified inputs cleanly separated from proxies and assumptions.
- [ ] Revealed spend/behavior signals prioritized over hypothetical survey compliments.
- [ ] Geography, currency, and dates are consistent.
