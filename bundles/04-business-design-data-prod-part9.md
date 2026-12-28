# Universal-AI-Skills Bundle: Business, Design, Data Science & Productivity (Part 9/11)

> Auto-generated copyright-safe bundle. Contains 4 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `12-data-science/sql-data-workflows/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# SQL and Data Workflows

## When to Use
When writing, debugging, optimizing, and validating analytical SQL queries, joins, CTEs, and window functions. **When not to use:** Statistical hypothesis testing (`statistics-inference`).

Use this skill when writing, debugging, reviewing, or optimizing analytical SQL queries (PostgreSQL, BigQuery, Snowflake, DuckDB, SQLite, MySQL) and building maintainable transformation layers.

## Core Principles

- **Correctness before cleverness:** Readable CTEs beat deeply nested subqueries.
- **Know the grain of every CTE:** Each step should have an explicit, intentional uniqueness key.
- **Prevent silent duplication:** Most analytical SQL bugs come from many-to-many joins, `NULL` semantics, or bad date boundaries.
- **Respect SQL dialect differences:** Verify dialect-specific date, JSON, division, and window functions before outputting executable SQL.

## Step-by-Step Workflow

### 1. State Grain, Dialect, and Output Contract
Before writing SQL:
- Confirm target SQL dialect (e.g., Postgres vs BigQuery vs SQLite).
- List input tables and their expected primary keys (grain).
- Define exact output grain, columns, filters, and timezone/date-boundary rules.

### 2. Structure Queries with Modular CTEs
Organize logically from raw to final:
1. `base_*` / `src_*`: Select needed columns, cast types, apply scope filters early, normalize names.
2. `deduped_*`: Resolve ingestion duplicates explicitly using `ROW_NUMBER()`.
3. `agg_*`: Pre-aggregate child tables to the target join key *before* joining.
4. `joined`: Combine tables cleanly using explicit `INNER` or `LEFT JOIN`.
5. `final`: Compute derived metrics, safe ratios, and final ordering/selection.

### 3. Write Safe Joins & Aggregations
- **Prevent fan-out:** Never join two 1-to-many tables together directly before aggregating them separately.
- **Avoid accidental INNER JOIN conversion:** Filtering on a `LEFT JOIN`ed table's column inside `WHERE` removes unmatched rows; put that filter inside the `ON` clause (or handle `NULL` explicitly).
- **Guard against integer division and division by zero:**
  ```sql
  CAST(conversions AS DOUBLE PRECISION) / NULLIF(visits, 0) AS conversion_rate
  ```
- **Handle `NULL` explicitly:** Remember `x != 'foo'` drops `NULL` rows; use `COALESCE(x, '') != 'foo'` or `x IS DISTINCT FROM 'foo'`. Never use `NOT IN (SELECT ...)` if the subquery can contain `NULL`—use `NOT EXISTS`.
- **Use half-open date ranges:** Prefer `[start, end)` so timestamps at `23:59:59.999` are never missed or double-counted:
  ```sql
  WHERE created_at >= DATE '2026-01-01'
    AND created_at <  DATE '2026-02-01'
  ```

### 4. Use Window Functions Cleanly
- Deduplicate deterministically (always include a unique tie-breaker in `ORDER BY`):
  ```sql
  SELECT *
  FROM (
      SELECT
          *,
          ROW_NUMBER() OVER (
              PARTITION BY order_id
              ORDER BY updated_at DESC, event_id DESC
          ) AS rn
      FROM raw_orders
  ) t
  WHERE rn = 1
  ```
- Check default window frames: `SUM(...) OVER (ORDER BY dt)` defaults to `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` (ties grouped together). Specify explicit `ROWS BETWEEN ...` frames for rolling windows and `LAST_VALUE` calculations.
- For sparse time series, generate a complete date spine before computing rolling sums or `LAG()` deltas so missing days aren't skipped.

### 5. Validate Query Output
Run targeted sanity checks:
- Row count matches expected output grain (`COUNT(*) = COUNT(DISTINCT primary_key)`).
- Control totals reconcile against a simple direct query on the source table.
- Ratio metrics lie within valid bounds (e.g., `[0, 1]`).
- Spot-check 2–5 individual entities end-to-end by hand.

### 6. Performance Hygiene
- Filter early on partitioned/clustered date columns (avoid wrapping indexed columns in functions like `WHERE DATE(ts) = ...` when range predicates work).
- Select explicit columns instead of `SELECT *` in final models.
- Replace correlated subqueries on large tables with joins or window functions.
- Inspect `EXPLAIN` / query plan when optimizing slow queries.

## Common Pitfalls

- `COUNT(col)` ignores `NULL`s while `COUNT(*)` counts all rows.
- Joining on non-unique keys and summing revenue twice.
- Using `BETWEEN` on timestamps instead of `>=` and `<`.
- Sorting by unrounded strings or ambiguous column aliases.
- Using `UNION` (deduplicates, slower) when `UNION ALL` is intended and safe.

## Completion Checklist

- [ ] Target SQL dialect is confirmed or clearly labeled.
- [ ] Every CTE has a clear grain and explicit column names.
- [ ] Joins avoid fan-out and preserve intended `LEFT JOIN` behavior.
- [ ] `NULL`, division-by-zero, and half-open date ranges are handled safely.
- [ ] Reconciliation checks for row counts and totals are provided.

---

## Skill: `12-data-science/statistics-inference/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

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

---

## Skill: `12-data-science/time-series-forecasting/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Time Series Forecasting

Use this skill when forecasting future demand, traffic, revenue, resource usage, or KPIs over time, analyzing seasonality/trends, or evaluating time-series models rigorously.

## Core Principles

- **Never shuffle time:** Always evaluate chronologically using rolling or expanding backtests.
- **Always beat naive baselines:** If a model cannot beat seasonal naive (`y_{t-m}`), do not deploy it.
- **Forecasts are distributions, not single numbers:** Always communicate prediction intervals, especially for longer horizons.
- **Know your forecast horizon and origin:** Model accuracy at `h=1` tells you almost nothing about `h=30`.

## Step-by-Step Workflow

### 1. Audit Time Series Structure
Inspect carefully:
- Frequency & regularity (hourly, daily, weekly, monthly) and missing timestamps.
- Multiple seasonalities (e.g., hour-of-day + day-of-week + yearly).
- Trend direction, regime shifts, structural breaks, and holiday/calendar effects.
- Zeros / intermittent demand (sparse counts behave very differently from smooth totals).
- Outliers and data outages (flag logging gaps separately from genuine zero demand).
- Confirm whether external regressors (promotions, weather, price) are **known in advance** at forecast time; otherwise they must themselves be forecasted.

### 2. Define the Forecasting Contract
Specify:
- **Target granularity:** Per SKU, region, total system, etc.
- **Forecast horizon (`H`):** How many steps ahead (e.g., next 7 days, next 12 weeks).
- **Update cadence:** Retrain/refresh daily, weekly, or monthly.
- **Metric aligned with cost:**
  - *MAE:* Penalizes absolute error equally (median-optimal).
  - *RMSE:* Penalizes large misses heavily (mean-optimal).
  - *WAPE / sMAPE:* Scale-free comparisons across series (avoid plain **MAPE** when actuals contain zeros or near-zeros).
  - *Pinball / Quantile loss:* Evaluates probabilistic interval quality (`p10`, `p50`, `p90`).
  - *MASE:* Compares error directly against a naive baseline.

### 3. Build Naive & Statistical Baselines
Establish benchmarks across identical backtest windows:
1. **Naive (last value):** Good sanity check for random-walk-like series.
2. **Seasonal naive:** Value from last matching cycle (e.g., same weekday last week or same month last year).
3. **Moving average / drift / ETS (Exponential Smoothing):** Strong, fast baselines for level, trend, and single seasonality.
4. **SARIMA / dynamic regression:** Useful when autocorrelation and known calendar/exogenous regressors dominate (check differencing/stationarity diagnostics).
5. **Global ML / GBDT models:** Effective for many related series using lag features, rolling stats, calendar flags, and series metadata (use **direct** or carefully validated **recursive** multi-step strategies).

### 4. Design Temporal Backtesting
- Use **expanding-window** or **sliding-window** cross-validation across multiple cutoff dates spanning different seasons.
- Mirror the exact deployment horizon and ingestion lag (e.g., if yesterday's data arrives 2 days late, include a 2-step gap).
- Compute ALL preprocessing, target transforms, imputations, lag statistics, and differencing inside each training window only.
- Check both **aggregate error** and **error by horizon step (`h = 1, 2, ..., H`)** and by segment/volume tier.

### 5. Produce Calibrated Uncertainty & Diagnostics
- Generate prediction intervals (analytical, quantile regression, or conformal/empirical backtest residual intervals).
- Inspect residuals: check for remaining autocorrelation, bias (systematic over/under-forecasting), and error spikes around holidays/events.
- Verify **coverage** on backtests (do 80% intervals actually contain ~80% of realized values?).
- Reconcile hierarchical forecasts when sub-series must sum to totals.

### 6. Document Limitations & Operational Triggers
Highlight:
- Known blind spots (unseen events, structural shifts, new cold-start series).
- Retraining cadence and alert thresholds for sustained forecast bias or WAPE spikes.

## Common Pitfalls

- Evaluating with random K-fold CV (massive temporal leakage).
- Using MAPE on intermittent/zero-heavy series (division by zero / exploded penalties).
- Passing future actuals of exogenous variables into backtests (unrealistic accuracy).
- Building lag features from the validation horizon accidentally (`shift` direction bug).
- Presenting point forecasts with no uncertainty bands to budget/capacity planners.

## Worked Example
**Illustrative Example — Walk-Forward Split (No Shuffle):** Train Months 1–12 -> Val Month 13; Train 1–13 -> Val Month 14. Benchmark against seasonal naive (`y[t-7]` weekly) using MAE/WAPE and report 80%/95% intervals.

## Completion Checklist

- [ ] Frequency, missing periods, outages, and seasonality were audited.
- [ ] Forecast horizon, lag constraints, and zero-safe metrics are defined.
- [ ] Model beats naive and seasonal-naive baselines on rolling backtests.
- [ ] Residual bias/autocorrelation and interval coverage were verified.
- [ ] Future-regressor availability matches real deployment conditions.

---

## Skill: `13-productivity/decision-making-frameworks/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Decision-Making Frameworks

Use this skill when comparing complex options, resolving tradeoffs or uncertainty, breaking analysis paralysis, auditing high-stakes choices, or documenting decisions so they remain understandable later.

## Core Principles

- **Match decision rigor to reversibility:** Move fast on reversible choices; slow down and scrutinize irreversible or high-blast-radius ones.
- **Always compare against the real alternative:** Include "do nothing / wait" and opportunity cost, not just competing shiny options.
- **Expose hidden assumptions:** Weak decisions usually fail from untested assumptions, not arithmetic errors.
- **Document *why*, not just *what*:** Future you needs the reasoning and tradeoffs, especially when conditions shift.

## Step-by-Step Workflow

### 1. Classify Decision Type & Speed
- **Type 2 (Reversible / Low cost to undo):** Decide with ~70% confidence, set a quick checkpoint, and learn from reality.
- **Type 1 (Hard to reverse / High blast radius):** Gather targeted evidence, seek disconfirming views, run a pre-mortem, and document criteria before deciding.

Define the **decision deadline** and the **exact decision owner**.

### 2. Frame the Decision & Real Options
State in 1–2 sentences:
- What problem must be solved now?
- What happens if we do nothing or wait?
- List **3–4 realistic options** (avoid false binary "Option A vs nothing" framing when a staged pilot or hybrid exists).

### 3. Evaluate Using Weighted Criteria
When options have competing tradeoffs:
1. Pick **3–6 decision criteria** that genuinely matter (e.g., correctness, cost, speed, maintainability, risk, security, user value).
2. Assign weights before scoring so you don't reverse-engineer the winner.
3. Score each option honestly with **evidence/reasoning**, noting high-uncertainty cells.
4. Highlight **deal-breakers (hard constraints)** separately—a high total score cannot override a security, legal, or safety violation.

### 4. Run a Quick Pre-Mortem (For Important Decisions)
Ask: *"Assume it is 6 months later and this decision failed badly. What are the 3 most plausible reasons?"*
For each serious failure mode, add:
- A cheap test/prototype to validate early, OR
- A concrete mitigation, OR
- A **kill/revisit trigger** (specific signal that prompts changing course).

### 5. Guard Against Common Biases
Pause briefly to check for:
- **Sunk-cost fallacy:** Would I choose this option fresh today with zero prior investment?
- **Confirmation bias:** What is the strongest argument *against* my preferred option?
- **Scope/optimism bias:** Are costs and timelines doubled safely against realistic history?
- **Analysis paralysis:** Will extra research actually change the choice, or only delay discomfort?

### 6. Record a Short Decision Log
Capture:
- Decision made, date, and owner
- Options considered & brief rationale
- Key assumptions, risks, and tradeoffs accepted
- Review date or condition that would trigger revisiting

## Common Pitfalls

- Spending days agonizing over trivial, easily reversible choices.
- Comparing ideal features of Option B against worst-case flaws of Option A.
- Ignoring opportunity cost (what this choice blocks you from doing).
- Failing to write down accepted risks, causing endless relitigation later.

## Output Template

```markdown
## Decision: [Short Title]
- **Date / Reversibility:** [Date] | [Reversible / Hard-to-reverse]
- **Options Considered:** [A, B, C, Do Nothing]
- **Chosen Option:** [Option]
- **Core Rationale:** [2–3 bullets grounded in criteria]
- **Tradeoffs & Risks Accepted:** [Key downsides + mitigations]
- **Revisit Trigger:** [Signal or date to re-evaluate]
```

## Completion Checklist

- [ ] Decision speed matches reversibility and blast radius.
- [ ] "Do nothing" and opportunity cost were considered.
- [ ] Hard constraints and tradeoffs are explicit.
- [ ] A pre-mortem and key bias checks were run for major choices.
- [ ] Reasoning and revisit triggers are recorded concisely.
