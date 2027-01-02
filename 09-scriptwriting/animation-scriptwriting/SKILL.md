---
name: "animation-scriptwriting"
description: "Write expressive, visual-first scripts for 2D/3D/anime/AI animation leveraging silhouette readability, exaggerated physical acting, concise dialogue, squash-and-stretch comedy/emotion, and production-aware scope."
license: "MIT"
---

# Animation & Stylized Visual Scriptwriting

## When to Use
- Scripting 2D/3D animated shorts, anime episodes, explainer animations, or stylized AI-animated stories.
- Adapting wordy live-action ideas into visual-first animated storytelling.

## When Not to Use
- Live-action multi-cam sitcoms or photoreal documentary scripts (use comedy-writing or documentary-scriptwriting).

## Purpose
Exploit what animation does uniquely well—pure visual acting, expressive silhouettes, imaginative worlds, and impossible transitions—while keeping asset/crowd counts production-feasible.

## Decision Rules
- **If** A scene relies on 10 lines of talking-head dialogue to explain an emotion or gag -> **Then** Cut 60% of the dialogue and replace with pure VISUAL ACTING (posture, silhouette, eye-darts, prop reactions, stylized exaggeration).
- **If** Designing scenes for indie, 2D/3D, or AI-animated production -> **Then** Enforce ASSET DISCIPLINE: minimize unique locations, crowd counts, and costume swaps unless dramatically vital—every new asset multiplies consistency cost.
- **If** Pacing visual gags or dramatic beats -> **Then** Build clear ANTICIPATION -> ACTION -> REACTION/BEAT timing cues directly into action lines so storyboarders and animators feel exact rhythm.
- **If** Choosing animation genre tone -> **Then** Match visual physics strictly to genre rules (grounded anime weight vs elastic cartoon squash-and-stretch vs sleek stylized explainer)—never mix conflicting physics randomly.

## Workflow
1. 1. Lock Visual Style, Target Age/Audience & Runtime Budget.
2. 2. Design Visual-First Beats: Confirm the story still reads clearly on MUTE.
3. 3. Control Asset & Character Scope: Track recurring locations, core cast, and key props cleanly.
4. 4. Write Crisp Visual Action + Lean Dialogue with clear comedic/emotional beat pauses.
5. 5. Prepare Storyboard/Visual-Bible Handoff notes (expressions, key visual gags, transitions).

## Output Contract
- **animation_script_pack:**
  - Visual Style, Physics Rules & Asset Count Summary
  - Mute-Test Verified Beat Sheet
  - Animation Script with Visual Acting & Timing Cues

## Failure Recovery
- **Failure:** Script accidentally calls for 12 locations and a 500-person battle in a 2-minute indie/AI short -> **Recovery:** Consolidate to 2-3 iconic high-impact locations and tell the scale through tight foreground character silhouettes, sound design, and smart framing.

## Anti-Patterns
- Writing radio plays (nonstop talking heads) that waste the animated medium.
- Ignoring production/asset scope with dozens of throwaway locations and crowds.
- Writing unfilmable internal thoughts ('he remembers his childhood philosophy') instead of visualizable behavior.

## Worked Example
- **scenario:** Visual-first animated beat for a shy robot trying to return a lost scarf.
- **beat:** TINY-BOT approaches the girl. Stops three feet short. Extends the scarf. Pulls it back. Extends it again—its chest indicator blinks rapid yellow. Drops the scarf neatly on her shoe, spins 180 degrees, and rolls straight into a potted fern.

## Auto-Switch Triggers (Load Next Skill When)
- If Creating multi-angle turnaround & expression sheets for animated characters -> load `character-sheet-and-visual-identity-lock`
- If Translating animated beats into shot-by-shot storyboards -> load `cinematic-storyboarding-and-shot-list`

## Verification Checklist
- [ ] Core story and emotions remain legible even with sound muted.
- [ ] Dialogue is lean; physical acting and visual gags carry the heavy lifting.
- [ ] Location, cast, and prop counts stay disciplined and production-feasible.
- [ ] Visual physics match the locked animation style consistently.
