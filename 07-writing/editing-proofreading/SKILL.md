---
name: "editing-proofreading"
description: "Elevate drafts via 4 disciplined passes—Structural Clarity, Line/Flow, Copyedit Consistency, and Final Proofread—preserving author voice and facts with a concise change summary."
license: "MIT"
---

# Multi-Pass Editing & Precision Proofreading

## When to Use
- Polishing articles, emails, reports, resumes, scripts, or docs (English or Bangla) before sending/publishing.
- Fixing grammar, punctuation, redundancy, clarity, or consistency without erasing author voice.

## When Not to Use
- Drafting a brand-new document from zero notes.

## Purpose
Catch structural gaps, wordiness, consistency slips, and subtle typos systematically while keeping 100% of original facts, numbers, and voice intact.

## Decision Rules
- **If** User requests 'light proofread' vs 'deep edit' -> **Then** Light = fix ONLY spelling, grammar, punctuation, broken links (keep phrasing); Deep = also tighten structure, transitions, rhythm, and cut fluff.
- **If** Editing technical, quoted, legal, or numerical copy -> **Then** NEVER alter numbers, direct quotes, code identifiers, or factual claims while smoothing grammar—flag suspected factual slips separately.
- **If** Checking consistency across sections -> **Then** Unify US/UK spelling, date/number formats, heading parallelism, and terminology (don't swap terms randomly).
- **If** Returning the edited text -> **Then** Provide the clean ready-to-use final text PLUS a short 3-5 bullet log of key improvements and flagged ambiguities.

## Workflow
1. 1. Pass 1 (Structure): Opening clarity, logical flow, transitions, audience fit.
2. 2. Pass 2 (Line Edit): Cut filler, untangle nested clauses, sharpen verbs, vary cadence.
3. 3. Pass 3 (Copyedit): Standardize terminology, tense, capitalization, list parallelism.
4. 4. Pass 4 (Proofread): Typos, homophones, duplicated words, Markdown/links, Bangla spelling/juktakkhor.
5. 5. Fact & Voice Check: Confirm zero meaning drift or voice flattening.

## Output Contract
- **editing_deliverables:**
  - Clean Ready-to-Publish Draft
  - Brief Log of Substantive Edits & Flagged Ambiguities

## Failure Recovery
- **Failure:** Original sentence is genuinely ambiguous with 2 opposite meanings -> **Recovery:** Choose the best context-supported phrasing in the clean draft AND explicitly tag `[AMBIGUITY CHECK]` for author confirmation.

## Anti-Patterns
- Flattening a distinctive human voice into bland corporate/AI prose.
- Silently altering numbers, dates, quotes, or technical terms.
- Doing an unrequested heavy rewrite when asked for light proofreading.

## Worked Example
- **scenario:** Line-editing a bloated status sentence.
- **before:** In order to be able to successfully complete the migration of the database in a timely manner, our team is currently in the process of testing all of the scripts.
- **after:** Our team is testing the database migration scripts to finish on schedule. (-54% words, active voice, zero meaning lost.)

## Auto-Switch Triggers (Load Next Skill When)
- If Specifically stripping recognizable AI clichés -> load `humanizer`
- If Verifying questionable statistics spotted in a draft -> load `fact-checking`

## Verification Checklist
- [ ] Edit scope matched request (Light Proofread vs Deep Edit).
- [ ] Zero typos, punctuation flaws, or terminology inconsistencies remain.
- [ ] Original facts, quotes, numbers, code, and author voice preserved.
- [ ] Any ambiguity or suspected factual slip flagged explicitly.
