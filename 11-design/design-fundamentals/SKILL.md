---
name: "design-fundamentals"
description: "Apply timeless visual design laws—focal hierarchy, grid alignment, intentional whitespace, typography scale, contrast, proximity/Gestalt grouping, and restraint—to elevate any UI, slide, or graphic."
license: "MIT"
---

# Visual Design Fundamentals & Craft Critique

## When to Use
- Designing or critiquing any visual layout (UI, poster, thumbnail, slide, dashboard) where visual clarity, hierarchy, spacing, or balance feels off.
- Diagnosing why a layout looks cluttered, amateur, or hard to scan.

## When Not to Use
- Pure backend code or detailed Figma component library tooling (use figma-workflow).

## Purpose
Guide the viewer's eye effortlessly in the intended reading order (1st -> 2nd -> 3rd) through disciplined hierarchy, alignment, spacing, and restraint.

## Decision Rules
- **If** A layout feels cluttered, loud, or confusing (Squint Test) -> **Then** Squint at the design: if 4+ elements scream for attention equally, pick ONE dominant focal point, mute secondary borders/colors, and double negative space around the hero.
- **If** Grouping related labels, metrics, or controls (Law of Proximity) -> **Then** Make spacing INSIDE a group strictly tighter than spacing BETWEEN groups (e.g., 8px label-to-value vs 24px between cards)—use whitespace before adding heavy divider boxes.
- **If** Choosing type hierarchy and spacing -> **Then** Use a disciplined modular scale (e.g., 4/8px spacing grid; max 3-4 distinct font sizes per screen; 1.4-1.6 body line-height; 45-75 char measure) instead of random 13px/15px/19px values.
- **If** Adding decorative icons, borders, gradients, or shadows -> **Then** Apply the Subtraction Test: remove every ornament that does not clarify hierarchy, grouping, or interactive state.

## Workflow
1. 1. Lock Communication Goal & Strict 1-2-3 Reading Order.
2. 2. Establish Grid, Margins & 4/8px Spacing Rhythm.
3. 3. Build Clear Contrast Hierarchy (size, weight, value, whitespace—not random colors).
4. 4. Group via Proximity & Align Every Edge Cleanly.
5. 5. Run Squint Test + Subtraction Pass (cut redundant boxes, lines, and competing accents).

## Output Contract
- **design_critique:**
  - Intended 1-2-3 Focal Hierarchy
  - Spacing, Grid & Typography Scale Spec
  - Concrete Subtraction/Alignment Fixes

## Failure Recovery
- **Failure:** Stakeholder keeps demanding 'make every button and banner bigger and brighter' -> **Recovery:** Demonstrate side-by-side that when everything is bold red 24px, NOTHING stands out—prove higher click clarity via disciplined focal contrast.

## Anti-Patterns
- Center-aligning long multi-line paragraphs or mixing random unaligned margins.
- Putting heavy drop-shadows and thick borders around every single element ('boxitis').
- Using 5 fonts and 6 competing accent colors on one view.

## Worked Example
- **scenario:** Fixing a cluttered KPI card grid.
- **fix:** Removed 6 nested borders and colored card backgrounds; set 8px internal label-to-metric gap vs 24px inter-card gap; bold 28px metric + muted 12px uppercase label -> instant 1-second scannability.

## Auto-Switch Triggers (Load Next Skill When)
- If Applying fundamentals specifically to thumbnails/posters -> load `graphic-design`
- If Translating visual craft into full UI/UX systems -> load `ui-ux-pro-max`

## Verification Checklist
- [ ] Unmistakable 1-2-3 focal hierarchy passes the Squint Test.
- [ ] Consistent 4/8px spacing grid and clean edge alignment throughout.
- [ ] Proximity groups items naturally without redundant box clutter.
- [ ] Typography scale, contrast, and restraint stay disciplined.
