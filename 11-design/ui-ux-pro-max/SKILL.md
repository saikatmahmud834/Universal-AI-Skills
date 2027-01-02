---
name: "ui-ux-pro-max"
description: "Deliver high-craft, non-generic UI/UX architecture across all 10 priority domains (Accessibility, Touch, Performance/CLS, Style, Responsive, Typography/Color, Motion, Forms, Navigation, Data) with Design Dials, RTL support, and anti-slop taste guardrails."
license: "MIT"
---

# UI/UX Pro Max — Complete Design Intelligence

## When to Use
- Designing complete web/mobile UIs, landing pages, dashboards, or component systems where elevated visual craft, interaction polish, and zero generic template sameness are required.
- Running full-spectrum UI/UX pre-delivery quality audits.

## When Not to Use
- Pure backend APIs, DB migrations, or non-visual CLI scripts.

## Purpose
Unify top-tier visual taste, strict usability/accessibility priorities, responsive performance, and honest tooling discipline into one high-craft UI/UX engine.

## Decision Rules
- **If** Auditing or building ANY UI (10-Tier Priority Order) -> **Then** Enforce strictly in priority order: (1) Accessibility (4.5:1, keyboard, focus, aria), (2) Touch & Feedback (44-48px, >=8px gap, loading states), (3) Performance/CLS (WebP/AVIF, reserved dimensions, CLS<0.1), (4) Cohesive Style & SVG icons (zero emoji-as-UI-icons), (5) Mobile-First Responsive (zero horizontal scroll), (6) Type & Semantic Color Tokens (16px base, 1.5 lh), (7) Purposeful Motion + reduced-motion, (8) Forms (visible labels, inline field errors), (9) Predictable Nav (<=5 bottom tabs, deep links), (10) Accessible Charts.
- **If** Tuning layout character via Design Dials (1-10) -> **Then** Set intentionally per product: Variance (1-3 centered minimal | 4-7 balanced | 8-10 editorial/bento/asymmetric), Density (1-3 spacious marketing | 4-7 standard app | 8-10 dense ops dashboard app-shell with zero heavy blur), Motion (1-3 crisp micro | 4-7 standard | 8-10 choreographed).
- **If** Building RTL interfaces (Arabic/Hebrew/Urdu/Persian) or Bangla bilingual UI -> **Then** Use CSS logical properties (`margin-inline-start`, `text-align: start`), audit directional icons/carousels for RTL mirroring, and leave +35% width headroom for Bangla/long strings.
- **If** Loaded in Web AI or an environment WITHOUT local `scripts/search.py` or CSV reference files mounted -> **Then** Apply all 10 priority tiers and taste guardrails directly—explicitly state local search scripts are not mounted and NEVER claim you ran `scripts/search.py`.

## Workflow
1. 1. Lock Product Type, Audience, Detected Stack (read package.json/Gradle—never assume) & Design Dials (Variance/Density/Motion).
2. 2. Define Cohesive System: 1 focal aesthetic direction (zero generic purple-gradient card-grid slop), semantic Light/Dark tokens, clean font pairing, SVG icon set.
3. 3. Design Realistic Full States: Real-length copy, Empty, Loading Skeleton, Error, Keyboard Focus, Mobile 360px + Desktop 1440px.
4. 4. Run Priority 1->10 Audit (Accessibility -> Touch -> CLS -> Visual Restraint -> Forms -> Nav).
5. 5. Independent Detached Review: Flag Blocker / Should / Nit and verify fixes.

## Output Contract
- **uiux_deliverable:**
  - Product Direction, Detected Stack & Design Dials
  - Semantic Token & Typography Spec (Light/Dark Verified)
  - Layout, Component States & Interaction/Motion Spec
  - Priority 1-10 Pre-Delivery QA Sign-Off

## Failure Recovery
- **Failure:** Generated UI looks like generic AI purple-gradient SaaS template slop -> **Recovery:** Strip neon gradients and unnecessary glass/blur cards; lock 1 calm neutral surface system + 1 disciplined primary accent + sharp typographic hierarchy + generous whitespace.

## Anti-Patterns
- Generic AI purple-gradient SaaS sameness or using emojis instead of crisp SVG icons.
- Animating layout-thrashing width/height instead of GPU transform/opacity.
- Ignoring dark-mode contrast, reduced-motion, mobile overflow, or empty/error states.
- Claiming local `scripts/search.py` ran when unmounted.

## Worked Example
- **scenario:** Internal Analytics Ops Console (Variance 4, Density 8, Motion 2).
- **direction:** App-shell sidebar + high-contrast crisp neutral surface (zero glass blur), 8-32px dense spacing tokens, tabular numerals for KPI alignment, colorblind-safe Okabe-Ito chart series, keyboard shortcuts + visible focus rings, realistic empty/error states.

## Auto-Switch Triggers (Load Next Skill When)
- If Implementing semantic token architecture -> load `design-systems`
- If Deep WCAG 2.2 AA accessibility audit -> load `accessibility-design`

## Verification Checklist
- [ ] Priority 1-3 (Accessibility, Touch/Feedback, Performance/CLS) verified first.
- [ ] Zero generic template slop, zero emoji-as-UI-icons, realistic copy & all edge states tested.
- [ ] Stack detected honestly; never claimed unmounted scripts ran.
- [ ] Responsive 360px->1440px, semantic tokens, and reduced-motion verified.
