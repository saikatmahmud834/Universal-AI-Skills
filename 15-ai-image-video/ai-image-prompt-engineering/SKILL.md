---
name: "ai-image-prompt-engineering"
description: "Compile vague image ideas into studio-grade, model-aware AI image prompts using a deterministic 8-slot visual architecture (Framing, Subject Micro-Details, Action, Wardrobe, Depth Layers, Optics, Motivated Lighting, Style Lock) with zero buzzword bloat."
license: "MIT"
---

# Master AI Image Prompt Compiler

## When to Use
- Writing high-precision still-image prompts for photorealistic portraits, cinematic video keyframes, product photography, YouTube thumbnails, historical scenes, or illustrations.
- Fixing generic, cluttered, plastic-looking, or off-subject AI image generations.

## When Not to Use
- Writing temporal motion/camera-movement prompts for AI video clips (use cinematic-video-prompt-compiler).
- Repairing a single broken hand or typo inside an already-great image (use image-editing-inpainting-upscaling-and-restoration).

## Purpose
Turn any simple idea into a crystal-clear, physically coherent image blueprint that modern diffusion and multimodal image models execute accurately on the first or second render.

## Decision Rules
- **If** Compiling ANY still-image prompt -> **Then** Fill the 8-Slot Visual Compiler in exact priority order: (1) Medium & Shot Size/Aspect Ratio, (2) Subject Identity + Micro-Details, (3) Specific Pose/Expression/Action, (4) Wardrobe & Material Texture, (5) Foreground/Midground/Background Spatial Layers, (6) Camera Lens/Aperture/Depth, (7) Motivated Light Direction & Atmosphere, (8) Color Palette, Style Lock & Constraints.
- **If** Targeting modern natural-language image models (Flux, GPT-Image, Imagen, Midjourney v6+, Seedream, Ideogram) -> **Then** Write clear, concrete descriptive sentences—STRIP outdated buzzword spam ('8k, ultra HD, masterpiece, trending on artstation, unreal engine, hyperrealistic') which causes synthetic over-sharpening.
- **If** Targeting tag/weight-based local models (SDXL, Pony, ComfyUI checkpoints) -> **Then** Front-load core subject + lighting in concise comma-separated tags, cap prompt weights cleanly (<=1.25), and pair with a targeted negative prompt.
- **If** Prompt requires exact visible text, signs, or typography inside the image -> **Then** Wrap exact short copy in double quotes with explicit placement, font weight, material, and contrast, and keep text <=5 words.
- **If** User asks for 4 different characters doing 4 simultaneous actions in one frame -> **Then** Simplify to 1-2 clear focal subjects with non-overlapping silhouettes to prevent anatomy merging and prompt bleed.

## Workflow
1. 1. Lock Intent & Canvas: Confirm standalone image vs video keyframe, aspect ratio (16:9 / 9:16 / 1:1 / 4:5), model dialect, and style lock.
2. 2. Anchor Subject & Micro-Details: Specify exact age, authentic cultural/era features, posture, and tangible textures (linen weave, weathered wood, rain droplets).
3. 3. Build 3-Plane Depth: Describe Foreground anchor -> Midground hero subject -> Background environment + depth-of-field separation.
4. 4. Specify Optics & Motivated Lighting: Pair exact focal length/aperture with a physically logical light source and cohesive 2-3 color palette.
5. 5. Run Conflict & Negative Sweep: Remove contradictory terms ('bright sunny midnight') and attach targeted negative constraints strictly if supported.

## Output Contract
- **compiled_image_pack:**
  - Target Aspect Ratio, Medium & Model Dialect
  - Primary Compiled Prompt (ready to paste, 60-140 crisp words)
  - Optional Negative Prompt / Exclusion Constraints (if model supports)
  - Quick Variation Knobs (tighter framing, alternate lighting mood)

## Failure Recovery
- **Failure:** Model ignores a critical detail or bleeds colors between objects -> **Recovery:** Shorten prompt by 30%, front-load the ignored subject in sentence 1, separate spatial regions explicitly ('on the left..., in the background...'), and remove conflicting color adjectives.

## Anti-Patterns
- Dumping buzzword soup ('8k, octane render, trending on artstation, ultra detailed, photorealistic masterpiece').
- Writing contradictory optics ('24mm ultra-wide extreme macro bokeh') or lighting ('pitch black bright daylight').
- Describing invisible inner thoughts instead of visible facial/body cues.
- Using negative phrasing inside positive-only natural-language prompts ('no hat, no crowd' often draws hats and crowds).

## Worked Example
- **scenario:** Compiling a photorealistic 16:9 keyframe of an 18th-century Dhaka muslin weaver.
- **prompt:** Cinematic 16:9 medium close-up film still of an elderly 65-year-old Bengali master weaver sitting at a handcrafted bamboo pit-loom inside a sunlit clay-walled workshop in 18th-century Sonargaon. Weathered hands with fine wrinkles carefully guide gossamer translucent white cotton muslin thread. Wearing a faded off-white handspun cotton dhoti and kurta with natural fabric creases. Warm late-afternoon sunlight streams through a narrow slatted wooden window on the left, illuminating floating cotton dust motes and casting soft Rembrandt shadows across the textured mud wall. Shot on 50mm cinema prime at f/2.0, shallow depth of field, subtle 35mm film grain, muted earthy ochre and warm ivory palette, authentic documentary realism.

## Auto-Switch Triggers (Load Next Skill When)
- If Eliminating plastic AI skin and dialing in exact lenses and studio lighting -> load `photorealism-optics-and-studio-lighting`
- If Locking repeatable character identity sheets across shots -> load `character-sheet-and-visual-identity-lock`
- If Auditing generated image for anatomy, physics, or realism flaws -> load `image-quality-audit-and-regeneration-recovery`

## Verification Checklist
- [ ] All 8 prompt slots are coherent with zero contradictory optics or lighting.
- [ ] Zero outdated buzzword spam pollutes modern natural-language prompts.
- [ ] Concrete tangible textures and visible cues replace abstract emotional adjectives.
- [ ] Aspect ratio, depth layers, and exact quoted text (if any) are unambiguous.
