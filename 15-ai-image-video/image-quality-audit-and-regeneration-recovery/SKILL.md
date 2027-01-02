---
name: "image-quality-audit-and-regeneration-recovery"
description: "Enforce a strict 7-point visual QA gate before approving any AI image or video keyframe—detecting anatomy, physics, realism, text, background, and identity defects and routing failures through a 3-strike root-cause retry matrix."
license: "MIT"
---

# Image Quality Audit Gate & Retry Recovery Matrix

## When to Use
- Mandatory QA Gate after generating ANY standalone AI image, thumbnail, character sheet, or video keyframe—BEFORE delivering or feeding into Image-to-Video.
- Diagnosing WHY a generation failed and choosing the cheapest targeted fix instead of blind retries.

## When Not to Use
- Auditing temporal video flicker, motion morphing, or audio sync across rendered video clips (use video-qa-defect-detection-and-delivery-gate).

## Purpose
Stop defective, plastic, or off-brand AI images from leaking into deliverables or poisoning downstream video generation—while cutting wasted credits via root-cause retry intelligence.

## Decision Rules
- **If** Auditing ANY generated image before approval -> **Then** Run the Mandatory 7-Point Defect Sweep at 100% zoom: (1) Anatomy (5 fingers, natural limbs, aligned pupils, teeth), (2) Physics & Light (consistent shadow angles, grounded contact shadows, reflections), (3) Anti-Plastic Realism (pores/fabric/grain), (4) Text & Signage (zero alien glyphs), (5) Background Integrity (no melted faces/extra limbs), (6) Identity & Style Lock vs Visual Bible, (7) Composition & Safe Zones.
- **If** Image FAILS only 1-2 localized spots while framing/identity/lighting PASS -> **Then** Route to SURGICAL INPAINT via image-editing-inpainting-upscaling-and-restoration—never discard and re-roll blindly.
- **If** Image FAILS fundamentally (wrong face, broken composition, plastic skin) -> **Then** Diagnose root cause and change ONE targeted lever per retry: Plastic look -> strip buzzwords + add candid optics; Identity drift -> raise reference weight / use neutral turnaround; Prompt bleed -> shorten & separate spatial planes.
- **If** Same shot fails 3 targeted attempts (3-Strike Circuit Breaker) -> **Then** STOP burning credits—switch model family, simplify staging (fewer hands/subjects), or choose a cleaner angle.

## Workflow
1. 1. Inspect at Two Zooms: Thumbnail zoom (10-15% silhouette/clarity) + 100% pixel zoom (eyes, hands, teeth, text, background limbs).
2. 2. Score All 7 QA Pillars: Tag each PASS | MINOR FIX (Inpaint) | CRITICAL FAIL (Regenerate).
3. 3. Issue Clear Verdict: APPROVE | SURGICAL INPAINT | REGENERATE WITH DIAGNOSIS.
4. 4. Apply Root-Cause Retry Matrix (if failed): Change specific diagnosed lever—never spam identical prompts.
5. 5. Tag Approved Master: Save as _APPROVED_vN.png so downstream I2V never grabs a rejected draft.

## Output Contract
- **image_qa_gate_card:**
  - Asset ID & Inspection Mode (Visual Verified vs Text-Only Checklist Mode)
  - 7-Point Defect Table (Anatomy | Physics/Light | Realism | Text | Background | Identity/Style | Safe Zones -> PASS/FAIL)
  - Verdict: APPROVE | SURGICAL INPAINT | REGENERATE (with exact lever change)
  - Retry Counter (Strike 1/3 -> 3/3 Circuit Breaker)

## Failure Recovery
- **Failure:** Operating in text-only Web AI without visual access to the user's rendered image -> **Recovery:** Never claim visual inspection passed—ask user to upload/describe flaws or supply a crisp 7-point inspection checklist + exact fix recipes.

## Anti-Patterns
- Approving images at tiny phone-thumbnail size without checking 100% zoom on eyes, hands, and text.
- Spamming Generate 8 times with the exact same broken prompt.
- Feeding an un-audited 6-fingered keyframe into Image-to-Video (multiplies defect across 120 frames!).
- Claiming an image passed QA when the AI could not visually see the file.

## Worked Example
- **scenario:** QA Gate audit on S02_SH03_keyframe_v1.png before I2V.
- **audit:** Anatomy: FAIL (fused left fingers) | Physics/Light: PASS | Realism: PASS | Text: PASS | Background: PASS | Identity: PASS | Framing: PASS. Verdict: SURGICAL INPAINT (6/7 PASS) -> Mask left hand + 20% border (0.65) -> Re-audit v2 -> APPROVE for I2V.

## Auto-Switch Triggers (Load Next Skill When)
- If Applying surgical inpainting for localized MINOR FIX verdicts -> load `image-editing-inpainting-upscaling-and-restoration`
- If Rewriting fundamentally failed prompts cleanly -> load `ai-image-prompt-engineering`
- If Switching image model family after Strike 3 -> load `ai-image-and-video-model-adapter`
- If Animating APPROVED keyframe into video -> load `image-to-video-and-keyframe-animation`

## Verification Checklist
- [ ] All 7 defect pillars checked at thumbnail + 100% zoom (or honest checklist mode).
- [ ] Localized flaws routed to surgical inpainting instead of full regeneration.
- [ ] Fundamental retries adjust a diagnosed lever (zero blind re-rolls).
- [ ] 3-strike circuit breaker respected; approved plates tagged cleanly.
