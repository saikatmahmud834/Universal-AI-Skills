---
name: "ai-media-copyright-license-and-disclosure"
description: "Audit every visual, voice, music, SFX, font, and archival asset for commercial license clearance, Content ID safety, likeness/voice consent, and mandatory YouTube/TikTok/Meta synthetic AI disclosure before publishing."
license: "MIT"
---

# AI Media Copyright, Asset License & Platform Disclosure Audit

## When to Use
- Mandatory pre-publish legal, license, and platform-safety audit for every AI image, YouTube video, Short/Reel, documentary, or commercial client project.
- Preventing copyright strikes, demonetization, Content ID claims, unauthorized voice/likeness risks, or missing AI disclosure penalties.

## When Not to Use
- Open-source software code package license auditing (use dependency-supply-chain).

## Purpose
Protect channels, clients, and creators from takedowns, demonetization, and ethical violations by maintaining a clean Asset Clearance Ledger and honest synthetic-media disclosures.

## Decision Rules
- **If** Including ANY music, SFX, archival photo/video, stock clip, or font in a monetized or client video -> **Then** Log explicit license provenance in the Asset Clearance Ledger (`Source | License Type | Commercial Rights? | Attribution Required? | Proof/Receipt`)—NEVER pull random Google Images, copyrighted movie clips, or commercial songs without verified clearance or valid documented fair-use/public-domain status.
- **If** Using AI Image, Video, Music, or Voice generators on a Free Tier for commercial/monetized videos -> **Then** CHECK THE SPECIFIC PROVIDER'S CURRENT TERMS OF SERVICE: many AI music/video/voice tools prohibit commercial monetization on Free Tiers or require paid tiers/attribution—tag `[VERIFY CURRENT TOS]` if offline and never assume 'free to generate = free to monetize'.
- **If** Generating realistic human likenesses, cloned voices, or real living public figures -> **Then** STRICT CONSENT & SAFETY RULE: NEVER clone a real person's voice or depict real living individuals doing/saying things they never did without explicit documented consent; avoid protected brand logos, trademarked characters, and copyrighted movie characters in commercial outputs.
- **If** Publishing realistic AI-generated visuals, historical reconstructions, or synthetic voices on YouTube, TikTok, Instagram, or Facebook -> **Then** Apply platform **'Altered or Synthetic Content' Disclosure** honestly whenever realistic footage/audio could be mistaken for real events/people—and label documentary visual reconstructions clearly on-screen (`AI Reconstruction / Dramatization`).

## Workflow
1. 1. Build Complete Asset Clearance Ledger: List every AI tool/tier used, music track, SFX pack, archival/stock asset, and font with exact license & attribution terms.
2. 2. Audit High-Risk Rights Zones: Check (a) Free-tier commercial restrictions on AI tools, (b) Music Content-ID clearance, (c) Real-person likeness/voice consent, (d) Protected logos/characters/trademarks, (e) Font embedding licenses (prefer SIL OFL/Apache fonts like Noto Sans / Noto Sans Bengali).
3. 3. Check Platform AI Disclosure & Documentary Ethics: Confirm platform synthetic-content checkbox status (YouTube Studio / TikTok / Meta) and clear on-screen labeling of AI reconstructions vs real archival footage.
4. 4. Resolve Blockers Before Export: Swap any uncleared music/font/image cleanly before upload—never gamble on 'maybe Content ID won't catch it'.
5. 5. Archive Clearance Receipt + Disclaimer: Store the signed Asset Clearance Ledger alongside the project exports (note: technical/operational checklist only—complex legal disputes require a qualified media attorney).

## Output Contract
- **clearance_audit_ledger:**
  - Asset Table (`Asset ID | Type | Tool/Source | Tier/License | Commercial OK? | Attribution Text`)
  - Likeness, Voice-Consent & Trademark Risk Check (PASS / BLOCKED)
  - Platform AI Synthetic Disclosure Status (YouTube | Shorts | Reels | TikTok) & On-Screen Reconstruction Labels
  - Final Legal/Rights Gate Verdict (`CLEARED` | `BLOCKED — REPLACE ASSET`)

## Failure Recovery
- **Failure:** A background music track triggers a Content ID claim or turns out to have non-commercial free-tier terms -> **Recovery:** Replace ONLY the `MUSIC_STEM.wav` with a verified royalty-free / YouTube Audio Library / commercially licensed track, re-run the 1-line FFmpeg audio mix + mux, and verify clearance before publishing.

## Anti-Patterns
- Assuming free-tier AI music/video/voice outputs automatically include commercial YouTube monetization rights without reading ToS.
- Scraping random copyrighted photos from search results for documentary B-roll.
- Clandestinely passing photorealistic AI reconstructions off as real historical photographs or breaking-news footage.
- Cloning celebrity voices or embedding trademarked superhero/brand characters in commercial videos.

## Worked Example
- **scenario:** Pre-upload Clearance Ledger for Bengal Muslin 4-Min Documentary.
- **ledger:**
  - Visuals (AI I2V/Stills): Generated on paid commercial tier (ToS verified) + on-screen label 'Visual Reconstruction' -> CLEARED.
  - Archival Map (1750s Bengal): Verified Wikimedia Commons Public Domain (PD-Old-100) -> CLEARED.
  - Music: YouTube Audio Library / CC0 instrumental tanpura ambient track -> CLEARED (0 Content ID risk).
  - Fonts: Noto Sans & Noto Sans Bengali (SIL Open Font License 1.1) -> CLEARED.
  - Platform Disclosure: YouTube Studio 'Altered or synthetic content' toggled YES for realistic historical reconstructions -> READY.

## Auto-Switch Triggers (Load Next Skill When)
- If Running final combined technical, visual, audio, and rights sign-off -> load `video-qa-defect-detection-and-delivery-gate`
- If Replacing uncleared music stems cleanly in FFmpeg mix -> load `music-scoring-and-audio-mixing`
- If Verifying documentary factual citations alongside archival rights -> load `fact-checking`

## Verification Checklist
- [ ] Every visual, music, SFX, archival, and font asset is logged with verified commercial clearance.
- [ ] AI tool tier ToS checked for commercial/monetization rights (or explicitly tagged `[VERIFY CURRENT TOS]`).
- [ ] Zero unauthorized real-person voice clones, misleading deepfakes, or trademarked characters.
- [ ] Platform AI synthetic-content disclosure and documentary reconstruction labels are applied honestly.
