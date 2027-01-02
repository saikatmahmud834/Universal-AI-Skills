---
name: "statistics-inference"
description: "Select valid statistical tests, quantify effect sizes and confidence intervals honestly, verify parametric assumptions, adjust for multiple comparisons, and prevent p-value misinterpretation."
license: "MIT"
---

# Applied Statistics & Rigorous Inference

## When to Use
- Choosing hypothesis tests, computing confidence intervals, checking power/sample size, interpreting p-values, or auditing statistical claims in research/business.

## When Not to Use
- Running full online product A/B rollout operations (use experimentation-ab-testing) or forecasting sequential time series (use time-series-forecasting).

## Purpose
Ensure every statistical conclusion states real effect size, uncertainty bounds, assumption validity, and exact scope of inference—never 'p < 0.05 = proven truth'.

## Decision Rules
- **If** Reporting ANY statistical test result -> **Then** ALWAYS report 4 numbers together: (1) Point Estimate / Effect Size (in real units), (2) Confidence/Credible Interval (e.g., 95% CI), (3) Sample Size `n`, and (4) p-value—NEVER report a bare p-value alone.
- **If** Choosing a test between groups -> **Then** Check distribution, independence, and variance FIRST: skewed continuous / outliers -> Mann-Whitney U, bootstrap CI, or Welch's t-test (prefer Welch's over equal-variance Student's t); binary proportions -> Fisher exact (small n) or two-proportion z/chi-square; clustered/repeated measures -> paired or mixed/clustered SE.
- **If** Running multiple subgroup tests or testing 10+ metrics simultaneously -> **Then** Apply explicit multiple-testing adjustment (Bonferroni / Holm / Benjamini-Hochberg FDR) OR label unadjusted findings strictly [Exploratory — Needs Confirmation].
- **If** Observed `p = 0.24` on a small sample (`n = 30`) -> **Then** NEVER conclude 'there is no effect!'—inspect the 95% CI width and power; absence of evidence is NOT evidence of absence.

## Workflow
1. 1. Lock Exact Question, Estimand (mean diff, median diff, odds ratio) & Independence Unit.
2. 2. Inspect Data & Check Assumptions (skew, clustering, missingness, sample size).
3. 3. Pick Valid Parametric / Non-Parametric / Bootstrap Method + Multiple-Testing Correction.
4. 4. Compute Effect Size, 95% CI & Practical Significance.
5. 5. Translate Plainly for Decision-Makers (what is proven vs uncertain vs non-causal).

## Output Contract
- **stats_report:**
  - Estimand, Independence Unit & Assumptions Checked
  - Method Chosen & Why (incl. Multiple-Testing Correction)
  - Effect Size + 95% CI + n + p-value
  - Plain-English Practical Verdict & Scope Limits

## Failure Recovery
- **Failure:** Heavy skew or non-standard metric (e.g., ratio of sums / p95 latency) violates textbook formulas -> **Recovery:** Use cluster-aware non-parametric Bootstrap confidence intervals (at the true independent user/entity level) instead of invalid normal-theory shortcuts.

## Anti-Patterns
- Interpreting p < 0.05 as '95% chance the hypothesis is true' or 'large practical impact'.
- Treating repeated events from the same user as independent rows (inflates false positives massively).
- Concluding 'zero effect' from an underpowered tiny sample.

## Worked Example
- **scenario:** Comparing skewed order values across 2 campaigns (n=400 vs 410).
- **analysis:** Heavy right skew detected -> Used Welch's t-test + 10,000-resample user-level Bootstrap CI -> Mean diff +$2.40 (95% CI [-$0.35, +$5.15], p=0.09); Median diff +$1.10 -> Verdict: inconclusive; wide CI includes meaningful upside and tiny loss, needs larger sample or clearer test.

## Auto-Switch Triggers (Load Next Skill When)
- If Designing randomized product A/B tests and SRM checks -> load `experimentation-ab-testing`
- If Auditing study designs in peer-reviewed papers -> load `scientific-literature-review`

## Verification Checklist
- [ ] Effect size, 95% CI, sample size n, and test method reported together.
- [ ] Independence unit, skew, and test assumptions checked before applying formulas.
- [ ] Multiple comparisons corrected or flagged [Exploratory].
- [ ] Statistical vs practical significance and observational causality limits stated honestly.
