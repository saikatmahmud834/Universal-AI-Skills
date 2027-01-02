---
name: "figma-workflow"
description: "Structure maintainable, engineering-ready Figma files using Auto Layout, Variables, Component Properties, explicit edge/error states, and zero-ambiguity dev handoff frames."
license: "MIT"
---

# Clean Figma Architecture & Dev Handoff Workflow

## When to Use
- Setting up Figma pages, Auto Layout responsive components, Variables/modes, or preparing clean developer handoff specs.

## When Not to Use
- Writing production frontend/Android code directly without Figma files.

## Purpose
Eliminate 'Frame 482' chaos and messy handoffs by keeping Figma components responsive, token-bound, cleanly named, and mapped 1-to-1 to engineering states.

## Decision Rules
- **If** Building any reusable UI container or screen in Figma -> **Then** Use AUTO LAYOUT (`Fill`, `Hug`, explicit gap/padding bound to Variables) everywhere—NEVER position UI children with fragile absolute pixel coordinates.
- **If** Managing component variations (sizes, icons, states) -> **Then** Use Figma Component Properties (Boolean, Text, Instance Swap) + minimal Variant axes instead of creating 250 exploding copy-pasted variants.
- **If** Structuring a Figma file for team/dev collaboration -> **Then** Separate pages clearly: `00 Cover & Status`, `01 Ready for Dev (Locked)`, `02 Prototypes & Flows`, `03 Local Components`, `99 Exploration / Archive`.
- **If** Handing off a screen to Engineering -> **Then** Include ALL real states on the Ready-for-Dev canvas (Default, Empty, Loading, Error, Long-Text/Bangla expansion, Mobile + Desktop breakpoints, and Focus/A11y notes)—never hand off 1 happy-path desktop frame.

## Workflow
1. 1. Bind Colors, Spacing & Radii to Figma Variables (Light/Dark modes).
2. 2. Build Auto-Layout Responsive Components with semantic layer names (zero `Rectangle 19`).
3. 3. Test Resize & Long-String Stress inside Figma before marking Ready for Dev.
4. 4. Annotate Edge States, Interactions, Touch Targets & Token Names cleanly.
5. 5. Lock Dev-Ready Version & Archive old drafts.

## Output Contract
- **figma_handoff_pack:**
  - Clean Page & Layer Structure
  - Auto-Layout + Variables Spec
  - Complete Edge-State Frames (Empty | Loading | Error | Long-Text | Responsive)
  - Interaction & A11y Dev Annotations

## Failure Recovery
- **Failure:** Inherited a messy legacy Figma file with 400 detached components -> **Recovery:** Create a clean `01 Ready for Dev` page using rebuilt tokenized components for the active sprint rather than spending 3 weeks reorganizing archived screens.

## Anti-Patterns
- Detaching component instances casually to tweak spacing.
- Handing devs only a single happy-path 1440px frame with 'Lorem ipsum' short words.
- Leaving unnamed layers (`Group 14`, `Frame 99`) and raw hardcoded hex values.

## Worked Example
- **scenario:** Dev-ready Checkout Card in Figma.
- **spec:** Auto Layout vertical (gap `space-3`, padding `space-4`), `Fill container` width, Variables bound for Light/Dark, tested at 360px + 1280px with 2-line Bangla title + inline error + loading spinner states.

## Auto-Switch Triggers (Load Next Skill When)
- If Defining the underlying semantic token architecture -> load `design-systems`
- If Designing responsive mobile touch ergonomics -> load `mobile-app-design`

## Verification Checklist
- [ ] Auto Layout and Variables used consistently (zero hardcoded random spacing/hex).
- [ ] Component Properties prevent variant explosion; zero detached overrides.
- [ ] Dev handoff includes Empty, Loading, Error, Long-Text, and Responsive states.
- [ ] Layers, pages, and Dev-Ready status are cleanly named.
