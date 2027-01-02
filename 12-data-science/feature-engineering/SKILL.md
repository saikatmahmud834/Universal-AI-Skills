---
name: "feature-engineering"
description: "Engineer high-signal, point-in-time-safe ML features (numeric, categorical, temporal, interaction, text) inside reproducible scikit-learn/SQL pipelines with zero train-test leakage or training-serving skew."
license: "MIT"
---

# Leak-Free Feature Engineering & Pipelines

## When to Use
- Designing, selecting, and validating features for tabular, time-series, or ranking ML models.
- Auditing existing ML pipelines for target leakage or training-serving skew.

## When Not to Use
- Basic raw CSV schema cleanup before modeling (use data-cleaning-wrangling).

## Purpose
Lift real out-of-sample model accuracy sustainably through domain-grounded features while strictly preventing subtle data leakage that creates fake offline scores.

## Decision Rules
- **If** Fitting ANY stateful preprocessor (scaler, imputer, target encoder, PCA, TF-IDF) -> **Then** Fit STRICTLY inside the training fold ONLY (`Pipeline`/`ColumnTransformer`), NEVER on the combined train+val/test set—global fitting causes silent data leakage.
- **If** Creating temporal, rolling, lag, or user-history features -> **Then** Enforce strict POINT-IN-TIME correctness (`timestamp < prediction_time`, e.g., `.shift(1)` before rolling)—NEVER let future rows or post-outcome columns leak into features.
- **If** Evaluating a newly engineered feature -> **Then** Prove measurable CV improvement over a clean baseline BEFORE keeping it—prune noisy, redundant, or high-latency features that add complexity without gain.
- **If** Feature will serve live production predictions -> **Then** Verify exact online availability, null/unseen-category fallback handling, and parity between offline training SQL/Python and online inference logic.

## Workflow
1. 1. Lock Prediction Timestamp & Target Definition (what is legally known at inference time?).
2. 2. Audit Leakage Traps (post-outcome IDs, updated_at timestamps, global aggregates).
3. 3. Build Domain Features Incrementally (ratios, cyclical time, leak-free lags, out-of-fold target/frequency encoding, missingness indicators).
4. 4. Encapsulate Inside Reproducible Pipeline handling unseen categories and nulls gracefully.
5. 5. Ablation Test vs Baseline on proper CV/time split + Prune weak features.

## Output Contract
- **feature_spec:**
  - Prediction-Time & Leakage Audit
  - Feature Dictionary (Name | Formula | Inference Availability | Missing/Unseen Policy)
  - CV Ablation Table (Baseline vs +Features)

## Failure Recovery
- **Failure:** Offline validation score jumps suspiciously to 0.99 AUC overnight -> **Recovery:** STOP and suspect TARGET LEAKAGE immediately—inspect top feature importances for post-event timestamps, status codes, or future aggregates.

## Anti-Patterns
- Fitting scalers, imputers, or target encoders on the full dataset before train/test split.
- Using columns updated AFTER the event occurred (e.g., `refund_reason` to predict fraud at checkout).
- Shipping 300 unpruned collinear features with zero ablation proof.

## Worked Example
- **scenario:** Preventing leakage in 7-day rolling user spend.
- **fix:** Leaky: `df.groupby('user')['spend'].rolling(7).mean()` (includes current row's outcome). Safe: sort by timestamp -> `.shift(1).rolling(7, min_periods=1).mean()` -> computed strictly inside time-split pipeline.

## Auto-Switch Triggers (Load Next Skill When)
- If Running full baseline-to-deployment ML pipeline -> load `machine-learning-workflows`
- If Designing temporal splits for forecasting models -> load `time-series-forecasting`

## Verification Checklist
- [ ] All scalers/encoders/imputers fit strictly on training folds inside a Pipeline.
- [ ] Every feature is verified available at exact prediction timestamp (zero leakage).
- [ ] Unseen categories and missing values handled deterministically.
- [ ] Kept features proved real out-of-sample CV lift over baseline.
