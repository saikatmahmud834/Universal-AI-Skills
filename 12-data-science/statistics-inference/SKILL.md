---
name: statistics-inference
description: "Descriptive statistics, probability distributions, confidence intervals, hypothesis testing, effect sizes, multiple-testing corrections, and statistical pitfall review."
---

# Statistics and Inference

## When to Use
When selecting hypothesis tests, computing confidence intervals/effect sizes, correcting multiple comparisons, and stating uncertainty honestly. **When not to use:** Production SQL ETL engineering (`sql-data-workflows`).

Use this skill when summarizing quantitative data, choosing a statistical test, interpreting p-values or confidence intervals, estimating uncertainty, or auditing statistical claims for validity.

## Core Principles

- **Effect size and uncertainty matter more than p-values alone:** Always report the estimated magnitude, direction, and interval alongside any test result.
- **Match the method to the data:** Distribution shape, independence, sample size, and variable types dictate valid tests.
- **Statistical significance != practical significance:** Large samples turn tiny, irrelevant differences into "significant" p-values.
- **Absence of evidence is not evidence of absence:** An insignificant result with a wide interval means inconclusive, not "no effect."

## Step-by-Step Workflow

### 1. Choose Appropriate Descriptive Summaries
- **Symmetric / continuous:** Mean and standard deviation (SD).
- **Skewed / outlier-heavy (revenue, latency, session length):** Median and interquartile range (IQR), plus key percentiles (`p90`, `p95`, `p99`).
- **Categorical / binary:** Counts, proportions, and denominators (`k / n`).
- **Uncertainty of an estimate:** Standard error (SE) or confidence interval (CI)—do not confuse SD (spread of data) with SE (uncertainty of the mean).

### 2. Formulate Hypotheses Clearly
Before computing a test:
- State the null (`H0`) and alternative (`H1`) hypotheses.
- Default to **two-sided tests** unless a one-sided hypothesis is strictly justified beforehand.
- Define the significance threshold (`alpha`, commonly `0.05`) and the minimum practically meaningful effect.
- Verify independence of observations (clustered/repeated data by user or account requires clustered SE, aggregation to the independent unit, or mixed/hierarchical models).

### 3. Select the Right Test or Estimator

| Question / Data Type | Independent Groups | Paired / Repeated |
|---|---|---|
| Continuous, approx. normal or large `n` | Welch's t-test (prefer over equal-var t-test) | Paired t-test |
| Continuous, heavily skewed / ordinal | Mann-Whitney U (rank difference) or bootstrap CI | Wilcoxon signed-rank |
| Binary / proportion | Two-proportion z-test, Fisher's exact (small `n`), Wilson CI | McNemar's test |
| Count / categorical contingency | Chi-square test (Fisher's exact for low expected counts) | Conditional / log-linear |
| 3+ groups (continuous) | Welch's ANOVA / Kruskal-Wallis + post-hoc correction | Repeated-measures / Friedman |
| Relationship between variables | Pearson (linear), Spearman (monotonic), regression with controls | Mixed effects / clustered regression |

Note: For ratios of sums (e.g., revenue per session randomized by user), use the **delta method** or **cluster bootstrap** rather than naive observation-level t-tests.

### 4. Check Assumptions & Diagnostics
- Independence and sampling mechanism (representative vs convenience sample).
- Expected cell counts for chi-square (typically >= 5 per cell).
- Severe skewness, outliers, or multimodality in small samples.
- Equal vs unequal variances (use Welch's correction by default).
- Regression assumptions where relevant: linearity, residual patterns, leverage/influential points, multicollinearity.

### 5. Control Multiple Testing
When testing `m` hypotheses simultaneously:
- **Confirmatory / high-stakes family-wise control:** Holm-Bonferroni (preferred over plain Bonferroni; less conservative).
- **Exploratory / large-scale screening:** Benjamini-Hochberg (False Discovery Rate, FDR).
- Always disclose how many tests/slices were run, including non-significant ones.

### 6. Interpret Results Correctly
- **P-value:** Probability of observing a test statistic at least as extreme *assuming H0 and all model assumptions hold*. It is NOT the probability that `H0` is true.
- **95% CI:** Under repeated identical sampling, 95% of intervals constructed this way contain the true parameter. Check both bounds against practical thresholds.
- **Power:** Low-power studies frequently miss real effects and exaggerate the magnitude of detected significant effects ("winner's curse").

## Common Pitfalls

- Interpreting `p > 0.05` as proof of equivalence (use equivalence/non-inferiority margins instead).
- Treating repeated observations from the same user as independent rows.
- Cherry-picking subgroups after viewing results ("p-hacking" / HARKing).
- Confusing relative lift (`+20%`) with absolute lift (`+0.4 percentage points`) without reporting the baseline.
- Applying parametric normality tests blindly on huge samples where trivial deviations look significant.

## Worked Example
**Illustrative Example — Reporting Template:** Report effect size + CI alongside p-value: "Mean latency decreased by 18 ms (95% CI: 9 to 27 ms, p < 0.001); practical win exceeds the 10 ms target." 

## Completion Checklist

- [ ] Summary metrics fit the distribution (median/IQR for skew).
- [ ] Unit of independence is verified (no naive clustering violation).
- [ ] Test choice and key assumptions are explicitly justified.
- [ ] Effect size, baseline, and CI are reported—not just p-values.
- [ ] Multiple comparisons and practical significance are addressed.
