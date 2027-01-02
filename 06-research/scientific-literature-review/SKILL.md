---
name: "scientific-literature-review"
description: "Conduct systematic, PRISMA-aligned scientific literature syntheses with explicit search strings, inclusion/exclusion rules, evidence-quality grading, bias appraisal, and thematic gap mapping."
license: "MIT"
---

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
