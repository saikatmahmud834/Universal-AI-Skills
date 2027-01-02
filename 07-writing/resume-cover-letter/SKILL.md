---
name: "resume-cover-letter"
description: "Craft ATS-readable, impact-focused resumes and tailored 3-paragraph cover letters using truthful XYZ accomplishment bullets—zero fabricated metrics or buzzword soup."
license: "MIT"
---

# ATS-Clean Resume & Tailored Cover Letters

## When to Use
- Writing, tailoring, or upgrading resumes/CVs, LinkedIn bios, or job-specific cover letters.
- Converting flat duty lists ('responsible for...') into concrete accomplishment bullets.

## When Not to Use
- Long academic CV publication lists (pair with academic-writing) or client bids (use proposal-writing).

## Purpose
Pass both automated ATS parsers and 7-second human recruiter scans with truthful, role-aligned proof of impact.

## Decision Rules
- **If** Rewriting a flat duty bullet ('Worked on Android app') -> **Then** Use XYZ Formula: Accomplished [X] as measured by [Y] by doing [Z]—ONLY with real candidate numbers; insert `[INSERT METRIC]` slots when missing rather than EVER inventing numbers.
- **If** Formatting for ATS compatibility -> **Then** Use clean single-column layout, standard headings (Experience, Projects, Skills, Education), plain dates/bullets, and zero complex tables, text boxes, or star-rating bars.
- **If** Tailoring to a Job Description (JD) -> **Then** Mirror truthful JD keywords naturally in Skills and Experience—NEVER claim unpossessed tools or inflated years.
- **If** Writing a cover letter -> **Then** Cap at <=250-300 words (3 tight paragraphs): (1) Role + value hook, (2) 2 concrete relevant proofs matching JD pains, (3) Why this specific team + clean close.

## Workflow
1. 1. Parse Target JD: Extract top 5 required skills, core problems, and seniority.
2. 2. Audit Real Facts: Separate verified achievements from missing metrics (`[INSERT METRIC]`).
3. 3. Craft Impact Bullets: Lead with strong action verbs (Built, Reduced, Automated, Audited), front-load top 3-5 relevant bullets per role.
4. 4. Optimize Length & ATS Cleanliness: 1 page for <7-10y exp (2 max senior), grouped Skills.
5. 5. Draft Tailored Cover Letter connecting 2 specific wins to the employer's pain.

## Output Contract
- **career_kit:**
  - ATS-Clean Tailored Resume (Truthful XYZ + [INSERT METRIC] prompts)
  - JD Keyword Match & Honest Gap Check
  - 3-Paragraph Tailored Cover Letter (<=300 words)

## Failure Recovery
- **Failure:** Candidate is a fresh grad or career switcher with minimal paid roles -> **Recovery:** Elevate real shipped Projects, GitHub repos, open-source PRs, and measurable outcomes right above/beside Education using full XYZ rigor.

## Anti-Patterns
- Fabricating percentages ('increased sales 47%') the candidate cannot defend in interviews.
- Generic Objective clichés ('Seeking a dynamic role to leverage my passion').
- 2-column Canva templates, skill-progress bars, or copy-paste cover letters repeating the resume.

## Worked Example
- **scenario:** Upgrading a weak Android resume bullet.
- **before:** Responsible for fixing bugs and working on Jetpack Compose screens.
- **after:** Migrated 4 core screens to stateless Jetpack Compose with stable LazyColumn keys and indexed Room migrations, cutting p95 scroll frame time from [INSERT BEFORE ms] to [INSERT AFTER ms] with zero migration crashes.

## Auto-Switch Triggers (Load Next Skill When)
- If Removing AI clichés from cover letters and LinkedIn bios -> load `humanizer`
- If Final typo and date-consistency proofread -> load `editing-proofreading`

## Verification Checklist
- [ ] Zero fabricated metrics, fake employers, or unpossessed skills.
- [ ] Bullets use action-verb + concrete outcome (XYZ) with zero fluff.
- [ ] Single-column ATS-clean layout with consistent dates.
- [ ] Cover letter <=300 words tying 2 real wins directly to target role.
