---
name: "cinematic-sound-design-and-foley"
description: "Transform silent AI video clips into tangible cinema using a 3-layer audio architecture—Continuous Ambience Bed, Synced Physical Foley, and Restraint-Driven Editorial Transitions + Dramatic Silence."
license: "MIT"
---

# Cinematic Sound Design, Foley & 3D Ambience

## When to Use
- Designing the non-music soundscape for any AI short film, documentary, explainer, or Short/Reel where silent AI video clips feel sterile or disconnected.
- Prompting AI SFX generators or curating royalty-free foley/ambience layers cleanly.

## When Not to Use
- Final loudness leveling and music sidechain ducking (use music-scoring-and-audio-mixing).

## Purpose
Glue separate AI visual cuts into one believable physical room—making viewers FEEL wind, wood, footsteps, rain, and tension subconsciously.

## Decision Rules
- **If** Sound-designing ANY scene made of stitched silent AI clips -> **Then** Build the Mandatory **3-Layer Cinema Sound Stack**: Layer 1 = CONTINUOUS AMBIENCE / ROOM TONE running smoothly UNDER every cut in the scene (glues cuts seamlessly so silence never drops dead between clips!); Layer 2 = SYNCED FOLEY matching visible actions (cloth rustle, footsteps, wooden loom click, door latch); Layer 3 = EDITORIAL TRANSITIONS (subtle risers, low sub-impacts, whooshes strictly on major shifts).
- **If** Using transition SFX (whooshes, risers, bass hits) in YouTube/Shorts -> **Then** Use RESTRAINT—trigger crisp transitions ONLY on real visual/narrative shifts (hook hit, chapter change, reveal, map zoom); whoosh-spamming every 2-second cut makes videos sound cheap and exhausting.
- **If** Heightening a peak dramatic turn, shock, or emotional beat -> **Then** Use **STRATEGIC SILENCE** (drop music and heavy ambience cleanly for 0.5-1.5 seconds right before or right after the peak word/reveal)—silence hits harder than any loud explosion.
- **If** Prompting AI SFX generators (or sourcing royalty-free SFX) -> **Then** Describe exact physical material + action + acoustic space ('close-mic wooden bamboo loom shuttle sliding softly, dry indoor clay room, zero music, zero background hiss') and log license clearance immediately.

## Workflow
1. 1. Spot the Cut (SFX Cue Sheet): Walk through the locked timeline marking every location change (Ambience), visible physical motion (Foley), and emotional peak (Riser/Impact/Silence).
2. 2. Lay Continuous Ambience Beds First: Extend room tone/weather smoothly across all shots in each scene with 0.5-1.0s crossfades at scene shifts (J/L audio overlaps!).
3. 3. Spot Synced Foley Accurately: Align physical sounds to the exact frame of visual contact (footstep landing, teacup touching table, switch click) with realistic perspective volume (close-up louder/brighter, wide shot softer/distant).
4. 4. Add Restraint-Driven Editorial Hits & Silence: Place subtle bass swells or clean dropouts strictly on major story turns.
5. 5. Export Clean Separate SFX & Ambience Stems (`AMB_STEM.wav`, `SFX_STEM.wav`) with generous headroom (-12 to -24 dB relative to voice).

## Output Contract
- **sfx_spotting_sheet:**
  - Timecode | Shot ID | Layer (AMBIENCE | FOLEY | TRANSITION | SILENCE)
  - Exact Sound Description / AI SFX Prompt + Perspective (Close vs Distant)
  - Target Relative Level (Subtle Bed -28dB | Mid Foley -18dB | Accent -12dB) & License Tag

## Failure Recovery
- **Failure:** A scene feels weirdly hollow or jarring every time the camera cuts between two AI clips -> **Recovery:** Add a single continuous low-level environmental room tone / subtle wind / distant city hum running unbroken beneath ALL shots of that scene at -28 to -34 dB—instant cinematic cohesion!

## Anti-Patterns
- Leaving dead digital zero-silence under dialogue/clips so cuts sound harsh and artificial.
- Spamming loud stock whoosh + boom + glitch sounds on every minor cut.
- Placing loud close-mic foley on a distant wide establishing shot (breaks spatial realism).
- Using unlicensed copyrighted movie sound effects or audio tracks.

## Worked Example
- **scenario:** 3-layer sound spotting for opening 10s of Bengal Muslin documentary.
- **sheet:**
  - 0:00-0:10 [AMBIENCE, -30dB]: Warm quiet sunlit workshop room tone + faint distant village birds (runs unbroken across Shots 1-2).
  - 0:00.5-0:03.2 [FOLEY, -18dB]: Close-mic delicate silk/cotton fabric sliding softly through metal ring.
  - 0:03.1 [TRANSITION, -14dB]: Subtle low resonant tanpura/sub swell bridging cleanly into the 1750s river map.

## Auto-Switch Triggers (Load Next Skill When)
- If Mixing ambience, foley, voice, and music cleanly to -14 LUFS -> load `music-scoring-and-audio-mixing`
- If Auditing commercial licenses for SFX and music assets -> load `ai-media-copyright-license-and-disclosure`
- If Designing audio-only drama soundscapes -> load `podcast-audio-drama`

## Verification Checklist
- [ ] Continuous ambience/room tone bridges all shots inside each scene smoothly.
- [ ] Key visible physical actions have frame-accurate, perspective-matched foley.
- [ ] Transition SFX are used with restraint; dramatic silence amplifies peak moments.
- [ ] All SFX/ambience assets have verified royalty-free or cleared commercial rights.
