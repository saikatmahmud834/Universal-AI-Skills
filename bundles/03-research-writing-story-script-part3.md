# Universal-AI-Skills Bundle: Research, Writing, Storytelling & Scriptwriting (Part 3/10)

> Auto-generated copyright-safe bundle. Contains 6 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `06-research/web-research/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Fast Precision Web Research

## When to Use
- Looking up current facts, recent releases, live pricing/quotas, news updates, official docs, or time-sensitive questions.
- Whenever training knowledge may be stale or exact current figures/dates are required.

## When Not to Use
- Complex multi-angle investigations (use deep-research) or formal peer-reviewed reviews (use scientific-literature-review).

## Purpose
Deliver verified, current, primary-backed web answers rapidly while filtering SEO spam, outdated posts, and snippet-only misreadings.

## Decision Rules
- **If** Query involves 'latest', 'current', pricing, versions, laws, or recent events -> **Then** ALWAYS search live primary sources first—never answer time-sensitive facts from stale memory.
- **If** Search returns SEO listicles alongside an official doc/gov/vendor page -> **Then** Open and cite the official primary page directly—skip ad-heavy aggregator blogs.
- **If** Only a snippet is visible and the page has NOT been opened -> **Then** Open the page before citing caveats/details; if fetch fails, tag explicitly as [Snippet-Only / Page Unread].
- **If** First query misses authoritative sources -> **Then** Refine using targeted operators (`site:docs.*`, exact quotes, year, official entity name) instead of repeating vague queries.

## Workflow
1. 1. Craft Targeted Query with exact entities, official site filters, and year where recency matters.
2. 2. Filter for Primary Sources (official docs, institutional portals, filings, original reporting).
3. 3. Verify Date & Context by opening key pages to inspect footnotes and exact numbers.
4. 4. Synthesize Tightly with exact as-of dates, clean links, and honest note of any unreadable URLs.

## Output Contract
- **web_answer:**
  - Direct Answer with As-Of Date
  - Verified Key Facts + Primary Links
  - Caveats / Unread URLs (if any)

## Failure Recovery
- **Failure:** No live web search/browse tool exists in current environment -> **Recovery:** State clearly 'Live web access unavailable'—never pretend to have searched or invent live URLs.

## Anti-Patterns
- Citing search snippets out of context without reading the underlying page.
- Trusting top SEO spam blogs for current pricing, legal rules, or medical facts.
- Fabricating plausible URLs or hiding failed fetches.
- Omitting exact dates on fast-changing figures or software releases.

## Worked Example
- **scenario:** Checking current YouTube Shorts max length and aspect ratio.
- **execution:** Query `site:support.google.com/youtube shorts maximum length` -> open official YouTube Help doc -> verify updated policy date and 9:16/square specs -> report with exact date and official link.

## Auto-Switch Triggers (Load Next Skill When)
- If Query expands into multi-hop deep investigation -> load `deep-research`
- If Need to audit publisher authenticity or trace viral claims -> load `source-verification`

## Verification Checklist
- [ ] Time-sensitive claims verified live with exact dates (or explicitly flagged if offline).
- [ ] Official/primary sources prioritized over SEO aggregators.
- [ ] Key pages read in context rather than guessed from snippets.
- [ ] Zero fabricated URLs or hidden fetch errors.

---

## Skill: `07-writing/academic-writing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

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

---

## Skill: `07-writing/business-writing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Executive Business Writing (BLUF)

## When to Use
- Writing executive memos, decision briefs, stakeholder updates, SOPs, or project status reports.
- Turning messy technical/analytical details into scannable business communication.

## When Not to Use
- Persuasive ad/landing copy (use copywriting) or short 1-to-1 emails (use professional-email-writing).

## Purpose
Respect busy decision-makers' time by putting the verdict, status, or ask in the first 2 sentences backed by tight jargon-free evidence.

## Decision Rules
- **If** Writing any business memo, update, or brief -> **Then** Lead with BLUF: put the exact decision needed, status (GREEN/YELLOW/RED), or headline outcome in the opening 2 sentences BEFORE backstory.
- **If** Draft contains corporate buzzwords ('synergy', 'leverage', 'circle back', 'paradigm shift') -> **Then** Replace every buzzword with plain concrete verbs, numbers, and named owners.
- **If** Requesting budget or approval -> **Then** Lead with recommended option, show 1-2 realistic alternatives with cost/risk tradeoffs, and specify exact decision deadline.
- **If** Document exceeds 250 words -> **Then** Use bold scannable headings, tight bullets (<=2 lines), and compact tables for 20-second executive scanning.

## Workflow
1. 1. Lock Audience & Ask (who decides, what exact action/approval is needed).
2. 2. Lead with 2-3 sentence BLUF Executive Summary.
3. 3. Support tightly: Context -> Key Evidence/Options -> Risks/Mitigations -> Next Steps (Owner + Date).
4. 4. Cut 25% fluff, passive voice, and corporate jargon.
5. 5. Verify all metrics, dates, and commitments honestly.

## Output Contract
- **memo_structure:**
  - BLUF Executive Summary (outcome + exact ask)
  - Key Evidence / Options Tradeoffs
  - Risks & Mitigations
  - Action Items (Owner | Deliverable | Exact Date)

## Failure Recovery
- **Failure:** Key metrics or dates are missing from user notes -> **Recovery:** Insert explicit `[INSERT METRIC / DATE]` placeholders instead of fabricating business numbers.

## Anti-Patterns
- Burying the actual ask or bad news in paragraph 5.
- Hiding delays behind vague optimism instead of clear YELLOW/RED status + recovery plan.
- Ending without named owners or decision deadlines.

## Worked Example
- **scenario:** Delayed mobile release executive update.
- **bluf:** Status: YELLOW — Android v2.4 shifts 3 days (Oct 14 -> Oct 17) to fix a staging Room migration crash. Zero customer impact. Decision needed: approve Oct 17 rollout by 5 PM today (Owner: Release Lead).

## Auto-Switch Triggers (Load Next Skill When)
- If Writing client/project proposals and pricing tiers -> load `proposal-writing`
- If Writing long analytical/audit reports -> load `report-writing`

## Verification Checklist
- [ ] Bottom line, status, or explicit ask appears in sentences 1-3 (BLUF).
- [ ] Zero corporate buzzwords, filler, or invented metrics remain.
- [ ] Scannable in 20 seconds with clear headings and tight bullets.
- [ ] Every action item carries an explicit owner and deadline.

---

## Skill: `07-writing/copywriting/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# High-Conversion Ethical Copywriting

## When to Use
- Writing landing pages, hero headlines, app store copy, product pages, ads, or sales pages.
- Converting dry feature lists into clear outcome-driven conversion copy.

## When Not to Use
- Neutral engineering docs (use documentation-writing) or analytical reports (use report-writing).

## Purpose
Convert the right reader cleanly using crystal-clear value propositions, specific proof, and friction-free CTAs without fake urgency or false claims.

## Decision Rules
- **If** Draft lists raw technical features ('23 KB JSON chunks', '256-bit encryption') -> **Then** Translate every feature into a concrete user outcome ('Every skill loads 100% cleanly on any AI—zero mid-chat truncation').
- **If** Writing a hero section -> **Then** Answer 3 questions above the fold in <5s: (1) What is this? (2) Who is it for & what pain does it end? (3) Exact next action CTA?
- **If** Adding social proof or urgency -> **Then** Use verifiable specifics, demos, or real guarantees—FORBID fabricated testimonials, fake countdowns, or invented ROI numbers.
- **If** Writing CTA buttons -> **Then** Use Verb + Value phrasing ('Start Free Audit', 'Download Offline Kit') instead of generic 'Submit'.

## Workflow
1. 1. Lock Audience, #1 Pain, Desired Outcome, Top 2 Objections & Single Primary CTA.
2. 2. Pick Proven Frame (PAS / AIDA / Value-Prop -> Proof -> How-It-Works -> FAQ -> CTA).
3. 3. Draft 3 Headline Angles (outcome-led, pain-led, proof/curiosity-led) + subheads.
4. 4. De-Hype & Tighten: Cut clichés ('unlock', 'revolutionary'), swap adjectives for specifics.
5. 5. Check Ethics & Mobile Scan: Zero unverified claims, 1 clear primary CTA.

## Output Contract
- **copy_deliverables:**
  - Audience, Pain & CTA Brief
  - 3 Headline/Subhead Options
  - Complete Conversion Copy
  - Optional A/B Hook Variants

## Failure Recovery
- **Failure:** No testimonials or metrics exist yet -> **Recovery:** Anchor on clear step-by-step mechanism, demo preview, and low-risk trial; insert `[INSERT VERIFIED PROOF]` placeholders instead of fake stats.

## Anti-Patterns
- Clever vague slogans hiding what the product actually does.
- Fake testimonials, fake scarcity timers, or unverified ROI claims.
- Cramming 4 competing CTAs into one hero block.

## Worked Example
- **scenario:** Hero copy for an offline-first Android Notes app.
- **copy:** Headline: Fast, private notes that never need internet—or a subscription. Subhead: Capture ideas in 1 second, export clean UTF-8 CSV anytime, encrypted 100% on your phone. CTA: Download Free on Android.

## Auto-Switch Triggers (Load Next Skill When)
- If Writing in-app buttons, empty states, and errors -> load `ux-writing`
- If Stripping robotic AI clichés for natural voice -> load `humanizer`

## Verification Checklist
- [ ] Hero answers what it is, who it helps, and exact CTA in <5 seconds.
- [ ] Features translated into tangible customer outcomes.
- [ ] Zero fake testimonials, false urgency, or invented metrics.
- [ ] Punchy, mobile-scannable, and anchored to 1 primary CTA.

---

## Skill: `07-writing/creative-writing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Literary & Creative Prose Craft

## When to Use
- Writing short fiction, literary scenes, reflective essays, monologues, or atmospheric prose in English or Bangla.
- Elevating flat draft prose into vivid, emotionally grounded writing.

## When Not to Use
- Macro multi-act story plotting (use plot-development) or screenplay formatting (use screenplay-formatting).

## Purpose
Make every sentence carry sensory truth, subtext, rhythm, and authentic voice—eliminating melodrama, cliché metaphors, and purple prose.

## Decision Rules
- **If** Draft tells an emotion flatly ('He felt deeply sad') -> **Then** Show it through concrete physical behavior, sensory detail, or unspoken subtext ('He folded the hospital receipt four times until the ink smeared onto his thumb').
- **If** Scene tension accelerates vs slows -> **Then** Modulate sentence length deliberately: crisp short beats speed panic/action; layered longer clauses create stillness and weight.
- **If** Nouns carry two adjectives and verbs carry adverbs -> **Then** Cut weak modifiers and pick ONE exact concrete noun and ONE physical verb.
- **If** Writing in Bangla or a specific cultural setting -> **Then** Ground imagery in authentic local texture, weather, cadence, and idiom—never awkward word-for-word Western translation.

## Workflow
1. 1. Lock POV, Tense, Emotional Core & Voice Register.
2. 2. Open Immediately on concrete physical detail, action, or tension (zero throat-clearing).
3. 3. Build Subtext & Contrast: Let characters want, hide, or misread rather than explain feelings.
4. 4. Tune Rhythm & Cut Purple Prose: Strip clichés ('tears rolled down', 'tapestry of shadows').
5. 5. Land Cleanly without lecturing the moral in the last line.

## Output Contract
- **prose_guarantees:**
  - Consistent POV, Tense & Authentic Voice
  - Specific Sensory Imagery + Subtext
  - Intentional Rhythm Matching Tension

## Failure Recovery
- **Failure:** Prose sounds stiff or AI-poetic ('symphony of whispered shadows') -> **Recovery:** Delete all abstract metaphors immediately and replace with plain concrete physical objects and grounded actions.

## Anti-Patterns
- Opening with cliché weather or mirror-description scenes.
- Purple prose and AI metaphors ('etched into the fabric of time').
- Over-explaining the theme/moral in the final paragraph or breaking POV.

## Worked Example
- **scenario:** Rewriting flat grief into Dhaka monsoon prose.
- **before:** Rafiq felt lonely and missed his father in the heavy rain.
- **after:** Monsoon water hammered the tin awning over the balcony. Rafiq set two teacups on the table before remembering, then slid the second one quietly back toward the wall.

## Auto-Switch Triggers (Load Next Skill When)
- If Structuring causal multi-act plots -> load `plot-development`
- If Sharpening spoken dialogue and subtext -> load `dialogue-writing`

## Verification Checklist
- [ ] POV, tense, and voice stay consistent throughout.
- [ ] Emotions shown via concrete behavior/imagery rather than flat telling.
- [ ] Zero AI cliché metaphors or overwritten purple prose.
- [ ] Sentence rhythm shifts deliberately with tension and closes cleanly.

---

## Skill: `07-writing/documentation-writing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Product & User Documentation (Diataxis)

## When to Use
- Writing user-facing product guides, onboarding quickstarts, tutorials, how-to guides, help-center articles, or public READMEs.
- Restructuring confusing documentation into fast scannable pages.

## When Not to Use
- Internal engineering ADRs (use 02-engineering/documentation-and-adrs).
- Formal developer RFCs/API specs (use technical-writing).

## Purpose
Help real users finish tasks accurately by separating learning tutorials, goal-driven how-tos, exact lookup references, and conceptual explanations.

## Decision Rules
- **If** Structuring any doc page (Diataxis Rule) -> **Then** Commit to ONE primary mode: Tutorial (learning step-by-step), How-To Guide (solve 1 concrete task), Reference (exact lookup table), or Explanation (conceptual 'why')—do not mash all 4 chaotically.
- **If** Writing a Quickstart or How-To -> **Then** List exact prerequisites upfront, use numbered imperative steps (1 action/step), show expected output checkpoints, and include Troubleshooting for top 2-3 errors.
- **If** Documenting CLI commands, paths, or UI button labels -> **Then** Verify every label and flag against live code/UI; tag unverified steps explicitly.
- **If** Guide grows past 1,000 words mixing theory and setup -> **Then** Split into a 5-min Quickstart + focused How-To pages + clean Reference index.

## Workflow
1. 1. Pick Diataxis Mode & Audience.
2. 2. State Prerequisites & Expected Outcome in opening 2 lines.
3. 3. Write Numbered Imperative Steps with copy-paste blocks and expected output checks.
4. 4. Add Top 2-3 Troubleshooting Fixes.
5. 5. Dry-Run from a fresh beginner mental state to catch skipped assumptions.

## Output Contract
- **howto_doc:**
  - Clear Goal (1 line)
  - Prerequisites
  - Numbered Steps + Exact Commands/Labels + Expected Output
  - Troubleshooting & Next Links

## Failure Recovery
- **Failure:** Existing docs are bloated and mixed -> **Recovery:** Extract a 5-minute Quickstart first, move specs to Reference tables, and link clearly from the top index.

## Anti-Patterns
- Dumping long theory into the middle of a Quickstart setup guide.
- Hand-waving prerequisites with 'simply configure X' or 'just run it'.
- Omitting expected outputs or leaving broken outdated commands.

## Worked Example
- **scenario:** Termux Quickstart for syncing JSON skills.
- **doc:** Goal: Sync skill.json -> SKILL.md + <=23KB bundles-json/. Prereqs: `pkg install python`, inside `~/Universal-AI-Skills`. Step 1: `python3 scripts/sync_json_skills.py` -> Expected: `SYNC PASSED`. Troubleshooting: `FileNotFoundError` -> run `pwd` to confirm repo root.

## Auto-Switch Triggers (Load Next Skill When)
- If Writing internal engineering ADRs -> load `documentation-and-adrs`
- If Writing formal API/protocol specs -> load `technical-writing`

## Verification Checklist
- [ ] Follows one clear Diataxis mode without chaotic mixing.
- [ ] Prerequisites, verified commands/UI labels, and expected outputs included.
- [ ] Zero hand-wavy 'simply/just' skipped steps.
- [ ] Top troubleshooting errors paired with exact fixes.
