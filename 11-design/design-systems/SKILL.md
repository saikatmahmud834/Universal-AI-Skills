---
name: design-systems
description: "Create, document, govern, and evolve reusable design systems, including design tokens, components, themes, accessibility, and design-to-code consistency."
---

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
