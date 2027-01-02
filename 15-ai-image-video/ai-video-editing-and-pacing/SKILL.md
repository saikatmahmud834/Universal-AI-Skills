---
name: "ai-video-editing-and-pacing"
description: "Assemble disconnected AI clips into seamless cinema using dead-frame head/tail trimming, J-cuts and L-cuts, action/match cuts, audio-first radio-cut pacing, and clean EDL/timeline blueprints."
license: "MIT"
---

# Cinematic AI Video Editing, Cuts & Pacing Rhythm

## When to Use
- Sequencing generated AI video clips, 4K Ken-Burns stills, motion graphics, and audio tracks into a tight, emotionally rhythmic timeline.
- Fixing choppy, robotic, sluggish, or awkward slideshow-like AI edits.

## When Not to Use
- Low-level FFmpeg encoding flags, scaling, and rendering pipelines (use video-assembly-and-ffmpeg-rendering).

## Purpose
Transform raw 4-5s AI clips into fluid professional cinema by cutting out unstable AI head/tail frames, weaving audio across cuts (J/L cuts), and pacing shot lengths to match emotional energy.

## Decision Rules
- **If** Placing ANY raw AI-generated video clip onto a timeline -> **Then** ALWAYS trim the unstable head (first 0.15-0.35s before motion settles) AND tail (last 0.3-1.0s where AI morphing/drift begins)—use ONLY the razor-sharp peak 2.0-4.2s core of every clip!
- **If** Cutting between consecutive dialogue, narration, or scene shots -> **Then** Use J-CUTS (next shot's audio/ambience starts 0.3-1.0s BEFORE the video cuts) and L-CUTS (previous audio lingers 0.3-1.0s OVER the incoming shot)—straight hard audio+video block cuts feel amateur and choppy.
- **If** Deciding shot duration and cut rhythm -> **Then** Build a Radio Cut FIRST (voiceover + silence beats + core SFX), then cut visuals dynamically to the audio arc: fast 1.5-2.5s cuts during hooks/tension peaks; longer 3.5-5.5s holds during awe/emotional reveals—NEVER cut every single shot on an identical robotic 4.0s metronome.
- **If** Choosing transitions between shots -> **Then** Default 90%+ to clean STRAIGHT CUTS (especially cutting ON action/motion peaks); reserve Match Cuts, Whip Cuts, or Short Cross-Dissolves (0.4-0.6s) strictly for intentional time/location/thematic jumps—avoid cheesy default swipe/zoom plugins.

## Workflow
1. 1. Build the Radio Cut First: Lay down cleaned voiceover, dialogue, intentional pauses, and rough music pulse BEFORE touching visuals so story pacing locks cleanly.
2. 2. Trim Every AI Clip to Its Best Core: Scrub head and tail frames of every clip; cut away any frozen start or late-frame morphing.
3. 3. Cut on Motion, Emotion & Sound: Align visual cuts to spoken emphasis, music downbeats, and physical action peaks; weave J-cuts/L-cuts across scene changes.
4. 4. Layer Pattern Interrupts & Breathing Room: Alternate wide/medium/close-up scales and pair fast buildup sequences with 1-2 earned quiet holds.
5. 5. Run the Mute + Audio-Only Pass: Watch once muted (check visual flow/jump-cuts) and listen once eyes-closed (check audio pacing/abrupt gaps).

## Output Contract
- **editorial_edl_table:**
  - Timeline Order | Shot ID | In-Point -> Out-Point Trim (sec) | Active Duration
  - Cut Type (Straight | Action Cut | Match Cut | J-Cut / L-Cut offset)
  - Audio/Music Beat Alignment & Pacing Note
  - Dual-Mode Output: CapCut/Resolve Timeline Guide + FFmpeg Trim List

## Failure Recovery
- **Failure:** A 4-second narration line only has a 2.4-second usable AI clip before morphing starts -> **Recovery:** Cut cleanly at 2.4s to a complementary reaction/detail 4K Ken-Burns still or insert shot (never slow-motion a glitchy 24fps clip down to 50% stutter just to stretch time!).

## Anti-Patterns
- Leaving full unedited 5.0-second raw AI clips back-to-back with warping tails intact.
- Slapping random glowing flash/spin/glitch transitions between every single shot.
- Cutting visuals strictly on flat 4.0-second intervals regardless of narration or music rhythm.
- Cutting visuals before locking spoken voiceover timing (forces endless painful re-edits).

## Worked Example
- **scenario:** 3-shot J-cut & trim EDL for opening 9.5 seconds of Bengal Muslin doc.
- **edl:**
  - 0:00.0-0:03.2 | S01-SH01 (Trim 0.3s-3.5s, cut before 4.1s thread morph) | Macro muslin ring I2V | Straight open on silk whisper SFX.
  - 0:03.2-0:06.4 | S01-SH02 (Trim 0.2s-3.4s) | J-Cut: low tanpura/cello drone enters at 0:02.7 before cutting to Sonargaon river wide.
  - 0:06.4-0:09.5 | S01-SH03 (4K Still + 4% push-in) | Cut on exact narration peak word 'vanished' with crisp bass drop.

## Auto-Switch Triggers (Load Next Skill When)
- If Rendering the locked EDL deterministically via FFmpeg/Python -> load `video-assembly-and-ffmpeg-rendering`
- If Unifying color and film grain across edited AI clips -> load `cinematic-color-grading-and-shot-matching`
- If Gluing cuts together seamlessly with ambient sound and foley -> load `cinematic-sound-design-and-foley`

## Verification Checklist
- [ ] Radio Cut (voiceover + pauses + music rhythm) locked before visual fine-cut.
- [ ] Every AI clip's unstable head and morphing tail frames are trimmed cleanly.
- [ ] J-cuts/L-cuts smooth scene and dialogue transitions; straight/action cuts dominate over gimmicks.
- [ ] Passed both Muted Visual Flow Check and Eyes-Closed Audio Rhythm Check.
