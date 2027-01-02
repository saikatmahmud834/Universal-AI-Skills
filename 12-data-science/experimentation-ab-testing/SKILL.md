---
name: "experimentation-ab-testing"
description: "Design, power, monitor, and analyze randomized A/B experiments cleanly with pre-registered primary + guardrail metrics, SRM checks, zero peeking bias, and practical-vs-statistical decision rigor."
license: "MIT"
---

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
