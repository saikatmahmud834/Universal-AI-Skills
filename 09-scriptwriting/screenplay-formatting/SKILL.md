---
name: "screenplay-formatting"
description: "Format spec scripts and shooting drafts cleanly using industry-standard sluglines, present-tense visual action, character cues, extensions (V.O./O.S.), transitions, and Fountain-compatible syntax."
license: "MIT"
---

# Industry Screenplay Formatting & Fountain Standards

## When to Use
- Formatting a screenplay properly for readers, contests, Fountain/Final Draft import, or AI video script handoff.
- Auditing an existing draft to fix broken sluglines, past-tense prose, or amateur camera-direction clutter.

## When Not to Use
- 2-column YouTube/documentary AV scripts (use av-script-narration-and-fact-citation-bridge) or novel prose.

## Purpose
Ensure every script page reads effortlessly at the ~1-page-per-minute industry rhythm with clean, professional formatting and zero amateur errors.

## Decision Rules
- **If** Writing ANY Scene Heading (Slugline) -> **Then** Use strict `INT./EXT. SPECIFIC LOCATION - DAY/NIGHT` (all caps); use `CONTINUOUS`, `LATER`, or `MOMENTS LATER` only when exact continuity demands it.
- **If** Writing Action/Description lines -> **Then** ALWAYS use active PRESENT TENSE (`He grabs the key`, NEVER `He grabbed` or `He is grabbing`), describe ONLY what camera sees and mic hears, keep paragraphs <=3-4 lines, and ALL-CAPS character names ONLY on their first speaking/major introduction (plus age/1-line visual impression).
- **If** Specifying off-camera speech -> **Then** Use `(O.S.)` when character is physically in the scene location but out of frame; use `(V.O.)` for narrator, phone voice, memory, or non-present voice.
- **If** Writing a spec script vs a shooting/production script -> **Then** In a spec script, omit scene numbers and avoid spamming `CUT TO:` or `CLOSE ON:`—imply visual focus naturally through crisp action lines; add scene numbers/shot specs ONLY in shooting drafts or shot lists.

## Workflow
1. 1. Validate Sluglines (INT./EXT., exact location, lighting time DAY/NIGHT).
2. 2. Convert all Action lines to crisp present-tense visual/auditory beats (<=4 lines/block).
3. 3. Enforce Character Introductions (ALL CAPS first appearance + brief visual impression) and exact `(O.S.)`/`(V.O.)`/`(CONT'D)` usage.
4. 4. Strip Amateur Clutter (excessive camera angles, unfilmable internal thoughts, redundant `CUT TO:`).
5. 5. Output Clean Plaintext/Fountain-Ready Pages (~1 page = ~1 minute runtime).

## Output Contract
- **formatted_script:**
  - Valid Sluglines (INT./EXT. - LOCATION - TIME)
  - Present-Tense <=4-Line Action Blocks
  - Accurate Character Cues & (O.S.)/(V.O.) Tags
  - Fountain/Final-Draft Ready Layout

## Failure Recovery
- **Failure:** User provides prose story with internal monologue and past tense -> **Recovery:** Convert past tense to active present tense, externalize internal thoughts into visible physical beats, and insert proper sluglines cleanly.

## Anti-Patterns
- Writing unfilmable prose ('Tariq secretly remembers his uncle's warning from 1998').
- Using past tense or progressive tense ('He was running') in action lines.
- Capitalizing character names in action lines on every single page instead of first intro only.
- Spamming `CUT TO:` after every scene or directing camera lenses inside a spec script.

## Worked Example
- **scenario:** Proper Fountain-ready opening scene.
- **sample:** EXT. SADARGHAT FERRY PIER - NIGHT
Monsoon rain hammers rusted iron roofs. KABIR (30s, drenched jacket, sharp eyes) scans the empty ticket gate.
A launch horn groans across the dark river.
STRANGER (O.S.)
You brought the ledger?

## Auto-Switch Triggers (Load Next Skill When)
- If Breaking formatted scenes into camera shot lists for AI video -> load `cinematic-storyboarding-and-shot-list`
- If Sharpening spoken screen dialogue inside formatted pages -> load `screen-character-dialogue`

## Verification Checklist
- [ ] Every slugline has INT./EXT., specific location, and DAY/NIGHT.
- [ ] Action lines stay present-tense, strictly visual/auditory, and <=4 lines.
- [ ] First character intros use ALL CAPS; (O.S.) and (V.O.) used accurately.
- [ ] Zero unfilmable interior thoughts or redundant spec-script camera clutter.
