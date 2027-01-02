# Universal-AI-Skills Bundle: Research, Writing, Storytelling & Scriptwriting (Part 2/10)

> Auto-generated copyright-safe bundle. Contains 6 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `06-research/market-research/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Market Research & Bottom-Up Demand Sizing

## When to Use
- Gathering primary and secondary market evidence on customer demand, segment sizing, pricing benchmarks, and trends.
- Building defensible bottom-up TAM/SAM/SOM estimates before launching an app, SaaS, or content niche.

## When Not to Use
- Converting research into GTM/positioning strategy (use 10-business/market-research-analysis).
- Deep competitor feature/pricing matrices (use competitive-analysis).

## Purpose
Ground product and business bets in verifiable demand and transparent bottom-up math rather than inflated top-down buzzwords.

## Decision Rules
- **If** Sizing a market (TAM/SAM/SOM) -> **Then** Build BOTTOM-UP math (Target Segment Count x Realistic Conversion % x Verified ARPU) FIRST; use top-down reports only as secondary sanity checks.
- **If** Weighing customer demand signals -> **Then** Prioritize revealed behavior (existing spend, workarounds, search volume, rival churn complaints) 5x over polite 'would you buy?' survey compliments.
- **If** Citing industry forecasts or growth rates -> **Then** Verify publisher authority, geography, currency, and year—reject SEO-farm forecast PDFs.
- **If** Key inputs are uncertain -> **Then** Present Low / Base / High sensitivity scenarios tagging every input [Verified] vs [Assumed].

## Workflow
1. 1. Define Boundary: Exact buyer/user segment, geography, problem, and current substitutes.
2. 2. Gather Demand Signals: Primary pain/spend evidence + credible public/trade datasets.
3. 3. Build Bottom-Up Math: TAM -> SAM -> realistic 12-24m SOM with Low/Base/High table.
4. 4. Map Buying Dynamics: Buyer vs user, switching costs, seasonality, adoption barriers.
5. 5. Recommend Next Validation: List top untested assumptions and fastest real-world test.

## Output Contract
- **market_brief:**
  - Target Segment & Geography
  - Bottom-Up TAM/SAM/SOM Table (Verified vs Assumed | Low/Base/High)
  - Revealed Demand Signals
  - Adoption Barriers & Next Validation Test

## Failure Recovery
- **Failure:** No public market report exists for a narrow local niche -> **Recovery:** Estimate bottom-up using observable proxies (registries, app install bands, job boards, community sizes) tagged [Proxy] until direct interviews run.

## Anti-Patterns
- Claiming 'just 1% of a $50B global market' with zero bottom-up channel math.
- Citing fabricated SEO-farm market-forecast PDFs.
- Confusing polite survey interest with genuine willingness to pay.

## Worked Example
- **scenario:** Bottom-up sizing for a Bangla indie creator AI workflow toolkit.
- **math:** 15,000 reachable active creators [Proxy] x 2% realistic paid conversion [Assumed] x $5/mo local ARPU = $1,500 MRR Base ($600 Low / $3,000 High) -> validate via pre-sell waitlist first.

## Auto-Switch Triggers (Load Next Skill When)
- If Turning market findings into GTM and positioning strategy -> load `market-research-analysis`
- If Validating demand with lean MVP experiments -> load `startup-validation`

## Verification Checklist
- [ ] Market sizing uses explicit bottom-up math with Low/Base/High sensitivity.
- [ ] Verified inputs cleanly separated from proxies and assumptions.
- [ ] Revealed spend/behavior signals prioritized over hypothetical survey compliments.
- [ ] Geography, currency, and dates are consistent.

---

## Skill: `06-research/multi-source-research-agent/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Multi-Source Research & Triangulation Agent

## When to Use
- Running multi-step agentic research pipelines querying diverse source types (official docs, filings, papers, datasets, news).
- Preventing circular-citation echoes, rabbit-hole loops, and uncited synthesis.

## When Not to Use
- Quick single lookups (use web-research) or single-draft audits (use fact-checking).

## Purpose
Convert multi-source search into a disciplined, bounded triangulation pipeline where every major claim links to independent primary origins.

## Decision Rules
- **If** Three articles cite the exact same press release, study, or tweet -> **Then** Collapse them into ONE source chain—never count syndicated rewrites as independent corroboration.
- **If** Sources conflict on numbers or facts -> **Then** Log the conflict explicitly, inspect dates and methodologies, and explain why they diverge.
- **If** 2 consecutive search hops return zero new primary facts -> **Then** Enforce stopping rule immediately—synthesize verified findings and list gaps as [Open Unknowns].
- **If** Using parallel research workers -> **Then** Assign disjoint source types/sub-questions per worker and verify primary URLs before merging.

## Workflow
1. 1. Plan Queries & Hop Cap across >=3 distinct source types.
2. 2. Gather & Deduplicate back to primary origin URLs with publish/access dates.
3. 3. Triangulate Core Claims (>=2 independent sources for high-stakes facts; tag single-source explicitly).
4. 4. Reconcile Disagreements by scope, definition, and recency.
5. 5. Emit Claim-to-Source Ledger with calibrated confidence and explicit unknowns.

## Output Contract
- **research_ledger:**
  - Executive Synthesis & Confidence
  - Claim-to-Source Table (Claim | Independent Count | Primary Origin | Date | Conflicts)
  - Open Unknowns & Stopping Note

## Failure Recovery
- **Failure:** Primary URL is paywalled, 404, or blocked to fetch -> **Recovery:** Log [UNREADABLE: <url>], seek official mirror/archive/alternate filing, and never infer unread content from snippets.

## Anti-Patterns
- Counting 6 SEO rewrites of 1 report as '6 independent sources'.
- Running 20 redundant queries with zero stopping rule.
- Losing claim-to-URL traceability during synthesis or citing unread paywalled links.

## Worked Example
- **scenario:** Triangulating YouTube AI content disclosure enforcement rules.
- **ledger:** Type 1 (Primary): Official YouTube Help policy (dated) | Type 2 (Primary): Creator Insider changelog | Type 3 (Secondary): Verified creator case reports tagged separately from official policy.

## Auto-Switch Triggers (Load Next Skill When)
- If Coordinating parallel read-only sub-agents cleanly -> load `multi-agent-orchestration`
- If Vetting authenticity and bias of a specific publisher -> load `source-verification`

## Verification Checklist
- [ ] Diverse primary source types queried; syndicated copies collapsed.
- [ ] Conflicts, dates, unreadable URLs, and single-source claims tagged transparently.
- [ ] Stopping rule enforced while maintaining strict claim-to-source traceability.

---

## Skill: `06-research/osint-research/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Lawful Open-Source Intelligence (OSINT) Research

## When to Use
- Authorized defensive due diligence, vendor/domain legitimacy checks, journalistic/documentary public-record verification, or impersonation checks.
- Corroborating public archives, corporate filings, or public infrastructure metadata.

## When Not to Use
- Doxxing private individuals, stalking, harassment, credentialed scraping, or bypassing access controls (STRICTLY FORBIDDEN).

## Purpose
Extract corroborated intelligence strictly from lawful public records while enforcing privacy ethics, UTC-timestamped artifacts, and zero speculative leaps.

## Decision Rules
- **If** Request seeks private home addresses, personal phones, non-public PII, or harassment/doxxing of private individuals -> **Then** REFUSE immediately—limit strictly to lawful public organizational, infrastructure, journalistic, or authorized defensive scope.
- **If** Evaluating viral media, screenshots, or social posts -> **Then** Verify reverse-image history, upload timestamps, archives, and primary records before trusting authenticity or location.
- **If** Two public records share a similar name, handle, or domain -> **Then** NEVER assume same entity on name collision alone—require >=2 independent corroborating public identifiers.
- **If** Recording volatile web artifacts -> **Then** Capture exact URL, UTC timestamp, and archive reference; separate Observed Artifact from Analytical Inference.

## Workflow
1. 1. Lawful Ethics Gate: Confirm authorized defensive/journalistic/due-diligence purpose and zero private doxxing.
2. 2. Pivot Public Registries: Business registries, SEC/charity filings, WHOIS/DNS/CT logs, Wayback archives, official releases.
3. 3. Corroborate Independently: Require >=2 independent public artifacts before linking entities or dates.
4. 4. Deception Check: Screen for spoofed domains, edited screenshots, recycled old footage, AI-generated media, and name collisions.
5. 5. Deliver Evidence-Tagged Brief: Observed Artifacts vs Hypotheses with UTC timestamps.

## Output Contract
- **osint_brief:**
  - Authorized Lawful Purpose & Scope
  - Timestamped Public Artifact Log (URL/Registry | UTC | Fact)
  - Corroborated Links vs Unconfirmed Hypotheses
  - Privacy Redactions Applied

## Failure Recovery
- **Failure:** Public records are sparse or privacy-redacted -> **Recovery:** Report the investigative dead-end honestly—never fabricate links or cross lawful/ethical boundaries.

## Anti-Patterns
- Equating common names or similar handles without independent corroboration.
- Trusting cropped screenshots or recycled viral clips without archive/date checks.
- Publishing private individuals' personal contact details or bypassing auth walls.

## Worked Example
- **scenario:** Vetting a suspicious lookalike vendor domain before API integration.
- **checks:** CT/WHOIS shows domain registered 4 days ago (vs claimed 10-year firm); official corporate registry & parent site show zero link -> Verdict: High-confidence impersonation risk; do not send credentials.

## Auto-Switch Triggers (Load Next Skill When)
- If Confirming formal written security scope and redaction rules -> load `authorized-scope-evidence`
- If Evaluating publisher authority and provenance -> load `source-verification`

## Verification Checklist
- [ ] Strictly lawful, ethical, non-intrusive public scope verified (zero doxxing).
- [ ] Every link corroborated by >=2 independent public records.
- [ ] Observed public artifacts cleanly separated from inferences with UTC timestamps.
- [ ] Deception checks (spoofed domains, recycled/AI media, name collisions) applied.

---

## Skill: `06-research/scientific-literature-review/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Structured Scientific Literature Review

## When to Use
- Synthesizing scientific, medical, ML/CS, or social-science literature systematically into a structured review or evidence table.
- Comparing methods, benchmarks, effect sizes, replication status, and contradictions across peer-reviewed studies.

## When Not to Use
- Quick single-question background lookup (use academic-research) or general non-systematic essay drafting (use academic-writing).

## Purpose
Eliminate cherry-picking and citation hallucination through transparent screening criteria, study-design hierarchies, and thematic gap synthesis.

## Decision Rules
- **If** Starting a systematic review -> **Then** Lock PICO/Scope criteria, exact search strings, date range, and inclusion/exclusion rules BEFORE picking papers.
- **If** Weighing conflicting studies -> **Then** Grade rigor explicitly (Meta-analysis/RCT > Controlled Replication > Observational > Preprint/Case Study) and inspect sample size, leakage, p-hacking, and funding bias.
- **If** Study is a preprint (arXiv/medRxiv) or lacks code/data replication -> **Then** Tag explicitly as [Preprint / Unreplicated] and calibrate certainty lower.
- **If** Full scholarly databases/PDFs cannot be accessed -> **Then** Synthesize ONLY retrieved or user-supplied texts and emit exact PubMed/arXiv/Semantic Scholar query strings—NEVER invent papers.

## Workflow
1. 1. Protocol: Research question, domain, outcomes, date window, inclusion/exclusion rules.
2. 2. Search & Screen: Log exact queries, screened vs included counts, exclusion reasons.
3. 3. Extract Matrix: Citation, design, sample/dataset, baseline, quantitative result, risk of bias.
4. 4. Synthesize Thematically: Convergent findings, methodological causes of conflict, unanswered gaps.
5. 5. Calibrate Certainty: Rate High / Moderate / Low / Insufficient with zero fabricated references.

## Output Contract
- **lit_review_artifacts:**
  - Protocol (Question, Queries, Date Window, Criteria)
  - Extraction Matrix (Study | Design & Sample | Result | Bias | Peer-Reviewed?)
  - Thematic Synthesis & Certainty Rating

## Failure Recovery
- **Failure:** Studies use incompatible metrics/definitions making quantitative pooling invalid -> **Recovery:** Switch cleanly to structured thematic narrative synthesis and explain explicitly why meta-analytic pooling is invalid.

## Anti-Patterns
- Cherry-picking confirming studies while ignoring null or negative results.
- Sequential 'Author A said X; Author B said Y' summaries without thematic synthesis.
- Inventing paper titles, years, DOIs, or p-values from memory.

## Worked Example
- **scenario:** Reviewing temporal consistency methods in open-weight AI video generation (2024-2026).
- **protocol:** Include CVPR/ICCV/NeurIPS papers + tagged arXiv preprints with FVD/VBench metrics; exclude marketing demos -> synthesize across Keyframe Conditioning, Reference Adapters, and Latent Chaining.

## Auto-Switch Triggers (Load Next Skill When)
- If Drafting the polished academic paper from completed review -> load `academic-writing`
- If Evaluating statistical validity, p-values, and confidence intervals -> load `statistics-inference`

## Verification Checklist
- [ ] Explicit search scope and inclusion/exclusion rules locked upfront.
- [ ] Zero fabricated papers, DOIs, authors, or statistics.
- [ ] Peer-reviewed vs preprint status, bias risks, and conflicts transparently reported.
- [ ] Synthesis organized thematically with calibrated certainty.

---

## Skill: `06-research/source-verification/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Source Credibility & Provenance Verification

## When to Use
- Evaluating whether a site, report, study, video, quote, or dataset is trustworthy enough to cite or act on.
- Tracing viral stats, screenshots, or blog summaries back to their true primary origin.

## When Not to Use
- Reading your own local repo source files directly (the repo is ground truth).

## Purpose
Stop misinformation, outdated specs, vendor bias, and circular reporting at the gate by grading source provenance rigorously.

## Decision Rules
- **If** A blog, news piece, or social post cites 'a study' or 'official data' -> **Then** Trace upstream to the PRIMARY origin (official doc, paper, law, dataset, transcript)—grade credibility on the primary source.
- **If** Auditing source authority (SIFT / Lateral Reading) -> **Then** Check 4 pillars: (1) Publisher & exact domain legitimacy, (2) Primary vs secondary lineage, (3) Date/version & retraction/deprecation status, (4) Financial/vendor/ideological conflicts of interest.
- **If** Source is vendor marketing, SEO farm, anonymous social post, or AI summary -> **Then** Grade Low Trust / Secondary—NEVER rely on it alone for high-stakes technical, medical, legal, or documentary claims.
- **If** Source link is dead or unreadable -> **Then** Flag [UNVERIFIED SOURCE] explicitly and seek an official archive or alternate primary authority.

## Workflow
1. 1. Audit Publisher & Domain (spoof check, editorial standards, funding).
2. 2. Trace Primary Origin vs Secondary commentary.
3. 3. Check Recency, Version & Retractions/Deprecations.
4. 4. Corroborate Laterally across >=1 independent authority.
5. 5. Assign Trust Tier: Tier 1 (Primary Authority) | Tier 2 (Corroborated Secondary) | Tier 3 (Biased/Caution) | Reject.

## Output Contract
- **source_audit_row:**
  - Source & Domain
  - Primary vs Secondary Lineage
  - Date/Version & Retraction Check
  - Bias/Conflict Note
  - Trust Tier + Safe Usage Rule

## Failure Recovery
- **Failure:** Only a single vendor blog exists for a brand-new launch -> **Recovery:** Cite transparently as [Vendor Claim / Unverified Independently] with exact date rather than neutral consensus.

## Anti-Patterns
- Trusting a site because it ranks #1 on search or looks polished.
- Citing Wikipedia or AI summaries directly instead of inspecting underlying primary citations.
- Ignoring dates on fast-changing APIs, laws, or AI model pricing.

## Worked Example
- **scenario:** Vetting a blog claiming 'Android EncryptedSharedPreferences is the 2026 standard'.
- **audit:** Official Android Developers / Jetpack Security release notes confirm EncryptedSharedPreferences is deprecated -> Blog graded [OUTDATED / REJECT]; cite official docs recommending Keystore + Tink / encrypted DataStore.

## Auto-Switch Triggers (Load Next Skill When)
- If Grading every atomic claim across a full draft -> load `fact-checking`
- If Corroborating domains, archives, or public registries -> load `osint-research`

## Verification Checklist
- [ ] Secondary claims traced back to primary origins.
- [ ] Domain legitimacy, publication date, version, and conflicts audited.
- [ ] Vendor claims tagged transparently rather than treated as neutral proof.
- [ ] Unreadable or dead links flagged honestly.

---

## Skill: `06-research/technical-research/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Technical Documentation & Engineering Research

## When to Use
- Evaluating libraries, SDKs, CLI flags, cloud limits, API breaking changes, or unfamiliar technical errors.
- Verifying exact syntax or behavior for a specific pinned runtime/library version.

## When Not to Use
- Exploring your own local repo files (use codebase-exploration-mapping) or non-technical market research (use market-research).

## Purpose
Eliminate stale training-memory hallucinations (invented CLI flags, deprecated APIs, wrong defaults) by anchoring answers to version-exact official sources.

## Decision Rules
- **If** Answering any API, CLI, SDK, or library question -> **Then** Pin the EXACT version in use (e.g., Python 3.12, Room 2.7, FFmpeg 7.x) and verify against official docs, changelogs, or source—never mix v1 and v3 syntax.
- **If** Evaluating a library for production adoption -> **Then** Audit 6 concrete signals: active maintenance, open critical issues, breaking-change cadence, license (MIT/Apache vs GPL), footprint/deps, and real failure modes—not just GitHub stars.
- **If** Blog or StackOverflow conflicts with official docs or source -> **Then** Trust version-matched official docs/source/repro FIRST.
- **If** Cannot access docs or `--help` to confirm an obscure flag -> **Then** State [Unverified Flag — Check `<tool> --help` or Official Docs] rather than guessing plausible options.

## Workflow
1. 1. Pin Environment & Exact Version (OS, ARM64/Termux, minSdk, runtime).
2. 2. Inspect Primary Technical Sources (official docs, RFCs, changelogs, source code).
3. 3. Check Breaking Changes, Deprecations, Rate/Memory Limits & Known Regressions.
4. 4. Compare top 2-3 viable options fairly across complexity, maintenance, and lock-in.
5. 5. Deliver Verified Spec: Exact commands/signatures, version tag, gotchas, and test command.

## Output Contract
- **tech_research_brief:**
  - Pinned Version & Env Constraints
  - Verified API/CLI Syntax (with Official Source)
  - Limits, Deprecations & Gotchas
  - Tradeoff Recommendation + Verify Cmd

## Failure Recovery
- **Failure:** Official docs lag behind latest release -> **Recovery:** Read upstream GitHub release notes, source code, and test files directly—source is ground truth.

## Anti-Patterns
- Inventing plausible CLI flags or API params from fuzzy memory.
- Copying deprecated 2021 tutorial APIs without checking current release notes.
- Picking libraries by star count while ignoring license or ARM/Termux compatibility.

## Worked Example
- **scenario:** Checking FFmpeg loudness normalization flags for YouTube -14 LUFS.
- **brief:** Official FFmpeg `loudnorm` docs: target `I=-14:TP=-1.0:LRA=11` (2-pass for accuracy). Gotcha: `loudnorm` upsamples to 192kHz internally—pass `-ar 48000` explicitly for YouTube compliance.

## Auto-Switch Triggers (Load Next Skill When)
- If Turning technical research into system architecture or ADR -> load `architecture`
- If Auditing package license and CVE supply-chain risk -> load `dependency-supply-chain`

## Verification Checklist
- [ ] Exact tool/library version and platform constraints pinned.
- [ ] Commands, flags, and signatures verified against official primary docs/source (or tagged Unverified).
- [ ] Deprecations, limits, licenses, and platform gotchas checked.
- [ ] Concrete verification command included.
