---
name: web-design
description: "Design usable, accessible, responsive websites and web experiences, including information architecture, landing pages, navigation, responsive layouts, interactions, conversion flows, and design reviews."
---

# Web Design

## Purpose
Design web experiences that help visitors understand a product, navigate information, and complete meaningful tasks across devices. Good web design combines content strategy, information architecture, visual design, accessibility, and technical feasibility.

## When to Use
- Designing or redesigning a website.
- Creating landing pages.
- Improving navigation.
- Planning responsive layouts.
- Reviewing website usability.
- Designing conversion journeys.
- Creating content-heavy or transactional websites.

## 1. Discovery
Identify website objectives, audience, user journeys, content inventory, business goals, required pages, search needs, supported browsers and devices, brand rules, and technical constraints. Define measurable outcomes.

## 2. Information Architecture
Organize content around user tasks. Create a sitemap, page hierarchy, navigation model, content categories, internal linking strategy, and search behavior where needed.

Use understandable labels, predictable navigation, limited nesting, clear page titles, and discoverable information.

## 3. Page Structure
For each page define its purpose, audience, primary action, main message, required and supporting content, trust evidence, and error, empty, and success states. Use wireframes before detailed styling when structure is uncertain.

## 4. Responsive Design
Design for available space rather than device names alone. Consider narrow, intermediate, and wide layouts; touch and pointer input; variable text length; dynamic content; and orientation changes.

Use flexible containers, fluid sizing where appropriate, responsive grids, intrinsic image dimensions, and content-driven breakpoints.

Check for horizontal overflow, clipping, unusable navigation, overlapping controls, excessive line length, and unreadable text. Never disable browser zoom.

## 5. Visual Design
Establish content hierarchy, typography scale, semantic color tokens, spacing scale, layout grid, component styles, image direction, iconography, and interaction states. Maintain consistency while respecting page-specific needs.

## 6. Navigation and Interaction
Define link versus button behavior, navigation state, focus behavior, form validation, loading feedback, error recovery, confirmation, and browser history behavior. Prefer native semantic elements. Avoid non-semantic clickable containers when a real link or button is appropriate.

## 7. Forms and Conversion
For forms:
- Provide persistent labels.
- Explain required fields.
- Use appropriate input types.
- Validate at useful moments.
- Preserve valid input after errors.
- Place errors near relevant fields.
- Explain recovery actions.
- Avoid unnecessary fields.

For conversion flows, make the primary action clear, substantiate important claims, explain costs and conditions, and avoid deceptive urgency or consent patterns.

## 8. Accessibility
- Use semantic HTML.
- Support keyboard navigation.
- Preserve visible focus.
- Provide meaningful page titles and heading structure.
- Label form controls.
- Provide alternative text.
- Announce important dynamic updates appropriately.
- Ensure sufficient contrast.
- Respect reduced-motion preferences.
- Test with assistive technologies.

Use WCAG 2.2 AA as a practical target unless the project requires another standard.

## 9. Performance and Technical Collaboration
Coordinate on responsive image delivery, appropriate formats, font loading, lazy loading where appropriate, layout stability, script weight, caching, and Core Web Vitals. Reserve space for media to reduce layout shifts.

Do not sacrifice accessibility or essential functionality for superficial speed metrics.

## 10. SEO and Content Structure
Use descriptive page titles, clear headings, descriptive links, crawlable content, logical internal links, and accurate metadata. Add structured data only when appropriate. Never use hidden or misleading content to manipulate rankings.

## 11. Testing and Review
Test core user journeys, keyboard-only navigation, mobile and desktop layouts, representative browsers, long and short content, form errors and success, loading and empty states, accessibility, performance, and broken links.

Review realistic viewport sizes with realistic content.

## 12. Common Failure Modes
Avoid desktop-only thinking, unclear navigation, generic placeholder content, unlabeled forms, hover-only interactions, excessive animation, unreadable text, layout shifts, fake testimonials, dark patterns, and unnecessarily long forms.

## Deliverables
- Sitemap and user journeys.
- Page requirements and responsive wireframes.
- Visual direction and component specifications.
- Interaction and state descriptions.
- Accessibility checklist.
- Responsive and browser test plan.

## Anti-Patterns & Common Mistakes
- Competing dual CTAs with equal visual weight.
- Hidden mobile horizontal scroll or clipping text.
- Decorative animations blocking readability or speed.

## Worked Example
Hero block: clear value headline + 1-line subhead + 1 primary CTA + calm visual proof above fold at 1440px and 390px.

## Quality Gate
Users must be able to understand the website's purpose, find essential information, complete core tasks, and access content across supported devices and input methods.

## 13. Independent Design Review (EGM)

Run a detached, **Evidence-Grounded** design critique as a separate pass after building (never while actively coding the layout):
1. **First-Impression Clarity:** Within 3 seconds, is it clear what the page is, who it serves, and what the primary action is?
2. **State & Viewport Audit:** Check mobile, tablet, and desktop widths plus empty, loading, error, long-text, and keyboard-focus states.
3. **Visual Consistency & Anti-Slop Check:** Flag inconsistent spacing, weak contrast, redundant boxes/borders, cluttered copy, overcrowded hero sections, or distracting decoration.
4. **Accessibility & Performance Check:** Confirm readable font sizes, tap target spacing, alt/ARIA essentials, and no heavy blocking media that slows mobile users.
5. **Severity-Ranked Output:** Label each finding as `Blocker` (broken/unusable/inaccessible), `Should` (clear UX or visual craft defect), or `Nit` (minor polish). Report exact element/state evidence and concrete fixes—or state `NO FINDINGS` if the design genuinely passes.
