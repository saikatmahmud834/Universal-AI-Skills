---
name: "data-research"
description: "Locate, vet, reconcile, and cite authoritative public or internal datasets by auditing definitions, units, denominators, time windows, sampling bias, and missing-data caveats."
license: "MIT"
---

# Dataset & Quantitative Evidence Research

## When to Use
- Finding and validating statistical datasets, benchmarks, economic/demographic numbers, or empirical metrics for reports or documentaries.
- Reconciling conflicting figures reported across agencies, papers, or dashboards.

## When Not to Use
- Running Python/SQL cleaning or statistical models on an already-downloaded file (use data-analysis-fundamentals or sql-data-workflows).

## Purpose
Prevent misleading statistics by verifying exact definitions, denominators, units, collection methods, and revision dates against primary publishers.

## Decision Rules
- **If** Two reputable sources report conflicting numbers for the same metric -> **Then** Audit 5 mismatch axes first: exact definition, population/geography scope, time window, units/inflation adjustment, and revision vintage.
- **If** A headline quotes a dramatic percentage jump ('+200%!') -> **Then** Demand raw numerator, denominator, and baseline count (1 -> 3 is +200%) before citing.
- **If** Using any public dataset for publication -> **Then** Verify publisher authority, release date, license/attribution, and sampling/survivorship bias.
- **If** Data is missing for a period or subgroup -> **Then** Report the gap explicitly—NEVER interpolate or fabricate missing statistics silently.

## Workflow
1. 1. Lock Exact Metric: Indicator, unit, denominator, geography, and date range.
2. 2. Find Primary Publisher: Official statistical agencies, institutional portals, peer-reviewed datasets over blog roundups.
3. 3. Audit Metadata: Codebook definitions, sampling method, margin of error, license.
4. 4. Reconcile & Normalize: Check numerator/denominator math, per-capita/inflation adjustments, and cross-check benchmarks.
5. 5. Deliver Cited Brief: Exact numbers, units, period, primary link, and caveats.

## Output Contract
- **data_brief:**
  - Metric Table (Indicator | Value & Unit | Denominator | Period | Primary Source)
  - Methodology & Bias Caveats
  - Conflict Reconciliation Notes
  - Explicit Data Gaps

## Failure Recovery
- **Failure:** No exact primary dataset exists for a narrow niche -> **Recovery:** Offer closest verified proxy labeled [Proxy], explain exact divergence from target, and never disguise estimates as measured data.

## Anti-Patterns
- Quoting stats from secondary blogs without tracing primary dataset or year.
- Comparing nominal unadjusted money across decades or raw totals without per-capita scaling.
- Hiding tiny denominators behind dramatic percentages.

## Worked Example
- **scenario:** Reconciling conflicting Bangladesh internet-penetration numbers.
- **audit:** Telecom regulator counts mobile-internet SIM subscriptions (multi-SIM counted repeatedly) vs ITU household survey counting unique individuals (% of population). Cite both with exact definitions.

## Auto-Switch Triggers (Load Next Skill When)
- If Cleaning and analyzing the downloaded dataset -> load `data-analysis-fundamentals`
- If Charting verified data honestly -> load `data-visualization`

## Verification Checklist
- [ ] Numbers trace to primary publishers with exact units, denominators, and periods.
- [ ] Definitions, inflation/per-capita scaling, and sampling biases checked.
- [ ] Conflicting numbers reconciled by methodology rather than cherry-picked.
- [ ] Zero interpolated or guessed values presented as measured data.
