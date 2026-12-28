---
name: model-evaluation-monitoring
description: "Model evaluation beyond aggregate accuracy: metric selection, calibration, slice/fairness auditing, drift detection, shadow testing, and production monitoring."
---

# Model Evaluation and Monitoring

Use this skill when rigorously evaluating trained models before release, auditing calibration and subgroup performance, designing offline-to-online checks, or setting up production monitoring and retraining policies.

## Core Principles

- **No single scalar tells the full story:** Combine primary performance metrics with calibration, worst-slice performance, and operational costs.
- **Offline gains must survive reality:** Static validation sets age; monitor data quality, input drift, prediction drift, and delayed outcomes continuously.
- **Actionable alerts only:** Every monitoring metric should map to a clear investigation or rollback trigger—avoid alert fatigue.

## Step-by-Step Workflow

### 1. Select Metrics Aligned to the Task & Cost

| Task Type | Core Metrics | When / Why |
|---|---|---|
| Binary classification (balanced) | ROC-AUC, Log Loss, Accuracy, F1 | Ranking + probability quality |
| Binary classification (imbalanced) | PR-AUC, Precision@k / Recall@k, F-beta | Focuses on rare positives without TN inflation |
| Multiclass classification | Macro-F1, Weighted-F1, Log Loss, Confusion Matrix | Exposes weak minority classes |
| Regression | MAE, RMSE, MedAE, R², Bias | Distinguishes typical vs tail errors |
| Ranking / recommendation | NDCG@k, MRR, Recall@k, Coverage | Rewards relevant top positions |
| Probability quality | Brier score, Log Loss, ECE / reliability curve | Essential when scores feed decisions/pricing |

Always compare metrics against:
- Previous production model or rule heuristic.
- Expected business payoff/cost across candidate **decision thresholds**.

### 2. Check Calibration & Thresholds
- Plot a **reliability diagram** (predicted probability vs observed event rate across bins).
- Remember: tree ensembles and SVMs can rank well (high AUC) yet produce poorly calibrated probabilities.
- If exact probabilities matter, calibrate using **Platt scaling (sigmoid)** or **isotonic regression** fit on a separate calibration/validation split (never on train data).
- Report confusion matrices (`TP, FP, TN, FN`) and cost curves at the chosen operating threshold.

### 3. Perform Slice, Robustness & Fairness Audits
Break down performance across meaningful subgroups:
- Core business segments (region, device, customer tier, volume bucket).
- Time slices (recent weeks vs older months, peak vs off-peak).
- Edge cases (cold-start users, missing fields, extreme inputs).
- Protected/sensitive attributes where applicable and legally permitted—check parity gaps in false positive rate, false negative rate, and calibration (document tradeoffs explicitly, since competing fairness criteria cannot all hold simultaneously when base rates differ).
- Report sample sizes per slice so tiny noisy slices aren't over-interpreted.

### 4. Set Up Production Monitoring Layers
Monitor four distinct layers:
1. **Service & pipeline health:** Latency (`p50`/`p95`/`p99`), error/timeout rates, missing input rates, schema violations, fallback invocation rate.
2. **Input feature drift (covariate shift):** Compare live feature distributions to training/reference baselines (e.g., PSI, KS/Wasserstein distance, null/category-frequency shifts). Treat drift alerts as *investigation triggers*, not automatic retraining triggers.
3. **Prediction drift:** Monitor score distributions, positive prediction rate, quantile shifts, and confidence collapse (early warning before labels arrive).
4. **Outcome performance (ground truth):** Track delayed business/ML metrics as labels mature, stratified by cohort and key slices.

### 5. Define Safe Rollout & Maintenance Triggers
- **Rollout path:** Shadow mode (log predictions without acting) -> canary/ramp -> A/B test against incumbent -> full rollout with instant rollback toggle.
- **Incident response rules:** Clear owners and thresholds for rollback, fallback to heuristic, upstream data-pipeline bug triage, or model retraining.
- **Retraining policy:** Scheduled cadence or performance-triggered retraining—always validating the candidate model on fresh temporal holdouts before promotion.

### 6. Produce an Evaluation Report / Model Card Summary
Document:
- Intended use and out-of-scope uses.
- Dataset scope, split dates, and known biases.
- Overall, threshold, calibration, and subgroup metrics (with baseline comparisons).
- Known failure modes, rollback thresholds, and monitoring links/ownership.

## Common Pitfalls

- Celebrating higher ROC-AUC while ignoring degraded precision at the actual operating threshold or degraded minority-slice recall.
- Using uncalibrated probability outputs directly in expected-value formulas (`p * payout`).
- Treating raw input drift (PSI spike) as proof the model broke—verify feature pipelines and real performance first.
- Having zero fallback or rollback mechanism when upstream schema changes unexpectedly.
- Retraining blindly on corrupted or biased post-incident data.

## Worked Example
**Illustrative Example — Imbalanced Metric Check:** On 1% fraud data, dummy model hits 99% accuracy with 0% recall. Track PR-AUC, recall@fixed-precision, and slice false-positive rates across regions.

## Completion Checklist

- [ ] Metrics match task imbalance, business cost, and baseline comparisons.
- [ ] Calibration and operating thresholds were evaluated on held-out data.
- [ ] Subgroup, cold-start, and recent-time slice audits include sample sizes.
- [ ] Monitoring covers pipeline health, feature drift, prediction drift, and ground truth.
- [ ] Rollout, fallback, rollback, and retraining triggers are documented.
