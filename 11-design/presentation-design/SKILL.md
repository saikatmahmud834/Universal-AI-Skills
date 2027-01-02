---
name: "presentation-design"
description: "Design crisp, persuasive slide decks with 1 takeaway per slide, conclusion-led action titles, honest readable charts, high-contrast legibility, and detailed narration cleanly moved into speaker notes."
license: "MIT"
---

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
