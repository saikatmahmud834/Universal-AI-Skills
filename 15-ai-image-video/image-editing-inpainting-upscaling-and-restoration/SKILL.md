---
name: "image-editing-inpainting-upscaling-and-restoration"
description: "Salvage and perfect 90%-great AI images surgically without losing composition—fixing broken hands/eyes/text via feathered inpainting, expanding 16:9 <-> 9:16 via outpainting, matching relighting, and clean 4K upscaling."
license: "MIT"
---

# Precision Image Inpainting, Outpainting & 4K Upscaling

## When to Use
- Fixing localized flaws (6 fingers, warped eyes, extra limb, garbled sign text, unwanted prop) inside an otherwise great generated image.
- Extending aspect ratio (16:9 <-> 9:16 outpainting), swapping backgrounds cleanly, or upscaling stills to 2K/4K for thumbnails, print, or I2V keyframes.

## When Not to Use
- When >50% of the image has broken composition, wrong angle, or wrong lighting (regenerate cleanly via ai-image-prompt-engineering).

## Purpose
Save 80% of generation credits and keep winning compositions via surgical local fixes, seamless framing extensions, and detail-preserving upscaling.

## Decision Rules
- **If** An image has great lighting, framing, and identity EXCEPT 1-2 localized flaws -> **Then** NEVER re-roll the whole image blindly—apply SURGICAL INPAINTING masking the defect + 15-20% feathered border so skin/light/grain blends seamlessly.
- **If** Choosing denoising/edit strength for Inpainting -> **Then** Minor texture/eye polish = low-medium (0.30-0.45); deformed fingers, prop swap, or object removal = medium-high (0.60-0.80) with a local prompt describing ONLY the masked area + matching light/grain.
- **If** Fixing garbled text on a thumbnail, poster, or clean sign (especially Bangla) -> **Then** Inpaint the surface CLEAN/BLANK first and overlay razor-sharp vector typography in Figma/Canva/Photoshop/Pillow.
- **If** Outpainting 16:9 <-> 9:16 or expanding framing -> **Then** Expand in moderate steps (<=35-45% canvas extension per pass) preserving horizon line, perspective, and light direction.
- **If** Upscaling a finished hero image or keyframe to 2K/4K -> **Then** Use low creative denoise (<=0.20-0.30) so locked faces never morph into strangers and edges avoid over-sharpened halos.

## Workflow
1. 1. Triage Edit vs Regenerate: Confirm core framing/identity is >=80% strong.
2. 2. Isolate & Mask Cleanly: Cover defect + 15-20% context (include cast shadows when removing/adding objects!).
3. 3. Prompt Locally with Global Cohesion: Describe ONLY the target replacement echoing original light direction, color temperature, depth blur, and grain.
4. 4. Fix Text & Relighting Separately: Clean blank-inpaint + vector text overlay for razor-sharp typography.
5. 5. Final Clean Upscale & 100% Zoom Check: Upscale at low drift, inspect eyes/hands/edges at 100% zoom, save _APPROVED master plate.

## Output Contract
- **image_repair_plan:**
  - Edit vs Regenerate Verdict
  - Exact Mask Regions & Feather/Strength Guidance
  - Targeted Local Inpaint/Outpaint Prompts (matching light + grain)
  - Upscale & Post-Overlay Plan + 100% Zoom Verification

## Failure Recovery
- **Failure:** Inpainting a mangled hand fails twice due to awkward overlapping fingers -> **Recovery:** Simplify the pose inside the mask (relaxed flat hand or simple prop grip) OR crop tighter above the wrist if composition improves.

## Anti-Patterns
- Re-rolling an entire prompt 15 times because one finger glitched on a brilliant shot.
- Masking an object tightly while leaving its cast shadow floating behind on the floor.
- Pasting the full 120-word scene prompt into a tiny hand-inpaint box (spawns mini faces inside the hand!).
- Cranking upscaler creative denoise to 0.70 and morphing the locked protagonist's face.

## Worked Example
- **scenario:** Repairing a 95%-perfect historical weaver keyframe with 6 fingers and a stray modern bottle.
- **steps:**
  - Pass 1: Mask bottle + cast shadow + 20% clay floor -> Local prompt: 'plain sun-dried mud floor with scattered cotton fibers, soft warm shadow, matching 35mm grain' (0.75).
  - Pass 2: Mask left hand + thread -> Local prompt: 'weathered elderly Bengali left hand with natural five fingers gently pinching fine white thread, warm left sunlight, shallow DOF' (0.65).
  - Pass 3: Clean 2x upscale at denoise 0.20 -> verify 5 fingers & face at 100% zoom.

## Auto-Switch Triggers (Load Next Skill When)
- If Running the full 7-point defect check before and after repair -> load `image-quality-audit-and-regeneration-recovery`
- If Adding crisp vector typography on blank-inpainted thumbnails -> load `graphic-design`
- If Animating the perfected upscaled still into video -> load `image-to-video-and-keyframe-animation`

## Verification Checklist
- [ ] Inpaint/outpaint masks include sufficient feathered context and associated shadows.
- [ ] Local prompts match global light direction, color temp, blur, and grain.
- [ ] Critical text (especially Bangla) is verified crisp or overlaid as vector.
- [ ] Upscaled 2K/4K output checked at 100% zoom with zero face drift or seam lines.
