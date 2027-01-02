---
name: "cinematic-video-prompt-compiler"
description: "Compile storyboard rows into precision temporal video prompts structured around Single Clear Motion, Camera Trajectory, 0s->5s Progression, Secondary Environmental Motion, and Stability Constraints."
license: "MIT"
---

# Cinematic Video Prompt Compiler (Temporal Shot Engine)

## When to Use
- Converting approved Storyboard rows and Visual Bible locks into ready-to-run prompts for AI video models (I2V, T2V, Start/End-Frame).
- Rewriting vague static video prompts that produce frozen slideshows or chaotic morphing.

## When Not to Use
- Generating still keyframe images before animating (use ai-image-prompt-engineering).

## Purpose
Turn story beats into unambiguous physical-motion blueprints that video models render with smooth temporal coherence, crisp camera control, and zero identity drift.

## Decision Rules
- **If** Compiling an Image-to-Video (I2V) prompt from a locked Keyframe Image -> **Then** OBEY THE GOLDEN I2V RULE: never waste 100 words re-describing static clothes or room details already visible in the keyframe—focus 85% strictly on (1) Subject Motion, (2) Single Camera Move + Speed, (3) 0s->5s Progression, (4) Subtle Secondary Motion.
- **If** Compiling a Text-to-Video (T2V) prompt with NO starting image -> **Then** Fill all 6 slots: Shot Size & Camera Move, Verbatim Bible Subject/Environment, Single Clear Action, 0s->5s Beat, Lighting/Style Lock, and Physics/Stability Constraints.
- **If** A shot prompt packs 2-3 sequential plot events into one 5-second clip -> **Then** STRIP to ONE continuous physical action + subtle micro-reaction to avoid melting morphs.
- **If** Specifying tempo and motion realism -> **Then** Use explicit physical tempo phrases ('slowly raises', 'steady unhurried stride', 'subtle blink and breathing') + 'natural physical weight, locked facial identity, smooth 24fps cinematic motion'.

## Workflow
1. 1. Pull Shot Inputs: Read Shot ID, Duration (4-5s), Mode (I2V/T2V/START-END), Camera Move, and Visual Bible locks.
2. 2. Isolate ONE Core Motion: Define Start State -> Mid-Clip Motion -> End State across 4-5s.
3. 3. Layer Secondary Motion: Add 1-2 micro-motions (hair breeze, drifting dust, flickering lamp, steam) so clips feel alive.
4. 4. Lock Camera & Stability Cues: State single clean camera move + speed + steady exposure constraint.
5. 5. Adapt Dialect: Format cleanly for the target model via ai-image-and-video-model-adapter (45-95 crisp words).

## Output Contract
- **compiled_video_prompt_card:**
  - Shot ID | Mode (I2V / T2V / START-END) | Duration (4-5s) | Input Plate Path
  - Compiled Ready-to-Paste Video Prompt (45-95 crisp words)
  - Temporal Beat Breakdown (0s -> 2.5s -> 5s)
  - Model Params / Negative Constraints

## Failure Recovery
- **Failure:** Video output stays nearly frozen like a slightly breathing JPEG -> **Recovery:** Increase explicit physical verb energy ('turns head deliberately toward window and exhales visibly'), add camera parallax, or raise motion strength slightly.

## Anti-Patterns
- Pasting a 140-word static image prompt verbatim into I2V with zero motion verbs.
- Writing unfilmable inner thoughts ('she realizes her mistake') instead of visible facial/body motion.
- Using negative phrasing ('do not morph, no shake') inside positive-only prompt boxes.
- Cramming 3 camera moves and 3 story events into one 5s clip.

## Worked Example
- **scenario:** Compiling S01-SH01 I2V prompt from KF_S01_SH01_APPROVED.png.
- **prompt:** Very slow smooth dolly push-in toward the elderly weaver. His weathered hands gently draw fine white cotton thread across the bamboo loom shuttle with steady precision. Subtle blinking and quiet focus in his eyes. Fine cotton dust motes drift lazily through the warm left-window sunbeam. Steady consistent lighting, authentic 24fps cinematic motion, locked facial identity and wardrobe.

## Auto-Switch Triggers (Load Next Skill When)
- If Tuning I2V motion strength and Start/End keyframe locking -> load `image-to-video-and-keyframe-animation`
- If Adapting prompt dialect to a specific video model -> load `ai-image-and-video-model-adapter`
- If Diagnosing and fixing failed video clips -> load `video-generation-failure-recovery`

## Verification Checklist
- [ ] I2V prompts focus on motion/camera/atmosphere rather than static description.
- [ ] Max ONE clear physical action and ONE motivated camera move per 4-5s clip.
- [ ] Explicit 0s->5s progression and subtle secondary ambient motion included.
- [ ] Zero buzzword spam, inner-thought prose, or contradictory physics.
