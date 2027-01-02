---
name: "cinematic-lighting-color-and-atmosphere"
description: "Design scene-by-scene film color scripts, physically motivated flicker-free lighting, and living atmospheric depth (mist, dust motes, rain, practical glow) that make AI video sequences feel like theatrical cinema."
license: "MIT"
---

# Cinematic Lighting, Color Scripts & Atmospheric Depth

## When to Use
- Planning the lighting mood, color palette progression (Color Script), and living atmospheric cues across scenes of an AI video or short film.
- Preventing lighting jumps, exposure flickering, or sterile flat CGI atmosphere between consecutive video shots.

## When Not to Use
- Post-production LUT/color-matching adjustments across already-rendered clips (use cinematic-color-grading-and-shot-matching).

## Purpose
Use light, shadow contrast, color evolution, and subtle air texture to steer viewer emotion unconsciously while locking physical light stability across every shot of a scene.

## Decision Rules
- **If** Designing color across a full short film, documentary, or YouTube story -> **Then** Build a 3-to-4 beat **Color Script** mapping emotional shifts (e.g., Act 1: warm amber nostalgia -> Act 2: desaturated cool slate tension -> Climax: stark high-contrast chiaroscuro + single practical warm accent -> Resolution: soft natural dawn gold)—never stay monotonously one tint OR shift colors chaotically.
- **If** Preventing AI video exposure flicker and lighting jumps during motion -> **Then** Lock ONE stable motivated light direction and exposure per scene (`consistent steady warm tungsten overhead practical key, stable exposure, zero lighting flicker`)—AVOID rapid strobing lights, lightning flashes, or wild neon shifts unless intentionally isolated to a 1-2s cut.
- **If** Making static or slow AI video shots feel genuinely alive and theatrical -> **Then** Layer subtle **Living Atmosphere** (slowly drifting dust motes in a sunbeam, gentle rising tea steam, fine rain streaks catching backlight, subtle curtain/foliage breeze)—atmospheric micro-motion sells realism 10x better than exaggerated character gestures.
- **If** Balancing light contrast for dark/night scenes in AI video -> **Then** Always anchor dark scenes with at least ONE motivated practical highlight (lantern, streetlamp, monitor glow, moonlit wet reflection) so shadow detail stays rich instead of crushing into muddy noisy black.

## Workflow
1. 1. Author Project Color Script: Lock dominant + accent color palettes for each Act/Chapter matching the emotional arc.
2. 2. Lock Per-Scene Lighting Rig: Define Key Direction, Hard/Soft Quality, Shadow Contrast Ratio (Low-Key moody vs High-Key clean), Practical Sources, and Exposure Stability.
3. 3. Add Living Atmospheric Cues: Assign 1-2 subtle physical air/weather textures matching the environment (dust, mist, rain, heat shimmer, embers).
4. 4. Sync with Visual Bible: Record exact lighting/atmosphere strings per Scene inside `visual-bible-and-continuity-lock` so Keyframe Images and Video Prompts inherit identical look.
5. 5. Pre-Check Post-Grade Compatibility: Leave clean highlight/shadow headroom (avoid baked extreme oversaturation or crushed blacks so post color-matching works cleanly).

## Output Contract
- **color_lighting_script:**
  - Act-by-Act Color Script (Emotional Beat | Dominant Hue | Accent | Contrast Ratio)
  - Per-Scene Motivated Lighting Lock (Key Side | Practical Sources | Exposure Stability Cue)
  - Living Atmosphere Layer (1-2 Subtle Micro-Motion Cues per Scene)

## Failure Recovery
- **Failure:** Rendered AI video clip pumps brightness/flickers mid-shot when camera pans across a window -> **Recovery:** Anchor prompt with 'locked manual exposure, steady consistent lighting throughout clip', reduce camera pan angle away from direct glare, or stabilize mild exposure flicker in post grading.

## Anti-Patterns
- Applying cliché hyper-saturated cyan-and-orange neon lighting to every genre including grounded documentaries.
- Crushing night scenes into pitch-black darkness with zero motivated rim or practical separation.
- Changing sun direction or daylight-to-night mood accidentally between two shots of the same 30-second scene.
- Overdoing thick artificial fog until faces turn washed-out and gray.

## Worked Example
- **scenario:** 3-Act Color & Atmosphere Script for a 3-minute historical documentary.
- **script:**
  - Act 1 (Golden Heritage): Warm sunlit ivory & golden ochre; directional late-afternoon slatted-window key; drifting cotton dust motes.
  - Act 2 (Colonial Decline): Muted cool monsoon slate & wet charcoal; overcast diffused gray sky + lone warm oil-lantern practical; fine diagonal rain mist.
  - Act 3 (Modern Revival): Crisp natural morning daylight with clean terracotta & warm white balance; soft open-courtyard bounce.

## Auto-Switch Triggers (Load Next Skill When)
- If Matching color and exposure across rendered clips in post-production -> load `cinematic-color-grading-and-shot-matching`
- If Locking per-scene lighting inside the Master Visual Bible -> load `visual-bible-and-continuity-lock`
- If Compiling lighting and atmosphere into still keyframes first -> load `photorealism-optics-and-studio-lighting`

## Verification Checklist
- [ ] Project Color Script evolves intentionally with the story's emotional arc.
- [ ] Every scene locks consistent motivated light direction, contrast, and steady exposure.
- [ ] Subtle living atmospheric elements add natural realism without washing out faces.
- [ ] Highlights and shadows preserve clean headroom for post-production color matching.
