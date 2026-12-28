---
name: figma-workflow
description: "Organize and deliver collaborative interface design work in Figma. Use for files, pages, frames, components, variants, variables, auto layout, prototyping, design reviews, developer handoff, and design-system maintenance."
---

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
