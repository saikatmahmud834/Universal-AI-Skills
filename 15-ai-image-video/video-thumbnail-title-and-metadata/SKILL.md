---
name: "video-thumbnail-title-and-metadata"
description: "Engineer high-click-through YouTube packaging combining 3-element 120px-legible AI thumbnails, complementary non-redundant titles, A/B test variants, timestamps/chapters, and honest search-friendly metadata."
license: "MIT"
---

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
