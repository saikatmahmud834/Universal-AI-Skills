# Universal-AI-Skills Bundle: Business, Design, Data Science & Productivity (Part 5/8)

> Auto-generated copyright-safe bundle. Contains 5 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `12-data-science/experimentation-ab-testing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Controlled Experimentation & A/B Testing

## When to Use
- Designing product/UI/pricing/algorithm A/B tests, sizing sample durations, or auditing whether an experiment lift is real.

## When Not to Use
- Observational analysis where randomization is impossible (use statistics-inference / data-analysis-fundamentals).

## Purpose
Generate trustworthy causal proof of what actually moves user behavior by preventing peeking bias, sample ratio mismatch (SRM), metric cherry-picking, and underpowered noise.

## Decision Rules
- **If** Launching ANY A/B test -> **Then** Pre-register BEFORE launch: (1) Falsifiable Hypothesis, (2) Randomization Unit (user/account/cluster), (3) ONE Primary Decision Metric, (4) Guardrail Metrics (crash, latency, churn, complaints), (5) Minimum Detectable Effect (MDE) + Fixed Sample/Duration (>=1-2 full weekly cycles).
- **If** Checking early Day-2 results and seeing 'p = 0.03! Ship now!' -> **Then** STOP—FORBID fixed-horizon peeking (inflates false positives >25%); wait until pre-registered sample size completes OR use a valid pre-planned sequential testing boundary.
- **If** Traffic split deviates meaningfully from expected 50/50 (e.g., 52.1% vs 47.9% with chi-square p < 0.001) -> **Then** HALT TRUST immediately—Sample Ratio Mismatch (SRM) proves broken randomization/logging; debug instrumentation BEFORE interpreting lift.
- **If** Result is statistically significant (p < 0.05) with tiny +0.08% lift below MDE or breaks a guardrail -> **Then** DO NOT ship blindly—weigh practical business value, confidence interval width, novelty decay, and guardrail harm.

## Workflow
1. 1. Pre-Register Design Doc (Hypothesis, Unit, Primary + Guardrails, MDE, Power=80%, Alpha=0.05, Full-Week Horizon).
2. 2. Verify Instrumentation & Run A/A or SRM Sanity Check.
3. 3. Hold Disciplined Horizon (zero unauthorized peeking or mid-test traffic tweaks).
4. 4. Analyze Effect Size + 95% CI + Guardrails + Novelty/Multiple-Testing Adjustment.
5. 5. Issue Honest Ship / Iterate / Rollback Verdict + Archive Learnings.

## Output Contract
- **experiment_doc:**
  - Hypothesis, Randomization Unit & Horizon
  - Primary Metric + Guardrail Metrics (exact formulas)
  - Power/MDE Sample Size Plan
  - SRM Check + Effect Size, 95% CI & Decision Verdict

## Failure Recovery
- **Failure:** Traffic is too low to detect realistic MDE within 4-6 weeks -> **Recovery:** Do NOT run a severely underpowered noisy A/B test—test a bolder change, use a higher-frequency upstream proxy metric, or validate qualitatively first.

## Anti-Patterns
- Peeking daily and stopping the instant p drops under 0.05.
- Scanning 20 metrics after launch and celebrating the 1 lucky metric that turned green (p-hacking).
- Ignoring Sample Ratio Mismatch (SRM) or network spillover interference.
- Declaring 'no difference' from an underpowered test that only had 20% power.

## Worked Example
- **scenario:** A/B test for 1-click onboarding template.
- **design:** Unit: new user_id (50/50) | Primary: 7d task-completion rate (baseline 30%, MDE +3pp, 80% power -> ~3,760/arm, min 14 days) | Guardrails: crash rate, Day-7 retention | Checks: SRM chi-square p=0.42 (clean) -> Result: +3.8pp (95% CI [+1.6, +6.0]), guardrails flat -> SHIP.

## Auto-Switch Triggers (Load Next Skill When)
- If Checking exact statistical tests, multiple-testing corrections, and CIs -> load `statistics-inference`
- If Monitoring shipped feature impact post-launch -> load `product-management`

## Verification Checklist
- [ ] Hypothesis, randomization unit, 1 primary metric, guardrails, and MDE/horizon locked pre-launch.
- [ ] SRM sanity check verified before reading lift.
- [ ] Zero unauthorized fixed-horizon peeking or post-hoc metric shopping.
- [ ] Decision weighs effect size, 95% CI, practical impact, and guardrails.

---

## Skill: `12-data-science/feature-engineering/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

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

---

## Skill: `12-data-science/machine-learning-workflows/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# End-to-End Disciplined Machine Learning Workflows

## When to Use
- Planning or building supervised/unsupervised ML models (tabular, NLP, vision, ranking) from business goal to production handoff.

## When Not to Use
- Simple deterministic rules where ML is unnecessary overhead, or post-deploy drift monitoring alone (use model-evaluation-monitoring).

## Purpose
Ship reliable, simple, reproducible ML models that beat real heuristics on the metrics that matter instead of chasing fragile leaderboard complexity.

## Decision Rules
- **If** Starting an ML project -> **Then** Ask FIRST: does a simple deterministic rule/SQL heuristic solve 90% of this? Always build and benchmark a trivial + heuristic baseline BEFORE training complex models.
- **If** Choosing train/validation/test split -> **Then** Match real deployment structure: Time-ordered split for temporal data, GroupKFold for repeated users/entities (zero user overlap across train/test!), Stratified split for imbalanced classes; lock test set untouched until final evaluation.
- **If** Selecting model family on tabular data -> **Then** Start with simple interpretable baseline (Logistic/Ridge) -> strong Gradient Boosted Trees (LightGBM/XGBoost/CatBoost) before touching heavy deep neural nets.
- **If** Iterating after baseline -> **Then** Run ERROR ANALYSIS on the worst validation failures (false positives/negatives by slice) to guide data/feature fixes rather than blind random hyperparameter sweeps.

## Workflow
1. 1. Frame Problem: Decision action, target label, cost of FP vs FN, latency/compute budget, non-ML baseline.
2. 2. Lock Leakage-Safe Split (Time/Group/Stratified) & Primary + Slice Metrics.
3. 3. Ship Simple Working Baseline End-to-End (pinned seeds, versioned data/code).
4. 4. Iterate via Error Analysis (data quality -> features -> model -> threshold/calibration).
5. 5. Final Holdout Verification + Model Card (limitations, fairness slices, serving spec, monitoring triggers).

## Output Contract
- **ml_model_card:**
  - Problem Framing, FP/FN Cost & Non-ML Baseline
  - Split Strategy & Leakage Audit
  - Experiment Ledger (Baseline -> Iterations on Same Split)
  - Holdout Metrics, Subgroup Slices, Calibration & Deployment Spec

## Failure Recovery
- **Failure:** Complex tuned model barely beats simple heuristic (+0.3% AUC) at 10x latency/ops cost -> **Recovery:** Ship the simpler interpretable model/heuristic honestly—complexity must pay for its maintenance burden.

## Anti-Patterns
- Tuning hyperparameters repeatedly on the final test set (test leakage).
- Randomly splitting time-series or multi-row-per-user data.
- Evaluating imbalanced 1% fraud detection using raw Accuracy (99% dummy accuracy).
- Shipping uncalibrated scores or undocumented non-reproducible notebooks.

## Worked Example
- **scenario:** Churn prediction workflow on 120k SaaS users.
- **ledger:** Split: temporal cutoff + GroupBy user_id -> Baseline (rule: inactive 14d): PR-AUC 0.41 -> Logistic Regression: 0.56 -> LightGBM + leak-free rolling usage + Platt calibration: 0.72 -> Verified on untouched holdout month + top-decile precision checked.

## Auto-Switch Triggers (Load Next Skill When)
- If Engineering leak-free domain features -> load `feature-engineering`
- If Setting production drift alerts and subgroup monitoring -> load `model-evaluation-monitoring`

## Verification Checklist
- [ ] Simple baseline benchmarked before complex modeling.
- [ ] Split matches real deployment (time/group/stratified) with untouched holdout test.
- [ ] Error analysis and subgroup/imbalance metrics evaluated (not just raw accuracy).
- [ ] Seeds, code, data snapshot, and preprocessing pipeline are reproducible.

---

## Skill: `12-data-science/model-evaluation-monitoring/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# ML Evaluation, Calibration & Production Monitoring

## When to Use
- Auditing a trained ML model before release, picking decision thresholds, or setting up production drift, quality, and rollback monitoring.

## When Not to Use
- Initial feature creation or baseline training (use machine-learning-workflows).

## Purpose
Prevent silent model decay, subgroup failures, and miscalibrated thresholds in production through rigorous slice audits and actionable drift/rollback gates.

## Decision Rules
- **If** Choosing evaluation metrics for imbalanced classification or regression -> **Then** Match real FP/FN business cost: Imbalanced classification -> PR-AUC, Precision@K, Recall at fixed FPR, Brier/ECE calibration (NEVER Accuracy alone); Regression -> MAE/RMSE/MAPE + tail p95 error.
- **If** Global test score looks strong (e.g., 0.88 AUC) -> **Then** Run SLICE & SUBGROUP EVALUATION (by region, device, cohort, rare class, demographic fairness where applicable)—never ship a model whose average hides catastrophic failure on a critical slice.
- **If** Using predicted probabilities for risk pricing, ranking, or thresholds -> **Then** Audit reliability/calibration curve (ECE/Brier) and optimize decision threshold explicitly on validation cost curve—NEVER assume default `0.5` is optimal.
- **If** Deploying a model into live production -> **Then** Monitor 4 pillars: (1) Pipeline health (null spikes, schema breaks, latency p95), (2) Input Feature Drift (PSI/KS), (3) Prediction Distribution Drift, (4) Delayed Ground-Truth Outcome Quality—paired with an instant fallback/rollback switch.

## Workflow
1. 1. Lock Cost-Aligned Offline Metrics + Threshold Operating Point + Calibration Audit.
2. 2. Run Slice, Edge-Case & Adversarial/OOD Stress Tests.
3. 3. Deploy Safely (Shadow / Canary rollout comparing live vs baseline).
4. 4. Wire Automated Alerts (Schema/Null breaks -> Drift -> Ground-Truth decay) with hysteresis to avoid alert fatigue.
5. 5. Document Retrain & Instant Rollback Runbook.

## Output Contract
- **eval_monitoring_spec:**
  - Cost-Aligned Metrics & Chosen Threshold
  - Subgroup/Slice Audit Table (highlighting worst slice)
  - Calibration & Stress-Test Results
  - Production Monitoring Thresholds + Fallback/Rollback Playbook

## Failure Recovery
- **Failure:** Production feature drift spikes suddenly after an upstream app change -> **Recovery:** Check upstream schema/logging bug FIRST (80% of 'drift' is broken ETL/nulls), switch safely to fallback model/heuristic if quality degrades, then fix pipeline before retraining.

## Anti-Patterns
- Reporting only global Accuracy on skewed classes.
- Leaving classification threshold at default 0.5 regardless of asymmetric FP/FN costs.
- Deploying models with zero null/schema monitoring or no rollback fallback.

## Worked Example
- **scenario:** Pre-release audit of a loan-default risk model.
- **audit:** Global ROC-AUC 0.84 hid poor recall (0.31) on thin-file rural applicants + overconfident probabilities (ECE 0.09). Fix: isotonic calibration + slice-specific review threshold + shadow deploy + PSI>0.2 alert with rule-based fallback.

## Auto-Switch Triggers (Load Next Skill When)
- If Investigating root cause of production pipeline drift -> load `root-cause-analysis`
- If Validating online lift of new model vs champion via A/B test -> load `experimentation-ab-testing`

## Verification Checklist
- [ ] Metrics and threshold align with real FP/FN costs (not raw accuracy/default 0.5).
- [ ] Worst-slice and subgroup performance audited alongside global averages.
- [ ] Probability calibration and OOD/null edge cases checked.
- [ ] Production health, drift, ground-truth alerts, and rollback playbook defined.

---

## Skill: `12-data-science/sql-data-workflows/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Correct, Fast & Maintainable SQL Data Workflows

## When to Use
- Writing analytical SQL, ETL/dbt transforms, cohort/funnel queries, reporting tables, or debugging slow/inflated SQL aggregations.

## When Not to Use
- Android Room Kotlin DAO/Migration APIs specifically (use 03-android/room-database).

## Purpose
Eliminate silent join fan-out (double-counted revenue!), NULL traps, and slow full-table scans by enforcing grain-first modular SQL and EXPLAIN verification.

## Decision Rules
- **If** Joining two or more tables before aggregating (`SUM`/`COUNT`) -> **Then** Verify the EXACT GRAIN (1:1, N:1, N:M) first and assert `COUNT(*) before join == expected count after join`—aggregate many-side tables inside a CTE BEFORE joining to prevent silent fan-out double-counting!
- **If** Writing multi-step analytics or transformations -> **Then** Use readable named CTEs (`WITH raw_orders AS (...), order_totals AS (...)`), explicit column lists (NEVER `SELECT *` in production pipelines), and standard `CASE`/window functions (`ROW_NUMBER()`, `LAG()`, `SUM() OVER`).
- **If** Filtering nullable columns or comparing `NOT IN (SELECT ...)` -> **Then** Remember SQL 3-valued NULL logic: NEVER use `NOT IN` on a nullable subquery (returns 0 rows if any NULL exists!)—use `NOT EXISTS` or `LEFT JOIN ... WHERE right.id IS NULL`.
- **If** A query runs slow on large tables -> **Then** Inspect `EXPLAIN (ANALYZE)` first, keep predicates sargable (`created_at >= '2026-01-01'` instead of `YEAR(created_at) = 2026`), filter early before joins, and partition/index hot filter keys.

## Workflow
1. 1. Lock Exact SQL Dialect (Postgres/BigQuery/Snowflake/SQLite/DuckDB) & Output Grain.
2. 2. Inspect Table Primary Keys, Join Cardinality & Timezone Conventions.
3. 3. Build Modular CTEs (Filter Early -> Pre-Aggregate Many-Sides -> Join -> Window/Final Projection).
4. 4. Run Sanity Checks (row-count conservation, NULL/zero-division `NULLIF`, duplicate PK check, total reconciliation).
5. 5. Check `EXPLAIN` Plan & Document Assumptions.

## Output Contract
- **sql_deliverable:**
  - Pinned SQL Dialect & Output Grain
  - Clean Modular CTE Query (explicit columns, zero fan-out)
  - Reconciliation / Data-Quality Check Queries

## Failure Recovery
- **Failure:** Revenue SUM doubles after adding a LEFT JOIN to shipments or coupons -> **Recovery:** Inspect 1:N multiplicity on the joined table (`GROUP BY order_id HAVING COUNT(*) > 1`), pre-aggregate the child table to 1 row per `order_id` inside a CTE, then re-join and confirm totals match.

## Anti-Patterns
- Joining two 1:N tables directly and summing revenue (silent catastrophic inflation).
- Using `NOT IN (subquery)` when the subquery can contain NULLs.
- Wrapping indexed timestamp columns in functions (`DATE(created_at) = ...`) destroying index usage.
- Using `SELECT *` or unguarded division (`/ total` without `NULLIF(total, 0)`).

## Worked Example
- **scenario:** Preventing fan-out & division-by-zero in monthly cohort revenue (Postgres).
- **sql:** WITH item_rev AS (SELECT order_id, SUM(amount) AS rev FROM order_items GROUP BY 1), paid_orders AS (SELECT o.user_id, DATE_TRUNC('month', o.created_at) AS mo, r.rev FROM orders o JOIN item_rev r USING (order_id) WHERE o.status = 'paid') SELECT mo, COUNT(DISTINCT user_id) AS buyers, SUM(rev) / NULLIF(COUNT(DISTINCT user_id), 0) AS arpu FROM paid_orders GROUP BY 1 ORDER BY 1;

## Auto-Switch Triggers (Load Next Skill When)
- If Analyzing cleaned SQL outputs for trends and anomalies -> load `data-analysis-fundamentals`
- If Optimizing slow DB indexes and server query latency -> load `performance-optimization`

## Verification Checklist
- [ ] Exact SQL dialect and output row grain stated explicitly.
- [ ] Join cardinality verified with zero silent fan-out double-counting.
- [ ] NULL traps (`NOT EXISTS`, `COALESCE`) and zero-division (`NULLIF`) guarded.
- [ ] Predicates stay sargable; `EXPLAIN` and total reconciliation checked.
