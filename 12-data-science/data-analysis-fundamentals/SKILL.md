---
name: data-analysis-fundamentals
description: "Structured exploratory data analysis (EDA), metric framing, segmentation, anomaly investigation, and decision-ready analytical reporting."
---

# Data Analysis Fundamentals

## When to Use
When framing analytical questions, exploring datasets (EDA), checking data quality, and summarizing findings. **When not to use:** Causal A/B tests (`experimentation-ab-testing`) or predictive ML (`machine-learning-workflows`).

Use this skill when exploring an unfamiliar dataset, answering an open-ended analytical question, investigating a metric drop or spike, or turning raw numbers into decision-ready insights.

## Core Principles

- Start with the decision, not the chart: clarify what action depends on the answer.
- Separate **observation** (what changed in the data), **interpretation** (plausible reasons), and **recommendation** (what to do next).
- Always check data quality, denominator definitions, and time windows before interpreting trends.
- Prefer simple, transparent comparisons (baselines, rates, medians, segments) over complex models until complexity is justified.

## Step-by-Step Workflow

### 1. Frame the Question
Define explicitly:
- **Decision/Goal:** What decision or hypothesis is being evaluated?
- **Unit of analysis:** User, session, order, account, day, or transaction?
- **Primary metric & denominator:** Exact formula, numerator, denominator, and filters.
- **Comparison baseline:** Prior period, YoY, target, control group, or benchmark.
- **Time window & granularity:** Date range, timezone, and lag/maturity window (e.g., 7-day conversion).

### 2. Inspect Data Scope & Grain
Before aggregating:
- Confirm row count, unique entity count, and expected grain (e.g., 1 row per order).
- Check date min/max, timezone, missing periods, and late-arriving data.
- Audit null rates, sentinel values (`-1`, `0`, `9999`, `"N/A"`), and obvious duplicates.
- Verify joins do not silently drop rows or multiply counts (fan-out).

### 3. Perform Exploratory Analysis
1. **Univariate checks:** Distribution shape, mean vs median, min/max, percentiles (`p10`, `p50`, `p90`, `p99`), top categories.
2. **Temporal trends:** Trend, seasonality, step changes, weekday/weekend effects, and missingness over time.
3. **Segmentation & mix shift:** Slice by key dimensions (channel, region, device, cohort, plan). Check whether aggregate change is driven by *within-segment change* or *composition/mix shift* (Simpson's paradox).
4. **Cohort & funnel views:** For lifecycle questions, compare aligned cohorts instead of mixing new and mature entities.
5. **Anomaly checks:** Distinguish tracking bugs/outages from real behavioral shifts.

### 4. Validate Findings
- Recompute headline numbers a second way (e.g., sum of segments equals total).
- Check sensitivity to outliers (compare with and without extreme values).
- Explicitly check for survivorship bias, selection bias, censoring, and confounding.
- Quantify uncertainty (sample size, range, or confidence interval) before generalizing.

### 5. Present Decision-Ready Insights
Structure the final output as:
1. **Executive summary:** 2–4 bullets answering the core question with exact numbers and timeframes.
2. **Key drivers & evidence:** Ranked findings backed by baseline comparisons and segment breakdowns.
3. **Caveats & limitations:** Data gaps, assumptions, censoring, or alternative explanations.
4. **Recommended next steps:** Specific, testable actions or follow-up analyses.

## Common Pitfalls

- Comparing an incomplete current period to a full prior period.
- Reporting averages on heavily skewed data without median or percentiles.
- Mistaking correlation or post-hoc patterns for causation.
- Filtering out failed/churned records and accidentally analyzing only survivors.
- Optimizing a vanity metric while ignoring guardrail metrics.

## Worked Example
**Illustrative Example — Metric Slice Check:** Overall conversion rose 12%, but segmenting by device shows mobile dropped 4% while desktop jumped 22% after checkout redesign—always check Simpson's paradox before reporting headline totals.

## Completion Checklist

- [ ] Metric formula, grain, and timeframe are stated explicitly.
- [ ] Data completeness, nulls, duplicates, and join fan-out were checked.
- [ ] Both aggregate and segmented views were reviewed (checked for mix shift).
- [ ] Findings distinguish facts, assumptions, and open uncertainties.
- [ ] Recommendations tie directly to the evidence.
