---
name: "data-analysis-fundamentals"
description: "Analyze tabular and business datasets rigorously using exact metric definitions, grain/denominator audits, segmented EDA, Simpson's-paradox checks, and strict correlation-vs-causation discipline."
license: "MIT"
---

# Evidence-First Data Analysis & EDA

## When to Use
- Exploring a dataset (EDA), investigating KPI drops/spikes, building analytical summaries, or auditing stakeholder numbers.

## When Not to Use
- Sourcing external public datasets from the web (use 06-research/data-research) or heavy SQL warehouse pipeline engineering (use sql-data-workflows).

## Purpose
Deliver reproducible, decision-ready analytical insights where row grain, missingness, skew, outliers, and confounding segments are checked before drawing conclusions.

## Decision Rules
- **If** Receiving a new table or CSV for analysis -> **Then** Audit ROW GRAIN, date range, row count, primary-key uniqueness, null rates, units, and exact denominator BEFORE computing a single KPI.
- **If** Distribution is skewed or contains extreme outliers (income, latency, order size) -> **Then** Report MEDIAN + IQR (or p50/p95/p99) alongside Mean—never summarize heavy-tailed data with Mean alone.
- **If** An aggregate KPI shifts sharply -> **Then** Segment immediately by key cohorts (geo, device, channel, new vs returning) to check for mix-shift or Simpson's Paradox before blaming product quality.
- **If** Data is observational (no randomized experiment) -> **Then** NEVER claim causal impact ('X caused Y')—report associations transparently with alternative confounders and propose a controlled check.

## Workflow
1. 1. Lock Decision Question & Exact Metric Formulas (numerator, denominator, cohort, window).
2. 2. Run Data Audit (grain, duplicates, nulls, timezones, units).
3. 3. Exploratory & Segmented Analysis (distributions, medians/percentiles, cohort slices, outliers).
4. 4. Sanity-Check Totals & Confounders (cross-check against authoritative source counts).
5. 5. Deliver Decision Brief: Headline Finding -> Evidence Table -> Caveats/Limitations -> Next Action.

## Output Contract
- **analysis_brief:**
  - Decision Question & Exact Metric Definitions
  - Data Audit Summary (Grain, Window, Caveats)
  - Segmented Findings (Medians/Percentiles + Sample Sizes)
  - Limitations & Recommended Next Step

## Failure Recovery
- **Failure:** Source data has silent duplicate joins or missing recent days -> **Recovery:** Stop analysis immediately, isolate raw vs cleaned row counts via data-cleaning-wrangling, and exclude incomplete trailing periods.

## Anti-Patterns
- Reporting percentages without sample size `n` or baseline counts.
- Using Mean alone on skewed latency/revenue data.
- Claiming causation from observational correlations or slicing 20 subgroups to cherry-pick noise.

## Worked Example
- **scenario:** Overall conversion fell 12% -> 9.6% week-over-week.
- **audit:** Segmented by platform: Web stayed 12.1%, Android stayed 11.9%, but a new low-intent ad campaign tripled unqualified mobile traffic (mix-shift / Simpson's Paradox)—product funnel was NOT broken.

## Auto-Switch Triggers (Load Next Skill When)
- If Repairing messy raw files, duplicates, or mixed types first -> load `data-cleaning-wrangling`
- If Validating formal hypothesis tests and confidence intervals -> load `statistics-inference`

## Verification Checklist
- [ ] Exact metric definitions, row grain, units, and sample sizes stated.
- [ ] Skewed data summarized with median/percentiles alongside mean.
- [ ] Key segments checked for mix-shift / Simpson's Paradox.
- [ ] Observational findings strictly avoid false causal claims.
