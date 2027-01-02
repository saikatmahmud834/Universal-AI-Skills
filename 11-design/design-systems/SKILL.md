---
name: "design-systems"
description: "Architect maintainable UI design systems using 2-tier semantic design tokens (primitive -> semantic), complete component state matrices, light/dark parity, and code-synced governance."
license: "MIT"
---

# Scalable Design Systems & Semantic Tokens

## When to Use
- Creating or scaling a UI token system, component library, theming/dark mode architecture, or cross-platform (Web/Android/iOS) UI parity.

## When Not to Use
- One-off marketing posters (use graphic-design) or solo single-page prototypes needing zero reuse.

## Purpose
Keep product interfaces visually cohesive, fast to build, and effortlessly themeable across light/dark modes without rigid over-engineering.

## Decision Rules
- **If** Naming design tokens for colors, typography, and spacing -> **Then** Use a 2-TIER TOKEN ARCHITECTURE: Primitive (`blue-600`, `space-4`) -> Semantic (`color.action.primary`, `color.surface.card`, `color.text.muted`)—NEVER hardcode raw hex or primitive names directly inside UI components.
- **If** Defining ANY reusable interactive component (Button, Input, Card, Modal, Tab) -> **Then** Spec ALL 7 States upfront: Default, Hover, Focus-Visible, Active/Pressed, Disabled, Loading, and Error—plus short/long text overflow.
- **If** Supporting Dark Mode or high-contrast themes -> **Then** Switch ONLY semantic token mappings (never invert colors blindly); verify >=4.5:1 text and >=3:1 border contrast in BOTH light and dark modes.
- **If** Deciding whether a new pattern belongs in the Design System -> **Then** Rule of Three: keep one-off experiments local first; promote into the shared system once reused cleanly across >=2-3 real surfaces.

## Workflow
1. 1. Audit Existing UI & Collapse redundant colors/fonts/radii into lean primitives.
2. 2. Define Semantic Token Layer (W3C DTCG JSON / CSS vars / Compose MaterialTheme tokens).
3. 3. Build Core Components First (Button, Input, Text, Card, Dialog, Banner, Nav) with full 7-state matrices and a11y contracts.
4. 4. Sync Figma <-> Code naming 1-to-1 so zero translation guesswork exists.
5. 5. Maintain Lean Docs & Deprecation Policy (version cleanly, never silently break consumers).

## Output Contract
- **design_system_spec:**
  - 2-Tier Token Table (Primitive -> Semantic for Light & Dark)
  - Component State Matrix (7 States + Overflow + A11y)
  - Figma-to-Code Naming Contract

## Failure Recovery
- **Failure:** Design system becomes so rigid that teams fork rogue copies everywhere -> **Recovery:** Add clean composable slots/variants for genuine use cases and prune unused bloated variants.

## Anti-Patterns
- Hardcoding raw `#3B82F6` hex values inside 40 components instead of semantic tokens.
- Shipping components that only define the Default happy state (zero focus/error/loading/long-text specs).
- Building 60 speculative components nobody uses yet.

## Worked Example
- **scenario:** Semantic token mapping for Light + Dark mode.
- **tokens:** `color.surface.base`: Light `#FFFFFF` / Dark `#0B1120` | `color.text.primary`: Light `#0F172A` / Dark `#F8FAFC` | `color.action.primary`: Light `#1D4ED8` / Dark `#60A5FA` (all pairs verified >=4.5:1).

## Auto-Switch Triggers (Load Next Skill When)
- If Organizing Figma variables, auto-layout, and dev handoff -> load `figma-workflow`
- If Implementing Material 3 tokens in Jetpack Compose -> load `jetpack-compose`

## Verification Checklist
- [ ] 2-tier primitive -> semantic token hierarchy enforced (zero raw hex in components).
- [ ] Every interactive component specifies all 7 states + overflow + accessibility.
- [ ] Light and dark semantic pairs verified for WCAG AA contrast.
- [ ] 1-to-1 naming parity between design files and code.
