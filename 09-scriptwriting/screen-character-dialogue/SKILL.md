---
name: "screen-character-dialogue"
description: "Write actor-ready, concise screen dialogue where spoken lines act as tactical behavior, never repeat visible screen action, avoid cluttering parentheticals, and reveal character under pressure."
license: "MIT"
---

# Screenplay Character Voice & Lean Film Dialogue

## When to Use
- Writing or punching up dialogue for film, TV, short-film, or AI-video screenplays.
- Trimming wordy speeches into playable screen lines.

## When Not to Use
- Prose novel dialogue tags/punctuation (use 08-storytelling/dialogue-writing).

## Purpose
Make every spoken screen line short, actable, subtext-loaded, and distinct—letting faces, silences, and cuts carry half the meaning.

## Decision Rules
- **If** A screen dialogue block exceeds 3-4 lines -> **Then** Trim or break with physical action/reaction beats unless it is an intentional earned climax monologue.
- **If** Dialogue describes what the viewer ALREADY sees on screen -> **Then** DELETE the redundant line—let visuals carry the object and dialogue carry subtext or silence.
- **If** Tempted to add actor line-reading parentheticals (`(angrily)`) on every turn -> **Then** DELETE 90% of parentheticals—keep ONLY when literal words mean the opposite (`(deadpan)`, `(to phone)`).
- **If** Checking speakability for actors or AI TTS -> **Then** Read aloud in one breath; strip tongue-twisters and essay syntax.

## Workflow
1. 1. Lock Verbal Action Verb (deflect, corner, bluff, soothe).
2. 2. Cut visual-action duplication.
3. 3. Compress to <=3-line turns with loaded silences.
4. 4. Strip 90% of parentheticals + run Name-Cover Voice Test.
5. 5. Read aloud for breath and subtext.

## Output Contract
- **screen_dialogue:**
  - <=3-line tight turns
  - Zero visual duplication
  - Minimal essential parentheticals
  - Distinct playable voices

## Failure Recovery
- **Failure:** Scene feels slow despite sharp lines -> **Recovery:** Cut 2 exchanges off the top, replace 1 verbal reply with a silent close-up reaction, and sharpen the closing sting.

## Anti-Patterns
- 10-line podcast-essay speeches.
- Micromanaging actors via `(sarcastically)` on every cue.
- Explaining visible props aloud.

## Worked Example
- **scenario:** Tightening a betrayal beat.
- **after:** Nadia drops the passport onto the table.
NADIA: Flight leaves in forty minutes.
RAFIQ (doesn't look up): Then you're late.

## Auto-Switch Triggers (Load Next Skill When)
- If Applying Fountain/industry screenplay formatting -> load `screenplay-formatting`
- If Syncing dialogue with AI TTS and lip-sync -> load `ai-voiceover-dialogue-and-lipsync`

## Verification Checklist
- [ ] Dialogue turns <=3-4 lines with zero visual redundancy.
- [ ] Parentheticals used sparingly for true irony/clarity.
- [ ] Passes Name-Cover Voice Test aloud.
