# Universal-AI-Skills Bundle: AI Image Generation & Cinematic Video Production (Part 6/9)

> Auto-generated copyright-safe bundle. Contains 4 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `15-ai-image-video/motion-graphics-vfx-and-upscaling/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

# Motion Graphics, Clean VFX Polish & Video Upscaling

## When to Use
- Adding title cards, documentary lower thirds, animated maps, data callouts, kinetic highlights, or clean Bangla/English on-screen text over video.
- Repairing AI clip flicker, low 720p resolution, or choppy 16fps output via interpolation and upscaling.

## When Not to Use
- Full dialogue subtitle/SRT captioning pipelines (use subtitles-captions-and-localization).

## Purpose
Add broadcast-grade polish and clear visual storytelling overlays—handling crisp text, data, and resolution upgrades cleanly in post instead of forcing AI video models to hallucinate them.

## Decision Rules
- **If** A documentary, explainer, or ad needs readable dates, names, locations, stats, or maps on screen -> **Then** NEVER ask an AI video generator to bake readable text/maps inside raw video—generate a clean uncluttered AI background plate and render razor-sharp vector Motion Graphics / Lower Thirds in post (FFmpeg `drawtext`/Pillow/CapCut/Resolve/Remotion).
- **If** Designing Lower Thirds, Title Cards, or Data Callouts -> **Then** Follow strict Broadcast Polish: max 2 lines of text, readable high contrast (>=4.5:1 via subtle dark scrim if over bright video), smooth 0.25-0.4s ease-out entry/exit, consistent brand fonts (Noto Sans Bengali for crisp Bangla), and strict safe-margin inset (>=8% from edges, clear of Shorts UI!).
- **If** Upgrading a choppy 16fps or soft 720p local/free AI video clip -> **Then** Apply gentle motion-compensated interpolation (RIFE -> 24fps, NEVER push 24fps cinema to soap-opera 60fps unless game/sports!) and restrained 2x upscaling (Real-ESRGAN / Topaz / Lanczos + light unsharp) WITHOUT over-sharpening halos or waxy faces.
- **If** Adding atmospheric VFX overlays (film dust, light leaks, subtle rain, vignette) -> **Then** Keep blend opacity restrained (10-25% Screen/Overlay) strictly matching scene lighting—heavy cheesy overlays scream amateur.

## Workflow
1. 1. Map Graphic Beats: Pull exact timestamps, text strings, locations, and data points directly from the locked AV Script.
2. 2. Design Cohesive Graphic Kit: Lock 1 Title Card style, 1 Lower-Third template, and 1 Callout/Highlight style matching the project's brand/color script.
3. 3. Fix Technical Clip Flaws First: Apply deflicker, clean 24fps interpolation (for 16fps local clips), and 2x upscaling BEFORE burning in crisp vector graphics so text stays razor sharp.
4. 4. Animate with Restraint: Smooth ease-out entries (250-400ms), sufficient reading hold time (`word_count / 2.5 + 1.2s` minimum!), clean exits.
5. 5. Safe-Zone & Bangla Glyph Check: Verify zero clipped edges, crisp Bangla juktakkhor rendering (use HarfBuzz/libass/Pillow-raqm/Resolve—watch for broken Bangla shaping in raw FFmpeg drawtext!), and clean mobile legibility.

## Output Contract
- **vfx_mograph_pack:**
  - Graphic Cue Sheet (Timecode | Element Type | Exact Text | Safe-Zone Placement | Hold Duration)
  - Upscale / Deflicker / FPS Interpolation Pipeline Spec
  - Bangla/Unicode Text-Shaping & Legibility Verification Note

## Failure Recovery
- **Failure:** Raw FFmpeg `drawtext` breaks Bangla complex script/juktakkhor shaping -> **Recovery:** Render crisp transparent PNG text/lower-third cards using HTML/CSS headless browser, Pillow+HarfBuzz/raqm, or Figma/Canva, then composite cleanly with FFmpeg `overlay` filter—guarantees 100% flawless Bangla typography!

## Anti-Patterns
- Using raw unshaped FFmpeg `drawtext` on Bangla script without verifying juktakkhor rendering.
- Over-upscaling soft faces until eyes look glassy/alien and edges glow with white sharpen halos.
- Flashing data callouts for 0.8 seconds—far too fast for humans to read.
- Covering faces or Shorts right-side buttons with cluttered bouncing text graphics.

## Worked Example
- **scenario:** Compositing a crisp transparent Bangla/English Lower-Third PNG cleanly over 1080p video via FFmpeg with smooth fade.
- **command:** ffmpeg -y -i scene01.mp4 -loop 1 -i lower_third_sonargaon.png -filter_complex "[1:v]format=rgba,fade=t=in:st=1.0:d=0.35:alpha=1,fade=t=out:st=4.5:d=0.35:alpha=1[ov];[0:v][ov]overlay=0:0:shortest=1,format=yuv420p" -c:v libx264 -crf 17 -c:a copy scene01_gfx.mp4

## Auto-Switch Triggers (Load Next Skill When)
- If Applying brand typography and color rules to graphic overlays -> load `brand-identity`
- If Handling full dialogue subtitles and burned-in Shorts captions -> load `subtitles-captions-and-localization`
- If Checking safe zones across 16:9 and 9:16 exports -> load `multi-format-mastering-and-reframing`

## Verification Checklist
- [ ] All readable text, dates, and maps are crisp post-production overlays (not blurry AI video text).
- [ ] Graphics stay strictly inside safe zones with >=4.5:1 contrast and enough hold time to read.
- [ ] Bangla/complex Unicode glyphs verified shaped cleanly (PNG overlay fallback used if drawtext breaks).
- [ ] Upscaling and interpolation add sharpness cleanly without waxy faces or soap-opera stutter.

---

## Skill: `15-ai-image-video/multi-format-mastering-and-reframing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

# One-Project Multi-Format Mastering (16:9 YouTube + 9:16 Shorts)

## When to Use
- Producing BOTH a 16:9 YouTube video and 1-3 companion 9:16 Shorts/Reels from the same project without shooting/generating everything twice.
- Reframing widescreen footage to vertical cleanly without chopping off faces, text, or key props.

## When Not to Use
- Standalone single-format static thumbnail/poster design (use graphic-design or video-thumbnail-title-and-metadata).

## Purpose
Multiply distribution reach cleanly from one single production pipeline while ensuring the 9:16 vertical version feels purposefully crafted—never like a lazy chopped center-crop.

## Decision Rules
- **If** Cropping a 16:9 shot into 9:16 vertical (`1080x1920`) -> **Then** NEVER apply one blind static center-crop across the whole video (slices off off-center faces and text!)—track the active subject's horizontal X-center per shot (dynamic pan/crop), use split-screen / blurred-backdrop + clean framed inset ONLY for wide maps/diagrams, or regenerate critical 9:16 hero hook shots natively.
- **If** Checking 9:16 Vertical Platform Safe Zones (YouTube Shorts / Instagram Reels / TikTok) -> **Then** Keep ALL faces, key visual subjects, and burned-in text strictly inside the **Safe Core**: clear top **12-14%** (status/tabs), bottom **22-25%** (caption/channel/audio bar), and right **15%** (like/comment/share icons).
- **If** Cutting a 35-to-58 second Short/Reel from a longer 16:9 YouTube video -> **Then** RE-EDIT for standalone vertical impact: open with a brand-new 0-2.5s visual+audio hook (do NOT start mid-sentence from minute 2:14!), tighten pacing 25% faster, close with a crisp self-contained payoff or seamless loop, and optionally point viewers to the full video via pinned link.
- **If** Exporting Platform-Compliant Masters -> **Then** YouTube 16:9: `1920x1080` (or `3840x2160` 4K), 24/30fps, H.264 High `yuv420p` CRF 16-18, `+faststart`, AAC 192k 48kHz `-14 LUFS`. Shorts/Reels 9:16: `1080x1920`, <=59s (or platform current cap), identical crisp codec & loudness.

## Workflow
1. 1. Lock 16:9 Master First (or Shoot/Generate Center-Safe): Finalize the 16:9 YouTube master cleanly before extracting companion vertical cuts.
2. 2. Select Golden Vertical Slice(s): Pick the 1-3 highest-tension, self-contained 35-58s stories/reveals that work standalone for cold Shorts viewers.
3. 3. Reframe Shot-by-Shot: Apply per-shot subject-centered X-crop (or native 9:16 keyframe/I2V for hook shot) + clean inset framing for wide maps/charts.
4. 4. Re-Pace & Add Safe-Zone Captions: Tighten dead air by 20-30%, add punchy 0-2.5s visual hook, apply safe-zone `.ass` captions clearing bottom 25% and right 15%.
5. 5. Export & Inspect Both Masters: Verify exact dimensions (`1920x1080` and `1080x1920`), safe-zone overlay check, loudness `-14 LUFS`, and playback smoothness.

## Output Contract
- **multi_format_delivery_pack:**
  - 16:9 YouTube Master Spec (`1920x1080` / `4K`, soft `.srt`, full runtime)
  - 9:16 Short/Reel Reframe Table (`Shot ID | Subject Crop X-Offset | Safe-Zone Check | Standalone Hook`)
  - Executable FFmpeg Per-Shot Reframe & Export Commands

## Failure Recovery
- **Failure:** A wide 16:9 two-person dialogue shot cannot fit both speakers simultaneously in 9:16 -> **Recovery:** Cut dynamically between Speaker A (left crop) and Speaker B (right crop) on spoken turns—turns a flat wide shot into an energetic vertical edit!

## Anti-Patterns
- Running one blind centered `crop=ih*9/16:ih` across an entire 16:9 film and slicing speakers' heads in half.
- Posting a random 45-second middle clip with zero opening hook and an abrupt cut-off ending.
- Letting burned-in captions or lower thirds sit directly under the Reels/Shorts right-side icons or bottom caption bar.
- Stretching or letterboxing 16:9 with huge ugly black bars on a vertical 9:16 Short.

## Worked Example
- **scenario:** FFmpeg subject-tracked crop from 1920x1080 (subject centered at x=620) to 1080x1920 vertical Short.
- **command:** ffmpeg -y -i shot_16x9.mp4 -vf "crop=608:1080:316:0,scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p" -c:v libx264 -crf 17 -movflags +faststart -c:a aac -b:a 192k -ar 48000 shot_9x16.mp4

## Auto-Switch Triggers (Load Next Skill When)
- If Styling safe-zone burned-in captions for the 9:16 vertical export -> load `subtitles-captions-and-localization`
- If Packaging high-CTR thumbnail, title, and metadata for YouTube -> load `video-thumbnail-title-and-metadata`
- If Running final delivery QA across both 16:9 and 9:16 masters -> load `video-qa-defect-detection-and-delivery-gate`

## Verification Checklist
- [ ] Every 9:16 shot tracks active subject framing cleanly (zero sliced heads or off-frame action).
- [ ] All faces, graphics, and captions clear top 14%, bottom 25%, and right 15% vertical UI overlays.
- [ ] Short/Reel cut opens with a standalone 0-2.5s hook and closes cleanly.
- [ ] Both 16:9 and 9:16 masters pass codec (`h264 yuv420p +faststart`), 48kHz, and `-14 LUFS` checks.

---

## Skill: `15-ai-image-video/music-scoring-and-audio-mixing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

# Music Scoring, Auto-Ducking & -14 LUFS Broadcast Audio Mixing

## When to Use
- Selecting/prompting background music, balancing voiceover clarity over music/SFX, and mastering final stereo audio for YouTube 16:9, Shorts/Reels 9:16, or podcasts.
- Fixing muddy audio, overpowering background music drowning out narration, harsh clipping, or too-quiet exports.

## When Not to Use
- Recording/generating voiceover takes themselves (use ai-voiceover-dialogue-and-lipsync) or spotting foley (use cinematic-sound-design-and-foley).

## Purpose
Make every final video sound crisp, balanced, warm, and loud-enough on both cheap phone speakers and headphones—with 100% intelligible dialogue and zero distortion.

## Decision Rules
- **If** Setting final integrated loudness targets for online video delivery -> **Then** Master strictly to **-14 LUFS integrated** (tolerance +-1 LU) with **True Peak <= -1.0 dBTP** at **48 kHz Stereo** for YouTube, Shorts, Reels, and TikTok (use -16 LUFS for stereo podcasts)—NEVER leave audio un-normalized at -28 LUFS (whisper quiet) or brickwall-clipped at 0 dBFS.
- **If** Balancing Music under spoken Narration/Dialogue -> **Then** Keep voice 100% king: duck music smoothly by 12-18 dB underneath speech (typical music bed sits ~-20 to -26 dB below peak voice) using gentle `sidechaincompress` or manual volume automation (150-300ms smooth release), AND carve a subtle -2 to -3 dB EQ dip around 1.5-3.5 kHz in the music track so voice clarity cuts right through without turning music completely off.
- **If** Choosing or prompting background music for narrated videos -> **Then** ALWAYS choose **INSTRUMENTAL ONLY** music (zero competing lead vocals under narration!) matching scene tempo and emotional shifts; swell music briefly (+4-6 dB) during intentional silent visual breath beats.
- **If** Running FFmpeg `loudnorm` for final master export -> **Then** Explicitly add `-ar 48000` after `loudnorm` (because `loudnorm` internally upsamples to 192 kHz!) and verify final measured LUFS/True Peak on the exported file.

## Workflow
1. 1. Score Emotionally & Clear Rights: Pick or generate instrumental tracks matching Act 1/2/3 emotional shifts; verify commercial copyright clearance (log track license/AI tier terms).
2. 2. Prep Clean Stems: Align 48kHz stereo `VO_STEM.wav`, `AMB_STEM.wav`, `SFX_STEM.wav`, and `MUSIC_STEM.wav` to exact locked video timeline.
3. 3. Carve & Duck for Voice Clarity: High-pass voice (80Hz), dip music slightly in vocal clarity band (2-3kHz), apply smooth sidechain ducking triggered by VO stem so music breathes naturally during pauses.
4. 4. Check Mono & Phone-Speaker Translation: Collapse mix briefly to mono/small speaker check—confirm voice stays crystal clear and bass never buzzes.
5. 5. Master to -14 LUFS / -1 dBTP: Run FFmpeg `loudnorm=I=-14:TP=-1.0:LRA=11` (2-pass preferred for broadcast precision) + `-ar 48000` -> export `04_audio/FINAL_MASTER_14LUFS.wav`.

## Output Contract
- **mix_master_sheet:**
  - Music Cue Sheet (Timecode | Mood/BPM | Instrumental Track | License Status)
  - Stem Hierarchy Levels (VO Peak | SFX | Ambience | Ducked Music Bed)
  - Executable FFmpeg Sidechain-Duck + Loudnorm (-14 LUFS / -1 dBTP / 48kHz) Pipeline
  - Loudness & Phone-Speaker Check Status (PASS / NOT RUN)

## Failure Recovery
- **Failure:** Music pumps awkwardly up and down between every single syllable (harsh sidechain pumping) -> **Recovery:** Increase `sidechaincompress` release time to 450-800ms and lower ratio to 3:1-4:1 (or automate smooth manual -16dB fader rides per sentence block) so ducking feels invisible.

## Anti-Patterns
- Playing loud vocal pop songs underneath narration so words clash unintelligibly.
- Mixing solely on bass-heavy headphones and never checking how muffled the voice sounds on a phone speaker.
- Leaving sudden abrupt cuts in background music instead of clean 0.5-1.5s fade-outs or musical phrase endings.
- Skipping `-14 LUFS` normalization so your video plays half as loud as every neighboring YouTube video.

## Worked Example
- **scenario:** Executable FFmpeg mix: auto-duck music under clean VO + add ambience + master to -14 LUFS.
- **command:** ffmpeg -y -i VO_STEM.wav -i MUSIC_STEM.wav -i AMB_STEM.wav -filter_complex "[0:a]asplit=2[vo_main][vo_sc];[1:a]volume=-14dB,equalizer=f=2500:t=q:w=1.2:g=-3[mus_eq];[mus_eq][vo_sc]sidechaincompress=threshold=0.03:ratio=4:attack=30:release=500[mus_duck];[2:a]volume=-26dB[amb];[vo_main][mus_duck][amb]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.0:LRA=11" -ar 48000 -ac 2 FINAL_MASTER_14LUFS.wav

## Auto-Switch Triggers (Load Next Skill When)
- If Muxing the mastered -14 LUFS audio track cleanly into final MP4 -> load `video-assembly-and-ffmpeg-rendering`
- If Auditing music/AI audio commercial copyright and Content ID safety -> load `ai-media-copyright-license-and-disclosure`
- If Verifying final audio sync, clipping, and LUFS in Delivery QA -> load `video-qa-defect-detection-and-delivery-gate`

## Verification Checklist
- [ ] All music under narration is instrumental-only with cleared commercial rights.
- [ ] Voice remains 100% intelligible via smooth ducking and subtle vocal-band EQ space.
- [ ] Final stereo master hits -14 LUFS (+-1 LU), True Peak <= -1.0 dBTP, 48kHz.
- [ ] Zero harsh music cuts, clipping distortion, or jarring pumping artifacts remain.

---

## Skill: `15-ai-image-video/photorealism-optics-and-studio-lighting/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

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
