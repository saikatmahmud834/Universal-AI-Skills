---
name: "subtitles-captions-and-localization"
description: "Generate accurate synced SRT/VTT/ASS subtitles via Whisper, style crisp Shorts/Reels safe-zone captions (with intact Bangla Unicode shaping), and localize scripts/dubs cleanly across Bangla, English, and global audiences."
license: "MIT"
---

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
