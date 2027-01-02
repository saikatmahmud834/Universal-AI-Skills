---
name: "model-evaluation-monitoring"
description: "Evaluate models beyond aggregate averages using cost-aligned metrics, probability calibration, worst-slice/fairness audits, and production drift/latency monitoring with clear rollback playbooks."
license: "MIT"
---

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
