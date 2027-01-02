---
name: "multi-format-mastering-and-reframing"
description: "Deliver both YouTube 16:9 landscape masters and vertical 9:16 Shorts/Reels/TikTok cuts cleanly from one production using subject-tracked reframing, platform safe zones, standalone Short re-hooks, and compliant export specs."
license: "MIT"
---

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
