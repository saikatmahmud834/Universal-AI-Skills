---
name: "motion-graphics-vfx-and-upscaling"
description: "Elevate AI videos with crisp typography callouts, animated maps/lower thirds, flicker repair, subtle optical overlays, clean frame interpolation, and artifact-free 1080p/4K upscaling."
license: "MIT"
---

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
