# Universal-AI-Skills Bundle: Business, Design, Data Science & Productivity (Part 4/11)

> Auto-generated copyright-safe bundle. Contains 4 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `11-design/design-fundamentals/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Design Fundamentals

## Purpose

Create visual communication that helps people understand information and complete tasks. Good design is intentional, consistent, legible, and appropriate to its audience and context.

## When to Use

- Creating a new visual composition.
- Reviewing an existing interface or layout.
- Improving visual hierarchy and readability.
- Choosing typography, colors, spacing, and alignment.
- Diagnosing clutter, imbalance, inconsistency, or poor contrast.
- Explaining design decisions to stakeholders.

## 1. Understand the Design Problem

Before designing, identify:

- Objective: What must the design communicate or help users accomplish?
- Audience: Who will see or use it?
- Context: Where, when, and on what device will it appear?
- Content: What information is essential?
- Constraints: Brand rules, platform conventions, accessibility, time, budget, and technical limits.
- Success criteria: What observable outcome indicates that the design works?

Separate mandatory requirements from preferences.

## 2. Establish Visual Hierarchy

Organize information according to importance.

Use:
- Size and weight to distinguish primary and secondary content.
- Position and spacing to establish relationships.
- Contrast to emphasize important information.
- Grouping to show which elements belong together.
- Consistent alignment to create structure.

A viewer should be able to identify the primary message without studying every element.

Do not make every element visually prominent. Too many competing focal points weaken hierarchy.

## 3. Apply Core Composition Principles

### Contrast
Use meaningful differences in size, weight, color, shape, or spacing. Verify that contrast improves comprehension rather than adding decoration.

### Alignment
Use consistent edges, baselines, grids, and reference lines. Avoid accidental misalignment.

### Proximity
Place related elements near one another. Separate unrelated groups with sufficient space.

### Repetition
Repeat visual patterns, styles, and component treatments to create consistency.

### Balance
Distribute visual weight intentionally. Symmetrical and asymmetrical compositions can both work.

### Whitespace
Treat empty space as a structural tool. Do not fill every available area.

### Gestalt relationships
Consider proximity, similarity, continuity, closure, and figure-ground separation when grouping information.

## 4. Typography

Choose typefaces based on readability, language support, context, and personality.

Define:
- Display and heading styles.
- Body text.
- Supporting text and captions.
- Numeric and data styles where needed.
- Weight and line-height rules.
- Maximum readable line lengths.

Guidelines:
- Use a limited type family and weight range.
- Maintain clear size differences between hierarchy levels.
- Avoid long passages in decorative typefaces.
- Check real content, not only placeholder text.
- Test multilingual text, punctuation, and number rendering.
- Do not reduce text size merely to force content into a layout.

## 5. Color

Use color to communicate meaning and establish hierarchy.

Define:
- Primary and secondary colors.
- Neutral surfaces and text.
- Semantic success, warning, error, and information colors.
- Interactive states.
- Light and dark surface relationships.

Rules:
- Never communicate meaning through color alone.
- Verify text and component contrast.
- Consider color-vision differences.
- Test colors on actual devices and backgrounds.
- Avoid adding accent colors without a clear purpose.

## 6. Spacing and Layout

Create a consistent spacing scale and use it systematically.

- Align related elements.
- Keep component padding predictable.
- Use whitespace to distinguish sections.
- Define content width and readable line length.
- Adapt layouts to available space.
- Prevent unintended overlap and clipping.

A grid is a guide for consistency, not a reason to force every design into identical columns.

## 7. Shape, Imagery, and Visual Assets

- Use imagery that supports the message.
- Preserve image aspect ratios unless intentional cropping is required.
- Use consistent icon families.
- Avoid decorative imagery that competes with essential information.
- Verify image licensing and usage rights.
- Provide meaningful text alternatives where images communicate information.

## 8. Interaction and Feedback

For interactive designs, define:
- Default state.
- Hover state where relevant.
- Focus state.
- Pressed state.
- Disabled state.
- Loading state.
- Success and error feedback.

Do not rely exclusively on hover. Touch, keyboard, and assistive technology users need equivalent access.

## 9. Design Review Procedure

1. Restate the design objective.
2. Identify the primary user and context.
3. Check information hierarchy.
4. Inspect typography and readability.
5. Check contrast and color semantics.
6. Review alignment, grouping, and spacing.
7. Inspect imagery and icon consistency.
8. Check responsive behavior.
9. Evaluate accessibility.
10. Test realistic content and interaction states.
11. Record issues by severity.
12. Verify corrections against the original objective.

## 10. Common Failure Modes

Avoid:
- Decorative complexity without purpose.
- Inconsistent spacing and typography.
- Weak or competing hierarchy.
- Low-contrast text.
- Overuse of colors, shadows, gradients, and borders.
- Unreadable text over imagery.
- Arbitrary alignment.
- Excessively dense layouts.
- Treating aesthetic preference as usability evidence.

## Deliverables

When asked to design or review, provide:
- Design objective and assumptions.
- Visual direction.
- Hierarchy and layout rationale.
- Typography and color decisions.
- Accessibility concerns.
- Responsive considerations.
- Identified problems and recommended corrections.

## Anti-Patterns & Common Mistakes
- Uniform bolding everywhere (zero hierarchy).
- Random non-grid padding (7px, 13px, 19px).
- Cramped walls of text over 75ch wide.

## Worked Example
Hierarchy fix: title 28px/700, body 16px/400, meta 13px/muted; group related fields 8px apart, sections 32px.

## Quality Gate

A design is ready for handoff only when:
- The primary message or task is immediately understandable.
- Visual hierarchy is coherent.
- Text is readable.
- Color is not the sole carrier of meaning.
- Alignment and spacing are intentional.
- Assets have appropriate rights and alternatives.
- Relevant interaction states are considered.
- The design has been checked at realistic sizes.

---

## Skill: `11-design/design-systems/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Design Systems

## Purpose
Create a shared visual and interaction language that makes products consistent, accessible, scalable, and maintainable. A design system includes foundations, tokens, components, patterns, documentation, implementation rules, and governance.

## When to Use
- Building a reusable component library.
- Standardizing inconsistent interfaces.
- Defining design tokens and themes.
- Connecting design specifications to code.
- Establishing contribution and release processes.

## 1. Discovery
Identify product goals, users, platforms, existing components, brand rules, accessibility needs, localization requirements, and technical constraints. Inventory existing patterns before creating replacements.

## 2. System Architecture

### Foundations
Color, typography, spacing, sizing, grid, shape, elevation, motion, and iconography.

### Semantic Tokens
Use tokens that describe intent rather than isolated appearance. Examples:
- `color.text.primary`
- `color.surface.default`
- `color.action.primary`
- `color.status.error`
- `spacing.component.padding`
- `typography.heading.large`

Separate primitive values from semantic roles.

### Components
Examples include buttons, text fields, cards, dialogs, menus, navigation, tabs, notifications, and data displays.

### Patterns
Document repeatable solutions such as authentication, search, filtering, empty states, form validation, and multi-step workflows.

## 3. Token Specifications
Each token should have a unique name, value, type, semantic purpose, supported themes, and usage guidance.

Rules:
- Avoid unexplained magic numbers.
- Reference semantic tokens instead of duplicating literals.
- Keep naming predictable.
- Document token dependencies.
- Validate contrast in every supported theme.
- Document deprecated tokens and migration paths.

Example token:
```json
{
  "color": {
    "text": {
      "primary": {
        "$value": "#202124",
        "$type": "color"
      }
    }
  }
}
```
This is illustrative, not a universal color recommendation.

## 4. Component Specifications
For every component document:
1. Purpose and anatomy.
2. Properties and variants.
3. Interaction behavior.
4. Applicable states.
5. Responsive behavior.
6. Accessibility semantics.
7. Content rules.
8. Usage examples and anti-patterns.
9. Implementation notes.

Do not add variants without a real use case.

## 5. State Matrix
Consider applicable states: default, hover, focus-visible, pressed, disabled, loading, selected, error, success, empty, and read-only. Document which states apply to each component.

## 6. Accessibility
- Define contrast requirements.
- Document keyboard behavior and focus management.
- Include accessible names and semantic roles.
- Support text scaling.
- Avoid color-only communication.
- Respect reduced-motion preferences.
- Document touch target expectations.
- Test with assistive technologies.

Accessibility belongs in component acceptance criteria, not a later cleanup phase.

## 7. Themes and Platforms
Plan for light and dark themes, responsive layouts, localization, RTL direction, different input methods, and platform conventions. Do not blindly copy web interaction patterns into native mobile applications.

## 8. Design-to-Code Workflow
1. Agree on the proposed change.
2. Update the design specification.
3. Update tokens or components in code.
4. Add or update tests.
5. Verify accessibility and visual behavior.
6. Update documentation and examples.
7. Communicate migration requirements.

Never claim design and code are synchronized without checking both.

## 9. Governance
Define maintainers, contribution process, review requirements, naming conventions, versioning, release notes, deprecation policy, breaking-change policy, and migration instructions.

## 10. Change Management
For each change, identify affected consumers, determine compatibility impact, check accessibility and visual regression, document migration, update examples, test representative products, and communicate the release.

## 11. Common Failure Modes
Avoid building a huge library before validating demand, tokens without semantic meaning, duplicate components, undocumented exceptions, optional documentation, token changes without migration planning, designing for one viewport only, and postponing accessibility.

## Deliverables
- System architecture and token taxonomy.
- Foundation and component specifications.
- Component state matrix.
- Accessibility standards.
- Contribution guidelines.
- Versioning and migration policy.

## Anti-Patterns & Common Mistakes
- Hardcoded hex codes duplicated across screens.
- Shipping components missing error/empty/disabled states.
- Over-abstracting one-off layouts too early.

## Quality Gate
The system is ready when tokens, components, documentation, implementation, accessibility expectations, and governance rules are consistent and independently testable.

---

## Skill: `11-design/figma-workflow/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Figma Workflow

## Purpose

Use Figma as a structured collaboration environment for interface design, prototyping, documentation, and developer handoff.

The goal is a maintainable source of design intent, not merely a collection of attractive frames.

## When to Use

- Starting or organizing a Figma project.
- Building reusable components.
- Creating interactive prototypes.
- Maintaining design systems.
- Preparing implementation handoff.
- Reviewing collaborative design changes.

## 1. File and Page Organization

Use a predictable file structure.

Possible pages:
- Cover and project overview.
- Foundations and variables.
- Components.
- User flows.
- Feature designs.
- Prototypes.
- Archive.

Name pages, frames, and layers descriptively. Keep obsolete explorations separate from approved designs.

## 2. Frames and Layout

- Use frames to represent meaningful screens or sections.
- Apply Auto Layout for content-driven structures.
- Use constraints and resizing rules intentionally.
- Avoid unnecessary absolute positioning.
- Test long text and variable content.
- Organize layers in a logical hierarchy.
- Keep reusable sections as components where appropriate.

## 3. Variables and Tokens

Use variables for reusable design values such as:
- Colors.
- Spacing.
- Dimensions.
- Typography-related values where supported.
- Modes such as light and dark.

Use semantic names that describe purpose.

Document:
- Token meaning.
- Allowed values.
- Modes.
- Dependencies.
- Usage restrictions.

Do not create variables for every isolated value without a reuse or governance reason.

## 4. Components and Variants

Create components for repeated interface patterns.

For each component:
- Define its purpose.
- Use clear property names.
- Keep variants meaningful.
- Represent relevant interaction states.
- Document intended use.
- Include accessibility notes.
- Avoid excessive variant combinations.

Use component properties to express real configuration differences, not arbitrary naming complexity.

## 5. Prototyping

Prototype important user journeys rather than every decorative interaction.

Define:
- Starting points.
- Navigation links.
- Overlays and dialogs.
- Interaction triggers.
- Transitions.
- Error and success paths.
- Back and cancellation behavior.

Use prototypes to validate flow and comprehension. Do not present a prototype as proof that production code will behave identically.

## 6. Responsive and Content Testing

Create representative frames for narrow, medium, and wide layouts where relevant.

Test:
- Long and short labels.
- Empty states.
- Error messages.
- Large text.
- Localization.
- RTL content.
- Different image proportions.
- Dynamic content.

Avoid designing only with ideal placeholder text.

## 7. Collaboration and Review

Establish:
- File ownership.
- Naming conventions.
- Review status.
- Comment resolution.
- Version history practices.
- Approval responsibilities.

Separate draft, review, and approved work clearly.

Do not overwrite another contributor's work without coordination.

## 8. Developer Handoff

Provide:
- Approved screen and component links.
- Layout and spacing intent.
- Token references.
- Interaction behavior.
- State definitions.
- Responsive rules.
- Asset exports.
- Accessibility requirements.
- Unresolved questions.

Use inspect and export features as aids, but communicate behavior that cannot be inferred from visual properties.

## 9. Asset Export

Before exporting:
- Confirm intended dimensions.
- Choose an appropriate format.
- Preserve transparency where required.
- Use meaningful filenames.
- Avoid unnecessary duplicate exports.
- Check SVG and raster output.
- Verify licensing and ownership.

Reopen exported assets to confirm they render correctly.

## 10. Maintenance

- Remove or archive obsolete experiments.
- Update components when approved patterns change.
- Keep documentation aligned with current components.
- Record breaking changes.
- Avoid detached copies of shared components where reuse is intended.
- Review library updates before adopting them.

## 11. Common Failure Modes

Avoid vague layer names, detached components, duplicated tokens, overcomplicated variants, prototypes without clear starting points, unreviewed changes, missing responsive examples, and handoff that omits interaction behavior.

## Deliverables

Provide an organized Figma file, reusable components, variables, representative prototypes, review notes, export assets, and implementation handoff documentation.

## Anti-Patterns & Common Mistakes
- Absolute-positioned cards that break on resize.
- Unlabeled `Frame 482` layers blocking dev handoff.
- Detaching shared components instead of adding a variant.

## Worked Example
Page order: `00_Cover -> 01_Components -> 02_Flows -> 03_Archive`; frames use Auto Layout + named tokens.

## Quality Gate

A Figma project is ready for handoff when its approved designs are organized, reusable patterns are clear, important flows are demonstrated, responsive cases are represented, and developers have the information needed beyond static appearance.

---

## Skill: `11-design/graphic-design/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Graphic Design

## Purpose
Communicate a message through deliberate composition, typography, color, imagery, and production choices. Every graphic should serve an audience, message, context, and delivery format.

## When to Use
- Posters, flyers, banners, and advertisements.
- Social media graphics and editorial layouts.
- Infographics and promotional visuals.
- Digital campaign assets and print-ready artwork.
- Graphic asset reviews.

## 1. Establish the Brief
Identify the objective, audience, main and supporting messages, call to action, dimensions, orientation, platform or print process, brand constraints, deadline, and production limits. Resolve conflicting requirements before composition.

## 2. Content Hierarchy
Organize content by importance:
1. Primary message.
2. Supporting message.
3. Essential details.
4. Call to action.
5. Legal or attribution information.

Do not let decoration overpower the message.

## 3. Composition
Choose a suitable grid-based, symmetrical, asymmetrical, modular, editorial, full-bleed, layered, or minimal composition. Apply alignment, proximity, contrast, repetition, scale, negative space, and visual balance. Test at actual display size.

## 4. Typography
- Limit the number of type families.
- Establish clear hierarchy and readable line lengths.
- Check line breaks, spacing, and language support.
- Verify font licensing.
- Preserve legibility over images.
- Avoid artificial font distortion.

For multilingual work, inspect actual script rendering and line wrapping.

## 5. Color and Image Treatment
Define a purposeful palette, use contrast to separate content, maintain consistency, check exposure and color balance, avoid excessive filters, and verify text readability over backgrounds. Never use color alone to communicate essential meaning.

## 6. Asset Rights
Before using assets, confirm ownership or license, permitted commercial use, required attribution, and releases where applicable. Record sources and do not remove copyright notices. Never claim an asset is royalty-free without evidence.

## 7. Digital Production
Use target platform dimensions, preserve safe areas, optimize image size and format, check mobile readability, consider light and dark surfaces, inspect reduced-size legibility, and verify export dimensions.

## 8. Print Production
Confirm requirements with the printer:
- Physical dimensions.
- Color mode and profile.
- Bleed and safe margins.
- Image resolution at final size.
- Font embedding or outlining.
- Required export format.

Never assume one universal print specification. Inspect the exported file, not only the working canvas.

## 9. Infographics and Data Graphics
Verify source data, preserve accurate proportions, label units and time periods, explain visual encoding, provide accessible text alternatives, avoid misleading scales, and separate facts from interpretation. Visual attractiveness never justifies distorted data.

## 10. Production Workflow
1. Review the brief.
2. Gather appropriately licensed assets.
3. Create rough composition options.
4. Select a direction based on the objective.
5. Establish hierarchy and typography.
6. Refine color and imagery.
7. Check copy and factual details.
8. Review at final size.
9. Export to the requested specification.
10. Reopen and inspect the exported file.
11. Deliver source files when requested.

## 11. Common Failure Modes
Avoid too many fonts, inconsistent alignment, low-resolution images, weak contrast, unclear hierarchy, excessive decoration, tiny text, unlicensed assets, incorrect dimensions, print bleed errors, and misleading data visualization.

## Deliverables
Provide creative direction, composition rationale, palette, typography, asset licensing notes, final dimensions, export settings, and editable source format when requested.

## Anti-Patterns & Common Mistakes
- Cramming full paragraphs onto a small card.
- Busy gradients/shadows killing text contrast.
- Missing safe margins or print bleed.

## Worked Example
Thumbnail layout: 1 focal subject + <=4 high-contrast words + clean breathing room; verify legibility at 120px wide.

## Quality Gate
Confirm that the graphic communicates the intended message, remains legible at its actual size, uses appropriately licensed assets, and satisfies its digital or print production requirements.
