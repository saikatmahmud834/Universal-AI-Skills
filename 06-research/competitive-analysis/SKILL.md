---
name: "competitive-analysis"
description: "Compare competitors fairly using dated primary evidence (pricing pages, official docs, changelogs, real workflows) across feature, UX, pricing, moat, and gap dimensions."
license: "MIT"
---

# Evidence-Based Competitive Analysis

## When to Use
- Benchmarking direct and indirect rivals on features, pricing, limits, UX, strengths, weaknesses, and whitespace.
- Preparing product differentiation, GTM positioning, or build-vs-buy matrices.

## When Not to Use
- Formulating corporate moat strategy after data is gathered (use competitive-strategy) or total demand sizing (use market-research).

## Purpose
Deliver objective, dated, apples-to-apples competitive intelligence that exposes real gaps without stale memory or vendor hype.

## Decision Rules
- **If** Comparing pricing tiers, free quotas, or feature limits -> **Then** Verify directly on official pricing/docs pages and stamp exact 'as-of' date—never cite stale training-memory prices.
- **If** Choosing comparison targets -> **Then** Include direct rivals, indirect substitutes (spreadsheets/manual workflows), and status quo—never cherry-pick weak strawmen.
- **If** Competitor claims a feature on a marketing banner -> **Then** Verify real limits/caveats in docs, changelogs, or user reports before marking Full Support.
- **If** Data is behind sales-gated enterprise quotes -> **Then** Tag explicitly as [Unverified / Enterprise-Gated] instead of guessing prices.

## Workflow
1. 1. Define Scope: Target segment, apples-to-apples criteria, and as-of date.
2. 2. Collect Primary Proof: Official sites, pricing pages, docs, changelogs, credible user reviews.
3. 3. Build Fair Matrix: Acknowledge real competitor strengths honestly alongside gaps.
4. 4. Extract Whitespace: Identify underserved jobs-to-be-done, friction, and defensible wedges.
5. 5. Stamp Caveats: Separate verified facts from strategic inferences and list unknowns.

## Output Contract
- **competitive_brief:**
  - Scope, As-Of Date & Rival Set (Direct + Indirect)
  - Feature/Pricing/Limits Matrix with Primary Dates
  - Competitor Strengths vs Real Gaps
  - Differentiation Angles + Unverified Flags

## Failure Recovery
- **Failure:** No live web access to verify current pricing -> **Recovery:** Flag figures explicitly as unverified/historical, provide exact verification URLs, and focus on structural workflow comparison.

## Anti-Patterns
- Citing outdated pricing or deprecated quotas as current truth.
- Biased matrices giving your product all checkmarks and rivals strawman weaknesses.
- Ignoring 'do nothing / manual workflow' as a primary competitor.

## Worked Example
- **scenario:** Benchmarking 3 AI video platforms for indie YouTube creators.
- **matrix:** Compared Free watermark | Keyframe I2V lock | Max clip sec | Commercial rights | As-Of Date — enterprise/unverified quotas tagged explicitly instead of guessed.

## Auto-Switch Triggers (Load Next Skill When)
- If Turning competitive intelligence into positioning and moat strategy -> load `competitive-strategy`
- If Sizing overall customer demand and TAM/SAM/SOM -> load `market-research`

## Verification Checklist
- [ ] Direct, indirect, and status-quo substitutes evaluated fairly.
- [ ] Pricing and tier limits carry primary source dates (or [Unverified] tags).
- [ ] Competitor strengths reported honestly alongside exploitable gaps.
- [ ] Observed facts separated cleanly from strategic recommendations.
