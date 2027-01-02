---
name: "graphic-design"
description: "Design punchy, legible YouTube thumbnails, social visuals, posters, covers, and print layouts with instant focal contrast, <=4-word display hooks, safe margins, and verified export specs."
license: "MIT"
---

# High-Impact Graphic, Thumbnail & Poster Design

## When to Use
- Designing YouTube thumbnails, social banners, posters, flyers, book/podcast covers, or print/digital marketing graphics.

## When Not to Use
- Interactive app/web interfaces (use mobile-app-design or web-design) or raw AI image generation prompts alone (pair with ai-image-prompt-engineering).

## Purpose
Capture attention in under 1 second at tiny mobile scale with crystal-clear focal hierarchy, bold readable typography, and production-accurate export specs.

## Decision Rules
- **If** Designing a YouTube thumbnail or social feed visual -> **Then** Enforce the 1-Second Thumbnail Rule: 1 unmistakable focal subject + <=3-4 high-contrast display words (extending, never duplicating the video title) + clean background separation + verified legibility shrunk down to 120px wide (keep bottom-right timestamp corner clear!).
- **If** Exporting for Digital vs Print -> **Then** Digital = sRGB, exact px dimensions (e.g., 1280x720 YouTube, 1080x1350 IG), crisp PNG/WebP; Print = 300 DPI, CMYK profile, 3mm bleed + inner safe margin, outlined/embedded licensed fonts.
- **If** Overlaying text on photography or AI-generated art -> **Then** Guarantee legibility via clean negative space, subtle dark/light gradient scrim, or crisp contrast separation—NEVER drop thin text over busy high-frequency textures.
- **If** Using photos, icons, illustrations, or fonts -> **Then** Verify commercial license clearance and aspect ratio without stretching/distorting subjects.

## Workflow
1. 1. Lock Format, Exact Dimensions, Platform Safe Zones & 1-Second Message.
2. 2. Establish Dominant Focal Subject + Background Contrast Separation.
3. 3. Set Bold Concise Typography (<=2 font families, strong size contrast, clean alignment).
4. 4. Run Tiny-Scale Test (120px mobile width) + Safe-Zone Check (timestamp/crop overlap).
5. 5. Export Clean Production Files (sRGB digital or 300 DPI CMYK + bleed print) + License Check.

## Output Contract
- **graphic_brief:**
  - Exact Dimensions, Safe Zones & Color Profile
  - Focal Subject & Background Separation Plan
  - Display Text (<=4 words for thumbnails) & Font Pairing
  - Tiny-Scale Legibility & Export Checklist

## Failure Recovery
- **Failure:** Thumbnail looks fine fullscreen on desktop but turns unreadable on mobile feed -> **Recovery:** Zoom subject 40% tighter, blur/darken background, cut text to 2-3 bold words, and boost subject-background luminance contrast.

## Anti-Patterns
- Cramming 15 words and 4 tiny faces onto a YouTube thumbnail.
- Placing critical text under YouTube's bottom-right duration badge or Reels UI overlays.
- Stretching logos/photos non-proportionally or exporting 72 DPI RGB files for commercial print.

## Worked Example
- **scenario:** 1280x720 YouTube documentary thumbnail on Dhaka Muslin.
- **layout:** Left 55%: dramatic warm macro close-up of sheer woven cloth glowing against deep indigo shadow (AI keyframe). Right 40%: clean dark negative space + 3 bold high-contrast words 'THE LOST FABRIC' (bottom-right kept empty for timestamp). Readable at 120px wide.

## Auto-Switch Triggers (Load Next Skill When)
- If Generating the underlying photorealistic focal visual with AI -> load `ai-image-prompt-engineering`
- If Pairing thumbnail concept with high-CTR YouTube titles and metadata -> load `video-thumbnail-title-and-metadata`

## Verification Checklist
- [ ] Passes 120px tiny-scale legibility check with 1 clear focal subject.
- [ ] Platform safe zones (timestamps/crops/bleed) respected.
- [ ] High text-to-background contrast; zero stretched assets.
- [ ] Correct color profile (sRGB vs CMYK 300 DPI) and font/asset licenses verified.
