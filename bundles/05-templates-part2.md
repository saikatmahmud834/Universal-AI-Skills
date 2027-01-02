# Universal-AI-Skills Bundle: Templates (Part 2/2)

> Auto-generated copyright-safe bundle. Contains 4 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `14-templates/report-template/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Reusable Executive & Analytical Report Template

## When to Use
- Formatting audit reports, quarterly analyses, research briefs, or technical assessments into a clean, executive-ready publication layout.

## When Not to Use
- Learning analytical report writing craft deeply (pair with 07-writing/report-writing) or 1-paragraph memos (use business-writing).

## Purpose
Make complex reports instantly scannable for decision-makers while keeping full methodology, caveats, numbers, and verifiable citations transparent.

## Decision Rules
- **If** Populating Executive Summary -> **Then** Draft it LAST and place it FIRST—must stand alone with Headline Verdict, Top 3 Findings, and P0/P1 Actions.
- **If** Populating Data Tables or Findings -> **Then** Require explicit Units, Time Windows, Sample Sizes (`n`), and Primary Source tags—NEVER leave unattributed or invented figures.

## Workflow
1. 1. Fill Title, Audience, Scope & Exact Date Window.
2. 2. Populate Methodology, Data Sources & Explicit Limitations.
3. 3. Enter Thematic Findings Tables with 1-Line Takeaways.
4. 4. Fill Prioritized Recommendations Table (Priority | Action | Impact | Owner | Verify Metric).
5. 5. Write Standalone Executive Summary at Top & Cross-Check All Totals.

## Output Contract
- **template_markdown:**
  - # <Report Title>
  - - **Author:** <name> | **Date:** YYYY-MM-DD | **Scope & Time Window:** <exact bounds>
  - ## 1. Executive Summary: Verdict | Top 3 Findings | Immediate Actions
  - ## 2. Methodology & Explicit Limitations: <sources, sample, unchecked scope>
  - ## 3. Key Findings: <tables with units/dates + crisp 'So What?' takeaways>
  - ## 4. Prioritized Recommendations: | Priority (P0/P1/P2) | Action | Expected Impact | Owner | Verify Metric |
  - ## 5. References & Appendix: <dated primary sources>

## Failure Recovery
- **Failure:** Key metrics or citations are not yet finalized -> **Recovery:** Mark `[PENDING VERIFICATION — OWNER]` visibly and flag report status as `DRAFT` rather than shipping guessed numbers.

## Anti-Patterns
- Hiding verdict in Section 5 while opening with 2 pages of generic background.
- Dropping raw unlabelled tables with missing units/dates or zero takeaway.
- Recommendations lacking priority, owner, or measurable check.

## Worked Example
- **scenario:** Filled Mini-Header for Skill Library Audit Report.
- **filled:** Title: Universal-AI-Skills V2 Quality Audit | Scope: 195 skills across 15 domains (Jan 2027) | Verdict: 100% synced to <=23KB JSON v2 + valid SKILL.md | Limitations: Local Termux check PASS; GitHub gitleaks runs on push.

## Auto-Switch Triggers (Load Next Skill When)
- If Applying full executive report writing craft -> load `report-writing`
- If Auditing every statistic and claim before publication -> load `fact-checking`

## Verification Checklist
- [ ] Executive Summary stands alone with clear verdict and actions.
- [ ] Methodology, scope, time windows, and limitations are transparent.
- [ ] All tables carry units, dates, and verified sources (zero invented numbers).
- [ ] Recommendations include priority, owner, and verification metric.

---

## Skill: `14-templates/research-template/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Reusable Evidence-Tagged Research Dossier Template

## When to Use
- Organizing deep research, competitive intelligence, documentary fact dossiers, or technical investigations into one reusable verified document.

## When Not to Use
- Executing search/verification methods themselves (pair with deep-research, fact-checking, or source-verification).

## Purpose
Keep every research finding permanently linked to its dated primary origin, confidence level, counter-evidence, and remaining gaps so zero hallucinations creep into downstream writing or scripts.

## Decision Rules
- **If** Logging sources in the Evidence Table -> **Then** Classify every entry strictly as `Primary` vs `Secondary`, stamp exact publish/access date, and tag unreadable/paywalled links `[UNREADABLE]`—NEVER fabricate citations or DOIs.
- **If** Summarizing uncertain or conflicting research -> **Then** Assign calibrated Confidence (`High | Medium | Low | Unknown`) per sub-question and dedicate a mandatory Counter-Evidence & Unknowns section.

## Workflow
1. 1. Fill Core Question, Scope, As-Of Date & Stopping Criteria.
2. 2. Log Sub-Question Findings with inline `[SRC-NN]` tags and Confidence levels.
3. 3. Populate Counter-Evidence / Contradictions & Explicit Unknowns.
4. 4. Complete Dated Source Ledger (ID | Title/Publisher | Primary/Secondary | Date | URL/Note).

## Output Contract
- **template_markdown:**
  - # Research Dossier: <Topic>
  - - **As-Of Date:** YYYY-MM-DD | **Core Question:** <exact inquiry> | **Overall Confidence:** High/Med/Low
  - ## Executive Answer: <3-5 crisp lines>
  - ## Sub-Question Findings: ### Q1 -> Finding [SRC-01] (Confidence: High/Med/Low)
  - ## Counter-Evidence, Caveats & Conflicts: <competing data/views>
  - ## Open Unknowns / Unreadable Sources: <explicit gaps>
  - ## Source Ledger: | ID | Source & Publisher | Type (Primary/Secondary) | Date | URL / Verification Note |

## Failure Recovery
- **Failure:** Offline or blocked fetch prevents verifying key citations -> **Recovery:** Keep verified notes clearly separated, list exact `[NEEDS PRIMARY VERIFICATION]` search queries in Open Unknowns, and downgrade confidence honestly.

## Anti-Patterns
- Mixing verified primary facts and unverified guesses in the same unmarked paragraph.
- Omitting dates or counter-evidence.
- Listing fabricated URLs/DOIs or counting 5 syndicated copies as 5 sources.

## Worked Example
- **scenario:** Documentary Dossier Header on Lost Dhaka Muslin.
- **filled:** As-Of: 2027-01-02 | Q1: Historical thread count & Phuti Karpas botanical lineage [SRC-01 Primary Museum Catalog, Confidence: High] | Counter-Evidence: Economic historians debate relative weight of British tariffs vs industrial mechanization [SRC-02] | Open Unknown: Exact 18th-c village loom census.

## Auto-Switch Triggers (Load Next Skill When)
- If Executing full multi-hop deep research -> load `deep-research`
- If Fact-checking atomic claims in the dossier -> load `fact-checking`

## Verification Checklist
- [ ] Every major claim links to a dated `[SRC-NN]` entry.
- [ ] Primary vs secondary sources and calibrated confidence ratings are explicit.
- [ ] Counter-evidence and open unknowns populated honestly.
- [ ] Zero fabricated citations, DOIs, or URLs.

---

## Skill: `14-templates/review-checklist-template/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Reusable Multi-Domain Review & QA Checklist Template

## When to Use
- Running structured code reviews, release readiness checks, document/script QA, or media delivery sign-offs with consistent severity standards.

## When Not to Use
- Deep domain review methodology itself (pair with code-review, security-audit-compliance, or video-qa-defect-detection-and-delivery-gate).

## Purpose
Turn subjective 'looks fine' reviews into auditable binary pass/fail gates with exact evidence pointers and clear merge/ship verdicts.

## Decision Rules
- **If** Marking ANY checklist row -> **Then** Use strictly 4 statuses: `PASS` (verified with evidence), `FAIL` (concrete defect logged), `NOT RUN` (tool/access missing), or `N/A` (with 1-line reason)—NEVER silently tick PASS without checking.
- **If** Logging discovered defects -> **Then** Assign exact severity: `[BLOCKER]` (must fix before ship/merge), `[MAJOR]` (high risk/quality gap), `[NIT]` (optional polish), plus exact location (`file:line` / `Shot ID` / `Section`) and concrete fix.

## Workflow
1. 1. Select Applicable Review Domains (Correctness, Security/Rights, Edge Cases/QA, Performance/Size, Verification).
2. 2. Audit Every Item Against Real Primary Artifact (diff, file, build output, video frame).
3. 3. Log Every `FAIL` With Severity, Exact Location & Concrete Fix.
4. 4. Issue Final Sign-Off Verdict: `APPROVE` | `REQUEST CHANGES` | `BLOCKED` (0 Blockers required to Approve).

## Output Contract
- **template_markdown:**
  - # Review & QA Checklist: <PR / Release / Deliverable>
  - - **Reviewer:** <name/AI> | **Date:** YYYY-MM-DD | **Target Ref:** `<commit/version>`
  - ## Gate Matrix: | Area | Check | Status (PASS/FAIL/NOT RUN/N/A) | Evidence |
  - ## Findings: - **[BLOCKER|MAJOR|NIT]** `<location>` — <impact> -> **Fix:** <exact action>
  - ## Unchecked Scope: <explicit list or None>
  - ## Final Verdict: APPROVE | REQUEST CHANGES | BLOCKED

## Failure Recovery
- **Failure:** Required automated test or visual check could not be run -> **Recovery:** Mark item `NOT RUN (<exact reason>)` in Gate Matrix and include exact command for human/CI to finish before final approval.

## Anti-Patterns
- Blanket-checking all 15 boxes PASS without reading the actual diff or running checks.
- Approving a deliverable while an unresolved `[BLOCKER]` remains open.
- Vague findings ('code feels messy') with zero location or concrete fix.

## Worked Example
- **scenario:** Pre-merge review gate for `upgrade/json-v2-suite`.
- **filled:** Schema/JSON Sync: PASS (`195 skill.json <=23KB`) | YAML Frontmatter/Index CI: PASS (`quality.yml` local parity) | Gitleaks Secret Scan: NOT RUN locally (runs on GitHub push) | Blockers: 0 | Verdict: READY FOR MERGE PENDING CI GITLEAKS.

## Auto-Switch Triggers (Load Next Skill When)
- If Conducting deep code/security diff review -> load `code-review`
- If Running final claim-to-evidence verification gate -> load `verification`

## Verification Checklist
- [ ] Every gate row marked honestly as PASS, FAIL, NOT RUN, or N/A with evidence.
- [ ] All findings tagged `[BLOCKER]`/`[MAJOR]`/`[NIT]` with exact location and fix.
- [ ] Unchecked areas stated transparently.
- [ ] Final Verdict aligns strictly with blocker count (0 Blockers = Approve).

---

## Skill: `14-templates/technical-spec-template/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Reusable Engineering & Technical Specification Template

## When to Use
- Drafting a pre-implementation engineering design doc, RFC, API/schema contract, or system-change specification for review before coding.

## When Not to Use
- Product user-story PRDs (use product-management) or post-decision 1-page ADRs (use decision-record-template).

## Purpose
Surface edge cases, schema/API contracts, security boundaries, failure modes, and rollback plans on paper BEFORE writing costly code.

## Decision Rules
- **If** Populating Interfaces, Data Models, or Schemas -> **Then** Specify EXACT types, nullability, bounds, units, encodings, defaults, and error codes—zero vague hand-waving ('returns error object').
- **If** Spec modifies persistent storage, auth, or public APIs -> **Then** Require explicit Backward Compatibility, Migration Steps, Security/AuthZ Boundary, and Deterministic Rollback Plan—block approval if omitted.

## Workflow
1. 1. Fill Context, Goals & Explicit Non-Goals.
2. 2. Define Architecture, Data Model & Exact Interface/Error Contracts.
3. 3. Detail Security/Privacy Boundaries, Failure Modes, Performance/Scale Targets & Observability.
4. 4. Specify Migration, Staged Rollout, Rollback & Concrete Test/Verification Matrix.
5. 5. List Open Questions & Sign-Off Owners before coding.

## Output Contract
- **template_markdown:**
  - # Technical Spec / RFC: <Feature or System Change>
  - - **Author:** <name> | **Status:** Draft / In Review / Approved | **Target Version:** <ver>
  - ## 1. Problem, Goals & Explicit Non-Goals
  - ## 2. Proposed Architecture & Data Flow (Modules, Ownership, Alternatives Considered)
  - ## 3. Exact Contracts (Data Schema | API/CLI Signatures | Types, Bounds & Error Codes)
  - ## 4. Security, Privacy, Failure Modes & Performance Budgets
  - ## 5. Migration, Rollout & Deterministic Rollback Plan
  - ## 6. Verification & Test Matrix (Unit | Integration | Security | Monitoring)
  - ## 7. Open Questions & Sign-Off

## Failure Recovery
- **Failure:** Spec turns into a 25-page unread novel delaying implementation -> **Recovery:** Cut prose repetition down to 2-4 crisp pages anchored by exact schema/API tables, failure matrix, and verification commands.

## Anti-Patterns
- Writing happy-path architecture diagrams while omitting error codes, retries, security, and rollback.
- Leaving ambiguous types/units ('timeout: fast', 'payload: json').
- Skipping Alternatives Considered or Open Questions.

## Worked Example
- **scenario:** Mini Tech Spec for `bundles-json/` Dual-Sync Pipeline.
- **filled:** Goals: Deterministic `skill.json -> SKILL.md + <=23KB bundles-json/*.json`. Non-Goals: Do not break YAML frontmatter CI. Contract: 16 required UTF-8 keys; hard fail-closed exit !=0 if any bundle >23,000B or duplicate ID. Rollback: pure git revert on feature branch. Verify: `sync_json_skills.py` + `build_bundles.py` + `quality.yml` parity.

## Auto-Switch Triggers (Load Next Skill When)
- If Designing underlying module boundaries and tradeoffs -> load `architecture`
- If Writing precise normative API documentation -> load `technical-writing`

## Verification Checklist
- [ ] Goals, Non-Goals, and exact typed data/API/error contracts defined.
- [ ] Security boundaries, failure modes, and performance budgets covered.
- [ ] Backward compatibility, migration, and rollback steps specified.
- [ ] Concrete test/verification matrix and sign-off owners included.
