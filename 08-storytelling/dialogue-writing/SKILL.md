---
name: "dialogue-writing"
description: "Write sharp, natural, conflict-driven dialogue with distinct character voices, unspoken subtext, purposeful silences/interruptions, and zero 'As you know, Bob' exposition dumps."
license: "MIT"
---

# Subtext-Rich Dialogue Writing

## When to Use
- Writing or punching up spoken conversations in novels, stories, comics, games, or narrative scripts.
- Fixing stiff, robotic, overly polite, or exposition-heavy exchanges.

## When Not to Use
- Film screenplay layout/parentheticals (pair with screen-character-dialogue) or TTS pacing tags (use ai-voiceover-dialogue-and-lipsync).

## Purpose
Make every spoken turn crackle with hidden agenda, unique character voice, and dramatic momentum instead of flat verbal ping-pong.

## Decision Rules
- **If** A character states feelings or backstory directly ('I am angry because you betrayed him!') -> **Then** Rewrite with SUBTEXT—argue over a small surface proxy while the real wound leaks through evasions, deflections, and silence.
- **If** Testing voice distinctiveness (Name-Cover Test) -> **Then** Hide speaker names—if cadence, diction, and attitude do not immediately reveal who is speaking, rewrite until voices diverge.
- **If** Scene opens with polite small talk ('Hi, how are you?') -> **Then** Cut greetings—enter late where goals or secrets already collide and exit early on a sharp beat.
- **If** Prose uses flashy tags ('hissed angrily', 'retorted sarcastically') -> **Then** Replace with invisible 'said', concrete action beats, or clean unmarked turns.

## Workflow
1. 1. Lock Hidden Agendas: What A wants, what B hides, who holds status.
2. 2. Enter Late / Leave Early: Strip filler greetings.
3. 3. Layer Oblique Answers, Interruptions & Silences.
4. 4. Pair with Physical Action Beats revealing lies or tension.
5. 5. Read Aloud Check (English or Bangla spoken cadence).

## Output Contract
- **dialogue_standards:**
  - Passes Name-Cover Test
  - Clear Subtext & Agenda Clash
  - Natural Spoken Rhythm + Silences
  - Zero Info-Dump Exposition

## Failure Recovery
- **Failure:** Mandatory plot facts MUST be spoken in conversation -> **Recovery:** Turn exposition into ammunition inside conflict—characters reveal facts only to accuse, bargain, or defend.

## Anti-Patterns
- 'As you know, Bob' speeches explaining shared history for the audience.
- On-the-nose therapy-speak explaining exact emotions neatly.
- Cluttered adverb dialogue tags ('whispered menacingly').

## Worked Example
- **scenario:** Son confronting father who skipped his graduation.
- **after:** 'Your suit's still wet.' / 'Traffic by the bridge.' / 'Ceremony ended at four, Baba. It didn't rain till six.' / Silence. His father reaches for the kettle.

## Auto-Switch Triggers (Load Next Skill When)
- If Adapting spoken lines for film/TV screenplays -> load `screen-character-dialogue`
- If Writing audio-only drama or voiceover cues -> load `podcast-audio-drama`

## Verification Checklist
- [ ] Every speaker passes the Name-Cover Test with distinct voice.
- [ ] Subtext and conflicting goals drive turns (not on-the-nose speeches).
- [ ] Zero 'As you know, Bob' dumps or bloated adverb tags.
- [ ] Reads naturally aloud in target language.
