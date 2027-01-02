---
name: "tv-web-series-writing"
description: "Design binge-worthy TV and YouTube/web series with repeatable story engines, strong Pilot setups, balanced A/B/C storylines, crisp episode hooks/cliffhangers, and season-long character arcs."
license: "MIT"
---

# TV & Web Series Episodic Architecture

## When to Use
- Creating a TV pilot, multi-episode web series, animated serial, or recurring YouTube narrative channel.
- Balancing standalone episodic satisfaction with serialized season-long hooks.

## When Not to Use
- Standalone single short films (use short-film-writing) or one-off features (use screenwriting-fundamentals).

## Purpose
Build a sustainable Series Engine capable of generating fresh, escalating episodes week after week while keeping audiences eager to click 'Next Episode'.

## Decision Rules
- **If** Designing a new series concept -> **Then** Verify the SERIES ENGINE first: can this core cast + central friction cleanly power 10-30 distinct episodes without exhausting the premise in Episode 2?
- **If** Writing Episode 1 (The Pilot) -> **Then** Deliver ALL 4 Pilot jobs cleanly: (1) Hook tone/world in first 2 min (Cold Open), (2) Establish core protagonist Want/Flaw + key ensemble dynamic, (3) Deliver a satisfying Episode-1 mini-story, (4) Ignite the Season-Long Question/Twist at the end.
- **If** Structuring episodes for Web/YouTube (5-15 min) vs Streaming/TV (30-60 min) -> **Then** Web/YouTube = tight A-plot + tiny B-beat (zero bloat, fast 15s Cold Open); TV/Streaming = A-plot (main conflict) + B-plot (emotional/relationship mirror) + optional C-runner weaving thematically.
- **If** Ending an episode with a cliffhanger -> **Then** Resolve the episode's immediate A-goal FIRST (so viewers feel satisfied, not cheated), THEN drop a sharp new revelation or complication pulling straight into Ep N+1.

## Workflow
1. 1. Lock Series Engine, Format Runtime & Standalone-vs-Serialized Ratio.
2. 2. Design Ensemble Friction Matrix (every character pair has a built-in spark or value clash).
3. 3. Map Season Arc (Ep 1 Pilot -> Mid-Season Reversal -> Penultimate Crisis -> Season Finale + Season 2 seed).
4. 4. Build Episode Beat Sheet (Cold Open -> A/B Intercut -> Act Turns -> Satisfying Resolution + Next-Ep Hook).
5. 5. Log Canon & Continuity Checkpoints across episodes.

## Output Contract
- **series_pack:**
  - Series Engine & Tone Statement
  - Ensemble Friction Matrix
  - Season Episode-by-Episode Arc Map
  - Pilot Cold Open + A/B Beat Sheet

## Failure Recovery
- **Failure:** Premise feels like a stretched 2-hour movie with no repeatable engine -> **Recovery:** Introduce an ongoing arena, rotating case/dilemma engine, or deep multi-faction power struggle that continuously produces new weekly conflicts.

## Anti-Patterns
- Spending the entire Pilot on slow setup with zero standalone payoff until Episode 4.
- Cheap fake-out cliffhangers that cheat viewers and resolve trivially in 5 seconds next episode.
- B-plots totally unrelated thematically to the episode's A-plot.

## Worked Example
- **scenario:** 6-episode 8-min YouTube thriller web series 'Night Shift Dispatch'.
- **engine:** Arena: 1 overnight emergency dispatcher + 1 rookie field courier -> Every episode = 1 high-stakes standalone midnight call (A-plot) while slowly uncovering a connected citywide smuggling conspiracy (Serialized Season Arc).

## Auto-Switch Triggers (Load Next Skill When)
- If Tracking secrets, clues, and canon across episodes -> load `continuity-canon-management`
- If Packaging the series into a producer pitch bible -> load `script-treatment-pitch`

## Verification Checklist
- [ ] Series Engine clearly sustains multiple distinct episodes.
- [ ] Pilot delivers tone, cast friction, standalone Ep-1 payoff, and season hook.
- [ ] A/B plots intercut smoothly and reinforce theme.
- [ ] Episode endings satisfy immediate tension before launching the next hook.
