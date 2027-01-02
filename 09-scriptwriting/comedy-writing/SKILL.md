---
name: "comedy-writing"
description: "Write genuinely funny scripts, sketches, sitcom beats, and humorous dialogue using clear Setup->Turn punchlines, Rule of Three escalation, Game of the Scene, character flaw comedy, and ruthless word-economy timing."
license: "MIT"
---

# Comedy Writing & Timing Architecture

## When to Use
- Writing comedy sketches, sitcoms, humorous YouTube/Shorts scripts, satirical essays, or punching up dry dialogue with earned humor.
- Diagnosing why a joke falls flat and tightening setup-to-punchline timing.

## When Not to Use
- High-stress error messages, tragedy/crisis notices, or dry technical/legal specs.

## Purpose
Generate authentic laughs rooted in character flaws, sharp subversion, and escalating absurdity rather than cringe puns or over-explained jokes.

## Decision Rules
- **If** Writing ANY joke or comedic line -> **Then** Place the FUNNY/SURPRISE WORD strictly at the VERY END of the sentence (back-load the punchline)—never bury the twist in the middle and trail off with extra words.
- **If** Building a sketch or comedic scene (Game of the Scene) -> **Then** Establish a grounded normal baseline -> introduce ONE clear unusual premise ('the game') -> heighten/escalate it 3 times (Rule of Three: establish, confirm, subvert/explode) -> cut out on the biggest laugh.
- **If** Comedy feels random, cringe, or mean-spirited -> **Then** Anchor humor in CHARACTER FLAWS, status reversal, and relatable truth ('punch up' or self-deprecating honesty) rather than random silliness or punching down.
- **If** A character explains why a joke was funny afterward -> **Then** DELETE the explanation immediately—trim every extra syllable around the laugh beat.

## Workflow
1. 1. Lock Comedic Premise & Tone (observational, deadpan, farce, satire, character cringe).
2. 2. Pair Straight Man (grounded logic) vs Unusual Voice/Flaw (escalating blindness).
3. 3. Build Rule-of-Three Escalation + Callbacks (bring an early detail back with sharper meaning).
4. 4. Punch-Up Pass: Cut setup fat by 30%, back-load every punchline word, add crisp visual/deadpan silence beats.
5. 5. Read Aloud Timing Check (English or Bangla natural delivery rhythm).

## Output Contract
- **comedy_pack:**
  - Comedic Premise ('Game of the Scene')
  - 3-Beat Escalation & Callback Map
  - Tightened Script with Back-Loaded Punchlines & Beat Timing

## Failure Recovery
- **Failure:** Sketch keeps adding 4 different unrelated jokes and loses momentum -> **Recovery:** Cut 3 distractions and heighten the SINGLE strongest premise three notches higher.

## Anti-Patterns
- Step-on-the-laugh trailing words after the punchline word.
- Explaining the joke or having characters laugh at their own lines.
- Random wacky nonsense detached from relatable human behavior or stakes.

## Worked Example
- **scenario:** Back-loading a punchline for sharper timing.
- **before:** He said he was a minimalist who only owns a laptop and three shirts, which was funny because he actually has six storage units full of sneakers.
- **after:** He calls himself a strict minimalist—just one laptop, three shirts, and six climate-controlled storage units for his sneakers.

## Auto-Switch Triggers (Load Next Skill When)
- If Sharpening snappy film/TV character exchanges -> load `screen-character-dialogue`
- If Pacing fast comedic Shorts/Reels hooks -> load `hook-retention-and-emotional-pacing`

## Verification Checklist
- [ ] Punchlines are back-loaded to the exact final word/beat.
- [ ] Scene commits to one clear comedic game with escalating Rule-of-Three turns.
- [ ] Humor flows from character flaws, truth, or status reversal (zero over-explanation).
- [ ] Reads aloud with crisp natural comedic timing.
