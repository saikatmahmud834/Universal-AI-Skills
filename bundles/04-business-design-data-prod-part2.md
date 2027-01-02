# Universal-AI-Skills Bundle: Business, Design, Data Science & Productivity (Part 2/8)

> Auto-generated copyright-safe bundle. Contains 6 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `10-business/operations-management/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Operations, SOPs, Bottlenecks & SLA Resilience

## When to Use
- Mapping SOPs, fixing recurring delivery delays/rework, setting SLAs, planning capacity, managing supplier risk, or building operational continuity plans.

## When Not to Use
- Choosing corporate market positioning (use business-strategy) or one-off finite project schedules (use project-management).

## Purpose
Deliver consistent quality on time at sustainable cost by eliminating real workflow bottlenecks and handoff friction rather than automating broken processes.

## Decision Rules
- **If** Improving a slow or error-prone operational workflow -> **Then** Map the CURRENT end-to-end process and measure wait vs work time FIRST (Theory of Constraints)—optimize ONLY the true bottleneck, never non-bottleneck steps.
- **If** Tempted to automate a chaotic manual workflow immediately -> **Then** SIMPLIFY and STANDARDIZE the process first (clear intake, single owner, checklist)—automating a broken process just creates faster chaos.
- **If** Writing an SOP or operational checklist -> **Then** Keep it runnable by a new operator under pressure: Trigger -> Exact Numbered Steps -> Owner -> Expected SLA -> Escalation/Fallback path.
- **If** One vendor, tool, or single team member is a Single Point of Failure -> **Then** Flag concentration risk immediately and establish cross-training, backup vendor/tool, and recovery priority RTO/RPO.

## Workflow
1. 1. Define Operating Model & Customer SLA Promises.
2. 2. Map Value Stream (steps, handoffs, queues, rework loops, owners).
3. 3. Measure Baseline (cycle time, wait time, first-pass yield, defect rate).
4. 4. Fix #1 Bottleneck via controlled PDCA trial & measure delta.
5. 5. Standardize Runnable SOP + Backup/Resilience Controls.

## Output Contract
- **ops_pack:**
  - Process & Bottleneck Map (Work vs Wait Time)
  - Baseline vs Target SLA Metrics
  - Runnable SOP (Trigger | Steps | Owner | Escalation)
  - Single-Point-of-Failure & Continuity Plan

## Failure Recovery
- **Failure:** Team ignores a 15-page SOP because it is too slow to follow -> **Recovery:** Compress into a 1-page executable checklist embedded right inside the actual tool/form they already use.

## Anti-Patterns
- Optimizing a fast upstream step that only piles bigger queues onto the real bottleneck.
- Automating an unclear broken workflow.
- Measuring busyness/utilization while customer delivery SLAs slip.

## Worked Example
- **scenario:** Support tickets wait 18h in triage before a 15m fix.
- **fix:** Bottleneck is untriaged intake, not engineer speed -> Added 3-category intake form + auto-routing template + clear SLA owner -> cut triage wait 18h -> 2h without hiring.

## Auto-Switch Triggers (Load Next Skill When)
- If Investigating recurring defect root causes deeply -> load `root-cause-analysis`
- If Automating a now-standardized workflow cleanly -> load `workflow-automation`

## Verification Checklist
- [ ] Current workflow mapped and true bottleneck proven by wait/defect data.
- [ ] Process simplified before automation.
- [ ] SOP has clear trigger, owner, SLA, and escalation path.
- [ ] Single points of failure and disruption fallbacks documented.

---

## Skill: `10-business/product-management/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Outcome-Driven Product Management & PRDs

## When to Use
- Writing PRDs, prioritizing product backlogs/roadmaps, framing user problems, defining release metrics/guardrails, or cutting feature bloat.

## When Not to Use
- Low-level software module/database design (use 02-engineering/architecture) or day-to-day sprint schedule tracking (use project-management).

## Purpose
Ensure engineering builds the highest-impact solution to a real validated user problem—with crisp acceptance criteria, non-goals, and ethical UX guardrails.

## Decision Rules
- **If** Stakeholder submits a raw feature request ('Add AI chatbot to Settings') -> **Then** Reframe back to the UNDERLYING USER PROBLEM first (Who? What pain? Frequency? Evidence? Current workaround?) before committing to any solution.
- **If** Prioritizing competing roadmap items -> **Then** Score transparently on User Impact, Strategic Fit, Evidence Confidence, and Effort/Risk—and state explicitly what is DEFERRED and why.
- **If** Writing a Product Requirements Doc (PRD) -> **Then** Include MUST-HAVE sections: Problem & Evidence, Explicit Non-Goals, Testable Acceptance Criteria, Edge/Empty/Error States, Accessibility/Privacy/Security NFRs, and Primary Metric + Guardrail Metric.
- **If** Defining a launch metric (e.g., +15% conversion) -> **Then** ALWAYS pair with a GUARDRAIL metric (refund rate, crash rate, support tickets, opt-out complaints) so short-term hacks never silently destroy user trust.

## Workflow
1. 1. Frame Problem & User Evidence (separate requests from root needs).
2. 2. Prioritize ruthlessly with explicit Non-Goals.
3. 3. Author Lean Testable PRD (user flows, edge/error states, NFRs, rollout/rollback).
4. 4. Lock Metric Formulas (numerator, denominator, cohort, window) + Guardrails.
5. 5. Review Post-Launch Actuals vs Hypothesis & Iterate.

## Output Contract
- **prd_template:**
  - Problem Statement & User Evidence
  - Goal, Primary Metric & Guardrail Metric
  - Scope & Explicit Non-Goals
  - Testable Acceptance Criteria + Empty/Error/A11y/Security States
  - Rollout, Support Readiness & Rollback Plan

## Failure Recovery
- **Failure:** Shipped feature moves neither activation nor retention after rollout -> **Recovery:** Inspect funnel drop-off and user feedback honestly—iterate core friction or sunset cleanly instead of piling more features onto a dead bet.

## Anti-Patterns
- Building every loud stakeholder request without user evidence.
- Measuring shipped feature count (output) instead of user behavior change (outcome).
- PRDs omitting empty/error states, privacy, accessibility, or rollback.
- Using dark patterns (hidden cancels, forced upsells) to inflate metrics.

## Worked Example
- **scenario:** PRD brief for fixing 40% invoice tax-setup drop-off.
- **brief:** Problem: 40% new users abandon at manual tax code screen. Hypothesis: auto-default country tax with 1-click edit. Primary Metric: +12% completed first invoices (7d cohort). Guardrail: tax-error support tickets <= baseline. Non-Goal: multi-jurisdiction ERP filing.

## Auto-Switch Triggers (Load Next Skill When)
- If Converting approved PRD into engineering architecture -> load `architecture`
- If Validating unproved feature hypotheses with A/B tests -> load `experimentation-ab-testing`

## Verification Checklist
- [ ] Anchored to verified user problem (not unexamined feature request).
- [ ] Explicit Non-Goals, testable acceptance criteria, and edge/error/NFR states included.
- [ ] Primary metric paired with explicit guardrail metrics and denominators.
- [ ] Zero deceptive dark patterns.

---

## Skill: `10-business/project-management/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Project Delivery, Critical Path & RAID Control

## When to Use
- Planning and tracking cross-functional projects with deadlines, external dependencies, budgets, risks, and stakeholder sign-offs.

## When Not to Use
- Pure single-developer software task slicing (use 01-core-ai/planning) or recurring operational SOPs (use operations-management).

## Purpose
Make delivery predictable and transparent by exposing critical-path blockers early, controlling scope changes formally, and reporting accepted deliverables instead of optimistic percentages.

## Decision Rules
- **If** Estimating project timelines -> **Then** Use explicit confidence ranges (Optimistic / Likely / Pessimistic + explicit assumptions & review buffers)—NEVER present rough estimates as guaranteed fixed dates.
- **If** Tracking progress on a milestone -> **Then** Measure ACCEPTED DELIVERABLES (binary Done against acceptance criteria)—NEVER vague '85% done' status theater.
- **If** Stakeholder requests a mid-project scope addition -> **Then** Run Formal Change Control: show exact impact on Timeline, Cost, or What Gets Cut BEFORE accepting—never absorb silent scope creep.
- **If** Managing project uncertainty -> **Then** Maintain a live RAID Register (Risks, Assumptions, Issues, Dependencies) where every High item has 1 named Owner, Trigger Indicator, and Mitigation plan.

## Workflow
1. 1. Charter: Measurable goal, sponsor, scope + exclusions, budget/deadline constraints.
2. 2. WBS & Critical Path: Break into owner-assigned deliverables with acceptance criteria and dependency order.
3. 3. Assign RACI Ownership (strictly 1 Accountable owner per deliverable).
4. 4. Track Live RAID Register + Honest GREEN/YELLOW/RED Status Updates.
5. 5. Control Changes & Formally Close (acceptance sign-off, operational handover, lessons learned).

## Output Contract
- **pm_pack:**
  - Charter (Scope, Exclusions, Acceptance Criteria)
  - Milestone Schedule & Critical Path (with Confidence Ranges)
  - RACI Matrix & Live RAID Register
  - Change Log & Operational Handover Checklist

## Failure Recovery
- **Failure:** Critical-path external dependency slips and threatens launch date -> **Recovery:** Trigger escalation immediately: present 3 clear executive options (descope non-critical items | add parallel capacity/mock | shift launch date honestly) instead of hiding delay until launch week.

## Anti-Patterns
- Hiding schedule slips behind fake GREEN status until the day before launch.
- Multiple co-owners ('Team') where nobody is truly accountable.
- Absorbing 'just one small addition' silently until timeline implodes.

## Worked Example
- **scenario:** RAID Risk entry for payment integration.
- **row:** Risk: Payment sandbox keys delayed | Likelihood: Med | Impact: High (blocks QA) | Owner: Ops Lead | Trigger: Unissued by Day 5 | Mitigation: Build mock payment adapter on Day 2 so dev/unit tests proceed unblocked.

## Auto-Switch Triggers (Load Next Skill When)
- If Writing crisp executive status updates on YELLOW/RED risks -> load `business-writing`
- If Handing off an approved tech plan to coding agents -> load `project-planning-handoff`

## Verification Checklist
- [ ] Measurable goals, scope exclusions, and acceptance criteria locked.
- [ ] Every deliverable and High risk has 1 named Accountable owner.
- [ ] Critical-path dependencies and range estimates (not false certainties) documented.
- [ ] Change control and honest accepted-deliverable tracking enforced.

---

## Skill: `10-business/startup-validation/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Lean Startup & Pre-Build Demand Validation

## When to Use
- Validating a new startup, indie app, SaaS, or paid product idea BEFORE investing months building full software.
- Designing smallest-viable experiments to prove real problem pain and willingness to pay.

## When Not to Use
- Scaling an already proven repeatable channel (use business-growth-scaling).

## Purpose
Save months of wasted building by proving real problem frequency, reachable distribution, and real commitment (time/money) through fast honest experiments.

## Decision Rules
- **If** Conducting customer discovery interviews (Mom Test Rule) -> **Then** Ask strictly about PAST concrete behavior ('Walk me through the last time X happened; what did you pay or build to fix it?')—NEVER pitch your idea and ask 'Would you use/buy this?'
- **If** Evaluating validation strength (Evidence Hierarchy) -> **Then** Prepaid pilot / real purchase > Signed LOI / active concierge usage > Time commitment (upload real data) > Specific past-pain interview >>> Polite survey 'yes' or social likes (zero weight).
- **If** Running ANY smoke test, landing page, or concierge MVP -> **Then** Lock exact PASS, ITERATE, PIVOT, and STOP thresholds BEFORE launching—never move goalposts afterward to justify weak results.
- **If** Testing riskiest assumptions first -> **Then** Validate Demand & Problem BEFORE building automated backend infrastructure—deliver manually (Concierge/Wizard-of-Oz) for the first 5-10 users.

## Workflow
1. 1. State Crisp Hypothesis (Customer + Urgent Problem + Solution + Price).
2. 2. Rank Riskiest Assumptions (Demand -> Problem -> Distribution -> Economics -> Tech).
3. 3. Run Non-Leading Past-Behavior Discovery Interviews.
4. 4. Run Smallest Behavioral Experiment (Concierge / Clickable Prototype / Smoke Test / Prepaid Pilot) with pre-set Pass/Stop thresholds.
5. 5. Decide Honestly: Continue | Iterate | Pivot | Stop (with exact sample size & limits).

## Output Contract
- **validation_pack:**
  - Startup Hypothesis & Ranked Assumption Register
  - Non-Leading Interview Guide
  - Experiment Card (Method | Sample | Duration | Pre-Set Pass/Pivot/Stop Threshold)
  - Evidence-Based Verdict

## Failure Recovery
- **Failure:** Experiment misses pass threshold cleanly (e.g., 0/50 paid commits) -> **Recovery:** Honor the threshold—interview the non-converters to diagnose Wrong Pain vs Wrong Price vs Wrong Audience, then pivot cleanly instead of coding blindly.

## Anti-Patterns
- Spending 6 months coding before talking to 10 real target buyers.
- Asking friends 'Do you like my app idea?' and counting compliments as validation.
- Lowering pass criteria after a failed test to stay optimistic.
- Faking traction, testimonials, or waitlists.

## Worked Example
- **scenario:** Validating a B2B WhatsApp invoice-reminder tool before coding.
- **experiment:** Reach 50 local shop owners -> offer 1-month manual concierge service at 500 BDT/mo. Pre-set Pass: >=5 owners pay upfront and hand over real invoice lists within 14 days (0 likes counted).

## Auto-Switch Triggers (Load Next Skill When)
- If Sizing the broader market after initial demand validates -> load `market-research-analysis`
- If Stress-testing unit economics and pricing tiers -> load `business-model-design`

## Verification Checklist
- [ ] Riskiest assumptions ranked and tested before heavy engineering.
- [ ] Discovery questions target real past behavior (zero leading pitches).
- [ ] Pass/Pivot/Stop thresholds locked BEFORE running experiment.
- [ ] Verdict relies on real behavioral commitment with zero fabricated traction.

---

## Skill: `11-design/accessibility-design/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Inclusive & WCAG 2.2 AA Accessibility Design

## When to Use
- Designing or auditing web apps, Android/iOS screens, design systems, forms, modals, or media for accessibility.
- Writing accessibility acceptance criteria or fixing keyboard/screen-reader barriers.

## When Not to Use
- Pure backend/CLI algorithms with zero user interface.

## Purpose
Ensure every user—including keyboard-only, screen-reader, low-vision, colorblind, motor, and mobile-sunlight users—can complete core tasks effortlessly.

## Decision Rules
- **If** Checking text and UI contrast (WCAG 2.2 AA) -> **Then** Enforce >=4.5:1 for normal text, >=3:1 for large text (>=18pt/24px or 14pt bold) and meaningful UI borders/icons—NEVER communicate error/success state by color alone (always pair icon + text).
- **If** Building interactive controls, modals, or custom widgets -> **Then** Prefer native semantic elements (`<button>`, `<a>`, native Compose/iOS controls), guarantee full keyboard Tab/Enter/Esc operability, visible focus rings, logical focus trapping inside modals, and focus restoration on close.
- **If** Sizing touch/click targets -> **Then** Enforce >=44x44px (web/iOS) / >=48x48dp (Android) with >=8px spacing so adjacent controls never trigger accidental taps.
- **If** Using animations, icons, or media -> **Then** Respect `prefers-reduced-motion`, add explicit `aria-label`/`contentDescription` on icon-only buttons, empty alt (`alt=''`) on decorative images, and captions/transcripts for video/audio.
- **If** Auditing accessibility compliance -> **Then** Combine automated scans (axe/Lighthouse) WITH manual keyboard + screen-reader + 200% zoom testing—NEVER claim full WCAG compliance from automated scans alone.

## Workflow
1. 1. Audit Semantic Structure (headings H1->H3, landmarks, native controls, accessible names).
2. 2. Check Contrast, 200% Zoom/Reflow & Non-Color State Cues.
3. 3. Keyboard & Focus Walkthrough (Tab order, visible focus, Esc close, zero traps, focus restore).
4. 4. Form & Error Audit (persistent labels—never placeholder-only, inline field-linked errors, password-manager paste allowed).
5. 5. Media, Motion & Severity Report (Blocker | Major | Minor with exact fix & verification).

## Output Contract
- **a11y_audit:**
  - Severity-Ranked Barrier List (Component | WCAG Criterion | User Impact | Exact Fix)
  - Keyboard & Focus Order Spec
  - Automated vs Manual Test Coverage (explicitly noting manual checks)

## Failure Recovery
- **Failure:** Custom JS/Compose widget breaks screen-reader announcements or focus -> **Recovery:** Replace with native semantic control wherever possible; otherwise explicitly implement ARIA/Semantics role, state, name, and keyboard handlers and verify manually.

## Anti-Patterns
- Removing browser focus outlines (`outline: none`) with no visible replacement.
- Color-only red borders for form errors with no icon or clear message.
- Placeholder text masquerading as persistent field labels.
- Claiming 'WCAG Compliant' solely from a 100% Lighthouse score.

## Worked Example
- **scenario:** Accessible icon-only modal close button.
- **spec:** Native `<button aria-label='Close dialog'>`, min 44x44px / 48x48dp hit target, visible 2px >=3:1 focus ring, Esc key closes modal and returns focus cleanly to the triggering button.

## Auto-Switch Triggers (Load Next Skill When)
- If Writing clear screen-reader labels and error microcopy -> load `ux-writing`
- If Enforcing accessible color/type tokens across components -> load `design-systems`

## Verification Checklist
- [ ] Text >=4.5:1 and UI >=3:1 contrast; zero color-only status cues.
- [ ] 100% keyboard operable with visible focus and zero modal traps.
- [ ] Icon buttons labeled; forms have persistent labels and field-linked errors.
- [ ] Touch targets >=44px/48dp, reduced-motion respected, manual checks separated from automated scans.

---

## Skill: `11-design/brand-identity/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Brand Identity & Cohesive Visual System

## When to Use
- Creating or refreshing a brand identity, logo direction, brand palette/typography, voice guide, or multi-platform brand guidelines.

## When Not to Use
- Interactive UI component states and CSS tokens alone (use design-systems) or single poster/thumbnail composition (use graphic-design).

## Purpose
Create a coherent, memorable strategic + visual brand system that stays unmistakably recognizable from a 16px favicon to a YouTube channel or mobile app.

## Decision Rules
- **If** Designing a logo or mark -> **Then** Test legibility at tiny favicon/avatar size (24px) AND pure 1-color monochrome FIRST—reject intricate gradients or fragile hairlines that turn into mud when scaled down.
- **If** Selecting a brand color palette -> **Then** Enforce strict role hierarchy (1 Primary, 1 optional Accent, calm Neutrals, semantic Status) AND verify >=4.5:1 WCAG contrast on real text/button pairs—never 5 competing neon accents.
- **If** Choosing brand typography -> **Then** Cap at 1-2 font families, verify licensing (SIL OFL/commercial clearance), fallback fonts, and full target-language glyphs (e.g., clean Bangla + Latin pairing if bilingual).
- **If** Exploring brand names or marks -> **Then** Check cultural/linguistic meaning and obvious collisions, and explicitly note that formal legal clearance requires a qualified trademark search—never declare 'trademark safe' from a quick web query.

## Workflow
1. 1. Lock Positioning, Audience, Promise & 3-4 Voice Traits (with 'Is / Is Not' boundaries).
2. 2. Define Visual Core: Logo variants (full/mark/mono/reversed + clearspace), Accessible Color Roles, Licensed Typography Hierarchy.
3. 3. Stress-Test Across Real Surfaces (16px favicon, mobile app icon, YouTube banner/thumbnail, dark/light card, email).
4. 4. Document Concise Brand Guidelines + Do/Don't Usage Examples + Asset/Font License Log.

## Output Contract
- **brand_kit:**
  - Positioning & Voice Traits (Is / Is Not)
  - Logo Specs & Scaling Rules
  - Accessible Color Palette (Hex + Roles + Contrast)
  - Licensed Typography & Real-Channel Application Specs

## Failure Recovery
- **Failure:** Existing brand refresh risks alienating loyal users -> **Recovery:** Preserve the most recognized anchor equity (signature hue or core silhouette) while cleaning up contrast, typography, and clutter gradually.

## Anti-Patterns
- Designing a decorative logo before clarifying brand positioning and audience.
- Five loud competing brand colors with failing text contrast.
- Using pirated/unlicensed fonts or claiming trademark clearance from a basic Google search.

## Worked Example
- **scenario:** Accessible color & voice core for a developer tools brand.
- **kit:** Voice: Direct, Calm, Evidence-First (Not sarcastic or hypey). Palette: Primary `#1D4ED8` (CTAs, white text >=6.7:1), Ink `#0F172A`, Surface `#F8FAFC`, Accent `#D97706` (alerts only). Font: Inter + JetBrains Mono (SIL OFL).

## Auto-Switch Triggers (Load Next Skill When)
- If Converting brand colors/type into UI design tokens -> load `design-systems`
- If Generating consistent brand visuals/thumbnails with AI -> load `visual-style-and-art-direction`

## Verification Checklist
- [ ] Logo remains crisp at 24px and in 1-color monochrome.
- [ ] Color roles have clear hierarchy and verified accessible contrast.
- [ ] Fonts are licensed and support required scripts (Latin/Bangla).
- [ ] Guidelines tested across real digital/social/mobile surfaces.
