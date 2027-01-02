# Universal-AI-Skills Bundle: AI Image Generation & Cinematic Video Production (Part 3/9)

> Auto-generated copyright-safe bundle. Contains 4 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `15-ai-image-video/cinematic-camera-movement-and-blocking/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

# Cinematic Camera Movement, Blocking & Axis Continuity

## When to Use
- Choosing exact camera movements, lens dynamics, and character/subject spatial blocking for every shot in a storyboard or AI video prompt.
- Fixing dizzy, erratic, disorienting, or static-boring AI video camera behavior.

## When Not to Use
- Static single-frame still optics with zero movement (use photorealism-optics-and-studio-lighting).

## Purpose
Make every camera movement serve an unmistakable emotional purpose while obeying spatial continuity (180-degree rule, eyelines) and staying within AI video models' clean motion physics.

## Decision Rules
- **If** Specifying camera motion inside a 4-to-5 second AI video shot -> **Then** Enforce the **One-Motivated-Move Rule**: pick ONLY ONE clean camera motion per clip (e.g., slow dolly push-in OR smooth lateral truck left OR locked tripod)—NEVER stack 3 simultaneous moves ('zoom in while orbiting 360 and tilting up with handheld shake'), which triggers warping and melted backgrounds.
- **If** Matching camera move to exact emotional subtext -> **Then** Use deliberate film grammar: Slow Push-In = rising intimacy/realization/dread; Slow Pull-Back = isolation/scale reveal; Lateral Tracking = momentum/journey with strong foreground parallax; Locked Static Tripod = observational tension/comedy/quiet power; Subtle Handheld = documentary urgency; Slow Tilt/Crane Up = awe/reveal.
- **If** Cutting between two characters in dialogue or a chase across consecutive shots -> **Then** Enforce the **180-Degree Axis & Eyeline Match**: keep Character A consistently looking left-to-right and Character B right-to-left across reverse angles, and keep movement direction consistent (left->right) across cuts unless a visible neutral bridge shot resets the axis.
- **If** Creating dramatic cinematic depth during lateral or dolly movement -> **Then** Place a clear FOREGROUND element (doorframe, misty leaves, railing, shoulder silhouette) closer to the lens so genuine 3D parallax sells real physical camera movement.

## Workflow
1. 1. Assign Emotional Motivation: State WHY the camera moves (or deliberately stays still) on each shot.
2. 2. Lock Spatial Blocking & Axis: Sketch subject positions, facing direction (L->R / R->L), eyeline height, and foreground/background depth planes.
3. 3. Pick 1 Clean Camera Trajectory + Speed: Specify direction, speed ('very slow', 'steady medium'), and lens stability ('smooth gimbal/dolly' vs 'subtle handheld micro-sway').
4. 4. Check Cross-Cut Continuity: Verify incoming and outgoing motion directions, eyelines, and focal-length transitions feel seamless across cuts.
5. 5. Translate to Prompt-Safe Language: Convert technical direction into concrete motion phrases AI video generators interpret accurately.

## Output Contract
- **camera_blocking_spec:**
  - Shot ID & Emotional Intent of Motion
  - Exact Single Camera Move + Speed + Stability Cue
  - Spatial Blocking & 180-Degree Screen Direction (`L->R` / `R->L` / Center)
  - Foreground Parallax Anchor & Eyeline Continuity Note

## Failure Recovery
- **Failure:** AI video model ignores subtle dolly move or hallucinates wild spinning camera orbits -> **Recovery:** Switch to explicit camera-control sliders/parameters if supported, simplify prompt motion to 'locked tripod with subtle subject motion' (or use First-Frame + Last-Frame zoomed keyframe interpolation for rock-solid push-ins).

## Anti-Patterns
- Stacking pan + tilt + orbit + zoom inside one 4-second clip.
- Crossing the 180-degree line randomly so characters appear to look the same direction instead of at each other.
- Using frantic unmotivated drone orbits on quiet intimate emotional scenes.
- Prompting ambiguous camera terms ('cool dynamic cinematic camera movement') that cause random AI swooping.

## Worked Example
- **scenario:** 2-shot dialogue reverse cut obeying 180-degree axis and foreground parallax.
- **shots:**
  - S03-SH01 (4s): Medium close-up over Character B's blurred right shoulder (foreground parallax); Character A positioned left-third facing screen-right; very slow smooth dolly push-in on A's face as she hesitates.
  - S03-SH02 (4s): Matching reverse MCU over Character A's blurred left shoulder; Character B positioned right-third facing screen-left; locked static tripod holding B's cold stare.

## Auto-Switch Triggers (Load Next Skill When)
- If Compiling camera moves into full temporal video prompts -> load `cinematic-video-prompt-compiler`
- If Controlling complex action and avoiding AI motion-physics glitches -> load `motion-action-and-physics-control`
- If Laying out full scene shot progression -> load `cinematic-storyboarding-and-shot-list`

## Verification Checklist
- [ ] Each 4-5s shot uses at most ONE clear, emotionally motivated camera movement.
- [ ] Screen direction (180-degree axis) and eyelines hold cleanly across cuts.
- [ ] Foreground/midground/background depth layers support real parallax where camera moves.
- [ ] Camera instructions use unambiguous concrete phrasing (no vague 'epic dynamic camera').

---

## Skill: `15-ai-image-video/cinematic-color-grading-and-shot-matching/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

# Cinematic Color Grading & Cross-Clip Shot Matching

## When to Use
- When clips from different AI generations or models shift slightly in warmth, contrast, saturation, or black levels between consecutive cuts.
- Applying a clean theatrical film finish (DaVinci Resolve / CapCut / FFmpeg eq+curves+lut3d) without crushing shadows or turning skin orange.

## When Not to Use
- Planning pre-production scene lighting palettes before generating images (use cinematic-lighting-color-and-atmosphere).

## Purpose
Erase the telltale 'stitched AI clips' look by matching every shot's exposure, black point, white balance, and grain texture into one continuous optical film stock.

## Decision Rules
- **If** Grading a multi-shot AI video sequence -> **Then** ALWAYS execute in strict 2-Pass Order: Pass 1 = SHOT MATCHING (pick 1 Hero Reference Shot per scene -> match all neighbor clips' black point, midtone exposure, white balance, and saturation to the Hero FIRST); Pass 2 = CREATIVE LOOK/LUT applied UNIFORMLY across the whole matched scene—never slap a heavy LUT on unmatched clips!
- **If** Grading scenes with human faces (especially warm South Asian / diverse skin tones) -> **Then** Protect natural skin tones on the vectorscope skin-tone line—NEVER push teal-orange split toning or high saturation so far that faces turn neon orange, gray, or bruised magenta.
- **If** Unifying sharp 4K stills alongside slightly softer AI video clips -> **Then** Add ONE subtle, uniform 35mm fine film grain pass (e.g., FFmpeg `noise=alls=4:allf=t+u` or subtle Resolve grain) + light halation/sharpen match across the ENTIRE assembled timeline—uniform grain glues mixed AI textures together magically.
- **If** Using a Creative LUT (.cube) -> **Then** Dial LUT intensity down to **25% to 55%** (never 100% raw crushing!) and verify Rec.709 broadcast-safe highlights/shadows (no clipped white blobs or muddy crushed blacks).

## Workflow
1. 1. Pick 1 Hero Anchor Clip per Scene: Choose the cleanest, best-exposed clip in each scene as the visual target.
2. 2. Pass 1 — Primary Shot Match: Match Lift (shadows), Gamma (midtones), Gain (highlights), White Balance (temp/tint), and Saturation of every clip in the scene to the Hero Anchor.
3. 3. Fix Exposure Flicker (if any): Apply gentle deflicker on clips with mild brightness pumping.
4. 4. Pass 2 — Cohesive Creative Look: Apply restrained scene Color Script tint/LUT (25-55% blend) protecting natural skin tones.
5. 5. Final Texture Glue & Scope Check: Apply subtle uniform grain across all clips + stills; check consistency across adjacent cuts on both phone OLED and standard displays.

## Output Contract
- **color_grade_pack:**
  - Hero Anchor Shot per Scene & Per-Clip Primary Match Adjustments
  - Creative Look / LUT Spec (Strength %, Shadow/Highlight Tint, Skin-Tone Guard)
  - Uniform Grain & Texture Glue Filter (DaVinci/CapCut spec + FFmpeg eq/lut3d/noise filterchain)

## Failure Recovery
- **Failure:** One clip is wildly over-saturated or has a baked neon magenta tint compared to its scene neighbors -> **Recovery:** Neutralize its white balance and drop its saturation by 25-40% in Pass 1 BEFORE applying the shared scene grade; if still jarring, lower contrast slightly and match black lift cleanly.

## Anti-Patterns
- Dropping a 100% heavy teal-orange LUT over unmatched clips (amplifies color jumps between cuts!).
- Leaving 4K stills razor-clean while adjacent I2V clips look slightly softer with different grain (instant visual seam).
- Crushing dark shadows into solid #000000 blocks or blowing out faces to harsh clipped white.
- Over-saturating greens and skin tones so realistic footage looks like a cheap mobile filter.

## Worked Example
- **scenario:** FFmpeg subtle shot-match + LUT + uniform 35mm grain glue command.
- **command:** ffmpeg -y -i matched_timeline.mp4 -vf "eq=contrast=1.04:brightness=-0.01:saturation=0.95,curves=preset=vintage,noise=alls=4:allf=t+u,format=yuv420p" -c:v libx264 -crf 17 -c:a copy graded_master.mp4

## Auto-Switch Triggers (Load Next Skill When)
- If Planning act-by-act pre-production color scripts -> load `cinematic-lighting-color-and-atmosphere`
- If Fixing clip flicker, upscaling, or adding clean motion graphics -> load `motion-graphics-vfx-and-upscaling`
- If Auditing cross-cut color consistency in final QA -> load `video-qa-defect-detection-and-delivery-gate`

## Verification Checklist
- [ ] Pass 1 Shot Matching unified exposure, black levels, and white balance BEFORE creative LUT.
- [ ] Human skin tones remain natural and un-clipped across all lighting scenes.
- [ ] Uniform subtle grain/sharpness glues 4K stills and I2V clips cleanly together.
- [ ] Verified Rec.709 legibility on both bright mobile screens and dark viewing rooms.

---

## Skill: `15-ai-image-video/cinematic-lighting-color-and-atmosphere/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

# Cinematic Lighting, Color Scripts & Atmospheric Depth

## When to Use
- Planning the lighting mood, color palette progression (Color Script), and living atmospheric cues across scenes of an AI video or short film.
- Preventing lighting jumps, exposure flickering, or sterile flat CGI atmosphere between consecutive video shots.

## When Not to Use
- Post-production LUT/color-matching adjustments across already-rendered clips (use cinematic-color-grading-and-shot-matching).

## Purpose
Use light, shadow contrast, color evolution, and subtle air texture to steer viewer emotion unconsciously while locking physical light stability across every shot of a scene.

## Decision Rules
- **If** Designing color across a full short film, documentary, or YouTube story -> **Then** Build a 3-to-4 beat **Color Script** mapping emotional shifts (e.g., Act 1: warm amber nostalgia -> Act 2: desaturated cool slate tension -> Climax: stark high-contrast chiaroscuro + single practical warm accent -> Resolution: soft natural dawn gold)—never stay monotonously one tint OR shift colors chaotically.
- **If** Preventing AI video exposure flicker and lighting jumps during motion -> **Then** Lock ONE stable motivated light direction and exposure per scene (`consistent steady warm tungsten overhead practical key, stable exposure, zero lighting flicker`)—AVOID rapid strobing lights, lightning flashes, or wild neon shifts unless intentionally isolated to a 1-2s cut.
- **If** Making static or slow AI video shots feel genuinely alive and theatrical -> **Then** Layer subtle **Living Atmosphere** (slowly drifting dust motes in a sunbeam, gentle rising tea steam, fine rain streaks catching backlight, subtle curtain/foliage breeze)—atmospheric micro-motion sells realism 10x better than exaggerated character gestures.
- **If** Balancing light contrast for dark/night scenes in AI video -> **Then** Always anchor dark scenes with at least ONE motivated practical highlight (lantern, streetlamp, monitor glow, moonlit wet reflection) so shadow detail stays rich instead of crushing into muddy noisy black.

## Workflow
1. 1. Author Project Color Script: Lock dominant + accent color palettes for each Act/Chapter matching the emotional arc.
2. 2. Lock Per-Scene Lighting Rig: Define Key Direction, Hard/Soft Quality, Shadow Contrast Ratio (Low-Key moody vs High-Key clean), Practical Sources, and Exposure Stability.
3. 3. Add Living Atmospheric Cues: Assign 1-2 subtle physical air/weather textures matching the environment (dust, mist, rain, heat shimmer, embers).
4. 4. Sync with Visual Bible: Record exact lighting/atmosphere strings per Scene inside `visual-bible-and-continuity-lock` so Keyframe Images and Video Prompts inherit identical look.
5. 5. Pre-Check Post-Grade Compatibility: Leave clean highlight/shadow headroom (avoid baked extreme oversaturation or crushed blacks so post color-matching works cleanly).

## Output Contract
- **color_lighting_script:**
  - Act-by-Act Color Script (Emotional Beat | Dominant Hue | Accent | Contrast Ratio)
  - Per-Scene Motivated Lighting Lock (Key Side | Practical Sources | Exposure Stability Cue)
  - Living Atmosphere Layer (1-2 Subtle Micro-Motion Cues per Scene)

## Failure Recovery
- **Failure:** Rendered AI video clip pumps brightness/flickers mid-shot when camera pans across a window -> **Recovery:** Anchor prompt with 'locked manual exposure, steady consistent lighting throughout clip', reduce camera pan angle away from direct glare, or stabilize mild exposure flicker in post grading.

## Anti-Patterns
- Applying cliché hyper-saturated cyan-and-orange neon lighting to every genre including grounded documentaries.
- Crushing night scenes into pitch-black darkness with zero motivated rim or practical separation.
- Changing sun direction or daylight-to-night mood accidentally between two shots of the same 30-second scene.
- Overdoing thick artificial fog until faces turn washed-out and gray.

## Worked Example
- **scenario:** 3-Act Color & Atmosphere Script for a 3-minute historical documentary.
- **script:**
  - Act 1 (Golden Heritage): Warm sunlit ivory & golden ochre; directional late-afternoon slatted-window key; drifting cotton dust motes.
  - Act 2 (Colonial Decline): Muted cool monsoon slate & wet charcoal; overcast diffused gray sky + lone warm oil-lantern practical; fine diagonal rain mist.
  - Act 3 (Modern Revival): Crisp natural morning daylight with clean terracotta & warm white balance; soft open-courtyard bounce.

## Auto-Switch Triggers (Load Next Skill When)
- If Matching color and exposure across rendered clips in post-production -> load `cinematic-color-grading-and-shot-matching`
- If Locking per-scene lighting inside the Master Visual Bible -> load `visual-bible-and-continuity-lock`
- If Compiling lighting and atmosphere into still keyframes first -> load `photorealism-optics-and-studio-lighting`

## Verification Checklist
- [ ] Project Color Script evolves intentionally with the story's emotional arc.
- [ ] Every scene locks consistent motivated light direction, contrast, and steady exposure.
- [ ] Subtle living atmospheric elements add natural realism without washing out faces.
- [ ] Highlights and shadows preserve clean headroom for post-production color matching.

---

## Skill: `15-ai-image-video/cinematic-sound-design-and-foley/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

# Cinematic Sound Design, Foley & 3D Ambience

## When to Use
- Designing the non-music soundscape for any AI short film, documentary, explainer, or Short/Reel where silent AI video clips feel sterile or disconnected.
- Prompting AI SFX generators or curating royalty-free foley/ambience layers cleanly.

## When Not to Use
- Final loudness leveling and music sidechain ducking (use music-scoring-and-audio-mixing).

## Purpose
Glue separate AI visual cuts into one believable physical room—making viewers FEEL wind, wood, footsteps, rain, and tension subconsciously.

## Decision Rules
- **If** Sound-designing ANY scene made of stitched silent AI clips -> **Then** Build the Mandatory **3-Layer Cinema Sound Stack**: Layer 1 = CONTINUOUS AMBIENCE / ROOM TONE running smoothly UNDER every cut in the scene (glues cuts seamlessly so silence never drops dead between clips!); Layer 2 = SYNCED FOLEY matching visible actions (cloth rustle, footsteps, wooden loom click, door latch); Layer 3 = EDITORIAL TRANSITIONS (subtle risers, low sub-impacts, whooshes strictly on major shifts).
- **If** Using transition SFX (whooshes, risers, bass hits) in YouTube/Shorts -> **Then** Use RESTRAINT—trigger crisp transitions ONLY on real visual/narrative shifts (hook hit, chapter change, reveal, map zoom); whoosh-spamming every 2-second cut makes videos sound cheap and exhausting.
- **If** Heightening a peak dramatic turn, shock, or emotional beat -> **Then** Use **STRATEGIC SILENCE** (drop music and heavy ambience cleanly for 0.5-1.5 seconds right before or right after the peak word/reveal)—silence hits harder than any loud explosion.
- **If** Prompting AI SFX generators (or sourcing royalty-free SFX) -> **Then** Describe exact physical material + action + acoustic space ('close-mic wooden bamboo loom shuttle sliding softly, dry indoor clay room, zero music, zero background hiss') and log license clearance immediately.

## Workflow
1. 1. Spot the Cut (SFX Cue Sheet): Walk through the locked timeline marking every location change (Ambience), visible physical motion (Foley), and emotional peak (Riser/Impact/Silence).
2. 2. Lay Continuous Ambience Beds First: Extend room tone/weather smoothly across all shots in each scene with 0.5-1.0s crossfades at scene shifts (J/L audio overlaps!).
3. 3. Spot Synced Foley Accurately: Align physical sounds to the exact frame of visual contact (footstep landing, teacup touching table, switch click) with realistic perspective volume (close-up louder/brighter, wide shot softer/distant).
4. 4. Add Restraint-Driven Editorial Hits & Silence: Place subtle bass swells or clean dropouts strictly on major story turns.
5. 5. Export Clean Separate SFX & Ambience Stems (`AMB_STEM.wav`, `SFX_STEM.wav`) with generous headroom (-12 to -24 dB relative to voice).

## Output Contract
- **sfx_spotting_sheet:**
  - Timecode | Shot ID | Layer (AMBIENCE | FOLEY | TRANSITION | SILENCE)
  - Exact Sound Description / AI SFX Prompt + Perspective (Close vs Distant)
  - Target Relative Level (Subtle Bed -28dB | Mid Foley -18dB | Accent -12dB) & License Tag

## Failure Recovery
- **Failure:** A scene feels weirdly hollow or jarring every time the camera cuts between two AI clips -> **Recovery:** Add a single continuous low-level environmental room tone / subtle wind / distant city hum running unbroken beneath ALL shots of that scene at -28 to -34 dB—instant cinematic cohesion!

## Anti-Patterns
- Leaving dead digital zero-silence under dialogue/clips so cuts sound harsh and artificial.
- Spamming loud stock whoosh + boom + glitch sounds on every minor cut.
- Placing loud close-mic foley on a distant wide establishing shot (breaks spatial realism).
- Using unlicensed copyrighted movie sound effects or audio tracks.

## Worked Example
- **scenario:** 3-layer sound spotting for opening 10s of Bengal Muslin documentary.
- **sheet:**
  - 0:00-0:10 [AMBIENCE, -30dB]: Warm quiet sunlit workshop room tone + faint distant village birds (runs unbroken across Shots 1-2).
  - 0:00.5-0:03.2 [FOLEY, -18dB]: Close-mic delicate silk/cotton fabric sliding softly through metal ring.
  - 0:03.1 [TRANSITION, -14dB]: Subtle low resonant tanpura/sub swell bridging cleanly into the 1750s river map.

## Auto-Switch Triggers (Load Next Skill When)
- If Mixing ambience, foley, voice, and music cleanly to -14 LUFS -> load `music-scoring-and-audio-mixing`
- If Auditing commercial licenses for SFX and music assets -> load `ai-media-copyright-license-and-disclosure`
- If Designing audio-only drama soundscapes -> load `podcast-audio-drama`

## Verification Checklist
- [ ] Continuous ambience/room tone bridges all shots inside each scene smoothly.
- [ ] Key visible physical actions have frame-accurate, perspective-matched foley.
- [ ] Transition SFX are used with restraint; dramatic silence amplifies peak moments.
- [ ] All SFX/ambience assets have verified royalty-free or cleared commercial rights.
