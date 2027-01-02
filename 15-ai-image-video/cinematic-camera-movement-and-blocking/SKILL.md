---
name: "cinematic-camera-movement-and-blocking"
description: "Direct purposeful camera movement, 3D spatial blocking, parallax depth, eyeline matches, and 180-degree axis rules tailored for both real cinematography and stable, morph-free AI video generation."
license: "MIT"
---

# Cinematic Camera Movement, Blocking & Axis Continuity

## When to Use
- Choosing exact camera movements, lens dynamics, and character/subject spatial blocking for every shot in a storyboard or AI video prompt.
- Fixing dizzy, erratic, disorienting, or static-boring AI video camera behavior.

## When Not to Use
- Static single-frame still optics with zero movement (use photorealism-optics-and-studio-lighting).

## Purpose
Make every camera movement serve an unmistakable emotional purpose while obeying spatial continuity (180-degree rule, eyelines) and staying within AI video models' clean motion physics.

## Decision Rules
- **If** Specifying camera motion inside a 4-to-5 second AI video shot -> **Then** Enforce the **One-Motivated-Move Rule**: pick ONLY ONE clean camera motion per clip (e.g., slow dolly push-in OR smooth lateral truck left OR locked tripod)—NEVER stack 3 simultaneous moves ('zoom in while orbiting 360 and tilting up with handheld shake'), which triggers warping and melted backgrounds.
- **If** Matching camera move to exact emotional subtext -> **Then** Use deliberate film grammar: Slow Push-In = rising intimacy/realization/dread; Slow Pull-Back = isolation/scale reveal; Lateral Tracking = momentum/journey with strong foreground parallax; Locked Static Tripod = observational tension/comedy/quiet power; Subtle Handheld = documentary urgency; Slow Tilt/Crane Up = awe/reveal.
- **If** Cutting between two characters in dialogue or a chase across consecutive shots -> **Then** Enforce the **180-Degree Axis & Eyeline Match**: keep Character A consistently looking left-to-right and Character B right-to-left across reverse angles, and keep movement direction consistent (left->right) across cuts unless a visible neutral bridge shot resets the axis.
- **If** Creating dramatic cinematic depth during lateral or dolly movement -> **Then** Place a clear FOREGROUND element (doorframe, misty leaves, railing, shoulder silhouette) closer to the lens so genuine 3D parallax sells real physical camera movement.

## Workflow
1. 1. Assign Emotional Motivation: State WHY the camera moves (or deliberately stays still) on each shot.
2. 2. Lock Spatial Blocking & Axis: Sketch subject positions, facing direction (L->R / R->L), eyeline height, and foreground/background depth planes.
3. 3. Pick 1 Clean Camera Trajectory + Speed: Specify direction, speed ('very slow', 'steady medium'), and lens stability ('smooth gimbal/dolly' vs 'subtle handheld micro-sway').
4. 4. Check Cross-Cut Continuity: Verify incoming and outgoing motion directions, eyelines, and focal-length transitions feel seamless across cuts.
5. 5. Translate to Prompt-Safe Language: Convert technical direction into concrete motion phrases AI video generators interpret accurately.

## Output Contract
- **camera_blocking_spec:**
  - Shot ID & Emotional Intent of Motion
  - Exact Single Camera Move + Speed + Stability Cue
  - Spatial Blocking & 180-Degree Screen Direction (`L->R` / `R->L` / Center)
  - Foreground Parallax Anchor & Eyeline Continuity Note

## Failure Recovery
- **Failure:** AI video model ignores subtle dolly move or hallucinates wild spinning camera orbits -> **Recovery:** Switch to explicit camera-control sliders/parameters if supported, simplify prompt motion to 'locked tripod with subtle subject motion' (or use First-Frame + Last-Frame zoomed keyframe interpolation for rock-solid push-ins).

## Anti-Patterns
- Stacking pan + tilt + orbit + zoom inside one 4-second clip.
- Crossing the 180-degree line randomly so characters appear to look the same direction instead of at each other.
- Using frantic unmotivated drone orbits on quiet intimate emotional scenes.
- Prompting ambiguous camera terms ('cool dynamic cinematic camera movement') that cause random AI swooping.

## Worked Example
- **scenario:** 2-shot dialogue reverse cut obeying 180-degree axis and foreground parallax.
- **shots:**
  - S03-SH01 (4s): Medium close-up over Character B's blurred right shoulder (foreground parallax); Character A positioned left-third facing screen-right; very slow smooth dolly push-in on A's face as she hesitates.
  - S03-SH02 (4s): Matching reverse MCU over Character A's blurred left shoulder; Character B positioned right-third facing screen-left; locked static tripod holding B's cold stare.

## Auto-Switch Triggers (Load Next Skill When)
- If Compiling camera moves into full temporal video prompts -> load `cinematic-video-prompt-compiler`
- If Controlling complex action and avoiding AI motion-physics glitches -> load `motion-action-and-physics-control`
- If Laying out full scene shot progression -> load `cinematic-storyboarding-and-shot-list`

## Verification Checklist
- [ ] Each 4-5s shot uses at most ONE clear, emotionally motivated camera movement.
- [ ] Screen direction (180-degree axis) and eyelines hold cleanly across cuts.
- [ ] Foreground/midground/background depth layers support real parallax where camera moves.
- [ ] Camera instructions use unambiguous concrete phrasing (no vague 'epic dynamic camera').
