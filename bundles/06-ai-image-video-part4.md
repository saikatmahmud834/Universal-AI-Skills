# Universal-AI-Skills Bundle: AI Image Generation & Cinematic Video Production (Part 4/9)

> Auto-generated copyright-safe bundle. Contains 4 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `15-ai-image-video/cinematic-storyboarding-and-shot-list/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

# Cinematic Storyboarding & Shot-List Pre-Visualization

## When to Use
- Pre-visualizing a scene or complete video right after AV script/screenplay lock—BEFORE generating keyframes or video clips.
- Ensuring visual rhythm, shot-size variety, clean cuts, and exact reference-asset dependencies across every shot.

## When Not to Use
- Writing final diffusion model syntax strings (use ai-image-prompt-engineering and cinematic-video-prompt-compiler after shot list lock).

## Purpose
Give the production a crystal-clear visual blueprint where every shot has a dramatic purpose, readable framing progression, and traceable asset links.

## Decision Rules
- **If** Breaking a scene into consecutive shots -> **Then** Enforce SHOT-SIZE VARIETY: never stack 4 identical Medium Shots—alternate intentionally across EWS/WS (space) -> MS/OTS (interaction) -> MCU/CU (emotion) -> ECU/Insert (detail/tension).
- **If** Assigning duration to each AI video shot -> **Then** Keep each discrete generated shot inside the 3.0s to 5.5s AI coherence sweet spot (split any 10s beat into 2 complementary angles or a shot + reaction insert).
- **If** Linking shots to upstream Visual Bible & Keyframes -> **Then** Every row MUST specify: Shot ID, Asset Tier (HERO-I2V / STILL-KB / GFX), Bible Refs (CHAR_ID, LOC_ID, PROP_ID), Keyframe File ID, and ONE Clear Action.
- **If** Planning transitions between shots -> **Then** Default to crisp STRAIGHT CUTS and J/L audio overlaps; reserve Match Cuts, Whip Pans, or Dissolves strictly for intentional time/space/thematic shifts.

## Workflow
1. 1. Assign Stable Shot IDs (S01-SH01, S01-SH02...) matching AV Script timecodes 1-to-1.
2. 2. Design Coverage & Rhythm: Choose Shot Size, Camera Angle/Height, and Emotional Purpose per shot.
3. 3. Lock Single Action & Reference Links: 1 physical motion per shot + exact Visual Bible IDs + Keyframe ID.
4. 4. Plan Cuts & Continuity: Note screen direction, eyeline match, and planned cut type (Straight / Match / J-Cut).
5. 5. Audit vs Shot Budget: Confirm total count fits budget and zero repetitive flat runs exist.

## Output Contract
- **master_shot_list_columns:**
  - Shot ID & Timecode / Duration (3-5.5s)
  - Asset Tier (HERO-I2V | 4K-STILL-KB | MOTION-GFX | ARCHIVAL)
  - Shot Size, Angle & Camera Movement Intent
  - Bible Refs (CHAR / LOC / PROP) & Keyframe ID (KF_S01_SH01)
  - Single Clear Visual Action + Planned Edit Transition + Audio Beat

## Failure Recovery
- **Failure:** Script asks for a complex 12s continuous sequence (enter, open safe, read letter, turn to guard) -> **Recovery:** Break into three 4s shots: WS enters & kneels -> ECU hands crack dial & lift letter -> MCU freezes as shadow falls across door (3x better cinema, 5x higher AI reliability).

## Anti-Patterns
- Cramming 4 sequential actions into one 5-second AI video shot.
- Repeating eye-level Medium Shots across 8 consecutive cuts.
- Omitting Visual Bible IDs or Keyframe links from the shot list.
- Spamming gimmicky dissolves and wipes between normal cuts.

## Worked Example
- **scenario:** 3-shot storyboard progression for a 13-second dramatic discovery.
- **shots:**
  - S02-SH01 (4.5s) | HERO-I2V | WS Low-Angle | Refs: CHAR_01, LOC_02 | KF_S02_SH01 | Slow push-in as Maya enters dark archive aisle with flashlight | Cut: J-Cut guard footsteps.
  - S02-SH02 (4.0s) | HERO-I2V | ECU Insert | Refs: PROP_02 | KF_S02_SH02 | Static macro: gloved fingers slide cracked drive into terminal | Cut: Hard cut on beep.
  - S02-SH03 (4.5s) | 4K-STILL-KB | CU Eye-Level | Refs: CHAR_01 | KF_S02_SH03 | Slow 4% push-in on Maya's eyes freezing in shock | Cut: Smash cut to black.

## Auto-Switch Triggers (Load Next Skill When)
- If Specifying exact camera trajectory and 180-degree blocking -> load `cinematic-camera-movement-and-blocking`
- If Designing scene lighting mood and color scripts -> load `cinematic-lighting-color-and-atmosphere`
- If Generating locked keyframe stills from the shot table -> load `ai-image-prompt-engineering`

## Verification Checklist
- [ ] Every shot carries stable ID, 3-5.5s duration, Asset Tier, Bible Refs, and Keyframe ID.
- [ ] Shot sizes and angles vary intentionally for cinematic rhythm.
- [ ] Each generated shot focuses on ONE clear filmable action.
- [ ] Total count aligns cleanly with approved Shot Budget.

---

## Skill: `15-ai-image-video/cinematic-video-prompt-compiler/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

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

---

## Skill: `15-ai-image-video/hook-retention-and-emotional-pacing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

# Video Hook, Retention & Emotional Pacing Engineering

## When to Use
- Crafting or auditing the opening 3-30 seconds and full retention curve of a YouTube video, Short/Reel, documentary, explainer, or ad.
- Fixing steep intro drop-offs, flat middles, or abrupt unrewarding endings.

## When Not to Use
- Slow meditative ambient background art with no retention arc.

## Purpose
Hold viewer attention honestly from frame 1 to the final second by fulfilling the title/thumbnail promise instantly, pacing novelty cleanly, and landing real emotional payoff.

## Decision Rules
- **If** Crafting 0-3s (Shorts/Reels) or 0-15s (YouTube Long-Form) -> **Then** Enforce ALL 3 Hook Rules: (1) INSTANTLY confirm Title/Thumbnail promise (zero clickbait betrayal), (2) Open in active visual motion + sharp audio cue, (3) Open ONE unmistakable Curiosity Gap—FORBID logo stingers or 'Hey guys welcome back!'.
- **If** Preventing mid-video fatigue and drop-offs -> **Then** Place intentional PATTERN INTERRUPTS (shot scale shift, music drop/silence, surprise reveal, diagram cut, tonal shift) every 3-6s in Shorts/Reels and every 15-25s in YouTube long-form.
- **If** Structuring 2-to-15 minute YouTube retention -> **Then** Use Nested Open Loops: close Mini-Loop 1 early (builds trust) while opening deeper Stakes Loop 2 -> Peak Reveal at 75-85% -> crisp payoff.
- **If** Ending a Short/Reel vs Long-Form YouTube video -> **Then** Shorts: cut dead-sharp on punchline or seamless loop to Frame 1 (zero subscribe begging). Long-Form: deliver core payoff cleanly and bridge in 1 sentence to the exact next video.

## Workflow
1. 1. Audit Click-to-Hook Alignment: Frame 1 + Spoken Line 1 must confirm and escalate Title+Thumbnail immediately.
2. 2. Draft 3 Hook Variants: Visual-Paradox Hook, In-Media-Res Story Hook, and Myth-Busting Contrarian Hook.
3. 3. Map Retention & Emotion Curve: Hook (0-10%) -> Stakes (10-25%) -> Escalating Discovery + Pattern Interrupts (25-75%) -> Climax Payoff (75-90%) -> Clean Close (90-100%).
4. 4. Cut Dead Air: Strip filler transitions ('Now let's talk about...', 'In conclusion...') and use brief intentional silence before peaks.
5. 5. Run Flatline Audit: Flag any stretch >20s (long) or >5s (Short) lacking visual or emotional shift.

## Output Contract
- **retention_blueprint:**
  - 3 Opening Hook Options (Frame-1 Visual + Line-1 Audio + SFX)
  - Time-Stamped Retention & Emotional Intensity Curve (0% -> 100%)
  - Pattern-Interrupt Schedule & Nested Open-Loop Map
  - Ending Payoff / Loop / Next-Video Bridge

## Failure Recovery
- **Failure:** Retention drops sharply in seconds 10-20 -> **Recovery:** Cut slow intro context by 60% and jump immediately into central visual proof, mystery, or character conflict.

## Anti-Patterns
- Opening with a 6-second spinning channel logo or 'Welcome back, smash subscribe!'.
- Hyper-frantic random whoosh/zoom spam every 0.8s with zero narrative substance.
- Dishonest clickbait hooks that fail to pay off (kills returning viewers).
- Announcing 'So in conclusion...' 45 seconds before the end.

## Worked Example
- **scenario:** 0-7s Hook for a 55s vertical Short on Bengal Muslin.
- **hook:** 0:00-0:03 VISUAL: Macro golden light—6 yards of translucent white cloth gliding cleanly through a gold finger ring. SFX: crisp silk whisper + bass swell. VO: 'This 200-year-old fabric from Dhaka was so fine, an entire sari fit inside a ring.' | 0:03-0:07 OPEN LOOP: Dark colonial harbor. VO: 'Then the secret vanished completely—until scientists tried one wild experiment.'

## Auto-Switch Triggers (Load Next Skill When)
- If Deepening earned emotional beats without melodrama -> load `emotional-storytelling`
- If Turning retention arc into a timed 2-column AV script -> load `av-script-narration-and-fact-citation-bridge`
- If Aligning thumbnail and title CTR promise with hook -> load `video-thumbnail-title-and-metadata`

## Verification Checklist
- [ ] Opening 0-3s/0-15s fulfills and escalates Title+Thumbnail with zero filler.
- [ ] Open curiosity loop hooks attention honestly without clickbait betrayal.
- [ ] Pattern interrupts and emotional contrast eliminate flat stretches.
- [ ] Ending lands cleanly without premature 'In conclusion...' signposting.

---

## Skill: `15-ai-image-video/image-composition-framing-and-style-direction/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

# Image Composition, Aspect Framing & Visual Style Direction

## When to Use
- Composing cinema keyframes, YouTube thumbnails, vertical Shorts/Reels stills, posters, illustrations, historical scenes, or stylized 2D/3D art.
- Locking a cohesive visual art style across an entire series of images or an AI video project.

## When Not to Use
- Camera motion trajectories over time (use cinematic-camera-movement-and-blocking) or localized hand/face repair (use image-editing-inpainting-upscaling-and-restoration).

## Purpose
Ensure every generated image has gallery-grade visual flow, clean subject separation, platform-safe framing, and rock-solid artistic style consistency.

## Decision Rules
- **If** Target is a YouTube Thumbnail, Poster, or Banner needing overlaid text -> **Then** Compose for NEGATIVE SPACE upfront ('subject on right third facing left, clean dark uncluttered negative space across upper-left third for typography, bottom-right clear for timestamp').
- **If** Generating vertical 9:16 stills for Shorts/Reels vs horizontal 16:9 cinema -> **Then** Compose NATIVELY for exact aspect ratio: 9:16 uses vertical depth and keeps bottom 22% + right 15% free of faces/text for UI overlays; 16:9 uses horizontal leading lines and clean rule-of-thirds headroom.
- **If** Directing a Historical, Period, or Cultural scene (e.g., 18th-century Bengal, 1940s Dhaka) -> **Then** Specify period-accurate materials, architecture, clothing cuts, and light sources (oil lamps/daylight)—explicitly forbid modern anachronisms (wristwatches, plastic bottles, LED bulbs, concrete utility poles).
- **If** Locking a consistent visual style across 10-30 images in one project -> **Then** Define ONE immutable STYLE_LOCK phrase (Medium + Palette + Texture + Light Rule, <=25 words) and append it verbatim to every prompt without swapping synonyms.

## Workflow
1. 1. Lock Aspect Ratio & Safe Zones: Confirm 16:9 / 9:16 / 1:1 / 4:5 and reserve clean zones for UI overlays or text.
2. 2. Choose Deliberate Composition Geometry: Rule of Thirds, Centered Symmetry, Leading Lines, Foreground Depth Framing, Low/High/Dutch angle.
3. 3. Enforce Figure-Ground Separation: Separate subject via luminance contrast, color contrast, rim light, or optical blur.
4. 4. Lock Art Style & Era Rules: Pick exact aesthetic + period authenticity guardrails.
5. 5. Run 1-Second Squint Test: Confirm the eye hits the focal hero immediately and reads the mood effortlessly.

## Output Contract
- **art_direction_block:**
  - Aspect Ratio, Safe Zones & Negative-Space Placement
  - Composition Geometry & Camera Angle Rationale
  - Immutable STYLE_LOCK Phrase (verbatim reuse string)
  - Period / Cultural Authenticity & Anachronism Guardrails

## Failure Recovery
- **Failure:** Subject blends confusingly into a cluttered background -> **Recovery:** Add rim-light separation, lower background contrast/saturation ('softly blurred muted background'), and simplify background elements to 1-2 clean planes.

## Anti-Patterns
- Defaulting to flat centered passport-photo framing on every image.
- Generating a tight 16:9 landscape and brutally chopping faces to force 9:16.
- Swapping style adjectives randomly mid-project ('oil painting' -> '3D render' -> 'concept art').
- Letting modern LED signs, plastic cups, or watches sneak into historical scenes.

## Worked Example
- **scenario:** Immutable STYLE_LOCK + Composition for a 9:16 animated historical Reels series.
- **spec:** 9:16 vertical, subject in upper-middle 55%, darker quiet bottom 25% for Bangla captions. Low-angle framed through misty bamboo archways toward an antique wooden boat. STYLE_LOCK: 'hand-painted watercolor and fine ink linework animation still, warm sepia-gold highlights and deep river indigo shadows, visible cold-press paper grain, gentle poetic realism'.

## Auto-Switch Triggers (Load Next Skill When)
- If Adding detailed thumbnail/poster typography layout rules -> load `graphic-design`
- If Compiling complete 8-slot image generation prompts -> load `ai-image-prompt-engineering`
- If Locking repeatable character/environment sheets across shots -> load `character-sheet-and-visual-identity-lock`

## Verification Checklist
- [ ] Composition is engineered natively for the target aspect ratio and safe zones.
- [ ] Intentional framing geometry and figure-ground contrast direct the eye in <1 second.
- [ ] One concise immutable STYLE_LOCK phrase enforces series-wide consistency.
- [ ] Historical/cultural scenes include explicit era-accuracy and anti-anachronism cues.
