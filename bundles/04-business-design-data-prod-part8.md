# Universal-AI-Skills Bundle: Business, Design, Data Science & Productivity (Part 8/11)

> Auto-generated copyright-safe bundle. Contains 4 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `12-data-science/experimentation-ab-testing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Experimentation and A/B Testing

Use this skill when designing online or offline randomized experiments, calculating required sample size/duration, debugging invalid tests, or writing rigorous experiment readouts and ship/no-ship recommendations.

## Core Principles

- **Randomization is the foundation of causality:** Protect assignment integrity before trusting any metric delta.
- **Pre-register decisions before launch:** Define primary metric, guardrails, minimum detectable effect (MDE), duration, and decision rule up front.
- **One primary decision metric:** Secondary metrics explain *why*; guardrail metrics protect against hidden harm.
- **Respect fixed horizons:** Do not stop early just because `p < 0.05` unless using a valid sequential testing method.

## Step-by-Step Workflow

### 1. Write an Experiment Spec
Before starting:
- **Hypothesis:** "If we change X for audience Y, primary metric Z will move by at least MDE because of mechanism M."
- **Randomization unit:** User, account/workspace, session, or geo/cluster. Match the unit to the treatment experience and interference risk (avoid splitting users across accounts or social networks).
- **Eligibility & trigger:** Point where a unit truly becomes exposed to the treatment (log exposure only when the treatment can actually take effect to avoid dilution).
- **Metrics:**
  - *Primary (OEC):* 1 metric tied directly to business/user value.
  - *Secondary/diagnostic:* Funnel/engagement steps explaining the mechanism.
  - *Guardrails:* Latency, crash rate, error rate, refund/churn rate, support tickets.
- **Decision rule:** Clear ship, iterate, hold, or kill criteria.

### 2. Plan Sample Size & Runtime
Estimate using:
- Baseline conversion rate or metric mean & variance.
- **MDE:** Smallest *practically worthwhile* lift (not wishful thinking).
- Significance level `alpha` (typically `0.05`, two-sided) and power `1 - beta` (typically `0.80`).
- Expected eligible traffic per variant and ramp percentage.

Duration rule:
- Run for **full weekly cycles** (usually at least 1–2 complete weeks) to capture weekday/weekend behavior.
- Add maturity buffer for delayed metrics (e.g., 7-day retention or return rate).

### 3. Monitor Health & Guardrails (Without Peeking Decisions)
During the run, check **data quality only**:
- **Sample Ratio Mismatch (SRM):** Run a chi-square goodness-of-fit test on observed vs expected assignment counts (e.g., 50/50). Treat `p < 0.001` as a blocker—do not analyze metric lift until the assignment/logging bug is fixed.
- **Triggering symmetry:** Treatment and control enter exposure at matching rates.
- **Pre-exposure balance (AA check):** Prior-period metrics should look balanced across variants.
- **Logging completeness & crashes:** Watch severe guardrail regressions or instrumentation drops.

### 4. Analyze Valid Results
Once runtime completes:
- Compute **intent-to-treat (ITT)** estimate across all randomized/exposed units (do not restrict to post-treatment converters or active users).
- Report absolute lift, relative lift, baseline, **95% CI**, and p-value.
- Check primary metric and all guardrails (apply variance reduction such as CUPED carefully if pre-experiment covariates are truly pre-assignment).
- Review pre-specified key segments (e.g., new vs returning, platform) for heterogeneity; treat post-hoc segment wins as hypotheses for a *follow-up* test, not proof.

### 5. Document the Readout
Include:
1. Decision recommendation (`Ship`, `Do Not Ship`, `Iterate`, or `Extend / Inconclusive`).
2. Health check summary (SRM result, exposure counts, runtime, missing data).
3. Table of primary, secondary, and guardrail metrics (Control, Treatment, Abs Diff, Rel Diff, 95% CI, p-value).
4. Caveats (novelty/primacy effect, seasonality, spillover/network interference, power limits).
5. Next steps and monitoring plan if shipped.

## Common Pitfalls

- **Peeking and early stopping** inflating false positive rates well above 5%.
- **Ignoring SRM** when a logging bug biases variant counts.
- **Analyzing per-order or per-session metrics** as independent when randomized by user (underestimates variance).
- **Dilution** from counting ineligible users who never reached the changed surface.
- **Mistaking novelty effects** (short-term curiosity bump) for durable gain.

## Completion Checklist

- [ ] Hypothesis, unit of randomization, primary metric, guardrails, and MDE are pre-defined.
- [ ] Duration covers full weekly cycles plus outcome maturity lag.
- [ ] SRM and instrumentation health checks passed before reading lifts.
- [ ] ITT analysis reports baseline, absolute/relative lift, and CI.
- [ ] Novelty, interference, and post-hoc slicing limits are disclosed.

---

## Skill: `12-data-science/feature-engineering/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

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

---

## Skill: `12-data-science/machine-learning-workflows/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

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

---

## Skill: `12-data-science/model-evaluation-monitoring/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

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
