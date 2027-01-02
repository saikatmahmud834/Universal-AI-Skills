---
name: "cinematic-storyboarding-and-shot-list"
description: "Translate AV scripts or screenplays into numbered, director-grade Storyboards and Shot Lists locking Shot IDs, 3-5.5s clip durations, shot sizes, angles, keyframe dependencies, Visual Bible references, and planned edit transitions."
license: "MIT"
---

# Cinematic Storyboarding & Shot-List Pre-Visualization

## When to Use
- Pre-visualizing a scene or complete video right after AV script/screenplay lock—BEFORE generating keyframes or video clips.
- Ensuring visual rhythm, shot-size variety, clean cuts, and exact reference-asset dependencies across every shot.

## When Not to Use
- Writing final diffusion model syntax strings (use ai-image-prompt-engineering and cinematic-video-prompt-compiler after shot list lock).

## Purpose
Give the production a crystal-clear visual blueprint where every shot has a dramatic purpose, readable framing progression, and traceable asset links.

## Decision Rules
- **If** Breaking a scene into consecutive shots -> **Then** Enforce SHOT-SIZE VARIETY: never stack 4 identical Medium Shots—alternate intentionally across EWS/WS (space) -> MS/OTS (interaction) -> MCU/CU (emotion) -> ECU/Insert (detail/tension).
- **If** Assigning duration to each AI video shot -> **Then** Keep each discrete generated shot inside the 3.0s to 5.5s AI coherence sweet spot (split any 10s beat into 2 complementary angles or a shot + reaction insert).
- **If** Linking shots to upstream Visual Bible & Keyframes -> **Then** Every row MUST specify: Shot ID, Asset Tier (HERO-I2V / STILL-KB / GFX), Bible Refs (CHAR_ID, LOC_ID, PROP_ID), Keyframe File ID, and ONE Clear Action.
- **If** Planning transitions between shots -> **Then** Default to crisp STRAIGHT CUTS and J/L audio overlaps; reserve Match Cuts, Whip Pans, or Dissolves strictly for intentional time/space/thematic shifts.

## Workflow
1. 1. Assign Stable Shot IDs (S01-SH01, S01-SH02...) matching AV Script timecodes 1-to-1.
2. 2. Design Coverage & Rhythm: Choose Shot Size, Camera Angle/Height, and Emotional Purpose per shot.
3. 3. Lock Single Action & Reference Links: 1 physical motion per shot + exact Visual Bible IDs + Keyframe ID.
4. 4. Plan Cuts & Continuity: Note screen direction, eyeline match, and planned cut type (Straight / Match / J-Cut).
5. 5. Audit vs Shot Budget: Confirm total count fits budget and zero repetitive flat runs exist.

## Output Contract
- **master_shot_list_columns:**
  - Shot ID & Timecode / Duration (3-5.5s)
  - Asset Tier (HERO-I2V | 4K-STILL-KB | MOTION-GFX | ARCHIVAL)
  - Shot Size, Angle & Camera Movement Intent
  - Bible Refs (CHAR / LOC / PROP) & Keyframe ID (KF_S01_SH01)
  - Single Clear Visual Action + Planned Edit Transition + Audio Beat

## Failure Recovery
- **Failure:** Script asks for a complex 12s continuous sequence (enter, open safe, read letter, turn to guard) -> **Recovery:** Break into three 4s shots: WS enters & kneels -> ECU hands crack dial & lift letter -> MCU freezes as shadow falls across door (3x better cinema, 5x higher AI reliability).

## Anti-Patterns
- Cramming 4 sequential actions into one 5-second AI video shot.
- Repeating eye-level Medium Shots across 8 consecutive cuts.
- Omitting Visual Bible IDs or Keyframe links from the shot list.
- Spamming gimmicky dissolves and wipes between normal cuts.

## Worked Example
- **scenario:** 3-shot storyboard progression for a 13-second dramatic discovery.
- **shots:**
  - S02-SH01 (4.5s) | HERO-I2V | WS Low-Angle | Refs: CHAR_01, LOC_02 | KF_S02_SH01 | Slow push-in as Maya enters dark archive aisle with flashlight | Cut: J-Cut guard footsteps.
  - S02-SH02 (4.0s) | HERO-I2V | ECU Insert | Refs: PROP_02 | KF_S02_SH02 | Static macro: gloved fingers slide cracked drive into terminal | Cut: Hard cut on beep.
  - S02-SH03 (4.5s) | 4K-STILL-KB | CU Eye-Level | Refs: CHAR_01 | KF_S02_SH03 | Slow 4% push-in on Maya's eyes freezing in shock | Cut: Smash cut to black.

## Auto-Switch Triggers (Load Next Skill When)
- If Specifying exact camera trajectory and 180-degree blocking -> load `cinematic-camera-movement-and-blocking`
- If Designing scene lighting mood and color scripts -> load `cinematic-lighting-color-and-atmosphere`
- If Generating locked keyframe stills from the shot table -> load `ai-image-prompt-engineering`

## Verification Checklist
- [ ] Every shot carries stable ID, 3-5.5s duration, Asset Tier, Bible Refs, and Keyframe ID.
- [ ] Shot sizes and angles vary intentionally for cinematic rhythm.
- [ ] Each generated shot focuses on ONE clear filmable action.
- [ ] Total count aligns cleanly with approved Shot Budget.
