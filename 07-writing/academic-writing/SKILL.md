---
name: "academic-writing"
description: "Write rigorous, thesis-driven academic papers, abstracts, essays, and methodology sections with calibrated epistemic hedging, crisp prose, and zero fabricated citations."
license: "MIT"
---

# Academic & Scholarly Writing

## When to Use
- Drafting or revising academic papers, abstracts, thesis chapters, research essays, or scholarly critiques.
- Improving clarity, formal register, and logical cohesion without inflating wordiness.

## When Not to Use
- Screening literature databases (use scientific-literature-review) or marketing copy (use copywriting).

## Purpose
Produce defensible scholarly prose where every claim matches its evidence strength, paragraphs flow logically, and zero citations are invented.

## Decision Rules
- **If** Drafting an empirical paper vs humanities/analytical essay -> **Then** Use IMRaD (Abstract, Intro, Methods, Results, Discussion/Limitations) for empirical work; use Thesis -> Literature Context -> Arguments + Counterarguments -> Conclusion for essays.
- **If** Describing empirical or observational findings -> **Then** Calibrate epistemic verbs strictly ('suggests', 'is associated with', 'indicates within this sample')—NEVER claim causal 'proves' from correlational data.
- **If** Inserting references in APA/IEEE/MLA/Chicago -> **Then** Cite ONLY user-supplied or verified sources; insert `[CITATION NEEDED: <topic>]` for unsupplied claims rather than inventing citations.
- **If** Prose feels stiff or padded with nominalizations -> **Then** Prefer crisp active scholarly prose ('We evaluate X using Y') over bloated passive jargon.

## Workflow
1. 1. Lock Thesis, Venue/Rubric, Citation Style & Word Cap.
2. 2. Outline Topic-Sentence Spine so reading topic sentences alone conveys the full argument.
3. 3. Draft with Evidence Discipline: Support every major claim, engage counterarguments fairly, state limitations candidly.
4. 4. Tighten Register: Cut redundancy, AI clichés ('delve', 'tapestry'), and journalistic hype.
5. 5. Audit Citations: Verify 1-to-1 match between in-text cites and reference list with zero fabrications.

## Output Contract
- **scholarly_deliverable:**
  - Clear Thesis/Contribution
  - Cohesive Section Spine
  - Explicit Limitations & Counterarguments
  - Verified Citations + [CITATION NEEDED] Placeholders

## Failure Recovery
- **Failure:** User notes lack citations or exact stats -> **Recovery:** Draft argument cleanly with explicit `[CITATION NEEDED]` / `[VERIFY DATA]` markers—never invent references.

## Anti-Patterns
- Fabricating authors, DOIs, journal names, or statistics.
- Padding sentences with convoluted jargon to 'sound academic'.
- Burying limitations or using hype adjectives ('groundbreaking', 'revolutionary').

## Worked Example
- **scenario:** Tightening a bloated AI academic abstract.
- **before:** In today's evolving educational landscape, this study delves into spaced repetition and definitively proves it revolutionizes outcomes.
- **after:** This study evaluates whether mobile spaced-repetition quizzes improve 30-day recall among medical undergraduates (n=142) vs massed review. Results indicate significant gains on factual recall, with smaller transfer to clinical synthesis.

## Auto-Switch Triggers (Load Next Skill When)
- If Conducting systematic literature screening first -> load `scientific-literature-review`
- If Final grammar and citation-format polish -> load `editing-proofreading`

## Verification Checklist
- [ ] Thesis/contribution is unmistakable in abstract and intro.
- [ ] Claims proportionally hedged to evidence strength.
- [ ] Zero fabricated citations; missing references flagged `[CITATION NEEDED]`.
- [ ] Limitations and counterarguments addressed in crisp formal prose.
