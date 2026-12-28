---
name: game-narrative-writing
description: Design interactive game narratives, branching dialogue, quests, character arcs, environmental storytelling, and player-driven choices.
---

# Game Narrative Writing

## When to Use
When writing interactive quests, branching dialogue, barks, item lore, and player choices.

## 1. Purpose

Create coherent narratives that respond meaningfully to player actions and support gameplay.

## 2. Narrative Foundation

Define:
- Game premise and genre.
- Player role and identity.
- World rules and history.
- Central conflict.
- Main characters and factions.
- Narrative themes.
- Gameplay and story relationship.

## 3. Interactive Structure

Plan:
- Main story path.
- Optional quests.
- Branching decisions.
- Consequences.
- Character relationships.
- Alternate outcomes.
- Conditions for progression.

Use branching only when it adds meaningful player agency.

## 4. Player Choice

For important choices, define:
- Available options.
- Player information.
- Immediate consequences.
- Delayed consequences.
- World-state changes.
- Character reactions.
- Whether outcomes are reversible.

Avoid presenting meaningless choices as major decisions.

## 5. Dialogue Systems

Design dialogue with:
- Clear speaker identity.
- Context and prerequisites.
- Player response options.
- Conditional lines.
- State changes.
- Fallback behavior.
- Continuity rules.

## 6. Environmental Storytelling

Communicate narrative through:
- Locations.
- Objects.
- Architecture.
- Documents and recordings.
- Visual changes.
- Character behavior.
- World reactions.

Ensure optional information does not make essential story progression confusing.

## 7. Narrative Documentation

Maintain:
- Character and faction references.
- World bible.
- Quest outlines.
- Dialogue records.
- Branch maps.
- State and condition definitions.
- Timeline and continuity notes.

## Anti-Patterns & Common Mistakes
- Fake choices merging into the exact same next line.
- 15-line NPC monologues blocking gameplay flow.

## Worked Example
Branch: `[Warn guard] -> alert -2, trust +1` vs `[Bribe: 20c] -> gate opens, rival hears rumor in Act 2`.

## 8. Quality Checklist

- Do player choices matter?
- Are branches understandable?
- Can every state be reached correctly?
- Are dialogue conditions consistent?
- Does gameplay support the narrative?
- Are consequences tracked?
- Is essential information accessible?

## Core Rule

Game narrative must respect player agency while preserving coherent world logic and meaningful consequences.
