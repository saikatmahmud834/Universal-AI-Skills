---
name: "time-series-forecasting"
description: "Build honest, calibrated time-series forecasts using strict chronological rolling-origin backtesting, seasonal naive baselines, decomposition, prediction intervals, and explicit holiday/regime-break handling."
license: "MIT"
---

# Time-Series Analysis & Leakage-Free Forecasting

## When to Use
- Forecasting demand, revenue, traffic, inventory, energy, or user metrics over future horizons.
- Auditing existing forecasting models for lookahead leakage or fake accuracy.

## When Not to Use
- Static cross-sectional classification/regression with no time horizon (use machine-learning-workflows).

## Purpose
Deliver reliable forecasts with honest uncertainty bands that genuinely beat simple seasonal naive benchmarks across multiple historical cutoffs.

## Decision Rules
- **If** Splitting time-series data for validation -> **Then** STRICTLY FORBID random K-fold shuffling—ALWAYS use chronological train -> future validation with ROLLING-ORIGIN / EXPANDING-WINDOW backtesting matching the exact production forecast horizon (`h`).
- **If** Building ANY forecasting model (ARIMA/ETS/Prophet/LightGBM/Deep) -> **Then** Benchmark FIRST against Simple Naive (`y_t = y_{t-1}`) and Seasonal Naive (`y_t = y_{t-s}`) on the exact same rolling backtest—never deploy a complex model that fails to beat Seasonal Naive!
- **If** Adding external regressors (weather, ad spend, price, promos) -> **Then** Include ONLY regressors genuinely KNOWN IN ADVANCE at forecast time (holidays, scheduled promos)—if a regressor itself must be forecasted, use its realistic forecasted value during backtesting (zero future-actual leakage!).
- **If** Presenting forecasts to planners/executives -> **Then** ALWAYS show calibrated PREDICTION INTERVALS (e.g., P10 / P50 / P90) alongside point estimates and explicitly warn on regime breaks (policy shift, launch, shock).
- **If** Selecting accuracy metrics on intermittent or zero-containing series -> **Then** Avoid raw MAPE (explodes to infinity at `y = 0`!)—use WAPE, sMAPE, MASE (relative to seasonal naive), or Pinball Loss for quantiles.

## Workflow
1. 1. Lock Frequency, Horizon `h`, Granularity & Decision Cost (under- vs over-forecast).
2. 2. Inspect Series: Missing timestamps, calendar/holiday effects (e.g., Eid/Diwali/Black Friday), trend, seasonality, regime shifts.
3. 3. Establish Chronological Rolling-Origin Backtest + Seasonal Naive Baseline.
4. 4. Iterate Progressively (ETS/ARIMA -> LightGBM with leak-free lags/calendar -> Quantile/Conformal Intervals).
5. 5. Monitor Forecast Bias & Error Drift by horizon step (`h=1` vs `h=14`).

## Output Contract
- **forecast_pack:**
  - Frequency, Horizon & Calendar/Regime Notes
  - Rolling-Origin Backtest Table (Seasonal Naive vs Candidate Models using MASE/WAPE/Pinball)
  - Calibrated P10/P50/P90 Forecast Output & Limitations

## Failure Recovery
- **Failure:** Recent structural shock (new pricing or sudden viral shift) invalidates 2-year historical trend -> **Recovery:** Shorten training window or apply heavier recency weighting, widen prediction intervals honestly, and combine short-term statistical trend with explicit scenario overlays.

## Anti-Patterns
- Using random train/test splits on time-series data (massive lookahead leakage).
- Skipping Seasonal Naive baseline and celebrating a complex model that performs worse.
- Reporting raw MAPE on series containing zeros or reporting single point estimates with zero uncertainty bands.

## Worked Example
- **scenario:** 14-day daily order forecast across Bangladesh Eid/weekend calendar.
- **backtest:** 6 rolling 14-day cutoffs -> Seasonal Naive (lag-7): WAPE 18.4%, MASE 1.00 -> LightGBM (lags 14/21/28 + day-of-week + movable lunar holiday calendar + conformal P10/P90): WAPE 11.2%, MASE 0.61 -> Approved for inventory planning.

## Auto-Switch Triggers (Load Next Skill When)
- If Engineering leak-free lag and rolling features safely -> load `feature-engineering`
- If Monitoring live forecast drift and bias post-deploy -> load `model-evaluation-monitoring`

## Verification Checklist
- [ ] Evaluated strictly via chronological rolling-origin backtesting (zero random splits).
- [ ] Beats Seasonal Naive benchmark on zero-safe metrics (WAPE/MASE/Pinball).
- [ ] External regressors verified known at forecast time (zero future-actual leakage).
- [ ] Calibrated prediction intervals (P10/P50/P90) and regime-break caveats included.
