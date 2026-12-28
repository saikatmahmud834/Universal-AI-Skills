---
name: machine-learning-workflows
description: "End-to-end supervised and unsupervised ML workflows: problem framing, baseline-first modeling, leakage-free splitting, cross-validation, tuning, and error analysis."
---

# Machine Learning Workflows

## When to Use
When building end-to-end supervised/unsupervised pipelines from baseline model to split design, tuning, and deployment handoff. **When not to use:** Simple descriptive reporting (`data-analysis-fundamentals`).

Use this skill when framing a machine learning problem, designing training and validation pipelines, comparing models fairly, diagnosing underfitting/overfitting, or preparing a model for real-world deployment.

## Core Principles

- **Confirm ML is needed:** If a simple rule, SQL heuristic, or summary statistic solves the problem reliably, start there.
- **Validation strategy mirrors deployment:** How you split data must match how the model will encounter future unseen data.
- **Simple baseline first:** Never tune complex models before measuring a dummy baseline and a fast interpretable baseline.
- **Iterate on errors and data quality, not just hyperparameters.**

## Step-by-Step Workflow

### 1. Frame the Problem & Success Criteria
Document before coding:
- **Real-world objective:** Decision or action powered by the prediction (and cost of false positives vs false negatives).
- **Task type:** Binary/multiclass classification, regression, ranking, forecasting, anomaly detection, or clustering.
- **Prediction unit & timing:** One prediction per what, when, and with what latency/batch budget?
- **Primary offline metric:** Tied to business value (e.g., PR-AUC for rare positives, MAE/RMSE/Pinball for regression, NDCG@k for ranking).
- **Minimum deployment bar & constraints:** Fairness, interpretability, memory/latency, privacy, and fallback behavior.

### 2. Design Leakage-Free Data Splits
Choose the split matching reality:
- **Independent tabular rows:** Stratified K-fold (classification) or K-fold (regression).
- **Repeated entities (multiple rows per user/patient/device):** `GroupKFold` / `StratifiedGroupKFold` so the same entity never appears in both train and validation.
- **Temporal prediction (predicting future from past):** Time-based split or expanding/rolling window CV—never randomly shuffle future rows into training.
- **Final untouched test set:** Lock a final holdout set used *once* for final reporting, never for tuning decisions.

### 3. Build Baselines in Order
1. **Sanity baseline:** Constant/majority/mean/naive persistence predictor (proves pipeline and metric direction).
2. **Simple interpretable baseline:** Regularized linear/logistic regression or shallow decision tree with minimal clean features.
3. **Strong tabular baseline:** Gradient boosted trees (LightGBM/XGBoost/CatBoost) or Random Forest.
4. **Complex models (only if justified):** Deep learning, stacking, or ensembles—adopt only when measurable lift outweighs operational cost.

### 4. Train, Tune, and Prevent Overfitting
- Wrap preprocessing + estimator in a single reproducible pipeline (fixed seeds, pinned configs/versions).
- Measure **train vs validation gap** across folds (mean and standard deviation, not just best fold).
- Diagnose systematically:
  - *High train & val error (underfitting):* Better features, lower regularization, richer model.
  - *Low train error, high val error (overfitting):* More data, simpler model, stronger regularization, early stopping, feature pruning.
- Tune systematically (random/Bayesian search on validation folds) *after* data, split, and features are solid.
- Save exact hyperparameters, data snapshot/version, feature list, and validation scores for reproducibility.

### 5. Conduct Error Analysis
Before declaring victory:
- Inspect the **worst predictions** (largest residuals, high-confidence wrong classifications).
- Slice errors across key segments (time, region, frequency bucket, minority groups, rare classes).
- Check whether errors come from label noise, missing features, distribution shift, class imbalance, or ambiguity in problem definition.
- Tune **decision thresholds** on validation data for the actual cost matrix—do not blindly accept `0.5`.

### 6. Prepare for Deployment
- Define fallback behavior when inputs are missing, out-of-range, or model service fails.
- Plan shadow deployment or A/B test comparing the ML model against the existing baseline in production.
- Hand off monitoring specs (inputs, prediction distribution, delayed ground-truth metrics).

## Common Pitfalls

- Optimizing accuracy on heavily imbalanced datasets.
- Random-splitting grouped or time-ordered data and reporting inflated offline metrics.
- Tuning hyperparameters repeatedly on the test set (silent test-set overfitting).
- Reporting a single split score without variance across folds or time windows.
- Jumping to deep learning on small clean tabular datasets before trying simple/GBDT baselines.

## Worked Example
**Illustrative Example — Baseline First:** Before tuning gradient boosting, benchmark a naive rule and Logistic Regression on the same time-ordered split; ship complexity only when validation lift justifies maintenance cost.

## Completion Checklist

- [ ] Task, unit, prediction timing, cost tradeoffs, and primary metric are defined.
- [ ] Split strategy prevents group and temporal leakage; final holdout is untouched during tuning.
- [ ] Simple heuristic and interpretable baselines were benchmarked first.
- [ ] Cross-validation reports mean, spread, and train/val gap.
- [ ] Error analysis and slice checks were completed before finalizing.
