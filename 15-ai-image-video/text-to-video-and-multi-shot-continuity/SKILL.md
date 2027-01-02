---
name: "text-to-video-and-multi-shot-continuity"
description: "Select T2V vs I2V intentionally, chain continuous shots beyond 5s via FFmpeg last-frame extraction and cleanup without generational blur decay, and coordinate multi-shot native sequences."
license: "MIT"
---

# Text-to-Video (T2V) & Multi-Shot Chaining Continuity

## When to Use
- Generating pure atmospheric/nature/abstract B-roll via Text-to-Video (T2V) or extending an action cleanly across 2+ chained clips.
- Orchestrating native multi-shot video models while preventing color shift, softening, and continuity breaks.

## When Not to Use
- Character-centric hero scenes where locked faces/wardrobe are required (use image-to-video-and-keyframe-animation first).

## Purpose
Avoid generational mush when extending clips and choose the right generation strategy (T2V vs I2V vs Multi-Shot) per shot for crisp continuity.

## Decision Rules
- **If** Deciding between T2V and Image-First I2V for a shot -> **Then** Use T2V ONLY for pure environment/weather/abstract shots with zero locked recurring characters; default to Image-First I2V for ANY shot containing a Visual Bible character, hero prop, or exact architecture.
- **If** Extending a clip past 5s via Last-Frame Extraction chaining -> **Then** NEVER feed a blurry/smeared final frame straight into I2V—extract the sharpest clean frame from the last 0.5s (ffmpeg -sseof -0.4 -i clip1.mp4 -frames:v 1), inspect/clean any warp first, THEN chain Clip 2; cap chains at 2-3 hops max before cutting to a fresh angle.
- **If** Using a native Multi-Shot video generator -> **Then** Separate shots cleanly with explicit timestamps ([0s-2.5s] Wide... [2.5s-5s] Cut to CU...), limit to 2-3 related angles in one location, and anchor shared Bible tokens.
- **If** Chained Clip 2 shows brightness/color shift at splice frame -> **Then** Match exposure/grade in post (cinematic-color-grading-and-shot-matching) or hide unavoidable seams behind a rhythmic action cut.

## Workflow
1. 1. Route Strategy: Tag each shot T2V (unanchored B-roll) | Native Multi-Shot | Last-Frame I2V Chain.
2. 2. Anchor T2V Prompts: Include all 6 prompt slots (framing, Bible subject/env, single motion, 0-5s beat, lighting/style lock, stability cues).
3. 3. Execute Clean Frame-Chaining: Extract sharp tail frame via FFmpeg -> repair/sharpen if softened -> animate Clip 2 preserving exact camera direction vector.
4. 4. Audit Seam Frame: Scrub across Clip1->Clip2 join at 100% zoom for luminance pop, direction reversal, or blur.

## Output Contract
- **multi_shot_plan:**
  - Strategy Choice (T2V | Multi-Shot | Last-Frame Chain) + Rationale
  - FFmpeg Last-Frame Extraction & Pre-Chain Cleanup Command
  - Compiled Shot Prompts with continuous motion vector & seam audit

## Failure Recovery
- **Failure:** 3-hop chained sequence looks muddy/soft by Hop 3 -> **Recovery:** Cut cleanly at Hop 1 or Hop 2 to a fresh camera angle (insert/reverse CU) generated from a crisp untouched 4K keyframe instead of chaining endlessly.

## Anti-Patterns
- Using T2V for recurring protagonist scenes and wondering why faces change every clip.
- Chaining 6 sequential last-frame generations until pixels turn to watercolor mush.
- Extracting a motion-blurred tail frame to start the next I2V shot.
- Reversing camera pan direction abruptly across a continuous splice.

## Worked Example
- **scenario:** Clean 8-second continuous river-boat tracking extension (2-hop FFmpeg chain).
- **commands:**
  - 1. Generate 4.5s Clip 1 (I2V from 4K boat keyframe): steady right-to-left riverbank pan.
  - 2. Extract sharp tail frame: ffmpeg -sseof -0.25 -i S01_SH01_v1.mp4 -frames:v 1 -q:v 2 S01_SH01_tail.png.
  - 3. Audit tail frame -> generate 4.5s Clip 2 I2V continuing the exact right-to-left speed -> cut cleanly at overlap.

## Auto-Switch Triggers (Load Next Skill When)
- If Fixing tail-frame softness before chaining -> load `image-editing-inpainting-upscaling-and-restoration`
- If Matching color shift across chained splices -> load `cinematic-color-grading-and-shot-matching`
- If Choosing editorial J/L cuts over forced continuous chaining -> load `ai-video-editing-and-pacing`

## Verification Checklist
- [ ] T2V is reserved for shots without locked recurring protagonist identity.
- [ ] Last-frame chains extract sharp clean frames and cap at 2-3 hops.
- [ ] Camera motion direction and lighting stay continuous across splices.
- [ ] Native multi-shot prompts use clear timestamped cuts in one coherent scene.
