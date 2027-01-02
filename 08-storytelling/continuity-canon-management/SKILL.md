---
name: "continuity-canon-management"
description: "Track story timelines, character knowledge states, injuries/props, world rules, Chekhov's guns, and retcon logs cleanly across multi-scene, episodic, or franchise narratives."
license: "MIT"
---

# Narrative Continuity & Canon Bible Management

## When to Use
- Managing multi-chapter fiction, TV/web series, multi-episode YouTube arcs, games, or screenplays.
- Auditing drafts for timeline contradictions, impossible travel times, or characters knowing unlearned secrets.

## When Not to Use
- Managing AI visual plates, seeds, and shot-to-shot pixel continuity (use visual-bible-and-continuity-lock).

## Purpose
Maintain one authoritative Narrative Canon Bible so timelines, secrets, wounds, items, and world laws stay 100% consistent.

## Decision Rules
- **If** A character acts on a secret or off-screen event -> **Then** Audit the Knowledge Matrix (Who Knows What & When)—flag [CANON BREAK] if they had zero valid way to learn it.
- **If** Establishing a magic/sci-fi rule, injury, or key prop -> **Then** Log exact limits/costs in the Canon Bible—never break established rules later to escape a corner.
- **If** An intentional revision changes established canon (retcon) -> **Then** Record in Retcon Ledger and sweep ALL prior and future scenes referencing it.
- **If** Planting a Chekhov's Gun (weapon, clue, promise, countdown) -> **Then** Track Plant Scene -> Reminder -> Payoff Scene so zero setups dangle forgotten.

## Workflow
1. 1. Master Timeline: Chronology (Day/Time/Travel) vs Narrative Order (flashbacks tagged).
2. 2. Character Ledgers: Physical state (wounds/items/location) + Knowledge Matrix.
3. 3. World Rules & Chekhov's Gun Tracker.
4. 4. 5-Point Continuity Sweep on every new draft/episode.
5. 5. Log Retcons & Cascade Fixes.

## Output Contract
- **canon_bible:**
  - Master Chronology
  - Knowledge & Physical State Ledger
  - World Rules & Setup/Payoff Tracker
  - Continuity Audit & Retcon Log

## Failure Recovery
- **Failure:** Late-stage timeline or secret contradiction discovered -> **Recovery:** Propose minimal-ripple fixes (shift 1 date/line vs insert 1 brief relay beat) instead of ignoring the plot hole.

## Anti-Patterns
- Characters teleporting across cities in impossible travel windows.
- Severe injuries disappearing magically in the next scene.
- Inventing convenient new world rules in Act 3 to solve Act 2 problems.

## Worked Example
- **scenario:** Ep3 mystery continuity sweep.
- **finding:** [CANON BREAK] Ep3 Sc4 detective confronts suspect about red keycard found only in Ep3 Sc7. Fix: move discovery before Sc4 OR have informant text photo in Sc2.

## Auto-Switch Triggers (Load Next Skill When)
- If Locking visual plates, outfits, and AI shot continuity -> load `visual-bible-and-continuity-lock`
- If Designing universe rules, history, and factions -> load `worldbuilding`

## Verification Checklist
- [ ] Master timeline verifies elapsed times and realistic travel.
- [ ] Knowledge matrix proves no character acts on unlearned secrets.
- [ ] Injuries, props, spellings, and world rules stay consistent.
- [ ] Major planted setups have tracked payoffs.
