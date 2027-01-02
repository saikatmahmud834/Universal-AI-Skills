---
name: "research-template"
description: "Structured research brief template enforcing clear research questions, primary-vs-secondary source ledgers, calibrated confidence ratings, counter-evidence, and explicit open unknowns."
license: "MIT"
---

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
