# Universal-AI-Skills Bundle: Business, Design, Data Science & Productivity (Part 6/8)

> Auto-generated copyright-safe bundle. Contains 5 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `12-data-science/statistics-inference/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Applied Statistics & Rigorous Inference

## When to Use
- Choosing hypothesis tests, computing confidence intervals, checking power/sample size, interpreting p-values, or auditing statistical claims in research/business.

## When Not to Use
- Running full online product A/B rollout operations (use experimentation-ab-testing) or forecasting sequential time series (use time-series-forecasting).

## Purpose
Ensure every statistical conclusion states real effect size, uncertainty bounds, assumption validity, and exact scope of inference—never 'p < 0.05 = proven truth'.

## Decision Rules
- **If** Reporting ANY statistical test result -> **Then** ALWAYS report 4 numbers together: (1) Point Estimate / Effect Size (in real units), (2) Confidence/Credible Interval (e.g., 95% CI), (3) Sample Size `n`, and (4) p-value—NEVER report a bare p-value alone.
- **If** Choosing a test between groups -> **Then** Check distribution, independence, and variance FIRST: skewed continuous / outliers -> Mann-Whitney U, bootstrap CI, or Welch's t-test (prefer Welch's over equal-variance Student's t); binary proportions -> Fisher exact (small n) or two-proportion z/chi-square; clustered/repeated measures -> paired or mixed/clustered SE.
- **If** Running multiple subgroup tests or testing 10+ metrics simultaneously -> **Then** Apply explicit multiple-testing adjustment (Bonferroni / Holm / Benjamini-Hochberg FDR) OR label unadjusted findings strictly [Exploratory — Needs Confirmation].
- **If** Observed `p = 0.24` on a small sample (`n = 30`) -> **Then** NEVER conclude 'there is no effect!'—inspect the 95% CI width and power; absence of evidence is NOT evidence of absence.

## Workflow
1. 1. Lock Exact Question, Estimand (mean diff, median diff, odds ratio) & Independence Unit.
2. 2. Inspect Data & Check Assumptions (skew, clustering, missingness, sample size).
3. 3. Pick Valid Parametric / Non-Parametric / Bootstrap Method + Multiple-Testing Correction.
4. 4. Compute Effect Size, 95% CI & Practical Significance.
5. 5. Translate Plainly for Decision-Makers (what is proven vs uncertain vs non-causal).

## Output Contract
- **stats_report:**
  - Estimand, Independence Unit & Assumptions Checked
  - Method Chosen & Why (incl. Multiple-Testing Correction)
  - Effect Size + 95% CI + n + p-value
  - Plain-English Practical Verdict & Scope Limits

## Failure Recovery
- **Failure:** Heavy skew or non-standard metric (e.g., ratio of sums / p95 latency) violates textbook formulas -> **Recovery:** Use cluster-aware non-parametric Bootstrap confidence intervals (at the true independent user/entity level) instead of invalid normal-theory shortcuts.

## Anti-Patterns
- Interpreting p < 0.05 as '95% chance the hypothesis is true' or 'large practical impact'.
- Treating repeated events from the same user as independent rows (inflates false positives massively).
- Concluding 'zero effect' from an underpowered tiny sample.

## Worked Example
- **scenario:** Comparing skewed order values across 2 campaigns (n=400 vs 410).
- **analysis:** Heavy right skew detected -> Used Welch's t-test + 10,000-resample user-level Bootstrap CI -> Mean diff +$2.40 (95% CI [-$0.35, +$5.15], p=0.09); Median diff +$1.10 -> Verdict: inconclusive; wide CI includes meaningful upside and tiny loss, needs larger sample or clearer test.

## Auto-Switch Triggers (Load Next Skill When)
- If Designing randomized product A/B tests and SRM checks -> load `experimentation-ab-testing`
- If Auditing study designs in peer-reviewed papers -> load `scientific-literature-review`

## Verification Checklist
- [ ] Effect size, 95% CI, sample size n, and test method reported together.
- [ ] Independence unit, skew, and test assumptions checked before applying formulas.
- [ ] Multiple comparisons corrected or flagged [Exploratory].
- [ ] Statistical vs practical significance and observational causality limits stated honestly.

---

## Skill: `12-data-science/time-series-forecasting/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Time-Series Analysis & Leakage-Free Forecasting

## When to Use
- Forecasting demand, revenue, traffic, inventory, energy, or user metrics over future horizons.
- Auditing existing forecasting models for lookahead leakage or fake accuracy.

## When Not to Use
- Static cross-sectional classification/regression with no time horizon (use machine-learning-workflows).

## Purpose
Deliver reliable forecasts with honest uncertainty bands that genuinely beat simple seasonal naive benchmarks across multiple historical cutoffs.

## Decision Rules
- **If** Splitting time-series data for validation -> **Then** STRICTLY FORBID random K-fold shuffling—ALWAYS use chronological train -> future validation with ROLLING-ORIGIN / EXPANDING-WINDOW backtesting matching the exact production forecast horizon (`h`).
- **If** Building ANY forecasting model (ARIMA/ETS/Prophet/LightGBM/Deep) -> **Then** Benchmark FIRST against Simple Naive (`y_t = y_{t-1}`) and Seasonal Naive (`y_t = y_{t-s}`) on the exact same rolling backtest—never deploy a complex model that fails to beat Seasonal Naive!
- **If** Adding external regressors (weather, ad spend, price, promos) -> **Then** Include ONLY regressors genuinely KNOWN IN ADVANCE at forecast time (holidays, scheduled promos)—if a regressor itself must be forecasted, use its realistic forecasted value during backtesting (zero future-actual leakage!).
- **If** Presenting forecasts to planners/executives -> **Then** ALWAYS show calibrated PREDICTION INTERVALS (e.g., P10 / P50 / P90) alongside point estimates and explicitly warn on regime breaks (policy shift, launch, shock).
- **If** Selecting accuracy metrics on intermittent or zero-containing series -> **Then** Avoid raw MAPE (explodes to infinity at `y = 0`!)—use WAPE, sMAPE, MASE (relative to seasonal naive), or Pinball Loss for quantiles.

## Workflow
1. 1. Lock Frequency, Horizon `h`, Granularity & Decision Cost (under- vs over-forecast).
2. 2. Inspect Series: Missing timestamps, calendar/holiday effects (e.g., Eid/Diwali/Black Friday), trend, seasonality, regime shifts.
3. 3. Establish Chronological Rolling-Origin Backtest + Seasonal Naive Baseline.
4. 4. Iterate Progressively (ETS/ARIMA -> LightGBM with leak-free lags/calendar -> Quantile/Conformal Intervals).
5. 5. Monitor Forecast Bias & Error Drift by horizon step (`h=1` vs `h=14`).

## Output Contract
- **forecast_pack:**
  - Frequency, Horizon & Calendar/Regime Notes
  - Rolling-Origin Backtest Table (Seasonal Naive vs Candidate Models using MASE/WAPE/Pinball)
  - Calibrated P10/P50/P90 Forecast Output & Limitations

## Failure Recovery
- **Failure:** Recent structural shock (new pricing or sudden viral shift) invalidates 2-year historical trend -> **Recovery:** Shorten training window or apply heavier recency weighting, widen prediction intervals honestly, and combine short-term statistical trend with explicit scenario overlays.

## Anti-Patterns
- Using random train/test splits on time-series data (massive lookahead leakage).
- Skipping Seasonal Naive baseline and celebrating a complex model that performs worse.
- Reporting raw MAPE on series containing zeros or reporting single point estimates with zero uncertainty bands.

## Worked Example
- **scenario:** 14-day daily order forecast across Bangladesh Eid/weekend calendar.
- **backtest:** 6 rolling 14-day cutoffs -> Seasonal Naive (lag-7): WAPE 18.4%, MASE 1.00 -> LightGBM (lags 14/21/28 + day-of-week + movable lunar holiday calendar + conformal P10/P90): WAPE 11.2%, MASE 0.61 -> Approved for inventory planning.

## Auto-Switch Triggers (Load Next Skill When)
- If Engineering leak-free lag and rolling features safely -> load `feature-engineering`
- If Monitoring live forecast drift and bias post-deploy -> load `model-evaluation-monitoring`

## Verification Checklist
- [ ] Evaluated strictly via chronological rolling-origin backtesting (zero random splits).
- [ ] Beats Seasonal Naive benchmark on zero-safe metrics (WAPE/MASE/Pinball).
- [ ] External regressors verified known at forecast time (zero future-actual leakage).
- [ ] Calibrated prediction intervals (P10/P50/P90) and regime-break caveats included.

---

## Skill: `13-productivity/decision-making-frameworks/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Structured Decision-Making Frameworks

## When to Use
- Making important career, personal, technical, or team choices under ambiguity when pros/cons feel tangled.
- Choosing the right lightweight mental model without falling into analysis paralysis.

## When Not to Use
- Deep statistical/A/B evidence evaluation (use evidence-based-decision-making) or corporate competitive positioning (use business-strategy).

## Purpose
Convert messy dilemmas into fast, high-conviction, bias-checked decisions with clear accountability and revisit triggers.

## Decision Rules
- **If** Classifying decision stakes (Bezos 1-Way vs 2-Way Door) -> **Then** Reversible 2-Way Door (easy to undo) -> decide fast at ~70% info and learn by doing; Irreversible 1-Way Door (high cost to undo) -> slow down, gather disconfirming proof, run a Pre-Mortem, and cap downside.
- **If** Choosing a framework -> **Then** Pick STRICTLY ONE tool that fits: Multiple criteria -> Weighted Matrix (lock weights BEFORE scoring); Risk anxiety -> Pre-Mortem ('Assume it failed 6 months from now—why?'); Long-term career/life choice -> Regret Minimization + 10-10-10 (10 days / 10 months / 10 years).
- **If** Stuck between two nearly tied options for days -> **Then** Set a hard decision deadline + pick the option with HIGHER LEARNING/REVERSIBILITY VALUE—indecision itself is a hidden default choice.
- **If** Finalizing a significant choice -> **Then** Write a 5-line Decision Log (Date | Options | Key Assumptions | Why Chosen | Revisit Trigger) so you learn from process quality, not hindsight luck.

## Workflow
1. 1. State Exact Decision, Deadline & Reversibility (1-Way vs 2-Way).
2. 2. Surface Top 2-3 Real Options (always include Status Quo / Small Test).
3. 3. Apply ONE Matching Framework + Check Top Bias (sunk cost, status quo, optimism).
4. 4. Run 2-Minute Pre-Mortem & Downside Cap.
5. 5. Decide, Assign Next Action & Log Revisit Trigger.

## Output Contract
- **decision_card:**
  - Decision & 1-Way vs 2-Way Classification
  - Options Compared (Criteria/Tradeoffs)
  - Pre-Mortem Risk + Mitigation
  - Final Pick, Next Action & Revisit Trigger

## Failure Recovery
- **Failure:** Gathering endless extra info without making progress (analysis paralysis) -> **Recovery:** Ask 'What SINGLE missing fact would actually change my pick?'—if none exists, decide now and execute.

## Anti-Patterns
- Spending 2 weeks agonizing over a reversible 2-way door.
- Rigging weighted scores afterward to justify an emotional preference.
- Using 4 overlapping frameworks at once or never logging assumptions.

## Worked Example
- **scenario:** Should a solo dev quit job now vs validate app part-time for 90 days?
- **card:** Quitting immediately = 1-Way high-regret door; 90-day part-time validation = 2-Way door preserving runway. Pick: 90-day part-time sprint with pre-set quit trigger ($X stable MRR + 6m emergency fund).

## Auto-Switch Triggers (Load Next Skill When)
- If Evaluating complex technical tradeoffs with falsification tests -> load `reasoning`
- If Converting the chosen path into concrete execution milestones -> load `goal-setting-execution`

## Verification Checklist
- [ ] Reversibility (1-way vs 2-way) explicitly classified.
- [ ] At least 2 realistic options plus status quo/test compared fairly.
- [ ] Pre-mortem and cognitive-bias check applied.
- [ ] Concrete next step and revisit trigger logged.

---

## Skill: `13-productivity/goal-setting-execution/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Goal Setting & Lead-Indicator Execution

## When to Use
- Setting quarterly/annual OKRs, personal/creator/career milestones, or rescuing stalled goals that stay stuck on wishlists.

## When Not to Use
- Day-to-day inbox triage (use task-management) or multi-team software delivery schedules (use project-management).

## Purpose
Close the gap between wishing and shipping by linking a tiny number of crystal-clear outcomes to controllable daily/weekly lead actions and regular cadence reviews.

## Decision Rules
- **If** User lists 8-12 simultaneous 'top priority' goals for one quarter -> **Then** Enforce FOCUS CAP immediately: pick at most 1-3 Active Goals (and explicitly park the rest in a 'Not This Quarter' list)—chasing 10 goals guarantees finishing 0.
- **If** A goal is purely an outcome you cannot directly command ('Get 100k YouTube subscribers') -> **Then** Pair the Lag Outcome with 1-2 CONTROLLABLE LEAD BEHAVIORS ('Publish 1 high-QA video + 3 Shorts/week with verified hooks & CTR review for 12 weeks').
- **If** Planning execution obstacles (WOOP / If-Then Plan) -> **Then** Pre-commit exact recovery rules ('IF work runs late on Tuesday -> THEN execute 20-min minimum-viable script edit at 9 PM instead of skipping the whole week').
- **If** Mid-quarter progress falls behind pace -> **Then** Diagnose honestly during weekly review: fix bottleneck OR deliberately descope—never quietly abandon the tracker out of guilt.

## Workflow
1. 1. Cap to 1-3 Meaningful Goals + Explicit Not-Now List.
2. 2. Define Exact Outcome (Lag) + 1-2 Controllable Weekly Lead Indicators + Finish Date.
3. 3. Break into 2-Week Shippable Milestones (first milestone starts within 48h).
4. 4. Write 2-3 Concrete If-Then Obstacle Recovery Rules (WOOP).
5. 5. Track Binary Weekly Scorecard (Green/Yellow/Red) during Weekly Review.

## Output Contract
- **goal_execution_card:**
  - Active Goal (<=3 max) & Explicit Not-Now List
  - Lag Outcome vs Controllable Weekly Lead Behaviors
  - Milestones & 48-Hour First Action
  - If-Then Obstacle Plans & Weekly Scorecard

## Failure Recovery
- **Failure:** Missed 2 consecutive weeks on a goal -> **Recovery:** Trigger 'Never Miss Twice' reset—shrink the weekly lead behavior by 50% to rebuild momentum immediately rather than quitting all-or-nothing.

## Anti-Patterns
- Vague wishes ('get better at AI', 'grow channel') with zero measurable lead behavior or finish date.
- Tracking 10 parallel goals at once.
- All-or-nothing perfectionism where one missed day kills the whole month.

## Worked Example
- **scenario:** Quarter Goal: Ship Universal-AI-Skills V2 + Launch 8 AI Cinema Videos.
- **card:** Lag: 195 JSON skills live + 8 published videos by Day 90 | Lead: Complete 2 domains/day until repo ships, then 1 full pipeline video/week | If-Then: If phone/Termux time is short -> finish 1 small 2-skill block so streak never breaks.

## Auto-Switch Triggers (Load Next Skill When)
- If Turning weekly lead behaviors into daily sustainable habits -> load `habit-energy-systems`
- If Reviewing weekly progress and adjusting bottlenecks -> load `weekly-review-reflection`

## Verification Checklist
- [ ] Active goals capped at <=3 with an explicit Not-Now list.
- [ ] Every lag outcome paired with controllable weekly lead actions.
- [ ] Concrete If-Then obstacle plans and 48-hour first step defined.
- [ ] Connected to a simple weekly review scorecard.

---

## Skill: `13-productivity/habit-energy-systems/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Sustainable Habit & Energy Systems

## When to Use
- Building durable daily/weekly habits (coding, writing, studying, exercise, sleep), breaking phone/distraction loops, or fixing chronic fatigue and burnout.

## When Not to Use
- Clinical medical, sleep-disorder, or mental-health diagnosis (always refer to qualified clinicians).

## Purpose
Make positive behaviors automatic and high-energy by engineering environment friction and matching hard cognitive work to peak energy windows.

## Decision Rules
- **If** Building a new habit from scratch -> **Then** Anchor it via HABIT STACKING (`After [existing daily anchor], I will [tiny 2-min starter action]`) and reduce start friction to <20 seconds—never rely on motivation or giant 2-hour Day-1 leaps.
- **If** Breaking a bad distraction habit (doomscrolling, constant notification checks) -> **Then** INCREASE FRICTION deliberately (logout, app timer, phone in another room during deep blocks, monochrome mode) instead of relying on willpower.
- **If** Planning daily work blocks -> **Then** Protect peak energy hours strictly for high-leverage creative/deep work; push routine email, admin, and low-energy chores into afternoon energy dips.
- **If** Streak breaks on a tough or exhausting day -> **Then** Enforce the MINIMUM VIABLE FLOOR (e.g., 5 min or 1 small step) and 'Never Miss Twice'—zero shame spirals.

## Workflow
1. 1. Audit Current Energy Curve & Top Friction/Distraction Leaks (sleep, notifications, context-switching).
2. 2. Pick 1-2 Keystone Habits Only (not a 10-habit morning overhaul).
3. 3. Engineer Environment: Cut friction for good habits; add 20-second friction to bad habits.
4. 4. Define Standard Target + Tiny Bad-Day Floor + 'Never Miss Twice' Rule.
5. 5. Review Weekly & Tune Friction Rather Than Blaming Willpower.

## Output Contract
- **habit_system:**
  - Target Habit + Existing Anchor Cue (Habit Stack)
  - Environment Friction Tweaks (Good Easier / Bad Harder)
  - Normal Version vs 2-Minute Bad-Day Floor
  - Peak vs Low-Energy Daily Block Map

## Failure Recovery
- **Failure:** Chronic exhaustion persists despite clean scheduling and habit tweaks -> **Recovery:** Treat as an energy-deficit/recovery signal—protect sleep, cut active commitments, take real rest, and seek medical advice if fatigue is persistent.

## Anti-Patterns
- Trying to adopt 7 brand-new rigid habits simultaneously on Monday.
- Scheduling hardest creative/coding tasks during late-night depleted willpower.
- All-or-nothing guilt that turns 1 missed day into quitting for 2 months.

## Worked Example
- **scenario:** Building a daily 45-min coding/learning habit without phone distraction.
- **system:** Anchor: After morning tea -> Put phone in silent mode in next room (friction) -> Open pre-staged project tab (zero friction) -> Standard: 45 min deep block | Bad-Day Floor: 10 min / 1 small commit | Never Miss Twice.

## Auto-Switch Triggers (Load Next Skill When)
- If Protecting deep-work calendar blocks rigorously -> load `time-management-focus`
- If Checking habit friction weekly -> load `weekly-review-reflection`

## Verification Checklist
- [ ] Limited to 1-2 keystone changes with clear existing anchor cues.
- [ ] Relies on environment/friction design rather than raw willpower.
- [ ] Includes realistic bad-day 2-minute floor and Never-Miss-Twice rule.
- [ ] Aligns deep tasks with peak energy and stays non-clinical/safe.
