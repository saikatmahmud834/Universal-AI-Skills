---
name: "music-scoring-and-audio-mixing"
description: "Score videos with emotionally aligned licensed/AI music and mix Voice, SFX, Ambience, and Music to clean broadcast standards (-14 LUFS, -1 dBTP) using EQ voice-pocket carving, smooth sidechain ducking, and reproducible FFmpeg loudnorm pipelines."
license: "MIT"
---

# Music Scoring, Auto-Ducking & -14 LUFS Broadcast Audio Mixing

## When to Use
- Selecting/prompting background music, balancing voiceover clarity over music/SFX, and mastering final stereo audio for YouTube 16:9, Shorts/Reels 9:16, or podcasts.
- Fixing muddy audio, overpowering background music drowning out narration, harsh clipping, or too-quiet exports.

## When Not to Use
- Recording/generating voiceover takes themselves (use ai-voiceover-dialogue-and-lipsync) or spotting foley (use cinematic-sound-design-and-foley).

## Purpose
Make every final video sound crisp, balanced, warm, and loud-enough on both cheap phone speakers and headphones—with 100% intelligible dialogue and zero distortion.

## Decision Rules
- **If** Setting final integrated loudness targets for online video delivery -> **Then** Master strictly to **-14 LUFS integrated** (tolerance +-1 LU) with **True Peak <= -1.0 dBTP** at **48 kHz Stereo** for YouTube, Shorts, Reels, and TikTok (use -16 LUFS for stereo podcasts)—NEVER leave audio un-normalized at -28 LUFS (whisper quiet) or brickwall-clipped at 0 dBFS.
- **If** Balancing Music under spoken Narration/Dialogue -> **Then** Keep voice 100% king: duck music smoothly by 12-18 dB underneath speech (typical music bed sits ~-20 to -26 dB below peak voice) using gentle `sidechaincompress` or manual volume automation (150-300ms smooth release), AND carve a subtle -2 to -3 dB EQ dip around 1.5-3.5 kHz in the music track so voice clarity cuts right through without turning music completely off.
- **If** Choosing or prompting background music for narrated videos -> **Then** ALWAYS choose **INSTRUMENTAL ONLY** music (zero competing lead vocals under narration!) matching scene tempo and emotional shifts; swell music briefly (+4-6 dB) during intentional silent visual breath beats.
- **If** Running FFmpeg `loudnorm` for final master export -> **Then** Explicitly add `-ar 48000` after `loudnorm` (because `loudnorm` internally upsamples to 192 kHz!) and verify final measured LUFS/True Peak on the exported file.

## Workflow
1. 1. Score Emotionally & Clear Rights: Pick or generate instrumental tracks matching Act 1/2/3 emotional shifts; verify commercial copyright clearance (log track license/AI tier terms).
2. 2. Prep Clean Stems: Align 48kHz stereo `VO_STEM.wav`, `AMB_STEM.wav`, `SFX_STEM.wav`, and `MUSIC_STEM.wav` to exact locked video timeline.
3. 3. Carve & Duck for Voice Clarity: High-pass voice (80Hz), dip music slightly in vocal clarity band (2-3kHz), apply smooth sidechain ducking triggered by VO stem so music breathes naturally during pauses.
4. 4. Check Mono & Phone-Speaker Translation: Collapse mix briefly to mono/small speaker check—confirm voice stays crystal clear and bass never buzzes.
5. 5. Master to -14 LUFS / -1 dBTP: Run FFmpeg `loudnorm=I=-14:TP=-1.0:LRA=11` (2-pass preferred for broadcast precision) + `-ar 48000` -> export `04_audio/FINAL_MASTER_14LUFS.wav`.

## Output Contract
- **mix_master_sheet:**
  - Music Cue Sheet (Timecode | Mood/BPM | Instrumental Track | License Status)
  - Stem Hierarchy Levels (VO Peak | SFX | Ambience | Ducked Music Bed)
  - Executable FFmpeg Sidechain-Duck + Loudnorm (-14 LUFS / -1 dBTP / 48kHz) Pipeline
  - Loudness & Phone-Speaker Check Status (PASS / NOT RUN)

## Failure Recovery
- **Failure:** Music pumps awkwardly up and down between every single syllable (harsh sidechain pumping) -> **Recovery:** Increase `sidechaincompress` release time to 450-800ms and lower ratio to 3:1-4:1 (or automate smooth manual -16dB fader rides per sentence block) so ducking feels invisible.

## Anti-Patterns
- Playing loud vocal pop songs underneath narration so words clash unintelligibly.
- Mixing solely on bass-heavy headphones and never checking how muffled the voice sounds on a phone speaker.
- Leaving sudden abrupt cuts in background music instead of clean 0.5-1.5s fade-outs or musical phrase endings.
- Skipping `-14 LUFS` normalization so your video plays half as loud as every neighboring YouTube video.

## Worked Example
- **scenario:** Executable FFmpeg mix: auto-duck music under clean VO + add ambience + master to -14 LUFS.
- **command:** ffmpeg -y -i VO_STEM.wav -i MUSIC_STEM.wav -i AMB_STEM.wav -filter_complex "[0:a]asplit=2[vo_main][vo_sc];[1:a]volume=-14dB,equalizer=f=2500:t=q:w=1.2:g=-3[mus_eq];[mus_eq][vo_sc]sidechaincompress=threshold=0.03:ratio=4:attack=30:release=500[mus_duck];[2:a]volume=-26dB[amb];[vo_main][mus_duck][amb]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.0:LRA=11" -ar 48000 -ac 2 FINAL_MASTER_14LUFS.wav

## Auto-Switch Triggers (Load Next Skill When)
- If Muxing the mastered -14 LUFS audio track cleanly into final MP4 -> load `video-assembly-and-ffmpeg-rendering`
- If Auditing music/AI audio commercial copyright and Content ID safety -> load `ai-media-copyright-license-and-disclosure`
- If Verifying final audio sync, clipping, and LUFS in Delivery QA -> load `video-qa-defect-detection-and-delivery-gate`

## Verification Checklist
- [ ] All music under narration is instrumental-only with cleared commercial rights.
- [ ] Voice remains 100% intelligible via smooth ducking and subtle vocal-band EQ space.
- [ ] Final stereo master hits -14 LUFS (+-1 LU), True Peak <= -1.0 dBTP, 48kHz.
- [ ] Zero harsh music cuts, clipping distortion, or jarring pumping artifacts remain.
