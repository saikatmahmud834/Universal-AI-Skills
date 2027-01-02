---
name: "image-to-video-and-keyframe-animation"
description: "Animate approved high-res keyframes into cinematic video clips while locking facial identity, wardrobe, and architecture via First-Frame I2V, Start+End Keyframe Interpolation, and motion-strength tuning."
license: "MIT"
---

# Image-to-Video (I2V) & Start/End-Frame Animation

## When to Use
- Animating locked Character/Location/Storyboard keyframes (primary recommended workflow for consistent AI cinema and documentaries).
- Directing exact transitions or choreographed movements using First-Frame + Last-Frame keyframe bridges.

## When Not to Use
- Unanchored atmospheric B-roll with no locked character/location plate (use text-to-video-and-multi-shot-continuity).

## Purpose
Preserve 100% of Pillar 01 still-image perfection while unlocking fluid, drift-free cinema motion.

## Decision Rules
- **If** Feeding ANY image into an I2V generator -> **Then** Enforce Approved-Plate Precondition: image MUST have passed image-quality-audit-and-regeneration-recovery (clean fingers/eyes, zero plastic texture, exact aspect ratio 16:9 or 9:16).
- **If** Shot needs exact start pose/framing AND exact end pose/framing -> **Then** Use First-Frame + Last-Frame Keyframe Interpolation (generate matching start & end stills from the same Visual Bible plate with identical light/wardrobe, then interpolate over 4-5s).
- **If** Tuning motion intensity on I2V models -> **Then** Close-Up Faces -> LOW-MODERATE motion (protects identity); Medium Tracking -> MODERATE motion; Wide Landscapes/Weather -> MODERATE-HIGH motion.
- **If** Animating a character head/face -> **Then** Avoid forcing a 180-degree back-to-front turn in one clip (invents a stranger's face)—start from a 3/4 or front-visible keyframe.

## Workflow
1. 1. Verify Input Plate(s): Confirm 16:9/9:16 aspect match, >=1080p/2K resolution, _APPROVED QA status, and matching lighting if using Start+End pairs.
2. 2. Select I2V Strategy: First-Frame (open motion) vs Start+End Interpolation (controlled transition) vs Reference-Guided I2V.
3. 3. Compile Motion-Only Prompt via cinematic-video-prompt-compiler.
4. 4. Inspect Output Frame-by-Frame: Check full-speed playback AND final 3.5-5s frames where morphing usually starts.
5. 5. Trim & Archive: Trim degraded start/end tail frames in editing and mark _APPROVED.

## Output Contract
- **i2v_run_sheet:**
  - Shot ID | Strategy (First-Frame | Start+End | Ref-Guided) | Input Plate Path(s)
  - Motion-Only Prompt + Motion/Camera Settings
  - End-Frame Drift Verdict (PASS | TRIM | RETRY)

## Failure Recovery
- **Failure:** Face stays locked 0-3.2s then begins melting in 3.5-5.0s -> **Recovery:** If 3.0s fits the edit cut, KEEP and trim cleanly at 3.2s instead of wasting credits; otherwise lower motion strength or add a matching End Keyframe.

## Anti-Patterns
- Revealing an unseen face from behind inside one unanchored I2V shot.
- Interpolating Start and End frames with mismatched lighting direction or wardrobe.
- Setting maximum motion strength on tight facial close-ups.
- Animating defective 6-fingered or un-audited keyframes.

## Worked Example
- **scenario:** Start+End Keyframe Interpolation revealing Bengal muslin inside a wooden chest.
- **setup:** Start Frame: Hands resting on closed carved teak box (left sunlight). End Frame: Exact same angle/light with lid open revealing glowing white muslin. Prompt (5s): 'Slow steady camera hold. Weathered hands smoothly lift the teak lid open revealing folded white muslin glowing softly in warm left sunlight, fine dust motes rising.'

## Auto-Switch Triggers (Load Next Skill When)
- If Repairing keyframe defects before animating -> load `image-editing-inpainting-upscaling-and-restoration`
- If Extending clips beyond 5s via last-frame extraction -> load `text-to-video-and-multi-shot-continuity`
- If Diagnosing morphing or frozen I2V clips -> load `video-generation-failure-recovery`

## Verification Checklist
- [ ] Input keyframe(s) passed Image QA and match target aspect ratio.
- [ ] Start+End frame pairs share identical light direction, angle, and wardrobe.
- [ ] Prompt describes motion/camera/atmosphere without repeating static pixels.
- [ ] Final seconds (3s-5s) inspected explicitly for identity or background drift.
