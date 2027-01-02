---
name: "market-research-analysis"
description: "Turn validated market research into segment attractiveness scores, reproducible bottom-up TAM/SAM/SOM commercial models, pricing insights, and crisp go/no-go market-entry recommendations."
license: "MIT"
---

# Market Attractiveness & Commercial Decision Analysis

## When to Use
- Evaluating which customer segment to enter, sizing commercial attractiveness, and translating validated market data into go/no-go business bets.

## When Not to Use
- Collecting raw primary/secondary web citations (use 06-research/market-research first).

## Purpose
Bridge raw market data and commercial bets cleanly—ranking segments by willingness-to-pay, reachability, switching friction, and honest uncertainty bounds.

## Decision Rules
- **If** Comparing 2+ candidate customer segments -> **Then** Score each objectively across Pain Urgency, Budget/WTP, Reachable Distribution, Competition Intensity, and Time-to-Revenue—pick ONE beachhead segment first.
- **If** Estimating commercial market size (TAM/SAM/SOM) -> **Then** Show reproducible bottom-up formulas with units, geography, time period, and Low/Base/High sensitivity—NEVER confuse global TAM with reachable 12-month SOM.
- **If** Primary customer interviews show polite interest ('cool idea!') -> **Then** Discount compliments heavily—base go/no-go strictly on observed pain spend, workarounds, or paid-pilot commitments.
- **If** Evidence is incomplete for a key variable -> **Then** Separate Verified Data vs `[Assumed]` inputs and define the cheapest next experiment that could flip the go/no-go verdict.

## Workflow
1. 1. Lock Commercial Decision & Market Boundaries.
2. 2. Profile Candidate Segments (pain, current spend, buyer vs user, switching barrier).
3. 3. Model Reproducible Bottom-Up TAM/SAM/SOM (Low/Base/High).
4. 4. Weigh Trends, Regulation & Competitive Intensity.
5. 5. Issue Go / Pilot / No-Go Verdict + Revisit Triggers.

## Output Contract
- **market_decision_brief:**
  - Beachhead Segment Scorecard
  - Reproducible Bottom-Up Sizing Table (Verified vs Assumed)
  - Go / Pilot / No-Go Verdict & Key Uncertainties

## Failure Recovery
- **Failure:** All segments look huge on paper but lack a clear acquisition channel -> **Recovery:** Pick the smallest segment you can reach directly this week (communities, directories, partnerships) for a fast paid validation pilot.

## Anti-Patterns
- Double-counting overlapping segments to inflate TAM.
- Treating survey 'yes' clicks as proven commercial revenue.
- Ignoring regional pricing power or regulatory barriers.

## Worked Example
- **scenario:** Beachhead sizing for clinic appointment SaaS.
- **math:** 12,000 target clinics x 8% reachable yr1 [Assumed] x $1,200/yr ACV = $1.15M addressable slice -> Verdict: Run 30-day pilot with 15 clinics to verify conversion before scaling sales.

## Auto-Switch Triggers (Load Next Skill When)
- If Gathering raw dated market citations first -> load `market-research`
- If Validating demand with lean pre-build experiments -> load `startup-validation`

## Verification Checklist
- [ ] Beachhead segment chosen via transparent criteria.
- [ ] Bottom-up TAM/SAM/SOM math is reproducible with Low/Base/High bounds.
- [ ] Verified data separated cleanly from assumptions.
- [ ] Go/Pilot/No-Go verdict includes what evidence would flip it.
