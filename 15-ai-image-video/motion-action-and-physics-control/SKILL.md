---
name: "motion-action-and-physics-control"
description: "Direct believable weight, speed, camera/subject motion paths, and physical interactions while preventing classic AI physics glitches (moonwalking feet, rubber limbs, backward liquid/smoke, melted hands)."
license: "MIT"
---

# Motion Trajectory, Action & AI Physics Control

## When to Use
- Directing action shots, walking/running, water/fire/cloth physics, motion-brush region control, or slow-motion beats in AI video.
- Diagnosing and fixing unnatural floaty speed, sliding feet, morphing hands, or broken gravity.

## When Not to Use
- Static 4K stills with digital FFmpeg Ken-Burns pan/zoom (use video-assembly-and-ffmpeg-rendering).

## Purpose
Make AI video movement obey real physical mass, momentum, and anatomical limits—steering clear of uncanny physics traps through smart framing and motion control.

## Decision Rules
- **If** Directing walking, running, or full-body action -> **Then** Use Strategic Framing Masking when footwork glitches: frame knee-up or waist-up with steady tracking parallax (hides sliding feet!), keep pacing deliberate, and keep limbs uncrossed against clean backgrounds.
- **If** Shot involves AI-hostile physics (pouring liquid into small cup, rapid typing, hand-to-hand grappling, juggling) -> **Then** Break into SAFE CINEMA INSERTS: (1) dramatic backlit silhouette, (2) macro detail holding steady prop, (3) reaction face + impact SFX.
- **If** Using Motion Brush / Regional Control -> **Then** Isolate ONLY 1-2 active motion regions (sail/river ripples, hair/lantern sway) and leave solid architecture unbrushed/locked so walls and horizons never wobble like jelly.
- **If** Prompting Slow Motion vs Real-Time speed -> **Then** Specify exact shutter/physics cues ('120fps smooth slow motion, heavy water droplets suspended in air, crisp edges')—never mix 'fast frantic dash' with 'slow motion'.

## Workflow
1. 1. Audit Physics Risk: Flag high-risk elements upfront (feet, intersecting hands, pouring water, fire/smoke, vehicle wheels, dense crowds).
2. 2. Choose Safe Framing & Trajectory: Protect fragile anatomy, lock static structural zones, specify clear directional vectors.
3. 3. Specify Weight & Material Physics: Describe real momentum, fabric/hair drag, splash gravity, and firm contact points.
4. 4. Apply Motion Controls (if supported): Map Motion Brush masks or Camera Trajectory paths cleanly.
5. 5. Inspect Playback: Watch at 1x speed for floaty timing, backward smoke/water, extra limbs, or wheel reversal.

## Output Contract
- **motion_control_spec:**
  - Physics Risk Audit & Framing Safeguard
  - Motion Brush Regions / Trajectory Vectors (Active Zones vs Locked Static Zones)
  - Speed, Weight & Physics Prompt Cues
  - Playback Glitch Checklist (Feet | Hands | Gravity | Background Stability)

## Failure Recovery
- **Failure:** Fast running or fighting clip turns into rubber-limb soup after 2 tries -> **Recovery:** Replace continuous action with two crisp 2.5s high-impact cuts (wind-up -> silhouette impact + dust burst + punchy SFX) which looks MORE cinematic and never breaks anatomy.

## Anti-Patterns
- Asking for 'fast martial arts backflip with 5 attackers in full-body wide shot' in one 5s clip.
- Brushing Motion Control across buildings and horizons (causes jelly-warping walls).
- Leaving hands waving rapidly in front of patterned shirts or faces.
- Confusing chaotic fast motion with cinematic energy.

## Worked Example
- **scenario:** Controlling a stormy wooden ferry scene without rubber-wall warping.
- **control:** Locked Static Mask: horizon & distant shore lights. Motion Brush 1 (River): directional chop flowing R->L. Motion Brush 2 (Boat + Lantern): gentle heavy pitch matching wave weight + swinging brass lantern. Boatman framed chest-up gripping heavy oar cleanly -> zero sliding-feet glitch.

## Auto-Switch Triggers (Load Next Skill When)
- If Selecting clean single camera moves and 180-degree blocking -> load `cinematic-camera-movement-and-blocking`
- If Compiling motion cues into final video prompts -> load `cinematic-video-prompt-compiler`
- If Switching model or fallback after physics failures -> load `video-generation-failure-recovery`

## Verification Checklist
- [ ] High-risk physics (feet, intersecting hands, pouring, combat) mitigated by framing or inserts.
- [ ] Solid architecture/horizons remain locked while only target zones carry motion.
- [ ] Prompt specifies natural physical weight, momentum, and coherent speed cues.
- [ ] Playback inspected for sliding feet, jelly walls, backward smoke/wheels, or morphing limbs.
