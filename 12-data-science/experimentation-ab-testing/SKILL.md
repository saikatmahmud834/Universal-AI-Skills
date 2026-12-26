---
name: experimentation-ab-testing
description: "A/B test design, hypothesis specs, sample-size and MDE planning, randomization, SRM checks, peeking prevention, guardrail metrics, and causal readout interpretation."
---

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
