---
name: "image-composition-framing-and-style-direction"
description: "Direct intentional frame geometry, aspect-ratio-native compositions (16:9, 9:16, 1:1, 4:5), purposeful negative space for thumbnails/posters, and era/genre-accurate art direction with zero visual drift."
license: "MIT"
---

# Image Composition, Aspect Framing & Visual Style Direction

## When to Use
- Composing cinema keyframes, YouTube thumbnails, vertical Shorts/Reels stills, posters, illustrations, historical scenes, or stylized 2D/3D art.
- Locking a cohesive visual art style across an entire series of images or an AI video project.

## When Not to Use
- Camera motion trajectories over time (use cinematic-camera-movement-and-blocking) or localized hand/face repair (use image-editing-inpainting-upscaling-and-restoration).

## Purpose
Ensure every generated image has gallery-grade visual flow, clean subject separation, platform-safe framing, and rock-solid artistic style consistency.

## Decision Rules
- **If** Target is a YouTube Thumbnail, Poster, or Banner needing overlaid text -> **Then** Compose for NEGATIVE SPACE upfront ('subject on right third facing left, clean dark uncluttered negative space across upper-left third for typography, bottom-right clear for timestamp').
- **If** Generating vertical 9:16 stills for Shorts/Reels vs horizontal 16:9 cinema -> **Then** Compose NATIVELY for exact aspect ratio: 9:16 uses vertical depth and keeps bottom 22% + right 15% free of faces/text for UI overlays; 16:9 uses horizontal leading lines and clean rule-of-thirds headroom.
- **If** Directing a Historical, Period, or Cultural scene (e.g., 18th-century Bengal, 1940s Dhaka) -> **Then** Specify period-accurate materials, architecture, clothing cuts, and light sources (oil lamps/daylight)—explicitly forbid modern anachronisms (wristwatches, plastic bottles, LED bulbs, concrete utility poles).
- **If** Locking a consistent visual style across 10-30 images in one project -> **Then** Define ONE immutable STYLE_LOCK phrase (Medium + Palette + Texture + Light Rule, <=25 words) and append it verbatim to every prompt without swapping synonyms.

## Workflow
1. 1. Lock Aspect Ratio & Safe Zones: Confirm 16:9 / 9:16 / 1:1 / 4:5 and reserve clean zones for UI overlays or text.
2. 2. Choose Deliberate Composition Geometry: Rule of Thirds, Centered Symmetry, Leading Lines, Foreground Depth Framing, Low/High/Dutch angle.
3. 3. Enforce Figure-Ground Separation: Separate subject via luminance contrast, color contrast, rim light, or optical blur.
4. 4. Lock Art Style & Era Rules: Pick exact aesthetic + period authenticity guardrails.
5. 5. Run 1-Second Squint Test: Confirm the eye hits the focal hero immediately and reads the mood effortlessly.

## Output Contract
- **art_direction_block:**
  - Aspect Ratio, Safe Zones & Negative-Space Placement
  - Composition Geometry & Camera Angle Rationale
  - Immutable STYLE_LOCK Phrase (verbatim reuse string)
  - Period / Cultural Authenticity & Anachronism Guardrails

## Failure Recovery
- **Failure:** Subject blends confusingly into a cluttered background -> **Recovery:** Add rim-light separation, lower background contrast/saturation ('softly blurred muted background'), and simplify background elements to 1-2 clean planes.

## Anti-Patterns
- Defaulting to flat centered passport-photo framing on every image.
- Generating a tight 16:9 landscape and brutally chopping faces to force 9:16.
- Swapping style adjectives randomly mid-project ('oil painting' -> '3D render' -> 'concept art').
- Letting modern LED signs, plastic cups, or watches sneak into historical scenes.

## Worked Example
- **scenario:** Immutable STYLE_LOCK + Composition for a 9:16 animated historical Reels series.
- **spec:** 9:16 vertical, subject in upper-middle 55%, darker quiet bottom 25% for Bangla captions. Low-angle framed through misty bamboo archways toward an antique wooden boat. STYLE_LOCK: 'hand-painted watercolor and fine ink linework animation still, warm sepia-gold highlights and deep river indigo shadows, visible cold-press paper grain, gentle poetic realism'.

## Auto-Switch Triggers (Load Next Skill When)
- If Adding detailed thumbnail/poster typography layout rules -> load `graphic-design`
- If Compiling complete 8-slot image generation prompts -> load `ai-image-prompt-engineering`
- If Locking repeatable character/environment sheets across shots -> load `character-sheet-and-visual-identity-lock`

## Verification Checklist
- [ ] Composition is engineered natively for the target aspect ratio and safe zones.
- [ ] Intentional framing geometry and figure-ground contrast direct the eye in <1 second.
- [ ] One concise immutable STYLE_LOCK phrase enforces series-wide consistency.
- [ ] Historical/cultural scenes include explicit era-accuracy and anti-anachronism cues.
