# Universal-AI-Skills Bundle: AI Image Generation & Cinematic Video Production (Part 1/9)

> Auto-generated copyright-safe bundle. Contains 4 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `15-ai-image-video/ai-image-and-video-model-adapter/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

# Model-Agnostic Selector & Prompt Dialect Adapter

## When to Use
- Choosing which AI image, video, audio, or local open-weight model family fits a specific shot's constraints, budget, or free-tier quota.
- Translating a master prompt between natural-language models, tag/weight ComfyUI pipelines, Start+End I2V tools, and camera-parameterized models.

## When Not to Use
- Core visual storytelling or prompt compilation before shot specs exist (run ai-image-prompt-engineering or cinematic-video-prompt-compiler first).

## Purpose
Keep workflows future-proof as AI models evolve every quarter—matching every task to the strongest capability class and clean dialect while consulting 15-ai-image-video/tool-registry.md for live tool mapping.

## Decision Rules
- **If** Selecting a tool or model for a specific shot -> **Then** Route strictly by CAPABILITY REQUIREMENT first: (1) Locked Character/Pose Transition -> Start+End Frame I2V; (2) Exact Readable Sign/Poster Text -> Text-Specialized Image Model + Vector Overlay; (3) Zero-Budget/Batch Local -> Open-Weight ComfyUI (Wan/LTX/Flux); (4) Static Map/Diagram/Low-Motion Narration -> 4K Still + FFmpeg Ken-Burns.
- **If** Adapting a prompt from natural-language cloud models to tag/weight local Stable Diffusion/ComfyUI -> **Then** Strip conversational fluff, front-load core subject + camera/light tokens as concise comma-separated descriptors, cap emphasis weights (<=1.25), and add a targeted negative prompt.
- **If** Adapting a prompt to a model with dedicated UI sliders (Aspect, Camera Pan/Zoom, Motion Strength, Seed, Duration) -> **Then** Move numeric specs out of text into explicit tool parameters so text focuses cleanly on subject, action, and lighting.
- **If** User asks for 'best free tool right now' or live free-tier quotas -> **Then** Consult 15-ai-image-video/tool-registry.md and live web verification if online; if offline, tag exact current quota/pricing as [VERIFY CURRENT QUOTA].

## Workflow
1. 1. Classify Shot Constraints: Aspect Ratio, Identity Lock?, Motion complexity, Exact Text?, Bangla Audio/Lip-Sync?, Budget/Hardware (Free/Cloud/Local GPU/Termux CLI).
2. 2. Consult Capability Registry (15-ai-image-video/tool-registry.md): Pick Primary Capability Class + Free/Open-Weight Fallback.
3. 3. Translate Prompt Dialect: Adapt master prompt into target syntax (Natural Prose vs Tag+Negative vs Slider+Motion-Only I2V).
4. 4. Attach Settings & Fallback: Output aspect, duration (4-5s), seed/motion guidance, and fallback model if Strike-3 fails.

## Output Contract
- **adapter_packet:**
  - Chosen Capability Class + Primary & Free Fallback Tool (referencing tool-registry.md)
  - Adapted Target-Dialect Prompt & Negative/Parameter Settings
  - Quota/Cost Optimization Note & Verification Tag ([VERIFY CURRENT QUOTA] if offline)

## Failure Recovery
- **Failure:** Primary cloud tool is rate-limited, paywalled, or fails physics/text -> **Recovery:** Switch immediately to paired fallback class (e.g., cloud T2V -> 4K Still + local/free I2V or FFmpeg Ken-Burns + Edge-TTS/Whisper) without stalling.

## Anti-Patterns
- Hardcoding specific 2024 model quirks or temporary free daily credit counts inside core skills.
- Using raw 8k/masterpiece tag soup inside modern natural-language DiT models, or 150-word essays inside older tag-only CLIP checkpoints.
- Asking a video model to render crisp Bangla paragraph text instead of post-production typography.
- Inventing live tool pricing or quotas from stale memory without verification tags.

## Worked Example
- **scenario:** Adapting Shot S01-SH01 across Cloud I2V vs Local ComfyUI Wan-I2V.
- **adapters:**
  - Cloud I2V: Upload KF_S01_SH01_APPROVED.png, set 16:9 | 5s | Motion Low-Mod, paste 65-word motion-only prose prompt.
  - Local ComfyUI Wan-I2V: Resize cleanly to 1280x720 (mod-16 aligned), 81 frames @ 16fps + RIFE 24fps, concise motion prompt + targeted negative (static, morphing fingers, flicker, watermark).

## Auto-Switch Triggers (Load Next Skill When)
- If Compiling raw shot specs before dialect adaptation -> load `cinematic-video-prompt-compiler`
- If Handling model switches after generation failures -> load `video-generation-failure-recovery`
- If Checking commercial license terms of selected free/open-weight models -> load `ai-media-copyright-license-and-disclosure`

## Verification Checklist
- [ ] Tool choice matches actual shot constraints (identity, text, physics, budget).
- [ ] Prompt syntax cleanly matches target model dialect (prose vs tags vs parameter split).
- [ ] Free/open-weight fallback path is ready if primary hits quota or fails.
- [ ] Live pricing/quotas are verified or explicitly tagged [VERIFY CURRENT QUOTA].

---

## Skill: `15-ai-image-video/ai-image-prompt-engineering/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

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

---

## Skill: `15-ai-image-video/ai-media-copyright-license-and-disclosure/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

# AI Media Copyright, Asset License & Platform Disclosure Audit

## When to Use
- Mandatory pre-publish legal, license, and platform-safety audit for every AI image, YouTube video, Short/Reel, documentary, or commercial client project.
- Preventing copyright strikes, demonetization, Content ID claims, unauthorized voice/likeness risks, or missing AI disclosure penalties.

## When Not to Use
- Open-source software code package license auditing (use dependency-supply-chain).

## Purpose
Protect channels, clients, and creators from takedowns, demonetization, and ethical violations by maintaining a clean Asset Clearance Ledger and honest synthetic-media disclosures.

## Decision Rules
- **If** Including ANY music, SFX, archival photo/video, stock clip, or font in a monetized or client video -> **Then** Log explicit license provenance in the Asset Clearance Ledger (`Source | License Type | Commercial Rights? | Attribution Required? | Proof/Receipt`)—NEVER pull random Google Images, copyrighted movie clips, or commercial songs without verified clearance or valid documented fair-use/public-domain status.
- **If** Using AI Image, Video, Music, or Voice generators on a Free Tier for commercial/monetized videos -> **Then** CHECK THE SPECIFIC PROVIDER'S CURRENT TERMS OF SERVICE: many AI music/video/voice tools prohibit commercial monetization on Free Tiers or require paid tiers/attribution—tag `[VERIFY CURRENT TOS]` if offline and never assume 'free to generate = free to monetize'.
- **If** Generating realistic human likenesses, cloned voices, or real living public figures -> **Then** STRICT CONSENT & SAFETY RULE: NEVER clone a real person's voice or depict real living individuals doing/saying things they never did without explicit documented consent; avoid protected brand logos, trademarked characters, and copyrighted movie characters in commercial outputs.
- **If** Publishing realistic AI-generated visuals, historical reconstructions, or synthetic voices on YouTube, TikTok, Instagram, or Facebook -> **Then** Apply platform **'Altered or Synthetic Content' Disclosure** honestly whenever realistic footage/audio could be mistaken for real events/people—and label documentary visual reconstructions clearly on-screen (`AI Reconstruction / Dramatization`).

## Workflow
1. 1. Build Complete Asset Clearance Ledger: List every AI tool/tier used, music track, SFX pack, archival/stock asset, and font with exact license & attribution terms.
2. 2. Audit High-Risk Rights Zones: Check (a) Free-tier commercial restrictions on AI tools, (b) Music Content-ID clearance, (c) Real-person likeness/voice consent, (d) Protected logos/characters/trademarks, (e) Font embedding licenses (prefer SIL OFL/Apache fonts like Noto Sans / Noto Sans Bengali).
3. 3. Check Platform AI Disclosure & Documentary Ethics: Confirm platform synthetic-content checkbox status (YouTube Studio / TikTok / Meta) and clear on-screen labeling of AI reconstructions vs real archival footage.
4. 4. Resolve Blockers Before Export: Swap any uncleared music/font/image cleanly before upload—never gamble on 'maybe Content ID won't catch it'.
5. 5. Archive Clearance Receipt + Disclaimer: Store the signed Asset Clearance Ledger alongside the project exports (note: technical/operational checklist only—complex legal disputes require a qualified media attorney).

## Output Contract
- **clearance_audit_ledger:**
  - Asset Table (`Asset ID | Type | Tool/Source | Tier/License | Commercial OK? | Attribution Text`)
  - Likeness, Voice-Consent & Trademark Risk Check (PASS / BLOCKED)
  - Platform AI Synthetic Disclosure Status (YouTube | Shorts | Reels | TikTok) & On-Screen Reconstruction Labels
  - Final Legal/Rights Gate Verdict (`CLEARED` | `BLOCKED — REPLACE ASSET`)

## Failure Recovery
- **Failure:** A background music track triggers a Content ID claim or turns out to have non-commercial free-tier terms -> **Recovery:** Replace ONLY the `MUSIC_STEM.wav` with a verified royalty-free / YouTube Audio Library / commercially licensed track, re-run the 1-line FFmpeg audio mix + mux, and verify clearance before publishing.

## Anti-Patterns
- Assuming free-tier AI music/video/voice outputs automatically include commercial YouTube monetization rights without reading ToS.
- Scraping random copyrighted photos from search results for documentary B-roll.
- Clandestinely passing photorealistic AI reconstructions off as real historical photographs or breaking-news footage.
- Cloning celebrity voices or embedding trademarked superhero/brand characters in commercial videos.

## Worked Example
- **scenario:** Pre-upload Clearance Ledger for Bengal Muslin 4-Min Documentary.
- **ledger:**
  - Visuals (AI I2V/Stills): Generated on paid commercial tier (ToS verified) + on-screen label 'Visual Reconstruction' -> CLEARED.
  - Archival Map (1750s Bengal): Verified Wikimedia Commons Public Domain (PD-Old-100) -> CLEARED.
  - Music: YouTube Audio Library / CC0 instrumental tanpura ambient track -> CLEARED (0 Content ID risk).
  - Fonts: Noto Sans & Noto Sans Bengali (SIL Open Font License 1.1) -> CLEARED.
  - Platform Disclosure: YouTube Studio 'Altered or synthetic content' toggled YES for realistic historical reconstructions -> READY.

## Auto-Switch Triggers (Load Next Skill When)
- If Running final combined technical, visual, audio, and rights sign-off -> load `video-qa-defect-detection-and-delivery-gate`
- If Replacing uncleared music stems cleanly in FFmpeg mix -> load `music-scoring-and-audio-mixing`
- If Verifying documentary factual citations alongside archival rights -> load `fact-checking`

## Verification Checklist
- [ ] Every visual, music, SFX, archival, and font asset is logged with verified commercial clearance.
- [ ] AI tool tier ToS checked for commercial/monetization rights (or explicitly tagged `[VERIFY CURRENT TOS]`).
- [ ] Zero unauthorized real-person voice clones, misleading deepfakes, or trademarked characters.
- [ ] Platform AI synthetic-content disclosure and documentary reconstruction labels are applied honestly.

---

## Skill: `15-ai-image-video/ai-video-director-orchestrator/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

# AI Video Director & Master Production Orchestrator

## When to Use
- Starting, coordinating, or recovering any complete AI video project—YouTube long-form, Shorts/Reels, documentary, explainer, ad, or cinematic short film.
- Routing seamlessly across existing research/scriptwriting skills and new AI image/video skills without skipping QA gates.

## When Not to Use
- Generating a single isolated still photo with no video pipeline (start with ai-image-prompt-engineering).

## Purpose
Act as executive Showrunner & Technical Director—enforcing shot budgets, locked references, quality gates between every stage, and truthful separation between Web AI blueprints and executed CLI renders.

## Decision Rules
- **If** Starting ANY new AI video request -> **Then** Enforce the Mandatory 7-Stage Gated Loop: (1) Brief & Shot Budget -> (2) Concept/Research/Fact-Checked AV Script -> (3) Visual Bible & Identity Plates -> (4) Keyframe Stills + Image QA Gate -> (5) Video Prompts & I2V/T2V + Video QA Gate -> (6) Edit, Color, Voice/SFX/Mix & Subtitles -> (7) Multi-Format 16:9/9:16 + Copyright & Final Delivery Gate.
- **If** Operating in Web AI vs local CLI/Coding Agent (Dual-Mode Honesty) -> **Then** In Web AI: deliver complete Production Blueprints, Visual Bible, Compiled Prompts, EDLs, and copy-paste FFmpeg scripts—NEVER claim a video was rendered or watched if unexecuted. In CLI mode: execute real FFmpeg/ffprobe/API checks and report exact exit codes.
- **If** Project is a documentary, history, science, or factual explainer -> **Then** Route Stage 2 MANDATORILY through deep-research, fact-checking, and documentary-scriptwriting BEFORE storyboarding—zero unverified claims allowed.
- **If** Any stage fails its Quality Gate (Image QA, Video QA, Audio LUFS, or Continuity) -> **Then** BLOCK progression immediately and trigger targeted recovery (image-quality-audit-and-regeneration-recovery or video-generation-failure-recovery).

## Workflow
1. 1. Intake & Constraints: Confirm topic, genre, runtime, formats (16:9 + 9:16), language (Bangla/English), budget tier, and Dual-Mode environment.
2. 2. Budget: Call video-project-and-shot-budgeting to cap shot count and hybrid I2V vs animated-still split.
3. 3. Story & Fact Lock: Route to video-concept-and-format-packaging, hook-retention-and-emotional-pacing, existing story/fact skills, and av-script-narration-and-fact-citation-bridge.
4. 4. Visual Bible & Keyframes (Image-First Gate): Lock identity/style via visual-bible-and-continuity-lock + Pillar 01 Image Engine -> PASS Image QA before animating.
5. 5. Video Gen & Post: Compile video prompts -> I2V/T2V -> PASS Video QA -> Edit/FFmpeg/Color/Audio/Subtitles -> Multi-Format + Thumbnail.
6. 6. Final Sign-Off: Run ai-media-copyright-license-and-disclosure + video-qa-defect-detection-and-delivery-gate.

## Output Contract
- **director_control_board:**
  - Project Spec (Genre | Runtime | Formats | Language | Execution Mode: Blueprint vs Executable)
  - Stage Gate Tracker (Stage 1..7 -> PENDING | IN PROGRESS | PASS | FAIL/RETRY)
  - Active Skill Routing Log & Locked Asset Manifest
  - Next Single Executable Milestone

## Failure Recovery
- **Failure:** Credits run low or a hero shot fails 3x mid-production -> **Recovery:** Re-budget cleanly: replace low-motion narration beats with 4K keyframe stills + smooth FFmpeg Ken-Burns pan/zoom, simplify failed choreography, and preserve narrative momentum.

## Anti-Patterns
- Generating 20 random T2V clips before writing a timed script or locking a Visual Bible.
- Letting a broken keyframe or drifting face pass into editing hoping color grading hides it.
- Claiming in Web AI that an MP4 was rendered and verified when only prompts were written.
- Treating YouTube 16:9 and Shorts 9:16 as two uncoordinated separate productions.

## Worked Example
- **scenario:** Directing a 2-min Bangla-English documentary on Bengal Muslin (16:9 + 60s 9:16 Short).
- **loop:**
  - Stage 1: Shot budget 26 shots (14 I2V + 12 4K Ken-Burns/map stills) -> PASS.
  - Stage 2: Fact-checked via fact-checking -> timed AV script (~280 words) -> PASS.
  - Stage 3-4: Locked CHAR_01 + LOC_01 + 26 keyframes -> 2 hands fixed via inpaint -> Image QA PASS.
  - Stage 5-7: I2V prompts -> FFmpeg assembly + Bangla VO/SFX/-14 LUFS mix + SRT -> 16:9 + 9:16 + Thumbnail -> Final Gate PASS.

## Auto-Switch Triggers (Load Next Skill When)
- If Calculating exact shot counts and hybrid credit budgets -> load `video-project-and-shot-budgeting`
- If Locking characters, props, locations, and continuity -> load `visual-bible-and-continuity-lock`
- If Packaging an AI-feasible video concept -> load `video-concept-and-format-packaging`
- If Running final video/audio QA gate before delivery -> load `video-qa-defect-detection-and-delivery-gate`

## Verification Checklist
- [ ] All 7 gated stages sequenced with explicit PASS/FAIL checkpoints.
- [ ] Dual-Mode honesty strictly separates Web AI blueprints from executed CLI renders.
- [ ] Documentary/factual projects passed research and fact-checking before visuals.
- [ ] Single project coordinates both 16:9 and 9:16 delivery cleanly.
