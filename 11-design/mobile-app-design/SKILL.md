---
name: mobile-app-design
description: "Design usable, accessible, platform-aware mobile application experiences for phones and tablets. Use for mobile information architecture, navigation, touch interaction, responsive layouts, onboarding, forms, and native app design reviews."
---

# Mobile App Design

## Purpose

Design mobile experiences that help people complete tasks comfortably on small, touch-first devices while respecting platform conventions, accessibility, performance, and real-world usage conditions.

## When to Use

- Designing a new mobile application.
- Redesigning mobile navigation or workflows.
- Creating Android or iOS screens.
- Planning onboarding, forms, settings, and task flows.
- Reviewing mobile usability and interaction behavior.

## 1. Discovery and Constraints

Identify:
- Primary users, goals, and top tasks.
- Supported platforms and minimum OS versions.
- Phone and tablet requirements.
- Offline, poor-network, and interrupted-session behavior.
- Authentication and privacy requirements.
- Localization, text expansion, and RTL needs.
- Technical constraints and available native components.

Prioritize frequent and critical tasks over secondary features.

## 2. Mobile Information Architecture

Organize features around user goals.

- Keep primary navigation limited and understandable.
- Use platform-appropriate navigation patterns.
- Make the current location and next action clear.
- Avoid deep navigation for frequent tasks.
- Preserve context when users move between screens.
- Provide predictable back behavior.
- Design meaningful empty, loading, and error states.

Do not copy a web navigation model onto mobile without evaluating its suitability.

## 3. Screen Layout

Design for variable screen sizes and system insets.

- Respect status bars, navigation areas, cutouts, and safe areas.
- Use flexible layouts rather than fixed device-specific coordinates.
- Keep important actions reachable.
- Avoid placing essential controls in obstructed areas.
- Support large text and long translated strings.
- Prevent keyboard overlap with focused fields.
- Test portrait and landscape when supported.

## 4. Touch and Gesture Interaction

- Make interactive targets comfortably tappable.
- Provide visible pressed and selected feedback.
- Do not rely on hover.
- Avoid gesture-only actions without an obvious alternative.
- Prevent accidental destructive actions.
- Use familiar platform gestures consistently.
- Consider one-handed reach for frequent actions.
- Preserve adequate spacing between adjacent controls.

## 5. Platform Conventions

Use native platform behavior where it improves predictability.

Consider:
- Android system navigation and back behavior.
- iOS navigation and modal conventions.
- Native text selection and input behavior.
- Permission prompts and rationale.
- Share sheets and system pickers.
- Status and notification behavior.
- Platform accessibility APIs.

Do not claim identical behavior across platforms when implementation differs.

## 6. Forms and Onboarding

- Ask only for information needed at that moment.
- Use appropriate keyboards and input types.
- Label fields persistently.
- Explain validation errors near the relevant field.
- Preserve valid input after errors.
- Show progress for multi-step flows.
- Allow users to understand and recover from failures.
- Explain permission requests in context.
- Avoid requesting permissions before their value is clear.

## 7. Network, Offline, and Lifecycle States

Design for:
- Slow connections.
- Offline operation.
- Retry and cancellation.
- Background and foreground transitions.
- Interrupted downloads or uploads.
- Session expiration.
- App process recreation.
- Duplicate submissions.

Communicate whether work is pending, complete, failed, or safely resumable.

## 8. Accessibility

- Support screen readers and semantic labels.
- Maintain logical focus order.
- Respect system text scaling.
- Provide sufficient contrast.
- Avoid color-only meaning.
- Support switch and keyboard access where applicable.
- Respect reduced-motion preferences.
- Announce important dynamic changes.
- Test with platform accessibility tools.

## 9. Performance-Aware Design

- Avoid unnecessary animations.
- Use progressive loading for large content.
- Provide placeholders that preserve layout.
- Communicate long-running work.
- Avoid blocking the entire interface for background tasks.
- Design graceful behavior for low-memory and low-bandwidth conditions.

## 10. Validation

Test on representative physical devices and screen sizes.

Review:
1. Primary user journeys.
2. Navigation and back behavior.
3. Touch target size and reach.
4. Keyboard and text input.
5. Screen reader behavior.
6. Large text and localization.
7. Offline and error states.
8. Rotation and lifecycle changes.
9. Performance and animation.
10. Privacy and permission flows.

## Common Failure Modes

Avoid fixed layouts, tiny touch targets, hidden gestures, permission overload, keyboard-obscured forms, unexplained loading, destructive actions without safeguards, and designs tested only on one device.

## Deliverables

Provide user flows, navigation model, screen specifications, interaction states, responsive rules, accessibility notes, and a device test plan.

## Anti-Patterns & Common Mistakes
- Desktop tables shrunk onto 360px screens.
- Tiny icon tap targets packed edge-to-edge.
- Ignoring keyboard overlap, loading, and offline states.

## Worked Example
Checkout sheet: sticky primary CTA inside thumb zone + safe-area bottom inset + 48dp touch targets + inline errors.

## Quality Gate

A mobile design is ready when core tasks work across supported devices, touch and assistive interactions are understandable, interruptions are handled, and platform conventions are respected.
