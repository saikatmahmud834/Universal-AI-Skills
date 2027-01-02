---
name: "character-development"
description: "Build memorable, active characters driven by conflicting Want vs Need, specific flaws/wounds, distinct voice, costly choices under pressure, and clear transformation arcs."
license: "MIT"
---

# Deep Character Development & Arc Design

## When to Use
- Creating protagonists, antagonists, or casts for fiction, films, games, animations, or narrative videos.
- Fixing flat, passive, overpowered, or interchangeable characters.

## When Not to Use
- Locking facial features, outfits, and turnaround plates for AI image/video (use character-sheet-and-visual-identity-lock).

## Purpose
Replace trivia character sheets with psychologically coherent, active characters whose choices under pressure generate plot and emotion.

## Decision Rules
- **If** A character feels flat or passive -> **Then** Lock 4 engines immediately: External WANT (goal), Internal NEED (truth), Core FLAW/LIE (obstacle), and ACTIVE CHOICE when blocked.
- **If** Designing an antagonist -> **Then** Give them coherent logic, real competence, and a value clash that directly pressures the protagonist's core flaw—never cartoon evil.
- **If** Choosing arc type -> **Then** Pick intentionally: Positive Change (overcomes flaw), Tragic/Negative (doubles down on lie), or Flat/Testing (steadfast truth changes world).
- **If** Two cast members sound identical -> **Then** Differentiate worldview, stress reflex (fight/freeze/joke/manipulate), cadence, and one physical habit.

## Workflow
1. 1. Lock Want, Need, Ghost/Wound, Core Flaw & Moral Line.
2. 2. Enforce Agency: Protagonist drives major turns via active, costly choices.
3. 3. Build Foils: Relationships that challenge different facets of the hero.
4. 4. Lock Voice & Physical Tells.
5. 5. Map Arc Checkpoints: Start -> Midpoint Test -> Climax Choice -> End State.

## Output Contract
- **character_card:**
  - Want vs Need vs Flaw/Lie
  - Stress Reflex & Voice Fingerprint
  - Foils/Relationships & Arc Beats

## Failure Recovery
- **Failure:** Sheet reads like hair-color/hobby trivia with zero dramatic tension -> **Recovery:** Delete trivia; rebuild strictly around current urgent goal, sabotaging flaw, and upcoming irreversible choice.

## Anti-Patterns
- Passive protagonists rescued repeatedly by coincidence.
- Flawless heroes with zero real consequences or unearned sudden redemptions.
- Interchangeable characters all speaking in the author's exact voice.

## Worked Example
- **scenario:** Reluctant investigative journalist in a thriller short.
- **card:** Want: Publish leak to save dying newsroom | Need: Protect vulnerable source over personal glory | Flaw: 'Truth justifies collateral damage' | Climax: Delays exclusive to get whistleblower across border safely.

## Auto-Switch Triggers (Load Next Skill When)
- If Locking visual face, costume, and turnaround consistency for AI media -> load `character-sheet-and-visual-identity-lock`
- If Writing distinct subtext-rich dialogue for these characters -> load `dialogue-writing`

## Verification Checklist
- [ ] Want, Need, and Core Flaw generate genuine internal conflict.
- [ ] Protagonist drives key turning points through costly active choices.
- [ ] Antagonist has coherent motive directly pressuring protagonist's flaw.
- [ ] Major characters have distinct voices and stress behaviors.
