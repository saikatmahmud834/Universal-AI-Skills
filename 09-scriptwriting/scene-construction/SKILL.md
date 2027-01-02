---
name: "scene-construction"
description: "Architect gripping individual scenes driven by competing character objectives, escalating tactical shifts, an irreversible polarity turn (+ to - or - to +), and late-entry/early-exit discipline."
license: "MIT"
---

# Dramatic Scene Construction & Polarity Turns

## When to Use
- Designing or diagnosing individual scenes in screenplays, novels, web series, or narrative short videos.
- Fixing flat, talky, aimless scenes where nothing actually changes from start to finish.

## When Not to Use
- Macro multi-act story outlining (use plot-development) or screenplay margin formatting rules (use screenplay-formatting).

## Purpose
Ensure every single scene earns its screen time by forcing a measurable change in power, knowledge, relationship, or stakes before cutting out.

## Decision Rules
- **If** Auditing whether a scene deserves to exist (Value-Polarity Test) -> **Then** Check start state vs end state (Trust -> Betrayal, Hope -> Trap, Ignorance -> Dread). If NOTHING irreversibly changes, cut or merge the scene immediately.
- **If** Drafting scene opening and ending -> **Then** ENTER LATE (after greetings/walking in, right where tension ignites) and EXIT EARLY (on the sharpest emotional/plot turn—never linger for polite goodbyes).
- **If** Middle of a scene feels static or repetitive -> **Then** Give characters 2-3 shifting TACTICS to pursue their scene objective (charm -> bargain -> threaten -> reveal leverage) until the turning point breaks the deadlock.
- **If** Scene exists only to deliver exposition -> **Then** Hide the exposition inside an active conflict, deadline, or power struggle so information lands as a weapon.

## Workflow
1. 1. Lock Scene Engine: Character A Objective vs Character B Obstacle + Start Polarity -> End Polarity.
2. 2. Anchor Physical Setting & Activity (characters doing something concrete while clashing).
3. 3. Build 3-Beat Escalation: Opening Hook -> Tactical Shift -> Irreversible Turning Point (Value Flip).
4. 4. Trim Entrance & Exit: Cut first 20% throat-clearing and last 15% wind-down.
5. 5. Verify Bridge: Confirm end-state causally launches the next scene.

## Output Contract
- **scene_blueprint:**
  - Scene Objective vs Obstacle
  - Start Value -> End Value Flip
  - 3-Beat Tactical Escalation
  - Late-Entry / Early-Exit Script Draft

## Failure Recovery
- **Failure:** Two characters agree too quickly and the scene dies flat -> **Recovery:** Raise the personal cost of saying 'yes' for Character B or inject a sudden external interruption/secret.

## Anti-Patterns
- Hanging-out scenes where characters chat pleasantly and end in the exact same state they started.
- Starting every scene with characters walking through doors, ordering coffee, and saying hello.
- Static talking heads with zero physical activity or tactical shifts.

## Worked Example
- **scenario:** Value-flip scene: Student asks professor for a deadline extension.
- **turn:** Start: Hope (+) -> Tactic 1 (apology fails) -> Tactic 2 (shows hospital slip) -> Turn: Professor notices the date on the slip is from last year -> End: Caught in lie / expulsion risk (-). Cuts immediately on the professor closing the folder.

## Auto-Switch Triggers (Load Next Skill When)
- If Polishing spoken subtext inside the scene -> load `screen-character-dialogue`
- If Breaking the finished scene into camera shots -> load `cinematic-storyboarding-and-shot-list`

## Verification Checklist
- [ ] Clear Start -> End polarity flip occurs (status, trust, danger, or truth changes).
- [ ] Competing objectives and shifting tactics drive momentum.
- [ ] Scene enters late and exits early with zero greeting/goodbye filler.
- [ ] Physical activity/blocking grounds the conflict.
