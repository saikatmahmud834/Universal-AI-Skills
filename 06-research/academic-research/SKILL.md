---
name: "academic-research"
description: "Conduct rigorous scholarly research using primary peer-reviewed literature, explicit study-design appraisal, zero fabricated citations/DOIs, and honest synthesis of consensus and gaps."
license: "MIT"
---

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
