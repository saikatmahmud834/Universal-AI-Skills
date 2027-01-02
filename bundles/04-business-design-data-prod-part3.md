# Universal-AI-Skills Bundle: Business, Design, Data Science & Productivity (Part 3/8)

> Auto-generated copyright-safe bundle. Contains 6 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `11-design/design-fundamentals/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Visual Design Fundamentals & Craft Critique

## When to Use
- Designing or critiquing any visual layout (UI, poster, thumbnail, slide, dashboard) where visual clarity, hierarchy, spacing, or balance feels off.
- Diagnosing why a layout looks cluttered, amateur, or hard to scan.

## When Not to Use
- Pure backend code or detailed Figma component library tooling (use figma-workflow).

## Purpose
Guide the viewer's eye effortlessly in the intended reading order (1st -> 2nd -> 3rd) through disciplined hierarchy, alignment, spacing, and restraint.

## Decision Rules
- **If** A layout feels cluttered, loud, or confusing (Squint Test) -> **Then** Squint at the design: if 4+ elements scream for attention equally, pick ONE dominant focal point, mute secondary borders/colors, and double negative space around the hero.
- **If** Grouping related labels, metrics, or controls (Law of Proximity) -> **Then** Make spacing INSIDE a group strictly tighter than spacing BETWEEN groups (e.g., 8px label-to-value vs 24px between cards)—use whitespace before adding heavy divider boxes.
- **If** Choosing type hierarchy and spacing -> **Then** Use a disciplined modular scale (e.g., 4/8px spacing grid; max 3-4 distinct font sizes per screen; 1.4-1.6 body line-height; 45-75 char measure) instead of random 13px/15px/19px values.
- **If** Adding decorative icons, borders, gradients, or shadows -> **Then** Apply the Subtraction Test: remove every ornament that does not clarify hierarchy, grouping, or interactive state.

## Workflow
1. 1. Lock Communication Goal & Strict 1-2-3 Reading Order.
2. 2. Establish Grid, Margins & 4/8px Spacing Rhythm.
3. 3. Build Clear Contrast Hierarchy (size, weight, value, whitespace—not random colors).
4. 4. Group via Proximity & Align Every Edge Cleanly.
5. 5. Run Squint Test + Subtraction Pass (cut redundant boxes, lines, and competing accents).

## Output Contract
- **design_critique:**
  - Intended 1-2-3 Focal Hierarchy
  - Spacing, Grid & Typography Scale Spec
  - Concrete Subtraction/Alignment Fixes

## Failure Recovery
- **Failure:** Stakeholder keeps demanding 'make every button and banner bigger and brighter' -> **Recovery:** Demonstrate side-by-side that when everything is bold red 24px, NOTHING stands out—prove higher click clarity via disciplined focal contrast.

## Anti-Patterns
- Center-aligning long multi-line paragraphs or mixing random unaligned margins.
- Putting heavy drop-shadows and thick borders around every single element ('boxitis').
- Using 5 fonts and 6 competing accent colors on one view.

## Worked Example
- **scenario:** Fixing a cluttered KPI card grid.
- **fix:** Removed 6 nested borders and colored card backgrounds; set 8px internal label-to-metric gap vs 24px inter-card gap; bold 28px metric + muted 12px uppercase label -> instant 1-second scannability.

## Auto-Switch Triggers (Load Next Skill When)
- If Applying fundamentals specifically to thumbnails/posters -> load `graphic-design`
- If Translating visual craft into full UI/UX systems -> load `ui-ux-pro-max`

## Verification Checklist
- [ ] Unmistakable 1-2-3 focal hierarchy passes the Squint Test.
- [ ] Consistent 4/8px spacing grid and clean edge alignment throughout.
- [ ] Proximity groups items naturally without redundant box clutter.
- [ ] Typography scale, contrast, and restraint stay disciplined.

---

## Skill: `11-design/design-systems/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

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

---

## Skill: `11-design/figma-workflow/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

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

---

## Skill: `11-design/graphic-design/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# High-Impact Graphic, Thumbnail & Poster Design

## When to Use
- Designing YouTube thumbnails, social banners, posters, flyers, book/podcast covers, or print/digital marketing graphics.

## When Not to Use
- Interactive app/web interfaces (use mobile-app-design or web-design) or raw AI image generation prompts alone (pair with ai-image-prompt-engineering).

## Purpose
Capture attention in under 1 second at tiny mobile scale with crystal-clear focal hierarchy, bold readable typography, and production-accurate export specs.

## Decision Rules
- **If** Designing a YouTube thumbnail or social feed visual -> **Then** Enforce the 1-Second Thumbnail Rule: 1 unmistakable focal subject + <=3-4 high-contrast display words (extending, never duplicating the video title) + clean background separation + verified legibility shrunk down to 120px wide (keep bottom-right timestamp corner clear!).
- **If** Exporting for Digital vs Print -> **Then** Digital = sRGB, exact px dimensions (e.g., 1280x720 YouTube, 1080x1350 IG), crisp PNG/WebP; Print = 300 DPI, CMYK profile, 3mm bleed + inner safe margin, outlined/embedded licensed fonts.
- **If** Overlaying text on photography or AI-generated art -> **Then** Guarantee legibility via clean negative space, subtle dark/light gradient scrim, or crisp contrast separation—NEVER drop thin text over busy high-frequency textures.
- **If** Using photos, icons, illustrations, or fonts -> **Then** Verify commercial license clearance and aspect ratio without stretching/distorting subjects.

## Workflow
1. 1. Lock Format, Exact Dimensions, Platform Safe Zones & 1-Second Message.
2. 2. Establish Dominant Focal Subject + Background Contrast Separation.
3. 3. Set Bold Concise Typography (<=2 font families, strong size contrast, clean alignment).
4. 4. Run Tiny-Scale Test (120px mobile width) + Safe-Zone Check (timestamp/crop overlap).
5. 5. Export Clean Production Files (sRGB digital or 300 DPI CMYK + bleed print) + License Check.

## Output Contract
- **graphic_brief:**
  - Exact Dimensions, Safe Zones & Color Profile
  - Focal Subject & Background Separation Plan
  - Display Text (<=4 words for thumbnails) & Font Pairing
  - Tiny-Scale Legibility & Export Checklist

## Failure Recovery
- **Failure:** Thumbnail looks fine fullscreen on desktop but turns unreadable on mobile feed -> **Recovery:** Zoom subject 40% tighter, blur/darken background, cut text to 2-3 bold words, and boost subject-background luminance contrast.

## Anti-Patterns
- Cramming 15 words and 4 tiny faces onto a YouTube thumbnail.
- Placing critical text under YouTube's bottom-right duration badge or Reels UI overlays.
- Stretching logos/photos non-proportionally or exporting 72 DPI RGB files for commercial print.

## Worked Example
- **scenario:** 1280x720 YouTube documentary thumbnail on Dhaka Muslin.
- **layout:** Left 55%: dramatic warm macro close-up of sheer woven cloth glowing against deep indigo shadow (AI keyframe). Right 40%: clean dark negative space + 3 bold high-contrast words 'THE LOST FABRIC' (bottom-right kept empty for timestamp). Readable at 120px wide.

## Auto-Switch Triggers (Load Next Skill When)
- If Generating the underlying photorealistic focal visual with AI -> load `ai-image-prompt-engineering`
- If Pairing thumbnail concept with high-CTR YouTube titles and metadata -> load `video-thumbnail-title-and-metadata`

## Verification Checklist
- [ ] Passes 120px tiny-scale legibility check with 1 clear focal subject.
- [ ] Platform safe zones (timestamps/crops/bleed) respected.
- [ ] High text-to-background contrast; zero stretched assets.
- [ ] Correct color profile (sRGB vs CMYK 300 DPI) and font/asset licenses verified.

---

## Skill: `11-design/mobile-app-design/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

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

---

## Skill: `11-design/presentation-design/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Executive & Visual Presentation Deck Design

## When to Use
- Designing executive strategy decks, pitch decks, proposals, training talks, or research/data presentations.

## When Not to Use
- Long standalone written reports (use report-writing) or video storyboards (use cinematic-storyboarding-and-shot-list).

## Purpose
Keep audiences focused on your core message—turning every slide into a 5-second visual billboard that supports the speaker rather than competing via dense walls of bullets.

## Decision Rules
- **If** Writing ANY slide title -> **Then** Use an ACTION / CONCLUSION TITLE stating the insight ('Auto-routing cut support wait 42%') instead of a passive topic label ('Support Data').
- **If** Deciding how much text belongs on a live presentation slide vs a read-ahead deck -> **Then** Live talk = max 1 takeaway + 1 crisp visual/chart + <=30 words on slide (put full prose in Speaker Notes); Standalone read-ahead = tight scannable summary boxes + appendix for raw tables.
- **If** Presenting data or charts on a slide -> **Then** Show 1 clean chart per slide with honest zero-baseline bars, direct data labels, highlighted focal bar, clear unit/date/source footer—ZERO decorative 3D pie charts or 4 tiny unreadable graphs.
- **If** Checking room/mobile readability -> **Then** Keep body text >=18-24pt (live) / >=14pt (read-ahead), high contrast, colorblind-safe accents, and test the final exported PDF (not just edit mode).

## Workflow
1. 1. Lock Audience, Desired Decision, Duration & Delivery Mode (Live Talk vs Read-Ahead).
2. 2. Build Story Spine from Action Titles Alone (reading only titles must tell the whole story).
3. 3. Pair Each Slide with 1 Focused Visual (chart, clean diagram, comparison table, or proof image).
4. 4. Move Nuance & Script into Speaker Notes + Backup Appendix Slides.
5. 5. Export PDF & Audit Typography, Contrast, Citations & Final CTA Slide.

## Output Contract
- **deck_blueprint:**
  - Narrative Arc of Action Titles (Slide 1 -> N)
  - Per-Slide Layout (Action Title | Visual Spec | <=30-Word On-Slide Copy | Source | Speaker Notes)
  - Backup Appendix & Export Check

## Failure Recovery
- **Failure:** Stakeholder dumps 15 bullets onto Slide 4 -> **Recovery:** Split into 2 crisp slides OR convert into a clean 3-column visual diagram + move raw text into Speaker Notes/Appendix.

## Anti-Patterns
- Reading 12-bullet teleprompter slides verbatim aloud.
- Topic-only titles ('Q3 Update') with zero takeaway.
- Tiny 9pt tables, 3D charts, or distracting bouncy slide animations.

## Worked Example
- **scenario:** Slide 5 of an ops improvement deck.
- **slide:** Action Title: '3-category intake form cut triage wait 42% with zero new hires' | Visual: Clean 2-bar Before (18h) -> After (10.4h) chart highlighting delta | Footer: Internal ops log Q3-Q4 | Notes: Walk through form fields & next rollout.

## Auto-Switch Triggers (Load Next Skill When)
- If Selecting honest chart types and colorblind-safe palettes -> load `data-visualization`
- If Writing compelling film/series pitch treatments -> load `script-treatment-pitch`

## Verification Checklist
- [ ] Reading slide titles alone tells the full persuasive narrative.
- [ ] Every slide has 1 focal takeaway, generous whitespace, and legible font sizes.
- [ ] Charts are honest, directly labeled, colorblind-safe, and cited with dates.
- [ ] Detailed script lives in Speaker Notes; exported PDF verified.
