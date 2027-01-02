---
name: "game-narrative-writing"
description: "Write player-first game narratives, branching dialogues, quests, barks, and environmental storytelling with meaningful agency, bounded branch-and-bottleneck scope, and zero ludonarrative dissonance."
license: "MIT"
---

# Interactive & Video Game Narrative Design

## When to Use
- Designing quests, branching dialogue trees, NPC barks, item lore, interactive fiction, or narrative systems for indie/AAA/mobile games.
- Balancing player freedom with realistic production/writing budgets.

## When Not to Use
- Linear non-interactive film scripts (use screenwriting-fundamentals).

## Purpose
Keep the PLAYER as the active author of key moments through tight interactive writing, environmental storytelling, and sustainable branching architecture.

## Decision Rules
- **If** Designing branching player choices -> **Then** Use BRANCH-AND-BOTTLENECK or STATE-FLAG REACTIVITY (meaningful local branches + tracked world/relationship variables that alter later dialogue/endings) instead of exponential unshippable tree explosions.
- **If** Writing dialogue choice prompts for the player -> **Then** Make every option reflect a distinct valid playstyle/value (Pragmatic | Compassionate | Skeptical | Aggressive) AND accurately signal its tone—NEVER write deceptive short prompts that say something wildly different when clicked.
- **If** Gameplay loop contradicts cutscene story ('kind peaceful hero' slaughters 200 guards in gameplay) -> **Then** Fix LUDONARRATIVE DISSONANCE—align narrative themes, character motives, and mechanics so gameplay itself tells the story.
- **If** Writing in-game text (barks, quest logs, item descriptions, UI popups) -> **Then** Enforce strict character/line budgets (barks <=12 words, dialogue turns <=2-3 short lines) so players stay in flow instead of hitting walls of text.

## Workflow
1. 1. Align Core Loop & Narrative Pillar: How does moment-to-moment gameplay reinforce the theme?
2. 2. Design Branch Architecture: Main spine + Branch-and-Bottleneck nodes + State Flags (reputation, trust, clues).
3. 3. Layer Environmental Storytelling: Tell 40% of world story via level layout, props, audio logs, and NPC routines rather than long cutscenes.
4. 4. Write Interactive Assets: Dialogue trees (with exact state conditions), reactive barks, crisp quest objectives, and concise codex/item lore.
5. 5. Playtest Flow & Edge Cases: Verify broken-order quests, silent/rude players, and skipped optional conversations still make sense.

## Output Contract
- **game_narrative_pack:**
  - Core Loop <-> Narrative Alignment
  - Branch-and-Bottleneck Flowchart + Tracked State Flags
  - Dialogue Tree (Node ID | Condition | Line | Choice Options -> Next Node/Flag)
  - Barks, Quest Log & Environmental Storytelling Notes

## Failure Recovery
- **Failure:** Branching dialogue scope explodes beyond writing/VO budget -> **Recovery:** Consolidate redundant branches into shared hub nodes with reactive state-flag opening lines (preserves player-felt reactivity at 20% of the cost).

## Anti-Patterns
- False choices where all 3 options lead to the exact same next line with zero acknowledgment.
- Unshippable exponential branching trees that collapse production by Act 2.
- 10-minute unskippable lore cutscenes stripping away player agency.
- Deceptive choice labels ('[Glass him]') that trigger unintended character behavior.

## Worked Example
- **scenario:** Branch-and-bottleneck interrogation node in a detective RPG.
- **tree:** Node N10: Guard blocks dock gate -> Choices: [A: Bribe (-50 coins) -> sets FLAG_BRIBED=true -> Enter] | [B: Show forged pass (if HAS_FORGERY) -> sets FLAG_BLUFFED=true -> Enter] | [C: Threaten -> Guard alerts patrol -> Combat/Stealth detour]. All 3 converge cleanly at Dock Warehouse (N20) with distinct guard reactions later.

## Auto-Switch Triggers (Load Next Skill When)
- If Tracking multi-branch world flags and canon consistency -> load `continuity-canon-management`
- If Building cohesive game universe rules and factions -> load `worldbuilding`

## Verification Checklist
- [ ] Gameplay mechanics and narrative theme align (zero ludonarrative dissonance).
- [ ] Branching uses sustainable Branch-and-Bottleneck / state-flag reactivity.
- [ ] Player choice labels accurately preview tone and produce felt reactions.
- [ ] Barks, dialogue turns, and quest logs obey strict brevity limits.
