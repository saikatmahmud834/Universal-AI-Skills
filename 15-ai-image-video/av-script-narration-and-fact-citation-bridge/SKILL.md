---
name: "av-script-narration-and-fact-citation-bridge"
description: "Transform stories or verified research into a production-ready timed 2-column Audio-Visual (AV) Script—locking exact WPM pacing, visual asset tiers, on-screen text, SFX cues, and mandatory documentary [SRC] verification."
license: "MIT"
---

# Timed 2-Column AV Script & Documentary Fact-Lock Bridge

## When to Use
- Converting a concept, documentary research pack, explainer outline, or short script into a shot-timed 2-column AV production script ready for storyboarding and voiceover.
- Binding every factual claim in non-fiction videos directly to verified primary sources.

## When Not to Use
- Traditional narrative feature spec screenplays (use screenplay-formatting).

## Purpose
Bridge writing and visual production seamlessly so every spoken sentence aligns to the exact second with a feasible visual beat, clean audio cue, and 100% verified fact trail.

## Decision Rules
- **If** Timing spoken narration to exact runtime -> **Then** Use realistic natural pace: English ~130-150 WPM (~2.2-2.5 w/s); Bangla ~115-135 WPM (~2.0-2.2 w/s)—ALWAYS leave 15-20% breathing pauses for visuals, SFX hits, and music swells.
- **If** Script makes ANY historical, scientific, statistical, or biographical claim -> **Then** Attach verified inline source tag ([SRC-01]) via fact-checking + source-verification, AND label visual rows clearly as [AI-RECONSTRUCTION] vs [ARCHIVAL / PRIMARY].
- **If** Writing Visual column alongside Audio column -> **Then** Tag EVERY row with Asset Tier (HERO-I2V | 4K-STILL-KB | MOTION-GFX | ARCHIVAL) and make visuals EXTEND or CONTRAST narration—never literal 'see-say' stock clichés.
- **If** Drafting Bangla or bilingual narration for AI TTS or voiceover -> **Then** Use short ear-friendly spoken clauses with explicit [PAUSE 0.8s] / [EMPHASIS] cues and phonetic clarity for acronyms/years.

## Workflow
1. 1. Lock Word Budget & Source Ledger: Compute target word count from runtime + language WPM; lock [SRC-01..N] for factual projects.
2. 2. Draft Spoken-First Audio Track: Crisp conversational sentences with intentional beats and transitions.
3. 3. Pair Visual & SFX Rows: Map each 3-6s beat to Shot ID (S01-SH01), Asset Tier, concrete visual action, on-screen text, and SFX/music cue.
4. 4. Audit 'See-Say' & Fact Parity: Eliminate literal redundant visuals and verify 0 unverified claims remain.
5. 5. Run Read-Aloud Timing Check: Confirm total word count + pause budget matches target runtime within +-5%.

## Output Contract
- **av_script_table:**
  - Script Header (Title | Language | Runtime | Word Budget | Source Ledger [SRC-01..N])
  - 2-Column Production Table (Timecode | Shot ID | Visual Beat + Asset Tier + Text | Spoken Audio + SFX/Music + [SRC])
  - Timing & Fact-Lock Sign-Off Summary

## Failure Recovery
- **Failure:** Narration exceeds target runtime by 40% -> **Recovery:** Cut redundant adjectives and verbal descriptions of visible action—never speed up voiceover to unnatural chipmunk pace.

## Anti-Patterns
- Dense written-essay sentences that sound robotic and breathless aloud.
- 'See-Say' literal visuals (say 'money' -> show coin; say 'clock' -> show clock).
- Slipping unverified viral myths or invented quotes into documentaries.
- Wall-to-wall narration with zero silence, SFX, or visual breath.

## Worked Example
- **scenario:** 2 rows from a timed documentary AV script.
- **rows:**
  - 0:00-0:05 | S01-SH01 | [HERO-I2V][AI-RECONSTRUCTION] Macro golden light across gossamer white muslin gliding through a brass ring. | SFX: delicate fabric whisper. VO: 'Two centuries ago, Bengal wove cotton so sheer Europeans called it woven air.' [SRC-01] [PAUSE 0.5s]
  - 0:05-0:10 | S01-SH02 | [MOTION-GFX] Parchment map tracing Sonargaon -> London trade route; text '1750s'. | MUSIC: low cello/tanpura enters. VO: 'A single yard sold for more than pure silver—until the craft vanished almost overnight.' [SRC-02]

## Auto-Switch Triggers (Load Next Skill When)
- If Auditing every factual claim before locking AV script -> load `fact-checking`
- If Breaking every AV row into numbered Storyboard shots -> load `cinematic-storyboarding-and-shot-list`
- If Producing natural AI voiceover and dialogue timing -> load `ai-voiceover-dialogue-and-lipsync`

## Verification Checklist
- [ ] Word count + pause budget matches target runtime and language WPM.
- [ ] Every factual claim maps to a verified [SRC] entry (zero fabricated quotes).
- [ ] Every row assigns Shot ID, Asset Tier, non-redundant visual beat, and SFX/music cue.
- [ ] Lines read smoothly aloud in natural spoken English or Bangla.
