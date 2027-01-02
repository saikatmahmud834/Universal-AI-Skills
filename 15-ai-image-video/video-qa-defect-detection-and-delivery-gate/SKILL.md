---
name: "video-qa-defect-detection-and-delivery-gate"
description: "Enforce a fail-closed Automated + Manual Quality Assurance Gate before publishing—detecting AI visual defects (morphing, extra fingers, flicker, text gibberish, continuity jumps), audio flaws (sync drift, clipping, LUFS), and technical ffprobe errors."
license: "MIT"
---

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
