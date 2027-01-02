---
name: "brand-identity"
description: "Build a recognizable, accessible, multi-channel brand identity—positioning, voice traits, scalable logo specs, semantic color/type palettes, real-world channel tests, and trademark/license hygiene."
license: "MIT"
---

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
