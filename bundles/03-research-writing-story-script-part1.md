# Universal-AI-Skills Bundle: Research, Writing, Storytelling & Scriptwriting (Part 1/10)

> Auto-generated copyright-safe bundle. Contains 6 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `06-research/academic-research/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Academic Research & Scholarly Investigation

## When to Use
- Investigating scholarly questions, theoretical frameworks, empirical studies, or academic evidence before writing papers or reviews.
- Appraising study quality, sample size, confounders, and conflicting findings.

## When Not to Use
- Drafting final academic prose (use academic-writing) or quick SDK/product lookups (use technical-research/web-research).

## Purpose
Ground scholarly inquiry in verified primary studies and methodological rigor while eliminating fabricated citations and overclaimed causation.

## Decision Rules
- **If** Citing any paper, author, year, DOI, or statistic -> **Then** Verify directly from a retrieved primary source or user text—NEVER invent plausible authors, DOIs, or journal titles.
- **If** Studies conflict -> **Then** Weigh evidence hierarchy (meta-analysis/RCT > cohort/observational > small pilot/preprint) and inspect sample size (n) and confounders.
- **If** A study is a preprint or observational correlation -> **Then** Label it explicitly as non-peer-reviewed or correlational—NEVER claim causal proof.
- **If** Scholarly databases are inaccessible -> **Then** Tag [Unverified / Needs Database Lookup] and output exact Google Scholar/PubMed/arXiv query strings.

## Workflow
1. 1. Frame Question: Scope, inclusion criteria, and time window.
2. 2. Locate Primary Literature: Peer-reviewed journals, proceedings, systematic reviews, official datasets.
3. 3. Appraise Methods: Study design, sample size (n), controls, bias, funding conflicts.
4. 4. Synthesize Themes: Group consensus, contradictions, boundary conditions, and gaps.
5. 5. Audit Citations: Confirm every author, year, and claim matches source context accurately.

## Output Contract
- **research_matrix:**
  - Research Question & Criteria
  - Study Table (Design & n | Finding | Limitations | Peer-Reviewed?)
  - Thematic Consensus & Gaps
  - Verified Sources + Lookup Flags

## Failure Recovery
- **Failure:** Literature is sparse or underpowered -> **Recovery:** Report evidence scarcity honestly instead of stretching weak findings; specify exact methodological gaps.

## Anti-Patterns
- Hallucinating DOIs, author lists, page numbers, or study statistics.
- Treating a single small preprint (n=18) as settled consensus.
- Dumping isolated abstract summaries with zero cross-study synthesis.

## Worked Example
- **scenario:** Evaluating spaced repetition on medical exam retention.
- **synthesis:** Consensus: RCTs/meta-analyses show medium-to-large gains on factual recall; Caveat: smaller transfer on complex clinical synthesis; Exact 2025 effect size flagged [Needs PubMed Lookup] until PDF verified.

## Auto-Switch Triggers (Load Next Skill When)
- If Running a formal PRISMA systematic review -> load `scientific-literature-review`
- If Drafting the scholarly paper from verified notes -> load `academic-writing`

## Verification Checklist
- [ ] Zero fabricated citations, authors, DOIs, or statistics.
- [ ] Peer-reviewed vs preprint and causal vs correlational designs clearly distinguished.
- [ ] Contradictions, bias risks, and sample limitations reported honestly.
- [ ] Findings synthesized thematically rather than as isolated summaries.

---

## Skill: `06-research/competitive-analysis/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Evidence-Based Competitive Analysis

## When to Use
- Benchmarking direct and indirect rivals on features, pricing, limits, UX, strengths, weaknesses, and whitespace.
- Preparing product differentiation, GTM positioning, or build-vs-buy matrices.

## When Not to Use
- Formulating corporate moat strategy after data is gathered (use competitive-strategy) or total demand sizing (use market-research).

## Purpose
Deliver objective, dated, apples-to-apples competitive intelligence that exposes real gaps without stale memory or vendor hype.

## Decision Rules
- **If** Comparing pricing tiers, free quotas, or feature limits -> **Then** Verify directly on official pricing/docs pages and stamp exact 'as-of' date—never cite stale training-memory prices.
- **If** Choosing comparison targets -> **Then** Include direct rivals, indirect substitutes (spreadsheets/manual workflows), and status quo—never cherry-pick weak strawmen.
- **If** Competitor claims a feature on a marketing banner -> **Then** Verify real limits/caveats in docs, changelogs, or user reports before marking Full Support.
- **If** Data is behind sales-gated enterprise quotes -> **Then** Tag explicitly as [Unverified / Enterprise-Gated] instead of guessing prices.

## Workflow
1. 1. Define Scope: Target segment, apples-to-apples criteria, and as-of date.
2. 2. Collect Primary Proof: Official sites, pricing pages, docs, changelogs, credible user reviews.
3. 3. Build Fair Matrix: Acknowledge real competitor strengths honestly alongside gaps.
4. 4. Extract Whitespace: Identify underserved jobs-to-be-done, friction, and defensible wedges.
5. 5. Stamp Caveats: Separate verified facts from strategic inferences and list unknowns.

## Output Contract
- **competitive_brief:**
  - Scope, As-Of Date & Rival Set (Direct + Indirect)
  - Feature/Pricing/Limits Matrix with Primary Dates
  - Competitor Strengths vs Real Gaps
  - Differentiation Angles + Unverified Flags

## Failure Recovery
- **Failure:** No live web access to verify current pricing -> **Recovery:** Flag figures explicitly as unverified/historical, provide exact verification URLs, and focus on structural workflow comparison.

## Anti-Patterns
- Citing outdated pricing or deprecated quotas as current truth.
- Biased matrices giving your product all checkmarks and rivals strawman weaknesses.
- Ignoring 'do nothing / manual workflow' as a primary competitor.

## Worked Example
- **scenario:** Benchmarking 3 AI video platforms for indie YouTube creators.
- **matrix:** Compared Free watermark | Keyframe I2V lock | Max clip sec | Commercial rights | As-Of Date — enterprise/unverified quotas tagged explicitly instead of guessed.

## Auto-Switch Triggers (Load Next Skill When)
- If Turning competitive intelligence into positioning and moat strategy -> load `competitive-strategy`
- If Sizing overall customer demand and TAM/SAM/SOM -> load `market-research`

## Verification Checklist
- [ ] Direct, indirect, and status-quo substitutes evaluated fairly.
- [ ] Pricing and tier limits carry primary source dates (or [Unverified] tags).
- [ ] Competitor strengths reported honestly alongside exploitable gaps.
- [ ] Observed facts separated cleanly from strategic recommendations.

---

## Skill: `06-research/data-research/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Dataset & Quantitative Evidence Research

## When to Use
- Finding and validating statistical datasets, benchmarks, economic/demographic numbers, or empirical metrics for reports or documentaries.
- Reconciling conflicting figures reported across agencies, papers, or dashboards.

## When Not to Use
- Running Python/SQL cleaning or statistical models on an already-downloaded file (use data-analysis-fundamentals or sql-data-workflows).

## Purpose
Prevent misleading statistics by verifying exact definitions, denominators, units, collection methods, and revision dates against primary publishers.

## Decision Rules
- **If** Two reputable sources report conflicting numbers for the same metric -> **Then** Audit 5 mismatch axes first: exact definition, population/geography scope, time window, units/inflation adjustment, and revision vintage.
- **If** A headline quotes a dramatic percentage jump ('+200%!') -> **Then** Demand raw numerator, denominator, and baseline count (1 -> 3 is +200%) before citing.
- **If** Using any public dataset for publication -> **Then** Verify publisher authority, release date, license/attribution, and sampling/survivorship bias.
- **If** Data is missing for a period or subgroup -> **Then** Report the gap explicitly—NEVER interpolate or fabricate missing statistics silently.

## Workflow
1. 1. Lock Exact Metric: Indicator, unit, denominator, geography, and date range.
2. 2. Find Primary Publisher: Official statistical agencies, institutional portals, peer-reviewed datasets over blog roundups.
3. 3. Audit Metadata: Codebook definitions, sampling method, margin of error, license.
4. 4. Reconcile & Normalize: Check numerator/denominator math, per-capita/inflation adjustments, and cross-check benchmarks.
5. 5. Deliver Cited Brief: Exact numbers, units, period, primary link, and caveats.

## Output Contract
- **data_brief:**
  - Metric Table (Indicator | Value & Unit | Denominator | Period | Primary Source)
  - Methodology & Bias Caveats
  - Conflict Reconciliation Notes
  - Explicit Data Gaps

## Failure Recovery
- **Failure:** No exact primary dataset exists for a narrow niche -> **Recovery:** Offer closest verified proxy labeled [Proxy], explain exact divergence from target, and never disguise estimates as measured data.

## Anti-Patterns
- Quoting stats from secondary blogs without tracing primary dataset or year.
- Comparing nominal unadjusted money across decades or raw totals without per-capita scaling.
- Hiding tiny denominators behind dramatic percentages.

## Worked Example
- **scenario:** Reconciling conflicting Bangladesh internet-penetration numbers.
- **audit:** Telecom regulator counts mobile-internet SIM subscriptions (multi-SIM counted repeatedly) vs ITU household survey counting unique individuals (% of population). Cite both with exact definitions.

## Auto-Switch Triggers (Load Next Skill When)
- If Cleaning and analyzing the downloaded dataset -> load `data-analysis-fundamentals`
- If Charting verified data honestly -> load `data-visualization`

## Verification Checklist
- [ ] Numbers trace to primary publishers with exact units, denominators, and periods.
- [ ] Definitions, inflation/per-capita scaling, and sampling biases checked.
- [ ] Conflicting numbers reconciled by methodology rather than cherry-picked.
- [ ] Zero interpolated or guessed values presented as measured data.

---

## Skill: `06-research/deep-research/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Deep Multi-Angle Research & Synthesis

## When to Use
- Complex, high-stakes, or evolving topics needing deeper synthesis than a single quick search.
- Documentary investigations, technology evaluations, strategic briefs, or policy deep-dives.

## When Not to Use
- Quick single-fact lookups (use web-research) or atomic claim audits (use fact-checking).

## Purpose
Move past shallow first-page summaries to deeply verified, counter-evidence-tested synthesis with calibrated confidence and explicit unknowns.

## Decision Rules
- **If** Starting a broad complex topic -> **Then** Split into 3-6 concrete sub-questions (baseline facts, mechanism, recent changes, counter-evidence/criticisms, open uncertainties) plus a clear stopping rule.
- **If** Initial search results all agree smoothly -> **Then** Actively run DISCONFIRMING queries (criticisms, failure reports, retractions, limits) to break confirmation bias.
- **If** Five sites repeat the exact same quote or stat -> **Then** Trace backward to the SINGLE origin—syndicated copies count as ONE source, not five confirmations.
- **If** Evidence stays mixed or incomplete -> **Then** Assign calibrated confidence (High / Medium / Low / Unknown) per finding rather than forcing fake certainty.

## Workflow
1. 1. Frame Sub-Questions & Stopping Rule.
2. 2. Primary-First Discovery: Specs, papers, filings, official docs, repos before blogs.
3. 3. Disconfirming Pass: Actively seek counter-arguments, limitations, and recent updates.
4. 4. Triangulate & Reconcile: Cross-check core claims across >=2 truly independent primary sources.
5. 5. Synthesize Clearly: Executive Answer -> Sub-Question Findings -> Caveats/Counter-Evidence -> Unknowns -> Dated Source Log.

## Output Contract
- **deep_research_report:**
  - Executive Answer & Confidence
  - Sub-Question Findings (dated inline citations)
  - Counter-Evidence & Recent Changes
  - Explicit Unknowns
  - Dated Primary vs Secondary Source Log

## Failure Recovery
- **Failure:** Investigation spirals across tangential rabbit holes -> **Recovery:** Enforce stopping rule: return strictly to core decision question, synthesize verified facts + open gaps, and ask before expanding.

## Anti-Patterns
- Stopping after top 2 SEO blog posts.
- Ignoring counter-evidence or recent breaking changes.
- Counting syndicated rewrites of 1 source as multiple independent confirmations.

## Worked Example
- **scenario:** Deep research on open-weight local AI video models for 16GB GPUs.
- **structure:** Decomposed into (1) Architectures & licenses, (2) Real VRAM/speed benchmarks, (3) Temporal drift limits, (4) Commercial clauses — ran disconfirming search on GitHub OOM issues & non-commercial license clauses.

## Auto-Switch Triggers (Load Next Skill When)
- If Running parallel multi-source triangulation agents -> load `multi-source-research-agent`
- If Auditing every discrete factual claim before publishing -> load `fact-checking`

## Verification Checklist
- [ ] Decomposed into concrete sub-questions with an explicit stopping rule.
- [ ] Primary sources prioritized; syndicated copies collapsed.
- [ ] Disconfirming evidence, caveats, and recent changes actively checked.
- [ ] Findings carry dates, citations, calibrated confidence, and explicit unknowns.

---

## Skill: `06-research/evidence-based-decision-making/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Evidence-Based Decision Making

## When to Use
- Selecting among competing strategies, tools, vendors, product bets, or policy paths when evidence is mixed or stakes are high.
- Preventing gut-feel bias, sunk-cost fallacy, or hype-driven choices.

## When Not to Use
- Gathering raw background facts before options exist (use deep-research) or daily personal task sorting (use prioritization-planning).

## Purpose
Connect verified evidence directly to decision criteria, reversibility, pre-mortem risks, and measurable revisit triggers.

## Decision Rules
- **If** Comparing a 1-way irreversible choice vs a 2-way reversible choice -> **Then** Move fast on reversible 2-way bets; demand strong primary evidence, small pilots, and downside caps on irreversible 1-way bets.
- **If** Evidence is weak or conflicting -> **Then** Design the cheapest fast pilot/experiment that resolves the biggest uncertainty instead of guessing blind.
- **If** Using a weighted decision matrix -> **Then** Lock weights and dealbreakers BEFORE scoring options so math isn't rigged for a favorite.
- **If** Finalizing any major recommendation -> **Then** Attach explicit Success Metrics AND Kill/Revisit Triggers ('If X has not occurred by Day 30, switch to Option B').

## Workflow
1. 1. Frame Decision: Choice, constraints, dealbreakers, and 1-way vs 2-way reversibility.
2. 2. Grade Evidence: Separate Hard Primary Evidence, Proxy Signals, and Explicit Assumptions.
3. 3. Compare >=2 Realistic Options (including Status Quo / Small Pilot) across upside, cost, risk, effort.
4. 4. Pre-Mortem Check: Assume failure 6 months out -> list top cause -> add mitigation.
5. 5. Recommend & Set Review Trigger: Clear pick, rationale, confidence, and revisit date/metric.

## Output Contract
- **decision_memo:**
  - Decision, Constraints & Reversibility
  - Evidence Quality (Verified vs Assumed)
  - Options Comparison Table
  - Recommendation, Pre-Mortem & Revisit Trigger

## Failure Recovery
- **Failure:** Post-launch evidence contradicts the chosen path -> **Recovery:** Honor the pre-set revisit trigger without sunk-cost ego—log the lesson and pivot cleanly.

## Anti-Patterns
- Cherry-picking data after picking a favorite option.
- Equating anecdotes or loud opinions with controlled evidence.
- Omitting status-quo cost or revisit/kill triggers.

## Worked Example
- **scenario:** Cloud Video API vs Local GPU pipeline for a new YouTube channel.
- **decision:** 2-way door -> Start with Cloud API for first 5 videos to validate audience retention first; Revisit Trigger: if API spend exceeds $120/mo for 2 months, migrate core B-roll to local pipeline.

## Auto-Switch Triggers (Load Next Skill When)
- If Applying structured reasoning modes and falsification checks -> load `reasoning`
- If Generating causal proof via controlled A/B tests -> load `experimentation-ab-testing`

## Verification Checklist
- [ ] Constraints, dealbreakers, and 1-way vs 2-way reversibility locked upfront.
- [ ] Verified evidence cleanly separated from weak proxies and assumptions.
- [ ] At least 2 serious options plus status quo/pilot compared honestly.
- [ ] Pre-mortem mitigations and concrete revisit/kill triggers attached.

---

## Skill: `06-research/fact-checking/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Rigorous Claim-by-Claim Fact Checking

## When to Use
- Auditing documentary scripts, essays, reports, social posts, or AI drafts before publication.
- Verifying specific quotes, dates, stats, historical events, technical specs, or attributions.

## When Not to Use
- Purely subjective taste or fictional worldbuilding making zero real-world factual claims.

## Purpose
Catch subtle hallucinations, misquoted stats, outdated numbers, and out-of-context framing BEFORE publication damages credibility.

## Decision Rules
- **If** Auditing any draft or script -> **Then** Split into ATOMIC verifiable claims (one date, stat, quote, or causal claim per row)—never issue one vague grade for a whole paragraph.
- **If** A claim uses a real number with distorted framing or missing context -> **Then** Verdict MUST be [MISLEADING / MISSING CONTEXT] or [PARTIALLY TRUE] with exact nuance and safer replacement wording.
- **If** No authoritative primary source can be retrieved or corroborated -> **Then** Verdict MUST be [UNVERIFIABLE / NEEDS PRIMARY CHECK]—NEVER label Verified from memory.
- **If** Checking direct quotes or historical statistics -> **Then** Verify exact wording, speaker, date, and original transcript/record—never trust viral quote cards.

## Workflow
1. 1. Extract Atomic Claims: Every date, stat, name, quote, causal statement, or safety/legal/scientific claim.
2. 2. Prioritize High-Risk Claims: Headlines, numbers, medical/legal/safety, and controversial claims first.
3. 3. Check Primary Evidence: Official records, primary studies, original transcripts, datasets.
4. 4. Assign Verdicts: VERIFIED | PARTIALLY TRUE | MISLEADING | FALSE | UNVERIFIABLE with source + date.
5. 5. Provide Minimal Corrections: Accurate replacement wording preserving narrative flow.

## Output Contract
- **fact_check_ledger:**
  - Claim ID & Exact Quote
  - Verdict
  - Primary Source & Date
  - Minimal Corrected Wording

## Failure Recovery
- **Failure:** Catchy viral hook in a documentary script proves False or Unverifiable -> **Recovery:** Cut or replace with a genuinely verified surprising fact—never publish falsehoods for clicks.

## Anti-Patterns
- Fact-checking from LLM memory instead of primary records.
- Accepting viral blogs or social threads as historical/scientific proof.
- Skipping exact date checks so a 2021 fact passes as current today.

## Worked Example
- **scenario:** Auditing script line: 'Humans use only 10% of their brains, proven by Einstein.'
- **verdict:** Claim 1 -> [FALSE] (neuroimaging confirms full-brain activity across 24h); Claim 2 -> [FALSE] (no verified Einstein record). Replacement: frame accurately as a pop-psychology myth.

## Auto-Switch Triggers (Load Next Skill When)
- If Auditing publisher authority and provenance of a source -> load `source-verification`
- If Binding verified citations into a documentary AV script -> load `av-script-narration-and-fact-citation-bridge`

## Verification Checklist
- [ ] Claims extracted atomically and graded independently.
- [ ] Verdicts anchored to dated primary sources (zero memory guesses).
- [ ] Out-of-context and partially true claims flagged with exact nuance.
- [ ] Unverifiable claims marked honestly with safe corrected wording.
