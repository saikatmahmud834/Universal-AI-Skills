---
name: "cinematic-color-grading-and-shot-matching"
description: "Unify disparate AI clips into one cohesive film look through primary exposure/white-balance shot matching, natural skin-tone protection, restrained film LUT grading, and subtle uniform grain glue."
license: "MIT"
---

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
