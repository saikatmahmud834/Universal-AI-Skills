---
name: accessibility-design
description: "Design inclusive digital experiences for people with diverse abilities and assistive technologies. Use when reviewing visual contrast, typography, keyboard access, screen readers, focus, motion, forms, content, and WCAG-aligned interaction requirements."
---

# Accessibility Design

## Purpose

Make products perceivable, operable, understandable, and robust for people with diverse abilities, contexts, and assistive technologies.

Accessibility is a design and engineering requirement, not a final visual polish step.

## When to Use

- Designing new interfaces and content.
- Auditing an existing product.
- Defining design-system requirements.
- Reviewing forms, navigation, media, and dynamic content.
- Preparing accessibility acceptance criteria.

## 1. Understand Users and Context

Consider people with:
- Visual disabilities.
- Hearing disabilities.
- Motor disabilities.
- Cognitive and learning disabilities.
- Speech disabilities.
- Temporary or situational limitations.

Consider assistive technology, environmental conditions, device limitations, and user preferences. Do not assume all users interact in the same way.

## 2. Use Standards Carefully

Use WCAG 2.2 AA as a common target unless the project, jurisdiction, or contract requires another standard.

Distinguish:
- Design guidance.
- Testable success criteria.
- Legal obligations.
- Platform-specific accessibility behavior.

Do not claim compliance from a visual inspection alone.

## 3. Perceivable Information

### Text and Contrast
- Use readable text sizes and line spacing.
- Check text contrast against its actual background.
- Check meaningful icons and control boundaries.
- Do not communicate status through color alone.
- Support text resizing and zoom.
- Avoid text embedded in images when real text is possible.

### Non-text Content
- Provide meaningful alternative text for informative images.
- Use empty alternatives for purely decorative images when appropriate.
- Provide captions and transcripts for relevant media.
- Describe charts and complex visuals in text.

### Color and Visual Meaning
Use labels, icons, patterns, or text alongside color to communicate state.

## 4. Operable Interfaces

- Ensure all functionality is keyboard accessible.
- Provide visible focus indicators.
- Keep focus order logical.
- Avoid keyboard traps.
- Provide alternatives to complex gestures.
- Allow sufficient time or a way to extend it where appropriate.
- Avoid flashing content that may trigger seizures.
- Ensure interactive targets are sufficiently large and separated.

## 5. Understandable Content and Behavior

- Use clear labels and instructions.
- Keep navigation consistent.
- Explain errors in plain language.
- Identify the affected field.
- Suggest how to correct errors.
- Avoid unexpected context changes.
- Use headings and content structure logically.
- Explain unusual terms and abbreviations.

## 6. Robust Semantics

- Prefer native semantic controls.
- Give controls accessible names and roles.
- Associate form labels and descriptions.
- Expose state changes programmatically.
- Ensure custom controls reproduce expected keyboard and assistive behavior.
- Avoid using visual styling as a substitute for semantic meaning.

## 7. Focus and Dynamic Content

Define:
- Initial focus for dialogs and new views.
- Focus order.
- Focus restoration after dismissal.
- Error focus behavior.
- Announcements for important asynchronous updates.
- Handling of content inserted or removed dynamically.

Do not move focus unexpectedly during routine updates.

## 8. Motion and Sensory Considerations

- Respect reduced-motion settings.
- Avoid unnecessary parallax and continuous motion.
- Do not rely on animation to convey essential information.
- Provide pause or stop controls for applicable moving content.
- Avoid audio-only or visual-only alerts for critical information.

## 9. Forms and Authentication

- Use persistent labels.
- Identify required fields clearly.
- Avoid relying only on placeholder text.
- Provide accessible validation messages.
- Preserve entered data after errors.
- Support password managers and paste where possible.
- Avoid cognitive puzzles as the only authentication method.
- Provide accessible alternatives for verification steps.

## 10. Accessibility Review Workflow

1. Identify relevant users and tasks.
2. Review content and information structure.
3. Check text and non-text contrast.
4. Test keyboard operation.
5. Inspect focus order and visibility.
6. Test screen-reader names, roles, and states.
7. Review forms and error recovery.
8. Check zoom, text scaling, and reflow.
9. Review motion and media alternatives.
10. Test with automated tools and manual evaluation.
11. Record failures with steps and impact.
12. Retest fixes.

Automated tools detect only a portion of accessibility issues. Manual testing is essential.

## 11. Severity and Documentation

For each issue record:
- Affected page or component.
- User impact.
- Reproduction steps.
- Relevant success criterion when known.
- Expected behavior.
- Actual behavior.
- Suggested correction.
- Verification method.

Prioritize barriers that prevent core tasks or exclude users from essential information.

## Common Failure Modes

Avoid color-only status, missing labels, invisible focus, keyboard traps, inaccessible custom widgets, unlabeled icon buttons, unexplained errors, forced time limits, and claims of compliance based only on automated scans.

## Deliverables

Provide accessibility requirements, annotated design specifications, component behavior, contrast results, keyboard and screen-reader expectations, test cases, and a prioritized issue report.

## Anti-Patterns & Common Mistakes
- Color-only error states without icon/text.
- Low-contrast placeholder text posing as labels.
- Keyboard traps inside modals.

## Worked Example
Icon-only close button: add `aria-label='Close dialog'`, 44x44px hit area, visible 2px focus ring, Esc closes.

## Quality Gate

An experience is not ready until essential tasks can be completed with supported input methods and assistive technologies, content remains perceivable, and identified barriers have been tested and addressed.
