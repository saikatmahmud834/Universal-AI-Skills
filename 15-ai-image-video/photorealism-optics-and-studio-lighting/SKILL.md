---
name: "photorealism-optics-and-studio-lighting"
description: "Eliminate the synthetic 'plastic/waxy AI look' completely by engineering true-to-life camera optics, focal-length perspective, physical lighting setups, natural micro-imperfections, and authentic film/sensor texture."
license: "MIT"
---

# Photorealism, Camera Optics & Studio Lighting Mastery

## When to Use
- Generating indistinguishable-from-real photographs, human portraits, documentary stills, architectural photography, or commercial product shots.
- Fixing overly smooth airbrushed faces, neon/teal-orange AI clichés, or flat shadowless lighting.

## When Not to Use
- Stylized 2D anime, flat vector art, or cel-shaded illustrations (use image-composition-framing-and-style-direction).

## Purpose
Make every photorealistic AI image look captured through real glass optics under physically plausible light—complete with believable skin texture, real shadow falloff, and authentic material response.

## Decision Rules
- **If** Generated portraits look waxy, airbrushed, overly symmetrical, or AI-glossy -> **Then** Inject NATURAL MICRO-IMPERFECTIONS explicitly: natural skin pores, fine laugh lines, subtle skin-tone variation, stray flyaway hairs, realistic eye catchlights matching light source, candid micro-expression, and subtle film/ISO grain—delete 'flawless, perfect skin, beauty lighting'.
- **If** Selecting focal length and aperture for visual psychology -> **Then** Match real optics: 24mm f/4-f/8 = sweeping architectural depth; 35mm f/2.0 = grounded cinema/street documentary; 50mm f/1.8 = human-eye candid; 85mm f/1.4-f/2.0 = flattering portrait compression + creamy bokeh; 100mm macro = crisp fabric/product detail.
- **If** Designing physically believable lighting -> **Then** Always name ONE primary MOTIVATED Light Source + Direction + Quality (Hard vs Soft) + Shadow Falloff + Rim/Practical accent—never vague 'epic cinematic lighting'.
- **If** Shooting reflective products (glass, metal, watches) or wet night streets -> **Then** Specify exact specular reflections (softbox gradient strips on brushed metal, wet asphalt streetlight reflections, grounded contact shadows).

## Workflow
1. 1. Pick Authentic Capture Medium: Candid 35mm film still, editorial medium-format portrait, gritty photojournalism, or clean studio commercial rig.
2. 2. Lock Lens & Exposure Physics: Exact focal length (24/35/50/85/100mm), aperture depth-of-field, and shutter cue.
3. 3. Engineer Motivated Light Setup: Rembrandt, Split, Chiaroscuro, Soft Window Overcast, Golden-Hour Backlight, Practical Tungsten+Cool Night, or Studio Key+Rim.
4. 4. Add Authentic Surface & Imperfection Cues: Pores, fabric weave, minor dust/wear, grounded contact shadows, natural color balance.
5. 5. Verify Optical Coherence: Confirm eye catchlights, shadow angles, and depth-of-field falloff obey one real camera.

## Output Contract
- **optics_lighting_block:**
  - Camera & Lens Spec (Focal Length | Aperture | Medium/Film Stock)
  - Motivated Lighting Blueprint (Key Direction & Quality | Shadow Falloff | Rim/Practical)
  - Anti-Plastic Micro-Texture Cues (Skin/Material/Environment Imperfections)
  - Color-Temperature & Contrast Calibration

## Failure Recovery
- **Failure:** Image still exhibits artificial HDR glow or doll-like eyes -> **Recovery:** Switch lighting cue to 'overcast diffused natural daylight, unretouched editorial documentary photograph, natural muted Kodak Portra 400 tonal curve, candid off-camera gaze'.

## Anti-Patterns
- Writing 'hyperrealistic, ultra detailed, 8k HDR, symmetrical perfect face' (guarantees waxy plastic skin).
- Using vague 'cinematic volumetric lighting' on every prompt so everything turns into foggy purple sci-fi.
- Forgetting grounded contact shadows so subjects/products look pasted onto the background.
- Mixing incompatible optical physics (24mm wide perspective with extreme 200mm telephoto bokeh).

## Worked Example
- **scenario:** Turning a synthetic AI portrait prompt into candid documentary photorealism.
- **before:** Photorealistic 8k masterpiece portrait of a young South Asian man in Dhaka, perfect skin, epic cinematic lighting, bokeh.
- **after:** Unretouched candid 35mm documentary portrait of a 28-year-old Bangladeshi architect standing under a shaded brick veranda in Dhaka during overcast monsoon afternoon light. Natural skin texture with subtle pores, light stubble, and stray damp hair; wrinkled navy cotton shirt. Soft directional courtyard daylight from camera-right creates gentle facial modeling and natural eye catchlights. 85mm prime at f/2.0, Kodak Portra 400 subtle grain, candid off-camera glance.

## Auto-Switch Triggers (Load Next Skill When)
- If Assembling the full 8-slot still-image prompt -> load `ai-image-prompt-engineering`
- If Setting framing geometry, negative space, and artistic style -> load `image-composition-framing-and-style-direction`
- If Translating still lighting moods into multi-shot film atmosphere -> load `cinematic-lighting-color-and-atmosphere`

## Verification Checklist
- [ ] Focal length, aperture depth-of-field, and capture medium are optically consistent.
- [ ] Primary light source has physical motivation, direction, quality, and matching shadows.
- [ ] Natural micro-imperfections eliminate the waxy/plastic AI look.
- [ ] Zero synthetic HDR/oversaturated buzzwords contaminate the prompt.
