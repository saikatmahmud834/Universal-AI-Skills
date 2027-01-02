---
name: "accessibility-design"
description: "Design and audit perceivable, operable, understandable, and robust interfaces (WCAG 2.2 AA) covering contrast, keyboard/focus traps, screen-reader semantics, touch targets, reduced motion, and accessible forms."
license: "MIT"
---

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
