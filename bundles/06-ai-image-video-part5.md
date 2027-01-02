# Universal-AI-Skills Bundle: AI Image Generation & Cinematic Video Production (Part 5/9)

> Auto-generated copyright-safe bundle. Contains 4 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `15-ai-image-video/image-editing-inpainting-upscaling-and-restoration/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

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

---

## Skill: `15-ai-image-video/image-quality-audit-and-regeneration-recovery/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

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

---

## Skill: `15-ai-image-video/image-to-video-and-keyframe-animation/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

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

---

## Skill: `15-ai-image-video/motion-action-and-physics-control/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

# Motion Trajectory, Action & AI Physics Control

## When to Use
- Directing action shots, walking/running, water/fire/cloth physics, motion-brush region control, or slow-motion beats in AI video.
- Diagnosing and fixing unnatural floaty speed, sliding feet, morphing hands, or broken gravity.

## When Not to Use
- Static 4K stills with digital FFmpeg Ken-Burns pan/zoom (use video-assembly-and-ffmpeg-rendering).

## Purpose
Make AI video movement obey real physical mass, momentum, and anatomical limits—steering clear of uncanny physics traps through smart framing and motion control.

## Decision Rules
- **If** Directing walking, running, or full-body action -> **Then** Use Strategic Framing Masking when footwork glitches: frame knee-up or waist-up with steady tracking parallax (hides sliding feet!), keep pacing deliberate, and keep limbs uncrossed against clean backgrounds.
- **If** Shot involves AI-hostile physics (pouring liquid into small cup, rapid typing, hand-to-hand grappling, juggling) -> **Then** Break into SAFE CINEMA INSERTS: (1) dramatic backlit silhouette, (2) macro detail holding steady prop, (3) reaction face + impact SFX.
- **If** Using Motion Brush / Regional Control -> **Then** Isolate ONLY 1-2 active motion regions (sail/river ripples, hair/lantern sway) and leave solid architecture unbrushed/locked so walls and horizons never wobble like jelly.
- **If** Prompting Slow Motion vs Real-Time speed -> **Then** Specify exact shutter/physics cues ('120fps smooth slow motion, heavy water droplets suspended in air, crisp edges')—never mix 'fast frantic dash' with 'slow motion'.

## Workflow
1. 1. Audit Physics Risk: Flag high-risk elements upfront (feet, intersecting hands, pouring water, fire/smoke, vehicle wheels, dense crowds).
2. 2. Choose Safe Framing & Trajectory: Protect fragile anatomy, lock static structural zones, specify clear directional vectors.
3. 3. Specify Weight & Material Physics: Describe real momentum, fabric/hair drag, splash gravity, and firm contact points.
4. 4. Apply Motion Controls (if supported): Map Motion Brush masks or Camera Trajectory paths cleanly.
5. 5. Inspect Playback: Watch at 1x speed for floaty timing, backward smoke/water, extra limbs, or wheel reversal.

## Output Contract
- **motion_control_spec:**
  - Physics Risk Audit & Framing Safeguard
  - Motion Brush Regions / Trajectory Vectors (Active Zones vs Locked Static Zones)
  - Speed, Weight & Physics Prompt Cues
  - Playback Glitch Checklist (Feet | Hands | Gravity | Background Stability)

## Failure Recovery
- **Failure:** Fast running or fighting clip turns into rubber-limb soup after 2 tries -> **Recovery:** Replace continuous action with two crisp 2.5s high-impact cuts (wind-up -> silhouette impact + dust burst + punchy SFX) which looks MORE cinematic and never breaks anatomy.

## Anti-Patterns
- Asking for 'fast martial arts backflip with 5 attackers in full-body wide shot' in one 5s clip.
- Brushing Motion Control across buildings and horizons (causes jelly-warping walls).
- Leaving hands waving rapidly in front of patterned shirts or faces.
- Confusing chaotic fast motion with cinematic energy.

## Worked Example
- **scenario:** Controlling a stormy wooden ferry scene without rubber-wall warping.
- **control:** Locked Static Mask: horizon & distant shore lights. Motion Brush 1 (River): directional chop flowing R->L. Motion Brush 2 (Boat + Lantern): gentle heavy pitch matching wave weight + swinging brass lantern. Boatman framed chest-up gripping heavy oar cleanly -> zero sliding-feet glitch.

## Auto-Switch Triggers (Load Next Skill When)
- If Selecting clean single camera moves and 180-degree blocking -> load `cinematic-camera-movement-and-blocking`
- If Compiling motion cues into final video prompts -> load `cinematic-video-prompt-compiler`
- If Switching model or fallback after physics failures -> load `video-generation-failure-recovery`

## Verification Checklist
- [ ] High-risk physics (feet, intersecting hands, pouring, combat) mitigated by framing or inserts.
- [ ] Solid architecture/horizons remain locked while only target zones carry motion.
- [ ] Prompt specifies natural physical weight, momentum, and coherent speed cues.
- [ ] Playback inspected for sliding feet, jelly walls, backward smoke/wheels, or morphing limbs.
