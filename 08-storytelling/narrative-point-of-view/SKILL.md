---
name: "narrative-point-of-view"
description: "Select and enforce disciplined narrative POV (1st, 3rd Close, 3rd Omniscient, Multi-POV, Unreliable), control psychic distance deliberately, and eliminate accidental head-hopping."
license: "MIT"
---

# Narrative Point of View & Psychic Distance

## When to Use
- Choosing optimal narrative perspective before drafting fiction, game stories, or narrated videos.
- Auditing drafts for accidental head-hopping, filter-word clutter, or POV information leaks.

## When Not to Use
- Visual camera placement in non-narrated scripts (use cinematic-camera-movement-and-blocking).

## Purpose
Keep readers immersed in one clear perspective lens so voice, perception bias, dramatic irony, and suspense stay airtight.

## Decision Rules
- **If** Selecting story POV -> **Then** 1st Person = intense subjective voice/unreliable secrets; 3rd Close = intimate empathy + scene-break POV shifts; 3rd Omniscient = deliberate thematic/ironic narrator; Multi-POV = epic competing stakes (switch ONLY at clean scene/chapter breaks).
- **If** Another character's unspoken private thought appears mid-scene in 1st/3rd Close -> **Then** Fix [HEAD-HOPPING] immediately—show other people strictly through observable behavior, tone, and what the POV character infers or misreads.
- **If** Draft is cluttered with filter words ('he saw the door open', 'she felt cold air') -> **Then** Cut filters in close distance ('The door swung open', 'Cold air stung her wrists') for immediate immersion.
- **If** Using an Unreliable Narrator -> **Then** Plant subtle objective cracks in external details or others' reactions so alert readers can spot the bias fairly.

## Workflow
1. 1. Lock POV Mode, Tense, Focal Character(s) & Reliability.
2. 2. Filter All Observations through THAT character's expertise, mood, and sightlines.
3. 3. Modulate Psychic Distance (zoom out for transitions, zoom deep in for high emotion).
4. 4. Ground Multi-POV shifts by name + voice within lines 1-2 after every break.
5. 5. Audit Draft for head-hopping, impossible sightlines, and filter clutter.

## Output Contract
- **pov_spec:**
  - Locked POV Mode, Tense & Focal Rules
  - Perception Lens Notes
  - Fixed Head-Hopping / Filter Edits

## Failure Recovery
- **Failure:** Scene needs info the POV character cannot witness -> **Recovery:** Never head-hop mid-scene—either dedicate the entire scene to the witness with highest stakes OR reveal it later via consequence for stronger suspense.

## Anti-Patterns
- Head-hopping between two minds inside the same paragraph.
- Repeating 'he saw / she heard / he realized' in every sentence.
- 1st-person narrator describing their own face as if watching from outside.

## Worked Example
- **scenario:** Fixing head-hopping in Tariq's 3rd-close POV.
- **before:** Tariq watched Mina enter. Mina secretly wondered if he read her letter and felt terrified.
- **after:** Mina stepped inside, dark shadows under her eyes. Her fingers tightened around her purse strap the instant she spotted the unopened envelope on Tariq's desk.

## Auto-Switch Triggers (Load Next Skill When)
- If Exploiting POV information gaps for tension -> load `suspense-and-tension`
- If Tracking who knows what across scenes -> load `continuity-canon-management`

## Verification Checklist
- [ ] POV and tense remain consistent with zero accidental head-hopping.
- [ ] Descriptions match focal character's knowledge, bias, and sightlines.
- [ ] Filter words trimmed in intimate moments.
- [ ] Multi-POV switches happen strictly at clean scene/chapter breaks.
