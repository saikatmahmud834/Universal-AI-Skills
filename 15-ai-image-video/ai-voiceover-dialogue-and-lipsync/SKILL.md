---
name: "ai-voiceover-dialogue-and-lipsync"
description: "Produce natural, emotionally expressive narration and character dialogue in Bangla/English with clean TTS prosody markup, pronunciation fixes, vocal cleanup, and believable lip-sync alignment."
license: "MIT"
---

# AI Voiceover, Dialogue Direction & Lip-Sync Production

## When to Use
- Directing AI voiceovers (ElevenLabs, Edge-TTS, XTTS/Fish-Speech) or human mic narration, multi-speaker dialogues, and talking-head lip-sync for AI videos.
- Fixing robotic monotone TTS delivery, mispronounced names/Bangla words, or uncanny drifting lip-sync.

## When Not to Use
- Writing the underlying dramatic script or subtext itself (use dialogue-writing or av-script-narration-and-fact-citation-bridge).

## Purpose
Make every spoken word sound warm, human, paced with real breath, and tightly synchronized to on-screen mouths or editorial cuts—because viewers forgive average visuals faster than bad audio.

## Decision Rules
- **If** Directing AI TTS / Voice-Cloning narration -> **Then** Prep a dedicated **TTS Performance Script** separate from subtitle text: break long sentences into short rhythmic clauses, insert natural punctuation pauses (`...`, `—`, line breaks), write phonetic spellings for tricky proper nouns/years/Bangla loanwords, and generate in 2-4 sentence emotional takes (never dump a 1,500-word essay in one flat pass!).
- **If** Using Voice Cloning or AI Voice Talent -> **Then** STRICT CONSENT RULE: clone ONLY your own voice, explicitly licensed commercial voices, or stock voices with clear commercial rights—NEVER clone real celebrities or private individuals without documented permission.
- **If** Producing on-camera speaking characters (Lip-Sync vs Audio-Native Video) -> **Then** Keep lip-sync camera shots clean: front or slight 3/4 face well-lit, unobstructed mouth (no hands/mics covering lips), short crisp 2-4s utterances per cut, and cut away to reaction shots / B-roll on long monologues to hide subtle lip-sync fatigue.
- **If** Cleaning raw voiceover or recorded audio before mixing -> **Then** Apply gentle cleanup chain: High-pass filter at 80Hz (removes low rumble) -> light noise reduction (if human mic) -> gentle vocal compression (3:1, subtle) -> consistent 48kHz WAV export before mixing with music.

## Workflow
1. 1. Cast & Lock Voice Identity: Pick 1 consistent voice timbre per narrator/character matching genre tone (warm documentary baritone, crisp explainer, intimate storyteller); verify Bangla/English accent quality on a 10-second test sample FIRST.
2. 2. Prep TTS Performance Script: Tune pacing, emphasis, breath breaks, and phonetic fixes; split into clean labeled takes (`VO_S01_01.wav`, `VO_S01_02.wav`).
3. 3. Generate & Audition Takes: Pick takes with authentic emotional inflection; re-roll ONLY mispronounced/flat sentences and splice cleanly on silence gaps.
4. 4. Clean & Sync Dialogue: Apply 80Hz high-pass + gentle compression + exact 48kHz export; for on-screen speakers, run lip-sync on clean unobstructed head shots and verify mouth-closure sync on plosives (`P`, `B`, `M`).
5. 5. Export Clean Dry Vocal Stem: Deliver `04_audio/VO_STEM_CLEAN_48k.wav` ready for sound design and `-14 LUFS` mixing.

## Output Contract
- **voice_production_pack:**
  - Voice Casting & Accent Verification Note (plus Consent/License Check)
  - TTS-Optimized Performance Script (breath pauses + phonetic fixes)
  - Vocal Cleanup FFmpeg Command (`highpass=f=80`, gentle `acompressor`, 48kHz WAV)
  - Lip-Sync Shot Prep & Plosive Sync QA Checklist

## Failure Recovery
- **Failure:** AI lip-sync looks uncanny/wobbly on an intense close-up dialogue shot -> **Recovery:** Switch immediately to an Over-The-Shoulder (OTS) shot from behind the speaker's head or cut to the listener's silent reaction close-up while the clean audio plays—real films do this constantly and it eliminates 100% of uncanny lip-sync!

## Anti-Patterns
- Generating a 5-minute monotone voiceover in one giant unpunctuated paste with zero breathing pauses.
- Leaving obvious TTS mispronunciations of historical names, Bangla words, or numbers unfixed.
- Forcing a 15-second unbroken front-on AI lip-sync monologue instead of cutting to reaction/B-roll.
- Cloning real people's or celebrities' voices without explicit written permission.

## Worked Example
- **scenario:** FFmpeg vocal cleanup & 48kHz stem prep for narration.
- **command:** ffmpeg -y -i raw_vo.mp3 -af "highpass=f=80,acompressor=threshold=-18dB:ratio=3:attack=10:release=120,alimiter=limit=-1.5dB" -ar 48000 -ac 2 04_audio/VO_STEM_CLEAN_48k.wav

## Auto-Switch Triggers (Load Next Skill When)
- If Adding continuous room tone, foley, and transition SFX around voice -> load `cinematic-sound-design-and-foley`
- If Ducking music cleanly under voiceover to -14 LUFS -> load `music-scoring-and-audio-mixing`
- If Generating synced SRT/ASS subtitles from the clean vocal stem -> load `subtitles-captions-and-localization`

## Verification Checklist
- [ ] Voice tone, language/Bangla pronunciation, and commercial/consent rights verified on sample first.
- [ ] Narration carries natural pauses, emotional variation, and zero mispronounced proper nouns.
- [ ] Vocal stem is cleaned (80Hz high-pass, gentle compression, 48kHz WAV) with zero clipping.
- [ ] On-screen lip-sync shots keep mouths unobstructed and verified on P/B/M plosives.
