# Universal-AI-Skills Bundle: AI Image Generation & Cinematic Video Production (Part 7/9)

> Auto-generated copyright-safe bundle. Contains 4 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `15-ai-image-video/subtitles-captions-and-localization/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

# Subtitles, Burned-In Captions & Multilingual Localization

## When to Use
- Generating accurate closed captions (SRT/VTT) for YouTube 16:9 or high-retention burned-in captions for 9:16 Shorts/Reels.
- Translating, adapting, and time-syncing subtitles or voiceover dubs between Bangla, English, and other languages.

## When Not to Use
- Title cards, animated maps, or documentary lower-third callouts (use motion-graphics-vfx-and-upscaling).

## Purpose
Maximize silent-autoplay retention and global accessibility with crystal-clear, properly timed, culturally natural captions that never get hidden behind platform UI buttons or suffer broken Bangla fonts.

## Decision Rules
- **If** Delivering captions for YouTube 16:9 Long-Form vs 9:16 Shorts/Reels -> **Then** YouTube 16:9 -> upload clean UTF-8 **Soft Subtitles (`.srt`/`.vtt`)** so viewers toggle languages cleanly and YouTube indexes text for SEO (never burn giant permanent captions across cinema widescreen!); Shorts/Reels 9:16 -> burn clean high-contrast **2-to-4 word rhythmic captions** positioned strictly in the middle-lower safe band (above the bottom 22% caption/description UI overlay!).
- **If** Formatting readable subtitle lines -> **Then** Cap 16:9 SRT lines strictly at <=42 chars/line, max 2 lines, reading speed <=17-20 chars/sec, breaking cleanly at natural grammatical phrases (never orphan a preposition or split a person's name across two lines).
- **If** Burning Bangla or complex Unicode subtitles via FFmpeg (`subtitles=` / libass) -> **Then** ALWAYS specify an explicit Bangla-capable OpenType font (e.g., `Noto Sans Bengali` / `Hind Siliguri`) with UTF-8 `.ass` styling and inspect a rendered sample frame to confirm zero broken juktakkhor/vowel-sign rendering.
- **If** Localizing a video from English <-> Bangla or another language -> **Then** Adapt idioms, cultural references, and timing cleanly (translated text often runs 15-30% longer—tighten phrasing so dubs/captions still fit the exact shot duration without rushing!).

## Workflow
1. 1. Generate Exact Timestamps: Run local `faster-whisper` / `whisper` on the clean dry `VO_STEM_CLEAN_48k.wav` (not noisy mixed music!) to get word-level timing.
2. 2. Proofread & Punctuate Humanly: Fix proper nouns, historical names, numbers, and Bangla spellings manually (NEVER publish raw unedited auto-captions!).
3. 3. Format per Platform: Clean 2-line UTF-8 `.srt` for YouTube CC; tight 2-4 word styled `.ass` (white bold text, crisp dark outline/box, highlight color, safe-zone `MarginV`) for 9:16 Shorts.
4. 4. Localize (if multi-language): Translate meaning & tone naturally matching timecode reading speed; align localized VO takes to existing visual cuts.
5. 5. Verify Sync & Glyph Render: Spot-check start, middle, and end frames for sync drift, safe-zone clearance, and clean Bangla/Latin glyph shaping.

## Output Contract
- **caption_localization_pack:**
  - Verified UTF-8 `.srt` (16:9 Soft CC) & Styled `.ass` (9:16 Safe-Zone Burn-In)
  - Whisper + FFmpeg Burn-In Command (with explicit Unicode font & safe MarginV)
  - Localized Script/SRT Timing Parity Check

## Failure Recovery
- **Failure:** Whisper drops punctuation or mishears Bangla/historical names on noisy audio -> **Recovery:** Transcribe strictly from the dry `VO_STEM`, pass the locked AV script as `--initial_prompt` vocabulary hint, and run a 2-minute human proofread pass before burning in.

## Anti-Patterns
- Publishing raw unproofread AI auto-captions full of hilarious name typos.
- Placing Shorts captions in the bottom 15% of the frame right behind the TikTok/Reels username and description text.
- Burning huge neon yellow bouncing karaoke text across a serene 16:9 cinematic documentary.
- Literal word-for-word machine translations that sound unnatural and overrun shot lengths by 40%.

## Worked Example
- **scenario:** Whisper SRT generation + safe-zone FFmpeg burn-in for 9:16 Short.
- **commands:**
  - 1. Generate SRT from clean VO: whisper 04_audio/VO_STEM_CLEAN_48k.wav --model medium --output_format srt --output_dir 04_audio/
  - 2. Proofread 04_audio/VO_STEM_CLEAN_48k.srt -> convert to styled ASS with MarginV=380 (clears bottom 22% UI) & Fontname='Noto Sans Bengali'.
  - 3. Burn cleanly: ffmpeg -y -i short_9x16.mp4 -vf "ass=04_audio/captions_9x16.ass,format=yuv420p" -c:v libx264 -crf 17 -c:a copy short_9x16_captioned.mp4

## Auto-Switch Triggers (Load Next Skill When)
- If Reframing 16:9 masters into 9:16 Shorts with safe UI margins -> load `multi-format-mastering-and-reframing`
- If Cleaning dry voiceover stems before running Whisper -> load `ai-voiceover-dialogue-and-lipsync`
- If Verifying final caption sync and glyph legibility -> load `video-qa-defect-detection-and-delivery-gate`

## Verification Checklist
- [ ] Subtitles were generated from dry vocal stem and human-proofread for proper nouns/spelling.
- [ ] 16:9 uses clean soft UTF-8 SRT (<=42 chars/line); 9:16 burned-in captions clear bottom 22% and right 15% UI overlays.
- [ ] Bangla/Unicode fonts render cleanly with zero broken conjuncts/juktakkhor.
- [ ] Localized translations sound natural and match shot duration reading speeds.

---

## Skill: `15-ai-image-video/text-to-video-and-multi-shot-continuity/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

# Text-to-Video (T2V) & Multi-Shot Chaining Continuity

## When to Use
- Generating pure atmospheric/nature/abstract B-roll via Text-to-Video (T2V) or extending an action cleanly across 2+ chained clips.
- Orchestrating native multi-shot video models while preventing color shift, softening, and continuity breaks.

## When Not to Use
- Character-centric hero scenes where locked faces/wardrobe are required (use image-to-video-and-keyframe-animation first).

## Purpose
Avoid generational mush when extending clips and choose the right generation strategy (T2V vs I2V vs Multi-Shot) per shot for crisp continuity.

## Decision Rules
- **If** Deciding between T2V and Image-First I2V for a shot -> **Then** Use T2V ONLY for pure environment/weather/abstract shots with zero locked recurring characters; default to Image-First I2V for ANY shot containing a Visual Bible character, hero prop, or exact architecture.
- **If** Extending a clip past 5s via Last-Frame Extraction chaining -> **Then** NEVER feed a blurry/smeared final frame straight into I2V—extract the sharpest clean frame from the last 0.5s (ffmpeg -sseof -0.4 -i clip1.mp4 -frames:v 1), inspect/clean any warp first, THEN chain Clip 2; cap chains at 2-3 hops max before cutting to a fresh angle.
- **If** Using a native Multi-Shot video generator -> **Then** Separate shots cleanly with explicit timestamps ([0s-2.5s] Wide... [2.5s-5s] Cut to CU...), limit to 2-3 related angles in one location, and anchor shared Bible tokens.
- **If** Chained Clip 2 shows brightness/color shift at splice frame -> **Then** Match exposure/grade in post (cinematic-color-grading-and-shot-matching) or hide unavoidable seams behind a rhythmic action cut.

## Workflow
1. 1. Route Strategy: Tag each shot T2V (unanchored B-roll) | Native Multi-Shot | Last-Frame I2V Chain.
2. 2. Anchor T2V Prompts: Include all 6 prompt slots (framing, Bible subject/env, single motion, 0-5s beat, lighting/style lock, stability cues).
3. 3. Execute Clean Frame-Chaining: Extract sharp tail frame via FFmpeg -> repair/sharpen if softened -> animate Clip 2 preserving exact camera direction vector.
4. 4. Audit Seam Frame: Scrub across Clip1->Clip2 join at 100% zoom for luminance pop, direction reversal, or blur.

## Output Contract
- **multi_shot_plan:**
  - Strategy Choice (T2V | Multi-Shot | Last-Frame Chain) + Rationale
  - FFmpeg Last-Frame Extraction & Pre-Chain Cleanup Command
  - Compiled Shot Prompts with continuous motion vector & seam audit

## Failure Recovery
- **Failure:** 3-hop chained sequence looks muddy/soft by Hop 3 -> **Recovery:** Cut cleanly at Hop 1 or Hop 2 to a fresh camera angle (insert/reverse CU) generated from a crisp untouched 4K keyframe instead of chaining endlessly.

## Anti-Patterns
- Using T2V for recurring protagonist scenes and wondering why faces change every clip.
- Chaining 6 sequential last-frame generations until pixels turn to watercolor mush.
- Extracting a motion-blurred tail frame to start the next I2V shot.
- Reversing camera pan direction abruptly across a continuous splice.

## Worked Example
- **scenario:** Clean 8-second continuous river-boat tracking extension (2-hop FFmpeg chain).
- **commands:**
  - 1. Generate 4.5s Clip 1 (I2V from 4K boat keyframe): steady right-to-left riverbank pan.
  - 2. Extract sharp tail frame: ffmpeg -sseof -0.25 -i S01_SH01_v1.mp4 -frames:v 1 -q:v 2 S01_SH01_tail.png.
  - 3. Audit tail frame -> generate 4.5s Clip 2 I2V continuing the exact right-to-left speed -> cut cleanly at overlap.

## Auto-Switch Triggers (Load Next Skill When)
- If Fixing tail-frame softness before chaining -> load `image-editing-inpainting-upscaling-and-restoration`
- If Matching color shift across chained splices -> load `cinematic-color-grading-and-shot-matching`
- If Choosing editorial J/L cuts over forced continuous chaining -> load `ai-video-editing-and-pacing`

## Verification Checklist
- [ ] T2V is reserved for shots without locked recurring protagonist identity.
- [ ] Last-frame chains extract sharp clean frames and cap at 2-3 hops.
- [ ] Camera motion direction and lighting stay continuous across splices.
- [ ] Native multi-shot prompts use clear timestamped cuts in one coherent scene.

---

## Skill: `15-ai-image-video/video-assembly-and-ffmpeg-rendering/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

# Deterministic Video Assembly & FFmpeg Rendering Pipeline

## When to Use
- Concatenating trimmed AI video clips, converting 4K stills to smooth Ken-Burns video, standardizing mismatched FPS/resolutions, and exporting crisp H.264/H.265 masters via FFmpeg (PC/Termux/CI) or GUI NLEs.
- Fixing FFmpeg concat desync, green/black frames, mismatched SAR/FPS crashes, or muddy low-bitrate exports.

## When Not to Use
- Creative editorial pacing choices before clip trims are decided (use ai-video-editing-and-pacing).

## Purpose
Make video assembly 100% deterministic, high-bitrate, and zero-artifact—preventing mismatched frame rates, stretched aspect ratios, audio drift, and broken player compatibility.

## Decision Rules
- **If** Concatenating AI clips generated by DIFFERENT models/tools (e.g., 16fps Wan + 24fps Kling + 30fps Veo + 4K PNG stills) -> **Then** NEVER use raw `ffmpeg -c copy` concat (causes broken timestamps, frozen frames, and severe audio desync!)—FIRST normalize every clip to identical width/height, `setsar=1`, constant FPS (`fps=24` or `30`), `yuv420p`, and `48000Hz stereo` audio before concat.
- **If** Animating a 4K AI Still Image cleanly via FFmpeg Ken-Burns (`zoompan`) -> **Then** Upscale to 2x working canvas before `zoompan` (prevents sub-pixel jitter!) with gentle 3-6% smooth linear zoom (`z='1+0.0005*on'`, centered `x='iw/2-(iw/zoom/2)'`, `y='ih/2-(ih/zoom/2)'`) at locked output FPS.
- **If** Exporting final Delivery Master for YouTube 16:9 or Shorts/Reels 9:16 -> **Then** Encode strictly with `libx264`, `-crf 16` to `18`, `-preset slow/medium`, `-pix_fmt yuv420p`, `-movflags +faststart`, `-c:a aac -b:a 192k -ar 48000` (universal compatibility + crisp streaming playback).
- **If** Operating in Web AI vs CLI/Termux with FFmpeg installed -> **Then** In Web AI: emit verified, copy-pasteable shell/Python FFmpeg scripts with explicit `[NOT RUN IN WEB AI]` tag. In CLI mode: run `ffprobe` on rendered output to verify exact resolution, FPS, duration, and zero missing streams.

## Workflow
1. 1. Probe All Inputs (`ffprobe`): Inspect width, height, FPS, pixel format, duration, and audio presence across all source clips and stills.
2. 2. Normalize Stage: Trim head/tail per EDL, convert 4K stills via anti-jitter Ken-Burns, unify every clip to exact target resolution (1920x1080 or 1080x1920), `fps=24` (or `30`), `setsar=1`, `yuv420p`.
3. 3. Assemble Video Track: Concatenate normalized segments (or apply selective short `xfade` dissolves where scripted).
4. 4. Mux Mastered Audio & Export: Combine normalized video with final mastered `-14 LUFS` stereo WAV/AAC track using `-shortest` or exact duration alignment + `+faststart`.
5. 5. Verify Output via `ffprobe`: Confirm exact codec (`h264`), `yuv420p`, `48kHz` stereo audio, target resolution, and duration parity.

## Output Contract
- **assembly_deliverables:**
  - Normalized Clip Spec (Resolution | FPS | Pixel Format | Audio Rate)
  - Reproducible FFmpeg / Python Assembly Script (trim + Ken-Burns + normalize + mux)
  - ffprobe Post-Render Verification Command & Status (PASS / NOT RUN)

## Failure Recovery
- **Failure:** Rendered MP4 plays black screen on WhatsApp/iOS/older phones despite working on VLC -> **Recovery:** Check `ffprobe` pixel format—AI tools often output `yuv444p` or 10-bit; re-encode strictly with `-pix_fmt yuv420p -profile:v high -level 4.1 -movflags +faststart`.

## Anti-Patterns
- Running `ffmpeg -f concat -c copy` on clips from mixed AI models with different FPS/codecs/timebases.
- Exporting `yuv444p` or missing `+faststart` so mobile apps fail playback or buffer slowly.
- Running raw `zoompan` directly on 1080p images without 2x supersampling (causes ugly shaky micro-jitter).
- Claiming a render succeeded without checking exit code and `ffprobe` output.

## Worked Example
- **scenario:** Clean FFmpeg normalize + anti-jitter Ken-Burns + YouTube master export.
- **commands:**
  - Normalize & Trim AI clip: ffmpeg -y -ss 0.3 -to 3.5 -i raw_sh01.mp4 -vf 'scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=24,setsar=1,format=yuv420p' -an -c:v libx264 -crf 16 norm_01.mp4
  - Smooth 4s Ken-Burns from 4K Still: ffmpeg -y -loop 1 -i kf_sh03_4k.png -vf "scale=3840:-2,zoompan=z='min(zoom+0.0006,1.06)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=96:s=1920x1080:fps=24,format=yuv420p" -t 4 -c:v libx264 -crf 16 norm_03.mp4
  - Mux Video + Mastered Audio: ffmpeg -y -f concat -safe 0 -i list.txt -i master_audio_14lufs.wav -c:v libx264 -crf 17 -pix_fmt yuv420p -movflags +faststart -c:a aac -b:a 192k -ar 48000 -shortest final_master_16x9.mp4

## Auto-Switch Triggers (Load Next Skill When)
- If Applying unified color grade and film grain before final export -> load `cinematic-color-grading-and-shot-matching`
- If Mastering -14 LUFS voice/SFX/music audio track before muxing -> load `music-scoring-and-audio-mixing`
- If Running ffprobe and visual/audio QA on the rendered final MP4 -> load `video-qa-defect-detection-and-delivery-gate`

## Verification Checklist
- [ ] All mixed-source clips normalized to identical resolution, SAR=1, constant FPS, and yuv420p before concat.
- [ ] 4K Ken-Burns stills supersampled before zoompan to prevent micro-jitter.
- [ ] Export uses libx264 CRF 16-18, yuv420p, +faststart, and 48kHz 192k+ AAC audio.
- [ ] Output verified via ffprobe (or explicitly tagged NOT RUN in Web AI mode).

---

## Skill: `15-ai-image-video/video-concept-and-format-packaging/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

# AI-Feasible Video Concept & Format Packaging

## When to Use
- Turning a rough idea, topic, or client brief into a sharp, clickable video concept BEFORE scripting or spending generation credits.
- Selecting format and redesigning AI-hostile scenes proactively.

## When Not to Use
- Writing full 120-page Hollywood spec features (use screenwriting-fundamentals).

## Purpose
Prevent wasted credits on concepts AI models render poorly—reshaping every idea into an iconic visual concept that shines with modern AI tools.

## Decision Rules
- **If** Concept depends on AI-HOSTILE visuals (30-person melee crowds, intricate interlocking fingers, readable moving newspaper paragraphs, 45s continuous single takes) -> **Then** REDESIGN upfront: swap huge brawls for dramatic 1-on-1 silhouettes + scale wides; swap moving text for crisp post Motion Graphics; pace in punchy 3-5s cuts.
- **If** Packaging for YouTube Long-Form + Shorts/Reels dual delivery -> **Then** Confirm (1) High-CTR Title + Thumbnail visual pre-test FIRST, (2) a standalone 45-60s 'golden core' slice that cuts cleanly into a Short, and (3) a consistent repeatable aesthetic.
- **If** Choosing visual medium for the topic -> **Then** History/Mystery/Sci-Fi -> 35mm Photoreal Cinema or Painterly Documentary; Abstract Science/Tech -> Stylized 3D Isometric + Clean Motion Graphics; Fables/Folklore -> Painterly 2D Anime/Watercolor (ultra-consistent, zero uncanny valley!).
- **If** Testing concept viability before scripting -> **Then** Run the Title+Thumbnail+Hook Pre-Test: if you cannot write a compelling 1-line Title, 3-element Thumbnail visual, and 3-second Opening Hook now, sharpen the concept BEFORE drafting scenes.

## Workflow
1. 1. Define Audience & Curiosity Angle: Lock who watches, why they click (Title+Thumbnail check), and emotional/intellectual payoff.
2. 2. Select Format & Visual Style: Pick optimal format and AI-friendly aesthetic lane.
3. 3. Run AI Feasibility Audit: Redesign AI-hostile traps into cinema-grade workarounds.
4. 4. Lock Dual-Format Potential: Define 16:9 Master spine + standalone 9:16 Short slice.
5. 5. Output 1-Page Concept Sheet ready for Shot Budgeting and Scriptwriting.

## Output Contract
- **concept_package:**
  - 3 Working Title Options + 1-Line Thumbnail Visual Concept
  - Format, Target Runtime (16:9 & 9:16 Slice) & Visual Aesthetic Direction
  - Core Premise, Opening Hook Spark & Payoff
  - AI Feasibility Audit (Avoided Failure Traps + Cinema Workarounds)

## Failure Recovery
- **Failure:** Topic is dry/abstract with zero inherent visual drama (e.g., 'How SQL indexes work') -> **Recovery:** Anchor it in a vivid physical visual metaphor (gigantic glowing library searching 10M books vs instant laser B-tree path) paired with clean post diagrams.

## Anti-Patterns
- Scripting a 10-minute video before testing whether anyone would click the Title + Thumbnail.
- Demanding complex 20-hand physics or tiny legible moving screens from AI video generators.
- Using generic neon cyberpunk visuals for grounded historical documentaries.
- Packing an entire encyclopedia ('All of World History in 3 Minutes') into one unfocused video.

## Worked Example
- **scenario:** Packaging 'The Vanished Secret of Dhaka Muslin' for AI Documentary.
- **package:** Title: 'The Forgotten Bangladeshi Fabric Worth More Than Gold' | Thumbnail: Translucent white cloth glowing through a gold ring + 'LOST FOREVER?'. Format: 4-min 16:9 + 55s 9:16 Ring-Test Short. Feasibility Redesign: silhouette colonial ships in fog + macro loom/thread I2V + animated trade maps in post.

## Auto-Switch Triggers (Load Next Skill When)
- If Engineering the 0-3s hook and full retention curve -> load `hook-retention-and-emotional-pacing`
- If Calculating shot budget and hybrid I2V/Still split -> load `video-project-and-shot-budgeting`
- If Applying core storytelling spine or short-film structure -> load `storytelling-fundamentals`

## Verification Checklist
- [ ] Concept passes the Title + Thumbnail + 3-Second Hook pre-test.
- [ ] Visual style fits audience trust and AI model strengths.
- [ ] AI-hostile traps were redesigned proactively into feasible workarounds.
- [ ] Dual-format 16:9 + 9:16 reuse is built in from day 1.
