---
name: "video-generation-failure-recovery"
description: "Stop wasting credits on blind identical retries—diagnose the exact failure mode (Morphing, Anatomy, Physics, Drift, Frozen Clip, Bad Camera, Flicker) and execute a targeted Root-Cause Fix Matrix with a hard 3-strike circuit breaker."
license: "MIT"
---

# AI Video Generation Failure Recovery & Retry Intelligence

## When to Use
- Whenever an AI video clip fails Video QA (melting face, rubber limbs, frozen motion, erratic camera orbit, wardrobe drift, or broken physics).
- Rescuing a stalled shot cheaply through surgical trims, method pivots, or smart editorial fallbacks.

## When Not to Use
- First-attempt prompt compilation before any failure has occurred (use cinematic-video-prompt-compiler).

## Purpose
Turn failed AI video renders into fast, surgical recoveries—changing the exact diagnosed lever on every retry and switching to high-craft editorial fallbacks automatically at Strike 3.

## Decision Rules
- **If** A video generation fails QA on Attempt 1 -> **Then** FORBID clicking 'Regenerate' with the exact same prompt and settings! FIRST classify the exact Failure Mode from the 7-Class Diagnostic Matrix, then mutate ONLY the targeted root-cause lever on Attempt 2.
- **If** Applying the 7-Class Root-Cause Fix Matrix -> **Then** (1) Late-Frame Morphing (0-3s good, 3.5-5s melts) -> TRIM cleanly at 3.0s if duration works, else lower motion strength or add matching End Keyframe; (2) Identity/Wardrobe Drift -> switch T2V to locked Image-First I2V anchored on Visual Bible plate; (3) Frozen / Barely Moving -> strengthen concrete physical action verb + add clean camera dolly/parallax; (4) Crazy Camera Orbit/Shake -> remove compound camera words and lock to ONE explicit slow move or static tripod; (5) Broken Hands/Feet/Physics -> reframe waist-up/silhouette/insert or split complex action into two 2.5s cuts; (6) Lighting/Exposure Flicker -> add 'locked manual exposure, steady lighting' or deflicker in post; (7) Bad Text/Logo -> blank-inpaint keyframe and overlay crisp vector graphics in post.
- **If** Same shot still fails after 3 targeted diagnostic attempts (3-Strike Circuit Breaker) -> **Then** HALT generation on that approach immediately—execute one of 3 **Zero-Waste Fallbacks**: (A) Switch to a different video model capability class via `ai-image-and-video-model-adapter`, (B) Replace with a perfected 4K Keyframe Still + smooth FFmpeg Ken-Burns + atmospheric sound design (0% morphing!), or (C) Re-stage via an editorial cutaway/reaction/insert shot that tells the beat even better.
- **If** Logging every retry -> **Then** Record `Attempt # | Exact Failure Mode | Specific Lever Changed | Outcome` so neither human nor AI repeats a failed dead-end.

## Workflow
1. 1. Inspect & Salvage First: Before spending 1 extra credit, check if trimming 0.5-1.5s off head/tail or applying mild post-deflicker/crop salvages the clip cleanly.
2. 2. Classify Exact Failure Mode: Tag strictly (Morphing | Identity Drift | Frozen | Erratic Camera | Anatomy/Physics | Flicker | Text).
3. 3. Execute Targeted Lever Change (Strike 2): Mutate method/framing/motion-strength/keyframe—NEVER identical re-roll.
4. 4. Escalate or Switch Model (Strike 3): Anchor Start+End keyframes OR switch model family via `ai-image-and-video-model-adapter`.
5. 5. Trip 3-Strike Circuit Breaker -> Editorial Fallback: Convert to perfected 4K Ken-Burns Still, silhouette insert, or OTS reaction cutaway so production finishes on budget.

## Output Contract
- **failure_recovery_log:**
  - Shot ID & Strike Counter (`1/3` | `2/3` | `3/3 — BREAKER TRIPPED`)
  - Exact Diagnosed Failure Mode & Salvage-by-Trim Check
  - Exact Lever Changed (Prompt / Keyframe / Framing / Motion Strength / Model Switch)
  - Fallback Plan if Next Attempt Fails (4K Ken-Burns Still or Cutaway Insert)

## Failure Recovery
- **Failure:** Entire scene concept keeps failing across multiple models because the shot asks for an impossible physical sequence -> **Recovery:** Escalate back to `cinematic-storyboarding-and-shot-list` to re-block the beat into 2-3 simple, emotionally sharper shots rather than fighting model limits.

## Anti-Patterns
- Clicking Regenerate 10 times with the exact same prompt and draining the entire month's credits on one shot.
- Throwing away a gorgeous 5-second clip because second 4.6 morphed slightly when the edit only needed 3.2 seconds.
- Forcing broken AI video into the final timeline when a crisp 4K animated still + rich sound design looks 5x more cinematic.
- Changing 6 variables randomly at once so you never learn what fixed or broke the render.

## Worked Example
- **scenario:** 3-Strike Recovery on Shot S04-SH02 (Hero walking briskly down wet alley while reading a paper note).
- **recovery:**
  - Strike 1 (T2V): Feet slide weirdly, note turns into unreadable alien glyphs -> Diagnosed: Anatomy/Physics + Text fail.
  - Strike 2 (Method Pivot -> I2V): Reframed chest-up (hides feet!), locked crisp keyframe of hero holding blank folded paper, motion-only slow tracking prompt -> Clean 3.8s core, slight hand glitch at 4.3s.
  - Resolution: Salvaged clean 0.2s-3.6s core + cut to crisp post-production insert of legible note text -> PASS on Strike 2 without wasting Strike 3!

## Auto-Switch Triggers (Load Next Skill When)
- If Switching to an alternate video model family or local stack -> load `ai-image-and-video-model-adapter`
- If Fixing the underlying keyframe plate before retrying I2V -> load `image-editing-inpainting-upscaling-and-restoration`
- If Re-running full QA Gate after recovery clip renders -> load `video-qa-defect-detection-and-delivery-gate`

## Verification Checklist
- [ ] Salvage-by-trim / post-fix was checked BEFORE spending new generation credits.
- [ ] Exact failure mode was classified and a specific diagnosed lever was changed (no blind re-rolls).
- [ ] Hard 3-strike circuit breaker protected budget with clean 4K still or cutaway fallback.
- [ ] Recovery log documents tried dead-ends cleanly.
