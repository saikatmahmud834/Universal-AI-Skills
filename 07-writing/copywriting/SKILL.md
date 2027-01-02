---
name: "copywriting"
description: "Write persuasive landing pages, hero headlines, product pages, ads, and CTAs grounded in concrete customer outcomes, proof, objection handling, and zero deceptive hype."
license: "MIT"
---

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
