# Universal-AI-Skills Bundle: Business, Design, Data Science & Productivity (Part 1/8)

> Auto-generated copyright-safe bundle. Contains 6 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `10-business/business-growth-scaling/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Sustainable Business Growth & Scaling

## When to Use
- Scaling marketing channels, team capacity, geography, or pricing AFTER initial repeatable product-market fit exists.
- Diagnosing leaky retention, rising CAC, or operational bottlenecks before pouring budget into growth.

## When Not to Use
- Pre-PMF early idea testing (use startup-validation) or designing initial revenue structure (use business-model-design).

## Purpose
Scale revenue profitably and durably by gating spend on retention, unit economics, and operational capacity rather than burning cash on leaky funnels.

## Decision Rules
- **If** Considering scaling paid acquisition spend or hiring rapidly -> **Then** Enforce the PRE-SCALE GATE first: verify stable/flat cohort retention, positive contribution margin, acceptable CAC payback (<6-12m), and onboarding/support capacity—NEVER scale a leaky bucket.
- **If** Evaluating acquisition channels -> **Then** Compare channels by LTV:CAC, payback period, cohort retention quality, and saturation ceiling—NOT raw cheap clicks or vanity signups.
- **If** Forecasting expansion -> **Then** Build Downside / Base / Upside scenarios with explicit cash-runway impact and hard STOP-LOSS triggers ('pause spend if Day-30 churn exceeds X% or payback exceeds Y months').
- **If** Single channel drives >80% of growth (e.g., one algorithm or ad network) -> **Then** Flag platform concentration risk and build a second repeatable channel before over-committing fixed overhead.

## Workflow
1. 1. Run Scaling-Readiness Gate: Cohort retention, unit economics, support/ops capacity, cash runway.
2. 2. Map Growth Engine & Biggest Leak (Acquisition -> Activation -> Retention -> Referral -> Revenue).
3. 3. Fix Retention/Onboarding Leaks BEFORE increasing top-of-funnel spend.
4. 4. Stage Controlled Pilots with explicit Downside/Base/Upside scenarios and stop-loss gates.
5. 5. Monitor Growth Quality (cohort churn, support load, net margin, cash conversion).

## Output Contract
- **growth_plan:**
  - Scaling-Readiness Gate (PASS/HOLD + Leaks)
  - Channel Unit-Economics Table (CAC | Payback | Cohort Retention)
  - 3-Scenario Forecast & Cash Runway
  - Staged Rollout Milestones + Stop-Loss Triggers

## Failure Recovery
- **Failure:** CAC spikes or churn rises right after scaling spend -> **Recovery:** Trip stop-loss gate immediately, roll spend back to profitable baseline, and diagnose channel-segment mismatch or onboarding breakdown.

## Anti-Patterns
- Pouring paid ad budget into a product with high Day-30 churn.
- Celebrating vanity signups/downloads while contribution margin is negative.
- Hiring ahead of repeatable demand or using deceptive dark-pattern growth hacks.

## Worked Example
- **scenario:** Channel scaling gate for a B2B SaaS moving ad spend $2k -> $15k/mo.
- **gate:** Verify CAC payback <6m AND Day-30 retention flat/rising on current cohorts. Stage 1: test $5k/mo for 30 days; Stop-Loss: pause immediately if payback >8m or support backlog >24h.

## Auto-Switch Triggers (Load Next Skill When)
- If Testing pre-PMF demand before scaling -> load `startup-validation`
- If Designing A/B tests to improve activation and retention -> load `experimentation-ab-testing`

## Verification Checklist
- [ ] Scaling readiness verified (retention, margins, ops capacity, cash runway).
- [ ] Channels evaluated on LTV/CAC, payback, and cohort quality (zero vanity metrics).
- [ ] Downside/Base/Upside scenarios and explicit stop-loss gates defined.
- [ ] Zero deceptive dark patterns or unverified financial promises.

---

## Skill: `10-business/business-model-design/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Business Model & Unit Economics Design

## When to Use
- Designing a new business model, pricing structure, monetization mix, or stress-testing margin sustainability.
- Mapping Business Model / Lean Canvas and unit-economics assumptions.

## When Not to Use
- Multi-year competitive moat positioning (use business-strategy) or detailed operational SOPs (use operations-management).

## Purpose
Turn a product idea into a financially plausible, customer-aligned value engine with transparent unit economics and clear tests for riskiest pricing assumptions.

## Decision Rules
- **If** Choosing a pricing/revenue model (one-time, subscription, usage-based, freemium, licensing, services) -> **Then** Align pricing metric directly with how customers experience value AND match their cash-flow/purchasing habits (e.g., local mobile affordability vs B2B annual invoicing).
- **If** Calculating unit economics (ARPU, gross/contribution margin, CAC, LTV, payback) -> **Then** Use strictly CONSISTENT time periods, include ALL variable costs (AI API/GPU tokens, payment fees, hosting, support), and tag every unmeasured number explicitly as [Assumed].
- **If** A model relies on 'freemium + massive scale' with high variable AI/compute cost per user -> **Then** Cap free-tier variable cost strictly (rate limits, smaller models, BYOK, or local execution) so free users cannot bankrupt unit economics.
- **If** Willingness-to-pay is unverified -> **Then** Design a real pricing/pre-order/pilot test before building complex billing tiers—never treat hypothetical estimates as facts.

## Workflow
1. 1. Lock Specific Customer Segment, Urgent Problem & Current Paid Alternative.
2. 2. Map 9-Block Value Engine (Segments, Value Prop, Channels, Revenue, Variable/Fixed Costs, Key Ops/Partners).
3. 3. Build Transparent Unit-Economics Sheet (ARPU, Variable Cost, Contribution Margin, CAC, Payback, Sensitivity).
4. 4. Audit Operational Feasibility & Platform/Supplier Dependencies.
5. 5. Rank Top 3 Riskiest Assumptions + Concrete Validation Experiments.

## Output Contract
- **model_blueprint:**
  - Customer & Value Proposition Summary
  - Revenue & Pricing Architecture
  - Unit Economics Table (Verified vs [Assumed] + Variable Costs)
  - Top Risks & Pricing Validation Tests

## Failure Recovery
- **Failure:** Contribution margin turns negative under realistic variable API/support costs -> **Recovery:** Raise price tier, shift to usage/credit packs, cut variable compute cost per task, or refocus on higher-WTP segment BEFORE launching.

## Anti-Patterns
- Confusing a cool product feature with a viable business model.
- Ignoring variable AI/hosting/payment/support costs in gross margin math.
- Calculating fantasy LTV with zero cohort retention evidence or using hidden-fee dark patterns.

## Worked Example
- **scenario:** Unit economics sanity check for a $10/mo AI Video Toolkit.
- **math:** ARPU $10/mo - $0.60 payment fee - $4.50 avg API render cost [Assumed] = $4.90 contribution/mo (49%). If CAC is $25 -> 5.1-month payback. Lever: cap heavy cloud renders by credit pack + offer local/BYOK mode to lift margin >75%.

## Auto-Switch Triggers (Load Next Skill When)
- If Testing willingness-to-pay before full build -> load `startup-validation`
- If Turning the validated model into a 90-day financial & execution plan -> load `business-planning`

## Verification Checklist
- [ ] Customer segment, problem, and differentiated value prop are specific.
- [ ] All variable costs (including compute/API/fees/support) included in margin math.
- [ ] Unit economics use consistent periods and tag assumptions transparently.
- [ ] Zero hidden fees, manipulative cancellations, or fabricated revenue claims.

---

## Skill: `10-business/business-planning/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Practical Business Planning & 90-Day Roadmaps

## When to Use
- Writing a structured business plan, annual operating plan, funding/budget brief, or 90-day execution roadmap.
- Connecting revenue/cost assumptions directly to cash runway, break-even math, and owners.

## When Not to Use
- Single software/feature sprint scheduling (use project-management) or high-level moat strategy alone (use business-strategy).

## Purpose
Create grounded, living execution plans where every objective ties to realistic cash flow, verified assumptions, risk owners, and concrete 30/60/90-day deliverables.

## Decision Rules
- **If** Building financial projections -> **Then** Separate Revenue, Gross Profit, Operating Profit, and Cash Flow explicitly; model Downside / Base / Upside scenarios, calculate break-even, and label ALL forecasts `[Estimate]`—never guaranteed returns.
- **If** Linking goals to execution -> **Then** Every major milestone MUST have 4 fields: Measurable Outcome, Single Accountable Owner, Budget/Resource Cap, and Exact Review Date.
- **If** Legal structure, registrations, market stats, or customer commitments are unknown -> **Then** Leave explicit `[INSERT VERIFIED DATA]` slots—NEVER fabricate licenses, partnerships, or market numbers.
- **If** Cash-flow timing lags revenue (B2B invoicing, inventory, upfront build costs) -> **Then** Model working capital and runway trough explicitly so a 'profitable on paper' plan does not run out of cash.

## Workflow
1. 1. Lock Stage, Planning Horizon, Core Objectives & Audience (founder, bank, investor, team).
2. 2. Ground Market, Customer & Offering in dated evidence (verified vs assumed).
3. 3. Map Go-to-Market, Operations, Staffing & Key Dependencies.
4. 4. Build 3-Scenario Financial Plan (startup costs, COGS, OpEx, cash flow, break-even, runway).
5. 5. Attach Risk Register + Accountable 30/60/90-Day Milestone Table.

## Output Contract
- **business_plan_pack:**
  - Executive Summary & Measurable Objectives
  - Market, Offering & GTM/Ops Overview
  - 3-Scenario Financial & Cash-Flow Summary (Assumptions Explicit)
  - Risk Register (Owner + Mitigation) & 30/60/90-Day Roadmap

## Failure Recovery
- **Failure:** Downside scenario hits cash exhaustion before break-even -> **Recovery:** Trim fixed overhead, narrow launch scope to faster-payback wedge, or quantify exact minimum funding gap before committing.

## Anti-Patterns
- Hockey-stick 'optimistic only' revenue charts with zero downside cash-flow check.
- Confusing gross revenue with profit or ignoring working-capital timing.
- Goals with zero owners, zero budgets, or fabricated customer traction.

## Worked Example
- **scenario:** 90-Day Launch Plan for a solo SaaS tool.
- **roadmap:** Days 1-30: Ship MVP + onboard 10 pilot teams (Metric: >=6 weekly active; Risk: slow setup) | Days 31-60: Launch paid tier (Metric: 3 paying teams, verify margin; Risk: price objection) | Days 61-90: Cut churn & optimize 1 organic channel (Break-even check at $X MRR).

## Auto-Switch Triggers (Load Next Skill When)
- If Stress-testing revenue model and unit economics first -> load `business-model-design`
- If Breaking quarterly plans into tracked project schedules -> load `project-management`

## Verification Checklist
- [ ] Facts, verified sources, and `[Estimate]` assumptions cleanly separated.
- [ ] Revenue, profit, cash flow, and break-even modeled across scenarios.
- [ ] Zero fabricated traction, partnerships, or market numbers.
- [ ] Every milestone and top risk has an accountable owner and metric.

---

## Skill: `10-business/business-strategy/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Business Strategy & Trade-Off Architecture

## When to Use
- Choosing target markets, core differentiation, multi-quarter bets, resource trade-offs, and explicit 'what we will NOT pursue' boundaries.
- Evaluating strategic pivots, expansion bets, or focus conflicts.

## When Not to Use
- Raw competitor web scraping (use 06-research/competitive-analysis) or sprint task tracking (use project-management).

## Purpose
Replace vague aspirational slogans ('be the #1 leader!') with sharp, falsifiable strategic choices that concentrate limited resources where you can genuinely win.

## Decision Rules
- **If** Testing whether a document is a real STRATEGY vs a wishlist -> **Then** Run the Opposite-Choice Test: if the opposite of your choice sounds ridiculous ('deliver bad quality'), it is NOT strategy. Real strategy makes painful explicit TRADE-OFFS ('Serve B2B clinics with 10-min setup; explicitly DECLINE enterprise custom ERP').
- **If** Evaluating strategic options -> **Then** Compare 2-3 genuinely distinct strategic paths across Customer Value, Defensibility, Required Capabilities, Resource Cost, and Downside Risk before choosing.
- **If** Applying SWOT / PESTLE / Five Forces / Ansoff -> **Then** Use ONLY the 1 framework that sharpens the actual decision—never dump generic textbook matrices that change nothing.
- **If** Finalizing a strategy -> **Then** Pair every strategic pillar with concrete resource reallocation, accountable owners, outcome KPIs, and an explicit 'what would invalidate this strategy' check.

## Workflow
1. 1. Frame Strategic Diagnosis (the single hardest obstacle or highest-leverage opportunity right now).
2. 2. Assess Internal Capabilities & External Dynamics honestly (Facts vs Assumptions).
3. 3. Generate 2-3 Mutually Exclusive Strategic Options (Where to Play + How to Win + Explicit Non-Goals).
4. 4. Stress-Test Downside: Competitor response, execution bottlenecks, assumption breaks.
5. 5. Lock Chosen Strategy + Resource Shifts + Outcome KPIs + Quarterly Review Trigger.

## Output Contract
- **strategy_memo:**
  - Core Diagnosis (The Crux)
  - Where to Play / How to Win / Explicit Non-Goals
  - Alternatives Considered & Trade-Offs
  - Resource Allocation, Outcome KPIs & Invalidation Triggers

## Failure Recovery
- **Failure:** Team refuses to pick non-goals and tries to chase 5 segments at once -> **Recovery:** Force resource-capacity math explicitly (hours/budget available vs required per bet) to prove focus is mandatory.

## Anti-Patterns
- Confusing a vision statement or wishful revenue goal with an actual strategy.
- Zero explicit non-goals (trying to serve everyone equally poorly).
- Copying a market leader's playbook without their budget or distribution moat.

## Worked Example
- **scenario:** Strategic trade-off for a regional delivery startup.
- **choice:** Where to Play: Scheduled same-day B2B pharmacy/clinic drops (high reliability SLA, predictable routes). Explicit Non-Goal: Decline on-demand consumer food delivery (thin margin, peak volatility). How to Win: 99.2% on-time chain-of-custody tracking.

## Auto-Switch Triggers (Load Next Skill When)
- If Crafting specific positioning and moat counter-moves against rivals -> load `competitive-strategy`
- If Translating chosen strategy into 90-day budgets and milestones -> load `business-planning`

## Verification Checklist
- [ ] Includes clear diagnosis, Where to Play, How to Win, and explicit Non-Goals.
- [ ] Passes Opposite-Choice Test (real trade-offs, not vague slogans).
- [ ] Supported by evidence with realistic capability/resource checks.
- [ ] Downside stress-test, outcome KPIs, and invalidation triggers defined.

---

## Skill: `10-business/competitive-strategy/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Competitive Positioning & Defensible Moat Strategy

## When to Use
- Choosing how to position, differentiate, price, and defend against direct rivals, substitutes, and status-quo workarounds.
- Designing a winning wedge strategy against entrenched incumbents.

## When Not to Use
- Collecting raw dated competitor facts, pricing pages, and feature teardowns (use 06-research/competitive-analysis first).

## Purpose
Win customers by creating genuine, hard-to-copy differentiation around underserved customer needs rather than engaging in race-to-the-bottom feature cloning or price wars.

## Decision Rules
- **If** Competing against a much larger entrenched incumbent -> **Then** NEVER fight head-to-head on their enterprise checklist—pick an ASYMMETRIC WEDGE where their business model prevents fast copying (e.g., 10-min self-serve setup, transparent flat pricing, local-language/offline mastery, or focused niche workflow).
- **If** Evaluating a proposed 'competitive advantage' -> **Then** Test DURABILITY honestly: temporary feature lead (easily copied in 3 months) vs durable moat (switching-value workflow integration, distribution, brand trust, cost structure, proprietary data/network effects).
- **If** A rival cuts price or ships a noisy feature -> **Then** Check actual customer switching evidence BEFORE reacting—avoid knee-jerk price wars or bloated feature parity that ruins your core simplicity.
- **If** Gathering or acting on rival intel -> **Then** Use strictly lawful public sources and truthful customer comparisons—NEVER unethical scraping, fake reviews, collusion, or disparagement.

## Workflow
1. 1. Import Verified Arena from competitive-analysis (Direct rivals + Indirect substitutes + Doing Nothing).
2. 2. Isolate Real Customer Buying Criteria (what actually drives switching vs ignored feature bloat).
3. 3. Select Asymmetric Wedge & Positioning Statement (For [Segment], unlike [Alternative], we deliver [Differentiated Outcome]).
4. 4. Audit Moat Durability & Likely Rival Counter-Moves.
5. 5. Set Lightweight Competitive Monitoring Triggers (pricing/positioning shifts, not daily obsession).

## Output Contract
- **competitive_strategy_pack:**
  - Customer Switching Criteria & Arena Summary
  - Wedge Positioning Statement & Differentiation Proof
  - Moat Durability & Counter-Move Assessment
  - Monitoring Triggers & Guardrails

## Failure Recovery
- **Failure:** Incumbent copies your initial wedge feature quickly -> **Recovery:** Deepen differentiation into harder-to-copy workflow integration, community/brand trust, speed, and specialized domain depth rather than competing on price alone.

## Anti-Patterns
- Blind feature-parity chasing that turns a crisp product into a worse clone of the incumbent.
- Calling a 2-week UI feature a 'defensible moat'.
- Ignoring manual workarounds/spreadsheets ('doing nothing') as the biggest real competitor.
- Making unverified or hostile claims about competitors.

## Worked Example
- **scenario:** Wedge positioning against bloated enterprise PM tools.
- **strategy:** Incumbent requires 6-week onboarding + per-seat enterprise contracts -> Wedge: 10-minute self-serve setup + transparent flat team pricing + offline mobile support for 5-20 person field teams. Moat: zero-friction mobile UX + local workflow templates.

## Auto-Switch Triggers (Load Next Skill When)
- If Gathering fresh dated rival pricing and feature proof first -> load `competitive-analysis`
- If Translating sharp positioning into landing-page headlines -> load `copywriting`

## Verification Checklist
- [ ] Accounts for direct rivals, indirect substitutes, and status quo.
- [ ] Positioning targets a genuine customer switching driver (not vanity feature parity).
- [ ] Distinguishes temporary leads from durable moats honestly.
- [ ] 100% lawful, truthful, and paired with realistic counter-move monitoring.

---

## Skill: `10-business/market-research-analysis/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Market Attractiveness & Commercial Decision Analysis

## When to Use
- Evaluating which customer segment to enter, sizing commercial attractiveness, and translating validated market data into go/no-go business bets.

## When Not to Use
- Collecting raw primary/secondary web citations (use 06-research/market-research first).

## Purpose
Bridge raw market data and commercial bets cleanly—ranking segments by willingness-to-pay, reachability, switching friction, and honest uncertainty bounds.

## Decision Rules
- **If** Comparing 2+ candidate customer segments -> **Then** Score each objectively across Pain Urgency, Budget/WTP, Reachable Distribution, Competition Intensity, and Time-to-Revenue—pick ONE beachhead segment first.
- **If** Estimating commercial market size (TAM/SAM/SOM) -> **Then** Show reproducible bottom-up formulas with units, geography, time period, and Low/Base/High sensitivity—NEVER confuse global TAM with reachable 12-month SOM.
- **If** Primary customer interviews show polite interest ('cool idea!') -> **Then** Discount compliments heavily—base go/no-go strictly on observed pain spend, workarounds, or paid-pilot commitments.
- **If** Evidence is incomplete for a key variable -> **Then** Separate Verified Data vs `[Assumed]` inputs and define the cheapest next experiment that could flip the go/no-go verdict.

## Workflow
1. 1. Lock Commercial Decision & Market Boundaries.
2. 2. Profile Candidate Segments (pain, current spend, buyer vs user, switching barrier).
3. 3. Model Reproducible Bottom-Up TAM/SAM/SOM (Low/Base/High).
4. 4. Weigh Trends, Regulation & Competitive Intensity.
5. 5. Issue Go / Pilot / No-Go Verdict + Revisit Triggers.

## Output Contract
- **market_decision_brief:**
  - Beachhead Segment Scorecard
  - Reproducible Bottom-Up Sizing Table (Verified vs Assumed)
  - Go / Pilot / No-Go Verdict & Key Uncertainties

## Failure Recovery
- **Failure:** All segments look huge on paper but lack a clear acquisition channel -> **Recovery:** Pick the smallest segment you can reach directly this week (communities, directories, partnerships) for a fast paid validation pilot.

## Anti-Patterns
- Double-counting overlapping segments to inflate TAM.
- Treating survey 'yes' clicks as proven commercial revenue.
- Ignoring regional pricing power or regulatory barriers.

## Worked Example
- **scenario:** Beachhead sizing for clinic appointment SaaS.
- **math:** 12,000 target clinics x 8% reachable yr1 [Assumed] x $1,200/yr ACV = $1.15M addressable slice -> Verdict: Run 30-day pilot with 15 clinics to verify conversion before scaling sales.

## Auto-Switch Triggers (Load Next Skill When)
- If Gathering raw dated market citations first -> load `market-research`
- If Validating demand with lean pre-build experiments -> load `startup-validation`

## Verification Checklist
- [ ] Beachhead segment chosen via transparent criteria.
- [ ] Bottom-up TAM/SAM/SOM math is reproducible with Low/Base/High bounds.
- [ ] Verified data separated cleanly from assumptions.
- [ ] Go/Pilot/No-Go verdict includes what evidence would flip it.
