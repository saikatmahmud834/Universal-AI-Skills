---
name: "machine-learning-workflows"
description: "Execute ML projects from problem framing and non-ML baselines through leakage-safe splitting, iterative modeling, error analysis, probability calibration, and reproducible deployment readiness."
license: "MIT"
---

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
