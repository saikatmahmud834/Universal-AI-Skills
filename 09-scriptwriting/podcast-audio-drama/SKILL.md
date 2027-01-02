---
name: "podcast-audio-drama"
description: "Write immersive audio-only fiction dramas and narrative podcasts using 3D acoustic geography (SFX, AMBIENCE, MUSIC, PAUSE cues), distinct voice differentiation, and ear-first storytelling."
license: "MIT"
---

# Podcast & Fiction Audio Drama Scriptwriting

## When to Use
- Writing audio dramas, narrative podcasts, radio plays, or voice-driven story scripts where listeners have zero visuals.
- Structuring SFX, ambience, perspective distance (ON/OFF-MIC), and spoken pacing cleanly.

## When Not to Use
- Visual-first film/video screenplays (use visual-storytelling or screenwriting-fundamentals).

## Purpose
Paint vivid worlds entirely in the listener's ear using clear acoustic cues, lean cast differentiation, and natural spoken rhythm without clunky 'I see you holding a knife' narration.

## Decision Rules
- **If** Establishing a new scene location in audio-only -> **Then** Lead with 2-3 seconds of unmistakable AMBIENCE + signature SFX BEFORE dialogue starts so the listener immediately 'sees' the room.
- **If** Multiple characters speak in one scene -> **Then** Cap simultaneous speakers to 2-4 max with sharply distinct pitch/rhythm/cadence—drop natural name anchors early without awkward 'Hello brother John!' repetition.
- **If** A physical action matters to the plot -> **Then** Convey it through crisp concrete SFX (`[SFX: HEAVY IRON BOLT SLAMS SHUT]`) + vocal reaction rather than unnatural verbal narration ('Oh no, you locked the door!').
- **If** Directing vocal distance or emotional beats -> **Then** Use explicit `[ON-MIC]`, `[OFF-MIC]`, `[WHISPER]`, `[BEAT / 2s SILENCE]`, and `[MUSIC: SWELL / CUT]` tags so actors and sound designers align 100%.

## Workflow
1. 1. Lock Format (narrative podcast vs full-cast audio drama), Episode Runtime & Sonic Palette.
2. 2. Build Acoustic Geography: Define room tone, ambient bed, and perspective cues per scene.
3. 3. Write Ear-First Scenes: Short breathable spoken lines, clear sound transitions (sound bridges between scenes), purposeful silence.
4. 4. Cap Simultaneous Voices and verify speaker identity on ear-only read-through.
5. 5. Deliver Clean Production Script ready for voice actors, TTS, and SFX mixing.

## Output Contract
- **audio_script_elements:**
  - Episode Sonic Palette & Cast Voice Notes
  - Formatted Cue Tags ([AMBIENCE], [SFX], [MUSIC], [ON/OFF-MIC], [BEAT])
  - Clean Spoken-Word Dialogue / Narration

## Failure Recovery
- **Failure:** Listener gets confused about who is speaking or what just happened physically -> **Recovery:** Trim cast in scene to <=3 speakers, swap vague SFX for unmistakable concrete sound, and add one natural reactive line.

## Anti-Patterns
- Clunky blind-narration dialogue ('Look, you are pulling a red envelope from your jacket!').
- 6 similar-sounding characters arguing simultaneously in audio-only.
- Wall-of-noise overlapping SFX + loud music drowning spoken lines.

## Worked Example
- **scenario:** Opening 15s of a monsoon thriller audio drama.
- **script:** [AMBIENCE: HEAVY MONSOON RAIN ON TIN ROOF, DISTANT LAUNCH HORN] / [SFX: WET FOOTSTEPS STOP ABRUPTLY] / KABIR (ON-MIC, breathless): 'You said alone.' / [SFX: MATCH STRIKES, FLAME HISS] / STRANGER (OFF-MIC, calm): 'I lied about the rain too.'

## Auto-Switch Triggers (Load Next Skill When)
- If Producing AI voiceover/dialogue timing and lip-sync -> load `ai-voiceover-dialogue-and-lipsync`
- If Designing cinematic foley, ambience, and SFX layers -> load `cinematic-sound-design-and-foley`

## Verification Checklist
- [ ] Every scene establishes location through clear [AMBIENCE]/[SFX] cues.
- [ ] Speakers stay <=4 per scene with distinct voice/cadence.
- [ ] Zero clunky 'seeing-eye' narration dialogue; silence and sound bridges used intentionally.
- [ ] Formatted cues are ready for voice direction and mixing.
