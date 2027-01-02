# Universal-AI-Skills Bundle: Research, Writing, Storytelling & Scriptwriting (Part 4/10)

> Auto-generated copyright-safe bundle. Contains 6 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `07-writing/editing-proofreading/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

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

---

## Skill: `07-writing/newsletter-writing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# High-Retention Email Newsletter Writing

## When to Use
- Drafting recurring creator, SaaS, educational, community, or curated email newsletters.
- Improving open rates, read-throughs, replies, and clicks without spammy clickbait.

## When Not to Use
- 1-to-1 workplace/client emails (use professional-email-writing) or full landing pages (use copywriting).

## Purpose
Build lasting subscriber trust and reading habit by delivering focused, skimmable value in a warm human voice.

## Decision Rules
- **If** Writing Subject Line + Preview Text -> **Then** Keep subject <=55 chars, make Preview Text EXTEND (never repeat) the subject, and avoid spam triggers (ALL CAPS, 'FREE!!!', fake 'Re:').
- **If** Structuring an issue -> **Then** Anchor around ONE core takeaway—even curated digests need one unifying lens so readers remember something concrete.
- **If** Formatting for 60%+ mobile inbox readers -> **Then** Short 1-3 line paragraphs, generous whitespace, scannable subheads, and ONE unmistakable primary CTA.
- **If** Opening says 'Hope you're having a great week!' or 'Welcome to Issue #14!' -> **Then** Delete the filler intro—open on line 1 with a sharp story, surprising fact, or concrete tension.

## Workflow
1. 1. Lock Target Reader, 1 Core Takeaway, Format (essay/digest/tutorial) & 1 Primary CTA.
2. 2. Draft 3 Subject + Preview Pairs (curiosity, direct-benefit, story/contrarian).
3. 3. Open Cold with immediate tension or value.
4. 4. Build Mobile-Scannable Body: Core insight -> concrete example -> actionable step -> single CTA + reply prompt.
5. 5. Voice & Spam Check: Strip AI transitions, verify honest promise-to-body match.

## Output Contract
- **newsletter_package:**
  - 3 Subject + Preview Pairs
  - Ready-to-Send Mobile-Scannable Body
  - Single Primary CTA + Optional P.S./Reply Prompt

## Failure Recovery
- **Failure:** Issue crams 4 unrelated promos and 6 random links -> **Recovery:** Promote #1 highest-value insight as Lead Story and tuck secondary items into a tight 3-bullet Quick Links footer.

## Anti-Patterns
- Clickbait subjects that disappoint inside (kills long-term open rates).
- Wasting top 5 lines on generic greetings or dense 8-line paragraphs.
- Stuffing 5 competing CTAs into one email.

## Worked Example
- **scenario:** Creator newsletter on Image-First AI video workflows.
- **preview:** Subject: Why 90% of AI videos fail in second 2 | Preview: Lock the still frame first—here is the 3-step fix. | Opening jumps straight into wasted-credit math and the 3-step keyframe method.

## Auto-Switch Triggers (Load Next Skill When)
- If Stripping robotic tone for authentic personal voice -> load `humanizer`
- If Repurposing newsletter insights into social threads -> load `social-media-writing`

## Verification Checklist
- [ ] Subject (<=55 chars) and Preview extend each other honestly without spam triggers.
- [ ] Line 1 hooks immediately with zero pleasantry fluff.
- [ ] Mobile-scannable paragraphs built around 1 core takeaway.
- [ ] Single unmistakable primary CTA closes cleanly.

---

## Skill: `07-writing/professional-email-writing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Professional & Action-Oriented Email Writing

## When to Use
- Writing client updates, outreach, follow-ups, escalations, apologies, scheduling, or approval emails.
- De-escalating tense threads into calm, solution-focused replies.

## When Not to Use
- Mass subscriber newsletters (use newsletter-writing) or multi-page memos (use business-writing).

## Purpose
Win fast, clear replies and professional trust by making every email effortless to scan, respectful, and unmistakable about the ask and deadline.

## Decision Rules
- **If** Writing any email needing an action or reply -> **Then** Put exact purpose in Subject (`[Action Needed] Approve Q3 Budget by Thu 4 PM`) and state the ask in lines 1-2.
- **If** Handling a delay, mistake, rejection, or tense conflict -> **Then** Own facts calmly without defensiveness or blame, offer a concrete fix immediately, and zero passive-aggressive jabs ('Per my last email...').
- **If** Writing cold outreach or busy-exec follow-up -> **Then** Stay <=100-130 words with 1 specific personalization hook and 1 low-friction CTA ('Open to a 10-min call Thu?').
- **If** Mentioning deadlines, meetings, or multiple owners -> **Then** Include explicit timezones (`2:00 PM BST / 08:00 UTC`), name exact owners, and double-check attachment mentions.

## Workflow
1. 1. Lock Recipient Relationship, Tone (warm/formal/firm) & Exact Outcome.
2. 2. Craft Specific Subject (<=8 words conveying topic + action).
3. 3. Open Cleanly & State Ask Upfront (skip 'I hope this email finds you well' filler).
4. 4. Format for Easy Reply (2-4 short paragraphs or 3 crisp bullets; Yes/No or Option A/B).
5. 5. Verify Names, Dates/Timezones, Attachments & Calm Tone.

## Output Contract
- **email_package:**
  - Specific Subject Line
  - Ready-to-Send Concise Body (clear ask + owner + deadline)
  - Optional Short Follow-Up Variant

## Failure Recovery
- **Failure:** User's rough draft is angry or heated after a tough thread -> **Recovery:** Preserve the firm boundary and facts while stripping emotional heat and sarcasm so the recipient actually solves the problem.

## Anti-Patterns
- Vague subjects like 'Quick question', 'Update', or 'Hi'.
- 500-word backstories burying the actual question at the bottom.
- Passive-aggressive digs ('As I already mentioned twice...') or missing timezones.

## Worked Example
- **scenario:** Polite firm follow-up on overdue client launch approval.
- **email:** Subject: Action needed by Wed 3 PM: Final sign-off for v2.4 launch | Body: Ready to push Thu morning pending your sign-off on attached copy. Reply 'Approved' or send edits by Wed 3:00 PM BST; otherwise we can cleanly shift to Monday.

## Auto-Switch Triggers (Load Next Skill When)
- If Writing formal multi-section executive memos -> load `business-writing`
- If Drafting full project/client proposals -> load `proposal-writing`

## Verification Checklist
- [ ] Subject line states specific topic and action/urgency.
- [ ] Core ask, owner, and deadline (with timezone if relevant) are upfront.
- [ ] Tone is calm, respectful, and free of passive-aggression or AI filler.
- [ ] Concise enough to read and answer in 20 seconds on mobile.

---

## Skill: `07-writing/proposal-writing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Persuasive Project & Client Proposal Writing

## When to Use
- Pitching freelance/agency client projects, internal budget requests, RFPs, or grant/partnership bids.
- Combining persuasive value framing with airtight scope boundaries to stop scope creep.

## When Not to Use
- Short status memos (use business-writing) or post-approval engineering kickoffs (use project-planning-handoff).

## Purpose
Make 'yes' effortless for decision-makers by framing their exact pain, proving execution credibility, and locking scope, cost, timeline, and exclusions clearly.

## Decision Rules
- **If** Opening a proposal -> **Then** Start with the BUYER'S problem, cost of inaction, and target outcome—NEVER open with 3 paragraphs bragging about your own bio.
- **If** Defining deliverables and pricing -> **Then** ALWAYS include explicit 'Out of Scope / Exclusions' AND client-side prerequisites (feedback turnaround, asset/access handoff).
- **If** Budget sensitivity is unclear -> **Then** Offer 2-3 clean tiered options (Core MVP | Recommended Full | Premium) so buyers choose 'which tier' instead of 'yes/no'.
- **If** Rates, timelines, or case studies are not provided -> **Then** Insert explicit `[INSERT RATE / TIMELINE / VERIFIED CASE STUDY]` slots—never fabricate clients or commitments.

## Workflow
1. 1. Capture Buyer Context: Pain, desired metrics, budget/timeline, decision-makers.
2. 2. Frame Problem -> Tailored Approach in plain outcome-driven language.
3. 3. Lock Scope: Deliverables, Phased Milestones, Pricing/Tiers, Assumptions, Out-of-Scope Exclusions.
4. 4. Add Credibility & Top-2 Risk Controls.
5. 5. Close with 1 Clear Sign-Off CTA + Proposal Validity Date.

## Output Contract
- **proposal_sections:**
  - Executive Summary (Buyer Problem -> Outcome)
  - Approach & Milestones
  - Deliverables + Explicit Out-of-Scope Exclusions
  - Tiered Pricing & Terms
  - Proof, Risks & Sign-Off CTA

## Failure Recovery
- **Failure:** Client brief is too vague for accurate fixed-price quoting -> **Recovery:** Propose a small fixed-scope paid Discovery/Audit Phase 1 first instead of gambling on a blind fixed bid.

## Anti-Patterns
- Generic copy-paste templates barely mentioning the client's real problem.
- Omitting Out-of-Scope exclusions and client dependencies (invites endless free revisions).
- Fabricating past client logos, ROI stats, or unapproved pricing.

## Worked Example
- **scenario:** Proposal for an offline-first Android inventory MVP.
- **highlights:** Pain: staff lose 40 min/day to internet dropouts. Tier 1 Core Offline + CSV (4 wks) vs Tier 2 Recommended + Auto Cloud Sync + Role Login (6 wks). Out-of-Scope: iOS app, ERP drivers.

## Auto-Switch Triggers (Load Next Skill When)
- If Writing the delivery email accompanying the proposal -> load `professional-email-writing`
- If Freezing an accepted proposal into an implementation kickoff -> load `project-planning-handoff`

## Verification Checklist
- [ ] Opens with buyer's exact problem and desired business outcome.
- [ ] Deliverables, milestones, pricing/tiers, and Out-of-Scope exclusions are unmistakable.
- [ ] Zero fabricated case studies, stats, or unapproved pricing commitments.
- [ ] Closes with one clear acceptance CTA and validity/kickoff date.

---

## Skill: `07-writing/report-writing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Analytical & Executive Report Writing

## When to Use
- Turning research, audits, data analyses, or postmortems into formal shareable reports.
- Writing reports read by both busy executives and technical specialists.

## When Not to Use
- 1-paragraph updates (use business-writing) or journal papers (use academic-writing).

## Purpose
Present complex evidence transparently so executives grasp the verdict in 60 seconds while specialists can verify every number, source, and limitation.

## Decision Rules
- **If** Report exceeds 2 pages -> **Then** Place a standalone 1-page Executive Summary FIRST (Context, Top 3 Findings, Verdict, Prioritized Actions)—must make complete sense on its own.
- **If** Presenting numerical comparisons or audit findings -> **Then** Use clean structured tables and takeaway callouts instead of burying figures in 10-line prose blocks.
- **If** Data has gaps, sample bias, or unchecked scope -> **Then** State exact date window, methodology, and Limitations transparently—never hide uncertainty.
- **If** Writing recommendations -> **Then** Rank by Priority (P0/P1/P2) with impact, effort, owner role, and concrete verification metric.

## Workflow
1. 1. Lock Audience, Report Type, Scope & Exact Date Window.
2. 2. Group Raw Evidence into 3-5 themes ordered highest-to-lowest impact.
3. 3. Draft Body: Methodology & Caveats -> Thematic Findings (tables + inline citations) -> Prioritized Recommendations.
4. 4. Write Standalone Executive Summary Last (Place First).
5. 5. Cross-Check all table totals, units, dates, and body-to-summary parity.

## Output Contract
- **report_blueprint:**
  - Title, Scope & Date Window
  - Standalone Executive Summary
  - Methodology & Explicit Limitations
  - Evidence Tables & Takeaways
  - Prioritized Recommendations (P0/P1/P2 | Owner | Verify Metric)

## Failure Recovery
- **Failure:** Source data has missing periods or conflicting numbers -> **Recovery:** Present verified figures cleanly, isolate gaps/conflicts in a transparent Data Caveats table, and list follow-up checks.

## Anti-Patterns
- Hiding the core verdict until page 12 ('mystery novel report').
- Dumping raw data tables with zero 'so what?' takeaway.
- Ending with vague recommendations lacking priority, owner, or verify metric.

## Worked Example
- **scenario:** Q4 Mobile App Crash & Retention Audit.
- **exec_summary:** Verdict: Two preventable bugs (Room migration crash + Compose jank) caused 68% of Q4 1-star reviews. P0 Fix (2d): tested Migration + LazyColumn keys -> projected crash-free sessions 97.1% -> >99.5%. Scope: Android Oct-Dec logs; iOS excluded.

## Auto-Switch Triggers (Load Next Skill When)
- If Conducting the deep investigation prior to report writing -> load `deep-research`
- If Auditing every statistic and claim before publishing -> load `fact-checking`

## Verification Checklist
- [ ] Executive Summary stands alone with clear verdict, top findings, and actions.
- [ ] Every figure carries units, time windows, and verified source attribution.
- [ ] Methodology, scope exclusions, and data limitations are transparent.
- [ ] Recommendations are prioritized with impact, owner, and verification criteria.

---

## Skill: `07-writing/resume-cover-letter/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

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
