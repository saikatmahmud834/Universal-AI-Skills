---
name: "web-design"
description: "Design fast, accessible, responsive websites and landing pages with clean information architecture, semantic HTML, conversion-honest forms, Core Web Vitals stability, and detached Evidence-Grounded Review."
license: "MIT"
---

# Responsive Web Design & Independent EGM Critique

## When to Use
- Designing or reviewing websites, SaaS marketing pages, web apps, sitemaps, responsive grids, or conversion forms.
- Running an independent post-build design critique across mobile, tablet, and desktop viewports.

## When Not to Use
- Native Android/iOS mobile app patterns (use mobile-app-design) or pure SEO keyword content drafting (use seo-writing).

## Purpose
Build websites that clarify value within 3 seconds, work flawlessly across every viewport and keyboard/screen-reader, load fast without layout shift, and convert ethically.

## Decision Rules
- **If** Designing above-the-fold Hero & Page Structure -> **Then** Pass the 3-Second Clarity Test at BOTH 1440px and 390px: unmistakable value headline + 1-line subhead + 1 dominant primary CTA + calm visual proof—NEVER 2 competing loud CTAs.
- **If** Implementing responsive layouts -> **Then** Design mobile-first using fluid grids/containers, intrinsic media aspect ratios (CLS < 0.1), zero horizontal overflow, readable line length (<=75ch), and NEVER disable browser pinch-zoom.
- **If** Choosing HTML elements for interaction -> **Then** Links (`<a href>`) navigate; Buttons (`<button>`) trigger actions—NEVER build fake clickable `<div>` controls lacking keyboard focus/semantics.
- **If** Running post-build Independent Design Review (EGM) -> **Then** Critique detached from coding across 4 checks—(1) 3-sec Clarity, (2) Viewports + Empty/Loading/Error/Long-Text/Focus states, (3) Anti-Slop Consistency, (4) A11y & Speed—ranking findings strictly as `Blocker` | `Should` | `Nit` (or `NO FINDINGS`).

## Workflow
1. 1. Lock Site Goal, Sitemap/IA, Audience Journeys & Technical Constraints.
2. 2. Wireframe Page Hierarchy & Content Structure before styling.
3. 3. Build Fluid Responsive System (390px / 768px / 1440px) with semantic HTML, WCAG AA contrast, and reserved media space (Core Web Vitals).
4. 4. Harden Forms & Conversion (persistent labels, inline validation, honest claims, zero dark patterns).
5. 5. Execute Detached EGM Critique across real viewports and states before shipping.

## Output Contract
- **web_design_pack:**
  - Sitemap & Page IA
  - Responsive Layout & Semantic HTML Spec (390px / 768px / 1440px)
  - Form, State & Core Web Vitals Checklist
  - Detached EGM Review (Blocker | Should | Nit | NO FINDINGS)

## Failure Recovery
- **Failure:** Mobile viewport develops horizontal overflow or clipped buttons -> **Recovery:** Inspect fixed pixel widths, overflowing code/tables, and unwrapping long strings; switch to fluid `min(100%, ...)`, `overflow-wrap: anywhere`, and stack flex/grid cleanly.

## Anti-Patterns
- Competing dual primary CTAs with identical loud styling.
- Desktop-only layouts causing hidden horizontal scroll on 390px mobile.
- Clickable `<div>`s, disabled browser zoom, heavy auto-playing hero videos, or fake scarcity countdowns.

## Worked Example
- **scenario:** EGM review of a SaaS landing page hero.
- **findings:** [Blocker] Mobile 390px overflows 28px horizontally due to fixed 420px pricing card width -> switch to `w-full max-w-[420px]`. [Should] Two identical solid primary buttons in hero compete -> demote secondary button to calm ghost/outline style.

## Auto-Switch Triggers (Load Next Skill When)
- If Applying full 10-tier UI/UX craft and design dials -> load `ui-ux-pro-max`
- If Writing high-converting ethical hero and landing copy -> load `copywriting`

## Verification Checklist
- [ ] Passes 3-second clarity test at both 1440px desktop and 390px mobile.
- [ ] Zero horizontal overflow, zero disabled zoom, semantic `<a>`/`<button>` HTML.
- [ ] Empty, loading, error, long-text, and keyboard-focus states verified.
- [ ] Detached EGM critique run with severity-ranked findings or clean NO FINDINGS.
