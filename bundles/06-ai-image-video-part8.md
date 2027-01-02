# Universal-AI-Skills Bundle: AI Image Generation & Cinematic Video Production (Part 8/9)

> Auto-generated copyright-safe bundle. Contains 4 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `15-ai-image-video/video-generation-failure-recovery/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

# AI Video Generation Failure Recovery & Retry Intelligence

## When to Use
- Whenever an AI video clip fails Video QA (melting face, rubber limbs, frozen motion, erratic camera orbit, wardrobe drift, or broken physics).
- Rescuing a stalled shot cheaply through surgical trims, method pivots, or smart editorial fallbacks.

## When Not to Use
- First-attempt prompt compilation before any failure has occurred (use cinematic-video-prompt-compiler).

## Purpose
Turn failed AI video renders into fast, surgical recoveries—changing the exact diagnosed lever on every retry and switching to high-craft editorial fallbacks automatically at Strike 3.

## Decision Rules
- **If** A video generation fails QA on Attempt 1 -> **Then** FORBID clicking 'Regenerate' with the exact same prompt and settings! FIRST classify the exact Failure Mode from the 7-Class Diagnostic Matrix, then mutate ONLY the targeted root-cause lever on Attempt 2.
- **If** Applying the 7-Class Root-Cause Fix Matrix -> **Then** (1) Late-Frame Morphing (0-3s good, 3.5-5s melts) -> TRIM cleanly at 3.0s if duration works, else lower motion strength or add matching End Keyframe; (2) Identity/Wardrobe Drift -> switch T2V to locked Image-First I2V anchored on Visual Bible plate; (3) Frozen / Barely Moving -> strengthen concrete physical action verb + add clean camera dolly/parallax; (4) Crazy Camera Orbit/Shake -> remove compound camera words and lock to ONE explicit slow move or static tripod; (5) Broken Hands/Feet/Physics -> reframe waist-up/silhouette/insert or split complex action into two 2.5s cuts; (6) Lighting/Exposure Flicker -> add 'locked manual exposure, steady lighting' or deflicker in post; (7) Bad Text/Logo -> blank-inpaint keyframe and overlay crisp vector graphics in post.
- **If** Same shot still fails after 3 targeted diagnostic attempts (3-Strike Circuit Breaker) -> **Then** HALT generation on that approach immediately—execute one of 3 **Zero-Waste Fallbacks**: (A) Switch to a different video model capability class via `ai-image-and-video-model-adapter`, (B) Replace with a perfected 4K Keyframe Still + smooth FFmpeg Ken-Burns + atmospheric sound design (0% morphing!), or (C) Re-stage via an editorial cutaway/reaction/insert shot that tells the beat even better.
- **If** Logging every retry -> **Then** Record `Attempt # | Exact Failure Mode | Specific Lever Changed | Outcome` so neither human nor AI repeats a failed dead-end.

## Workflow
1. 1. Inspect & Salvage First: Before spending 1 extra credit, check if trimming 0.5-1.5s off head/tail or applying mild post-deflicker/crop salvages the clip cleanly.
2. 2. Classify Exact Failure Mode: Tag strictly (Morphing | Identity Drift | Frozen | Erratic Camera | Anatomy/Physics | Flicker | Text).
3. 3. Execute Targeted Lever Change (Strike 2): Mutate method/framing/motion-strength/keyframe—NEVER identical re-roll.
4. 4. Escalate or Switch Model (Strike 3): Anchor Start+End keyframes OR switch model family via `ai-image-and-video-model-adapter`.
5. 5. Trip 3-Strike Circuit Breaker -> Editorial Fallback: Convert to perfected 4K Ken-Burns Still, silhouette insert, or OTS reaction cutaway so production finishes on budget.

## Output Contract
- **failure_recovery_log:**
  - Shot ID & Strike Counter (`1/3` | `2/3` | `3/3 — BREAKER TRIPPED`)
  - Exact Diagnosed Failure Mode & Salvage-by-Trim Check
  - Exact Lever Changed (Prompt / Keyframe / Framing / Motion Strength / Model Switch)
  - Fallback Plan if Next Attempt Fails (4K Ken-Burns Still or Cutaway Insert)

## Failure Recovery
- **Failure:** Entire scene concept keeps failing across multiple models because the shot asks for an impossible physical sequence -> **Recovery:** Escalate back to `cinematic-storyboarding-and-shot-list` to re-block the beat into 2-3 simple, emotionally sharper shots rather than fighting model limits.

## Anti-Patterns
- Clicking Regenerate 10 times with the exact same prompt and draining the entire month's credits on one shot.
- Throwing away a gorgeous 5-second clip because second 4.6 morphed slightly when the edit only needed 3.2 seconds.
- Forcing broken AI video into the final timeline when a crisp 4K animated still + rich sound design looks 5x more cinematic.
- Changing 6 variables randomly at once so you never learn what fixed or broke the render.

## Worked Example
- **scenario:** 3-Strike Recovery on Shot S04-SH02 (Hero walking briskly down wet alley while reading a paper note).
- **recovery:**
  - Strike 1 (T2V): Feet slide weirdly, note turns into unreadable alien glyphs -> Diagnosed: Anatomy/Physics + Text fail.
  - Strike 2 (Method Pivot -> I2V): Reframed chest-up (hides feet!), locked crisp keyframe of hero holding blank folded paper, motion-only slow tracking prompt -> Clean 3.8s core, slight hand glitch at 4.3s.
  - Resolution: Salvaged clean 0.2s-3.6s core + cut to crisp post-production insert of legible note text -> PASS on Strike 2 without wasting Strike 3!

## Auto-Switch Triggers (Load Next Skill When)
- If Switching to an alternate video model family or local stack -> load `ai-image-and-video-model-adapter`
- If Fixing the underlying keyframe plate before retrying I2V -> load `image-editing-inpainting-upscaling-and-restoration`
- If Re-running full QA Gate after recovery clip renders -> load `video-qa-defect-detection-and-delivery-gate`

## Verification Checklist
- [ ] Salvage-by-trim / post-fix was checked BEFORE spending new generation credits.
- [ ] Exact failure mode was classified and a specific diagnosed lever was changed (no blind re-rolls).
- [ ] Hard 3-strike circuit breaker protected budget with clean 4K still or cutaway fallback.
- [ ] Recovery log documents tried dead-ends cleanly.

---

## Skill: `15-ai-image-video/video-project-and-shot-budgeting/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

# Video Project Planning & Shot/Credit Budgeting

## When to Use
- Before generating a single image or video clip—calculating exact shot count, clip lengths, credit/quota cost, and production milestones.
- Cutting AI generation costs by 50-70% without losing cinematic quality.

## When Not to Use
- Pure software sprint planning unrelated to media (use planning or project-management).

## Purpose
Prevent burning all free/paid credits on Scene 1 by locking exact shot budgets, hybrid visual tiers, and retry reserves upfront.

## Decision Rules
- **If** Estimating total shot count for a target runtime -> **Then** Use realistic pace math: Shorts/Reels (avg 2.5-3.5s/shot -> ~18-24 shots/min); YouTube Cinema/Documentary (avg 4.0-6.0s/shot -> ~10-15 shots/min) + mandatory 25-35% Retry Reserve.
- **If** Budget or free-tier daily credits are limited -> **Then** Apply the Smart 40/40/20 Hybrid Rule: ~40% Hero AI Video (I2V for peak emotional/action beats), ~40% 4K AI Stills with smooth FFmpeg Ken-Burns pan/zoom (10x cheaper, 0% morphing!), and ~20% Clean Motion Graphics/Maps/Archival.
- **If** Planning clip durations -> **Then** Target reliable 4-to-5 second clips (peak temporal coherence) instead of risky 10-15s continuous takes that morph after second 5.
- **If** Quoting tool credit costs -> **Then** Consult 15-ai-image-video/tool-registry.md or user-confirmed live quotas—tag unverified quotas [VERIFY CURRENT QUOTA].

## Workflow
1. 1. Lock Deliverables: Exact runtime(s), pace tier, and available free/paid/local GPU budget.
2. 2. Compute Shot Budget: Base Shots + 30% Retry Reserve, assigning every shot an Asset Tier (HERO-I2V | STILL-KB | ARCHIVAL/GFX).
3. 3. Plan Multi-Format Reuse: Identify 16:9 hero shots reusable in the 9:16 Short to avoid double spend.
4. 4. Batch Production Order: Script -> Bible/Refs -> All Keyframes Batch -> Hero I2V Batch -> Audio -> Edit/QA.
5. 5. Enforce Spend Caps: Hard 3-strike retry cap per shot before swapping to 4K animated still fallback.

## Output Contract
- **shot_budget_sheet:**
  - Target Runtime, Pace (avg sec/shot) & Base Shots + 30% Retry Reserve
  - Hybrid Tier Split (HERO-I2V | 4K STILL-KB | GFX/Archival)
  - Estimated Generation Units (Images + Video Clips) & Tool-Tier Map
  - Batch Schedule & Hard 3-Strike Spend Guardrail

## Failure Recovery
- **Failure:** Free credits run out mid-project -> **Recovery:** Lock ALL 4K keyframes first, assemble full timed animatic with voiceover & music to prove pacing, then spend fresh credits strictly on the top 10 highest-impact hero shots.

## Anti-Patterns
- Generating 100% full AI video for maps and establishing narration bridges where 4K stills look sharper and cost 1/10th.
- Budgeting zero retry buffer and stalling at 60% completion.
- Attempting risky 12-second continuous generations that waste 3x credits.
- Generating randomly shot-by-shot instead of clean batch stages.

## Worked Example
- **scenario:** Shot Budget for a 2-minute (120s) Science Explainer on free/low budget.
- **budget:** Pace 4.5s/shot -> 27 base shots = 10 Hero I2V clips + 12 4K Ken-Burns Stills + 5 Motion-Graphics diagrams. With 30% retry reserve: ~30 Still Images + ~14 Video Clips (saves >60% video credits).

## Auto-Switch Triggers (Load Next Skill When)
- If Coordinating the master 7-stage loop -> load `ai-video-director-orchestrator`
- If Mapping budgeted shots into a numbered Storyboard -> load `cinematic-storyboarding-and-shot-list`
- If Selecting optimal free/paid/local models per tier -> load `ai-image-and-video-model-adapter`

## Verification Checklist
- [ ] Shot count matches target runtime and pace with 25-35% retry reserve.
- [ ] Hybrid mix (Hero I2V vs 4K Still vs GFX) maximizes quality per credit.
- [ ] Clips stay in reliable 4-5s coherence windows with a 3-strike retry cap.
- [ ] Tool quotas are verified or explicitly tagged [VERIFY CURRENT QUOTA].

---

## Skill: `15-ai-image-video/video-qa-defect-detection-and-delivery-gate/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

# Video & Audio QA Defect Detection & Final Delivery Gate

## When to Use
- Mandatory final QA checkpoint after assembling/rendering ANY AI video clip or complete 16:9 / 9:16 master BEFORE publishing or delivering to a client.
- Systematically spotting subtle AI artifacts, audio sync drift, caption clipping, or encoding bugs.

## When Not to Use
- Single still-image QA prior to video generation (use image-quality-audit-and-regeneration-recovery).

## Purpose
Ensure ZERO broken, flickering, off-sync, unlicensed, or amateur AI videos ever leave the studio—enforcing evidence-based PASS/FAIL sign-off across visual, audio, continuity, and technical specs.

## Decision Rules
- **If** Running Final QA on ANY rendered video deliverable -> **Then** Enforce the **5-Pillar Fail-Closed Delivery Gate**: (1) Technical Stream Check (`ffprobe`: codec h264, `yuv420p`, exact 1920x1080 or 1080x1920, constant FPS, 48kHz stereo, zero corrupt frames), (2) Visual Defect Sweep (morphing faces/hands, extra limbs, jelly walls, exposure flicker, alien text gibberish, black/frozen frames), (3) Continuity & Framing Check (wardrobe/light consistency, 180-deg axis, 9:16 safe zones), (4) Audio & Sync QA (lip/foley sync, zero clipping, -14 LUFS +-1 LU, smooth music ducking/fades, clean captions/Bangla glyphs), (5) Rights & Fact Sign-Off (copyright/disclosure cleared + documentary facts verified).
- **If** ANY `[BLOCKER]` defect is detected (melted hero face, 6 fingers prominent in CU, severe audio desync, clipping distortion, broken Bangla captions, wrong resolution/yuv444p, missing disclosure) -> **Then** Verdict MUST be **FAIL GATE — BLOCK DELIVERY** and route immediately to `video-generation-failure-recovery` or post-fix before re-testing.
- **If** Operating in CLI/Termux with FFmpeg/ffprobe vs Web AI without media playback -> **Then** In CLI mode: run automated `ffprobe`, `ebur128`/`loudnorm` loudness readout, `blackdetect`/`freezedetect`, and key-frame sampling PNG strips, reporting exact exit codes. In Web AI mode: NEVER pretend to have watched or probed an unseen MP4—mark automated media probes `[NOT RUN IN WEB AI]` and output exact runnable CLI QA commands + human review scorecard!

## Workflow
1. 1. Automated Technical Probe (CLI): Run `ffprobe` (codec/pix_fmt/res/fps/audio), `blackdetect`/`freezedetect`, and `ebur128` integrated loudness + true peak check.
2. 2. Visual Defect Pass (Full-Screen 1x + Problem-Frame Scrub): Inspect every cut transition, character close-up, hand/eye motion, background stability, and on-screen text/captions.
3. 3. Audio-Only Eyes-Closed Pass: Listen on both headphones AND phone speaker for voice intelligibility, sync drift, abrupt cuts, harsh S/plosives, or clipping.
4. 4. Continuity, Safe-Zone & Rights Check: Verify Visual Bible lock across cuts, 9:16 UI overlay clearance, and `ai-media-copyright-license-and-disclosure` clearance.
5. 5. Issue Final Signed Verdict: `PASS — READY TO PUBLISH` | `FAIL — FIX REQUIRED (exact timecodes + severity)`.

## Output Contract
- **delivery_qa_report:**
  - Asset Tested (16:9 Master | 9:16 Short | Thumbnail | SRT) & Execution Mode (CLI Verified vs Web AI Checklist)
  - Automated Technical Checks (`ffprobe` | Loudness LUFS/dBTP | Black/Freeze Detect -> PASS/FAIL/NOT RUN)
  - Timecoded Defect Ledger (`Timecode | Pillar | Severity [BLOCKER/MAJOR/NIT] | Defect | Route-To-Fix`)
  - Final Delivery Gate Verdict (`PASS` | `FAIL — BLOCKED`)

## Failure Recovery
- **Failure:** A `[BLOCKER]` visual defect appears only in the final 0.6s of Shot 7 inside the finished master -> **Recovery:** Never regenerate the entire project—surgical trim Shot 7 earlier or drop in a 1.0s clean 4K insert/B-roll cover over the flawed tail, re-render, and re-run the QA gate.

## Anti-Patterns
- Uploading straight from an editor or AI tool without watching the exported final MP4 from 0:00 to the very last frame.
- Ignoring a 0.3s black flash frame, abrupt music chop, or garbled caption hoping viewers won't notice.
- Claiming 'QA Passed' in Web AI without actually probing or inspecting the rendered video.
- Skipping phone-speaker audio check and 9:16 UI-overlay check.

## Worked Example
- **scenario:** Automated CLI Technical QA one-liner using ffprobe + ffmpeg loudnorm/blackdetect.
- **commands:**
  - Probe Streams: ffprobe -v error -show_entries stream=codec_name,pix_fmt,width,height,r_frame_rate,sample_rate,channels -show_entries format=duration -of default=noprint_wrappers=1 final_master_16x9.mp4
  - Check Black Frames & Loudness: ffmpeg -i final_master_16x9.mp4 -vf "blackdetect=d=0.1:pix_th=0.10" -af "ebur128=peak=true" -f null - 2>&1 | grep -E "black_start|I:|Peak:"

## Auto-Switch Triggers (Load Next Skill When)
- If Fixing failed or defective AI video shots caught by QA -> load `video-generation-failure-recovery`
- If Clearing music, asset licenses, and AI disclosure compliance -> load `ai-media-copyright-license-and-disclosure`
- If Fixing audio loudness/ducking issues caught during QA -> load `music-scoring-and-audio-mixing`

## Verification Checklist
- [ ] ffprobe confirms h264, yuv420p, exact target dimensions, constant FPS, and 48kHz stereo audio (or honestly marked NOT RUN in Web AI).
- [ ] Visual pass verified zero prominent morphing, extra limbs, flicker, black flashes, or broken text/captions.
- [ ] Audio pass verified -14 LUFS (+-1), <= -1 dBTP, clean sync, and phone-speaker voice clarity.
- [ ] Visual continuity, 9:16 safe zones, documentary facts, and copyright/AI disclosure all passed.

---

## Skill: `15-ai-image-video/video-thumbnail-title-and-metadata/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

# High-CTR Video Thumbnail, Title & YouTube Metadata Packaging

## When to Use
- Packaging any YouTube long-form video or Short/Reel for maximum honest CTR and discoverability—ideally BEFORE filming/generating and finalized right before upload.
- Creating thumbnail image prompts + vector text layouts, 5 title variants, descriptions, chapters, and A/B test concepts.

## When Not to Use
- Web-page blog SEO articles (use seo-writing) or print posters (use graphic-design).

## Purpose
Ensure great videos actually get clicked by the right viewers—matching thumbnail curiosity with title clarity and fulfilling 100% of the promise in the first 10 seconds.

## Decision Rules
- **If** Pairing a YouTube Title and Thumbnail Text -> **Then** Enforce the **Zero-Repetition Synergy Rule**: NEVER repeat the same words on both Thumbnail and Title! Thumbnail delivers instant emotional/visual intrigue (<=3-4 bold words max, or 0 words if image alone screams curiosity) while Title adds the sharp context/stakes (`Thumbnail: 'LOST FOREVER?'` + `Title: 'How the World's Finest Fabric Vanished From Bengal'`).
- **If** Designing the Thumbnail Visual (`1280x720`, 16:9, <2MB) -> **Then** Limit to MAX 3 focal elements (1 high-contrast hero subject/face + 1 visual curiosity object + <=3-4 big words), keep bottom-right corner completely clear of the YouTube timestamp badge, use Pillar 01 Image Engine for a clean text-free base plate + vector typography in post, and verify instant legibility shrunk to **120px wide**.
- **If** Writing YouTube Titles -> **Then** Keep core hook inside the first **50-60 characters** (so mobile feeds never truncate the payoff!), avoid all-caps spam or dishonest clickbait, and prepare 3 distinct angles for YouTube's built-in Thumbnail/Title A/B test: (1) Curiosity/Mystery, (2) Direct High-Stakes Benefit, (3) Contrarian/Surprising Fact.
- **If** Writing Description, Chapters & Tags -> **Then** Front-load a crisp 2-line human summary (visible above 'Show more') with natural topic terms, add clean `00:00` Chapter timestamps for videos >2 min, include verified documentary sources/credits, and add 5-10 relevant tags without keyword-spam blocks.

## Workflow
1. 1. Lock Core Click Hook: Identify the single sharpest curiosity gap or emotional tension truthfully fulfilled by the video.
2. 2. Generate 3 Distinct Title + Thumbnail Concepts: Ensure Title and Thumbnail complement (never echo) each other across 3 testable angles.
3. 3. Compile Clean Base Thumbnail Prompt: Use `ai-image-prompt-engineering` + `image-composition-framing-and-style-direction` reserving clean negative space for bold vector text + clear bottom-right timestamp corner.
4. 4. Verify 120px Mobile Feed Test: Shrink thumbnail mockup to 120px wide alongside competing feed thumbnails—confirm instant eye-pull and readability.
5. 5. Package Complete Metadata: Finalized Title (<=60 chars), A/B Variant Titles/Thumbnails, Front-Loaded Description + Chapters (`00:00`) + Source Credits + AI Disclosure flag check.

## Output Contract
- **youtube_packaging_kit:**
  - 3 Title + Thumbnail Synergy Pairs (for A/B testing, <=60 char titles)
  - Base Thumbnail AI Image Prompt (text-free, negative-space locked, clear bottom-right) + Vector Text Spec
  - Front-Loaded Description, Verified `00:00` Chapters & Clean Tags
  - 120px Legibility & Hook-Fulfillment Alignment Check

## Failure Recovery
- **Failure:** Published video gets strong impressions but weak CTR (<3-4%) in first 24-48 hours -> **Recovery:** Swap to pre-built A/B Variant 2 (simpler 1-hero close-up + sharper curiosity contrast) without altering the video file—never let a great video die under a cluttered thumbnail.

## Anti-Patterns
- Writing 12 words of tiny text on a thumbnail that repeats the entire video title verbatim.
- Placing key text or a face behind YouTube's bottom-right video duration timestamp.
- Clickbaiting a dramatic promise that never actually happens in the video (destroys retention & algorithm trust).
- Stuffing descriptions with spam blocks of 80 comma-separated keywords.

## Worked Example
- **scenario:** Packaging kit for 4-minute Bengal Muslin AI Documentary.
- **kit:**
  - Option A (Mystery): Title 'How the World's Finest Fabric Vanished From Dhaka' (49 chars) | Thumbnail: Macro translucent muslin glowing through gold ring + bold 2 words 'WOVEN AIR'.
  - Option B (Contrast): Title 'Why This 1750s Dhaka Cloth Cost More Than Gold' (46 chars) | Thumbnail: Split dark colonial ledger vs glowing luminous thread + 'WORTH MORE?'.
  - Chapters: `00:00 The Ring Test | 00:40 Woven Air of Sonargaon | 01:55 Why It Vanished | 03:10 The Revival`.

## Auto-Switch Triggers (Load Next Skill When)
- If Generating the clean high-contrast hero still for the thumbnail -> load `ai-image-prompt-engineering`
- If Applying thumbnail typography, contrast scrim, and 120px layout craft -> load `graphic-design`
- If Ensuring opening 0-15s hook pays off the thumbnail promise immediately -> load `hook-retention-and-emotional-pacing`

## Verification Checklist
- [ ] Title (<=60 chars) and Thumbnail text complement each other with zero verbatim repetition.
- [ ] Thumbnail uses <=3 focal elements, passes 120px legibility test, and leaves bottom-right timestamp corner clear.
- [ ] Opening 0-15s of the video directly fulfills the Title+Thumbnail promise (zero clickbait betrayal).
- [ ] Description front-loads clear summary, valid `00:00` chapters, credits, and clean tags.
