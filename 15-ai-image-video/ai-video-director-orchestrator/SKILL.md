---
name: "ai-video-director-orchestrator"
description: "Direct complete end-to-end AI video productions through a gated 7-stage control loop (Brief -> Script/Fact-Lock -> Visual Bible -> Keyframe Images + QA -> Video Gen + QA -> Edit/Audio -> Multi-Format Delivery) with strict Dual-Mode honesty."
license: "MIT"
---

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
