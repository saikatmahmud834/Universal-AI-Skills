---
name: "fact-checking"
description: "Audit articles, documentary scripts, reports, or AI outputs atomically claim-by-claim against primary sources using strict verdicts (Verified, Partially True, Misleading, False, Unverifiable)."
license: "MIT"
---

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
