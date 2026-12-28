# Universal-AI-Skills Bundle: Business, Design, Data Science & Productivity (Part 5/11)

> Auto-generated copyright-safe bundle. Contains 2 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `11-design/mobile-app-design/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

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

---

## Skill: `11-design/presentation-design/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Presentation Design

## Purpose

Turn information into a coherent visual narrative that an audience can understand and remember.

A presentation should support the speaker and audience, not compete with them through excessive text or decoration.

## When to Use

- Business and strategy presentations.
- Product and project proposals.
- Educational and training decks.
- Research and data presentations.
- Investor or stakeholder updates.
- Conference and keynote slides.

## 1. Define the Presentation Brief

Identify:
- Audience and prior knowledge.
- Purpose and desired decision.
- Core message.
- Presentation duration.
- Delivery context.
- Required evidence.
- Brand and accessibility requirements.
- Whether slides must stand alone after the meeting.

## 2. Build the Narrative

Create a logical story:
1. Context and audience problem.
2. Why the issue matters.
3. Key insight or proposal.
4. Supporting evidence.
5. Options or implementation.
6. Risks and limitations.
7. Recommendation or conclusion.
8. Clear next action.

Adapt the sequence to the purpose. Do not force every presentation into the same formula.

## 3. Slide Structure

Give each slide one primary purpose.

Use conclusion-led titles when useful. A title should communicate the slide's takeaway rather than only naming its topic.

Organize content into:
- Main claim.
- Supporting evidence.
- Visual explanation.
- Source or qualification.

Move detailed explanations into speaker notes or an appendix when the audience does not need them on screen.

## 4. Visual Hierarchy

- Use consistent margins and alignment.
- Establish a typography scale.
- Limit font families.
- Use contrast intentionally.
- Maintain sufficient whitespace.
- Highlight only essential information.
- Keep repeated slide types consistent.

Ensure text remains readable in the actual presentation environment.

## 5. Charts and Data

- Verify all figures and units.
- Label axes and time periods.
- Choose chart types suited to the question.
- Use honest scales.
- Highlight the relevant comparison.
- Include source and date.
- Explain uncertainty and limitations.
- Avoid decorative 3D effects that obscure values.

Never change a scale or omit data to create a misleading conclusion.

## 6. Diagrams and Visual Explanations

Use diagrams when relationships, processes, systems, or comparisons are easier to understand visually.

- Label relationships.
- Keep direction and grouping clear.
- Use consistent symbols.
- Provide a text explanation for complex diagrams.
- Avoid unnecessary detail.
- Distinguish actual process from conceptual illustration.

## 7. Accessibility

- Use readable type sizes.
- Maintain sufficient contrast.
- Do not use color as the only distinction.
- Add meaningful alternative text where supported.
- Use logical reading order.
- Avoid excessive animation.
- Provide captions or transcripts for embedded media.
- Check slides in grayscale when color distinctions matter.

## 8. Sources and Credibility

- Cite external data and claims.
- Include source dates.
- Distinguish fact, estimate, and opinion.
- Verify quotations and numbers.
- Disclose important assumptions.
- Avoid fabricated testimonials or evidence.

Place citations near the relevant claim or in a clearly readable source slide.

## 9. Speaker Support

Where useful, include:
- Speaker notes.
- Transitions between sections.
- Timing guidance.
- Anticipated questions.
- Backup slides.
- Clear definitions for technical terms.

Do not put the entire spoken script on the slide.

## 10. Delivery and Technical Review

Check:
- Slide dimensions and aspect ratio.
- Fonts and font substitution.
- Image resolution.
- Embedded media.
- Animation behavior.
- Exported PDF layout.
- Links and citations.
- File size.
- Compatibility with the delivery environment.

Test the actual exported file, not only the editing view.

## 11. Common Failure Modes

Avoid:
- Paragraph-heavy slides.
- Too many competing messages.
- Tiny charts and labels.
- Unsupported claims.
- Inconsistent alignment.
- Decorative animations.
- Misleading visualizations.
- Missing sources.
- Unreadable contrast.
- Ending without a clear conclusion or next step.

## Deliverables

Provide a slide outline, narrative structure, visual direction, slide content, data sources, speaker notes when requested, and a tested presentation file.

## Anti-Patterns & Common Mistakes
- Topic-only titles ('Q3 Data') with zero insight.
- 12-bullet slides read verbatim like a script.
- Mixing 4 tiny unreadable charts on one slide.

## Worked Example
Action title: 'Support wait fell 42% after auto-routing' + 1 clean bar chart + 2-line takeaway (detail in notes).

## Quality Gate

A presentation is ready when its narrative is coherent, each slide has a clear purpose, evidence is accurate, visuals are legible, sources are traceable, and the exported file works in the intended environment.
