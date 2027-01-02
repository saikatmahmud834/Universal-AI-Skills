---
name: "mobile-app-design"
description: "Design comfortable, thumb-friendly Android and iOS experiences respecting system insets, 48dp/44pt touch ergonomics, native conventions, offline/interrupted lifecycles, and keyboard/localization safety."
license: "MIT"
---

# Mobile-First App UX & Ergonomic Design (Android / iOS)

## When to Use
- Designing new Android/iOS screens, mobile navigation, onboarding, forms, bottom sheets, or auditing mobile usability.

## When Not to Use
- Desktop-first marketing sites (use web-design) or Kotlin/Compose code implementation alone (pair with jetpack-compose).

## Purpose
Make mobile apps feel fast, effortless one-handed, resilient on flaky networks, and genuinely native rather than shrunken desktop web pages.

## Decision Rules
- **If** Placing primary actions and bottom navigation on phones -> **Then** Place frequent primary actions inside the lower thumb-reach zone, cap bottom nav to 3-5 top destinations, and respect system status bars, cutouts, and gesture-bar safe insets.
- **If** Designing touch controls and gestures -> **Then** Enforce >=48x48dp (Android) / >=44x44pt (iOS) tap targets with >=8dp spacing, ZERO hover-dependent states, and provide visible button fallbacks for swipe/long-press gestures.
- **If** Designing forms and input screens -> **Then** Match exact soft keyboard type (email/number/phone), ensure focused field + submit CTA stay unobstructed when keyboard opens, use persistent labels, and preserve valid input on error.
- **If** Designing for real-world mobile conditions (especially developing/mobile-first networks) -> **Then** Design explicit Offline, Slow-Network Skeleton, Retry/Cancel, Duplicate-Tap Guard, and Process-Death recovery states upfront.
- **If** Requesting sensitive permissions (Camera, Location, Notifications, Storage) -> **Then** Ask JUST-IN-TIME in context with a clear 1-line benefit rationale—NEVER ambush users with 4 permission popups on first app launch.

## Workflow
1. 1. Lock Top 3 User Tasks, Platform Targets (Android/iOS), Safe Areas & Offline Needs.
2. 2. Design Shallow Native IA (<=5 bottom tabs, predictable Back behavior, bottom sheets for quick tasks).
3. 3. Layout One-Handed Ergonomics (48dp targets, sticky bottom CTA, keyboard-safe forms).
4. 4. Cover Full Lifecycle States (Loading, Empty, Offline, Error, Large Font 200%, Bangla/Long Strings).
5. 5. Validate on Real Small Phone Width (360dp) + TalkBack/VoiceOver.

## Output Contract
- **mobile_spec:**
  - Navigation & Back-Behavior Model
  - Screen Specs with Safe Insets & 48dp Touch Ergonomics
  - Keyboard, Offline, Empty, Loading & Error States
  - Just-in-Time Permission & Accessibility Notes

## Failure Recovery
- **Failure:** Desktop table or complex multi-column dashboard breaks on 360dp phone screen -> **Recovery:** Redesign natively as stacked scannable cards with 1 key KPI + tap-to-detail sheet instead of horizontal scroll tables.

## Anti-Patterns
- Shrinking desktop tables onto 360dp screens or relying on hover tooltips.
- Tiny edge-to-edge icon buttons under 48dp.
- Ambushing first-launch users with 4 permissions before showing value.
- Letting the soft keyboard cover the active input or Submit button.

## Worked Example
- **scenario:** Mobile Checkout Bottom Sheet.
- **spec:** Sticky primary CTA ('Pay 450 BDT') inside thumb zone above gesture-bar inset, 48dp fields with numeric keyboard for phone/OTP, inline field errors, disabled loading state preventing double-charge, clear offline retry banner.

## Auto-Switch Triggers (Load Next Skill When)
- If Implementing Android screens natively in Compose -> load `jetpack-compose`
- If Writing concise mobile buttons, modals, and errors -> load `ux-writing`

## Verification Checklist
- [ ] Safe-area insets, cutouts, and soft-keyboard clearance handled cleanly.
- [ ] All tap targets >=48dp/44pt; zero hover-only or hidden-gesture traps.
- [ ] Offline, slow-network, empty, error, and 200% text-scale states designed.
- [ ] Permissions requested just-in-time with clear rationale.
