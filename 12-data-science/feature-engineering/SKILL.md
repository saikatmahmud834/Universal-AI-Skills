---
name: feature-engineering
description: "Leakage-free feature creation, encoding, scaling, imputation, temporal/aggregation features, and feature selection for tabular and predictive machine learning."
---

# Feature Engineering

## When to Use
When creating, encoding, scaling, and validating tabular/time/text features without data leakage. **When not to use:** Ad-hoc BI reporting (`sql-data-workflows`).

Use this skill when designing, transforming, debugging, or selecting input features for predictive models while preventing target leakage and ensuring training/serving parity.

## Core Principles

- **Zero target leakage:** Every feature must be strictly computable at *prediction time* using only information available then.
- **Fit transforms on train only:** Compute scalers, encoders, imputers, target encodings, and thresholds inside cross-validation folds—never on the full dataset.
- **Domain signal beats brute force:** Meaningful ratios, rates, recency, and interaction terms often outperform blind polynomial expansion.
- **Serving parity:** Design features that can be reproduced identically in batch training and live inference.

## Step-by-Step Workflow

### 1. Define the Prediction Point
Lock down:
- **Entity & prediction timestamp (`t`):** Exactly when the model makes a prediction.
- **Feature window:** Historical window available strictly *before* `t` (`<= t`, respecting data pipeline ingestion lag).
- **Label window:** Future period after `t` that defines the target.
- Any column updated *after* `t` (e.g., final order status, refund timestamp, account close date) is a leakage risk and must be excluded or rebuilt via point-in-time joins.

### 2. Build Domain-Grounded Features
Common high-signal patterns:
- **Numeric transforms:** `log1p(x)` for non-negative heavy skew, ratios (`a / (b + eps)`), differences, share-of-total, quantile bins (when non-monotonicity helps linear models).
- **Temporal & cyclical:** Day of week, hour, holiday flags, `sin`/`cos` encoding for periodic cycles when using smooth/distance models.
- **Recency, frequency, monetary (RFM):** Time since last event, rolling counts/sums/means/max/min over multiple horizons (`7d`, `30d`, `90d`), trend ratios (`last_7d / last_30d`).
- **Missingness indicators:** Binary flags (`was_missing_x`) when absence itself carries predictive signal.
- **Text / semi-structured:** Lengths, counts, regex flags, TF-IDF, or embeddings fit strictly within training folds.

### 3. Handle Categoricals Properly
- **Low cardinality:** One-hot encoding (`handle_unknown='ignore'`), dropping one column only if required by unregularized linear models.
- **High cardinality:** Frequency encoding, grouping rare categories into `"__rare__"`, or **out-of-fold smoothed target encoding** (never naive in-sample target means).
- **Ordinal:** Explicit domain-ordered integer mapping (do not rely on alphabetical sorting).
- **Tree models with native categorical support:** Use carefully and still evaluate overfitting on high-cardinality IDs.

### 4. Scale & Transform According to Model Family
- **Distance/gradient/linear models** (KNN, SVM, Logistic/Ridge/Lasso, Neural Nets): Standardize (`StandardScaler`) or robust-scale (`RobustScaler`) continuous features; handle skew.
- **Tree ensembles** (Random Forest, XGBoost, LightGBM, CatBoost): Monotonic scaling is generally unnecessary; focus on informative ratios, aggregations, and clean categorical handling.

### 5. Select & Prune Features Rigorously
- Remove constants, near-zero-variance noise, exact duplicates, and unstable raw IDs (unless intentionally modeled as embeddings/groups).
- Check feature importance using **validation-set permutation importance** or SHAP—not solely split-count importance (which biases toward high-cardinality features).
- Verify ablation: keep feature groups that improve **out-of-fold validation score** meaningfully and remain stable across time splits.
- Inspect high-correlation clusters when interpretability or linear stability matters.

### 6. Audit for Leakage Red Flags
Investigate immediately if:
- Validation score is suspiciously high or near-perfect.
- A single unexpected feature dominates importance.
- Feature availability differs between train and production (e.g., always populated historically, missing live).
- Performance collapses between random CV and time-based holdout.

## Common Pitfalls

- Fitting scalers, imputers, PCA, or target encoders on the entire dataset before splitting.
- Aggregating rolling features with future rows included (`center=True`, or forgetting `shift(1)`).
- Using raw autoincrement IDs that inadvertently encode timestamp or source system.
- Failing to handle unseen categories at inference time.
- Building hundreds of fragile features when pipeline parity cannot be maintained.

## Worked Example
**Illustrative Example — Leak-Free Rollup:** Compute `user_7d_spend` using *strictly prior* transactions (`t < prediction_time`), and fit scalers/encoders **only** inside each training fold—never on the full dataset.

## Completion Checklist

- [ ] Every feature is strictly available at prediction time (ingestion lag accounted for).
- [ ] All stateful encoders, imputers, and scalers are wrapped inside fold-safe pipelines.
- [ ] Unseen categories and missing values at inference time are handled cleanly.
- [ ] Features are validated by ablation on realistic splits (including temporal checks).
- [ ] Leakage red flags were explicitly reviewed.
