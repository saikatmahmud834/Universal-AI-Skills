---
name: "character-sheet-and-visual-identity-lock"
description: "Guarantee rock-solid face, hair, costume, prop, and location consistency across dozens of AI images and video keyframes using immutable Character Token Blocks, neutral multi-angle turnaround sheets, and reference-anchor workflows."
license: "MIT"
---

# Character Turnaround Sheets & Visual Identity Lock

## When to Use
- Creating recurring protagonists, hosts, mascots, products, or locations that MUST look identical across multiple AI images, storyboards, or video shots.
- Building master Character Reference Plates, Expression Sheets, and Environment Anchor Plates before launching I2V generation.

## When Not to Use
- Developing internal character psychology, backstory, and plot arcs first (use 08-storytelling/character-development).

## Purpose
Eliminate AI identity drift (changing faces, shifting clothes, morphing hairstyles/props) by locking visual identity BEFORE rendering scene shots.

## Decision Rules
- **If** A character appears in >=2 images or video shots -> **Then** BUILD MASTER IDENTITY PACK FIRST before scene shots: (1) Immutable CHAR_ID Text Token Block (exact age, face geometry, brow/eye/nose/skin tone, specific hairstyle, 1-2 memorable anchors), (2) Clean Neutral Turnaround Reference Sheet, (3) Key Expression Sheet.
- **If** Generating a Master Turnaround Sheet (Front / 3-Quarter / Side / Back) for reference locking (IP-Adapter, Kontext, Omni-Ref, FaceID, LoRA, I2V) -> **Then** Use flat even studio lighting, plain neutral mid-gray #808080 background, neutral expression, unobstructed clothing, and zero dramatic colored tinting.
- **If** Giving a character memorable visual continuity hooks -> **Then** Lock 2-3 unmistakable, easy-for-AI-to-hold VISUAL ANCHORS (distinct scarf/jacket color, silhouette hairstyle, round brass glasses, subtle scar)—avoid tiny intricate micro-plaid patterns that flicker across renders.
- **If** Same character enters a new shot with different lighting, pose, or emotion -> **Then** Keep verbatim CHAR_ID Token Block + Master Reference Image LOCKED and modify ONLY Pose, Expression, Environment, and Lighting slots.

## Workflow
1. 1. Author Immutable CHAR_ID Token Block: Crisp 35-55 word physical & wardrobe descriptor using concrete geometry.
2. 2. Generate Hero Portrait Anchor: Crisp neutral front-3/4 portrait under clean even light; pass Image QA strictly.
3. 3. Build Turnaround & Expression Sheets: Generate matching Front / 3-Quarter / Side / Back turnaround + 4 core expressions on neutral gray using Hero Portrait reference.
4. 4. Lock Hero Props & Location Plates: Generate 1 wide + 1 reverse establishing plate per recurring location plus isolated prop plates.
5. 5. Register in Master Visual Bible with deterministic IDs (assets/CHAR_01_turnaround_v1.png).

## Output Contract
- **identity_lock_pack:**
  - Immutable CHAR_ID Text Token Block (verbatim reuse string)
  - Master Turnaround Sheet Prompt (Front / 3-Quarter / Side / Back on neutral gray)
  - Expression Sheet Prompt (4 core emotions)
  - Recurring Prop & Environment Anchor Plate Prompts + Asset Naming Map

## Failure Recovery
- **Failure:** Character face drifts slightly on distant wide shots or side profiles -> **Recovery:** Anchor wide shots to Full-Body Turnaround Sheet for silhouette/wardrobe lock, use Face-Reference/Inpaint with Hero Portrait on medium/close-ups, and avoid unreferenced back-to-front reveals.

## Anti-Patterns
- Re-describing the character with shifting synonyms across prompts ('green coat' vs 'olive parka').
- Using a heavily neon-lit shadowed shot as primary reference plate (causes color bleed into daylight scenes).
- Putting tiny intricate patterns or complex jewelry text on recurring characters.
- Skipping master turnaround plates and hoping text alone keeps a face identical across 20 shots.

## Worked Example
- **scenario:** Immutable CHAR_01 Token Block + Turnaround Prompt for an investigative journalist.
- **pack:**
  - CHAR_01_TOKEN: '30-year-old Bangladeshi woman with warm medium-brown skin, oval face, defined dark eyebrows, expressive dark brown eyes, shoulder-length wavy black hair tied loosely back with a few stray strands, small silver stud earrings, wearing a crisp dark terracotta cotton kurta under a tailored charcoal linen blazer and carrying a worn tan leather satchel.'
  - Turnaround Prompt: 'Character model turnaround sheet showing three full-body views (front view, three-quarter view, side profile) of [CHAR_01_TOKEN], relaxed neutral posture, neutral expression, flat even soft studio lighting, seamless neutral mid-gray background, sharp photographic focus, identical clothing across all three views, 16:9.'

## Auto-Switch Triggers (Load Next Skill When)
- If Registering locked character/prop/location plates into full video continuity bible -> load `visual-bible-and-continuity-lock`
- If Animating locked still keyframes into motion cleanly via I2V -> load `image-to-video-and-keyframe-animation`
- If Repairing minor face or wardrobe drift via surgical inpainting -> load `image-editing-inpainting-upscaling-and-restoration`

## Verification Checklist
- [ ] Character traits and wardrobe are locked in one verbatim reusable Token Block.
- [ ] Master turnaround sheet uses flat neutral lighting on neutral gray background.
- [ ] 2-3 clear visual anchors exist without flicker-prone micro-patterns.
- [ ] Recurring props and location plates carry deterministic asset IDs.
