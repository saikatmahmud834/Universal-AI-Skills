---
name: time-series-forecasting
description: "Time-series decomposition, naive and statistical baselines, temporal backtesting, horizon uncertainty, seasonality handling, and multi-step forecasting workflows."
---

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
