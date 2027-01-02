# Universal-AI-Skills Bundle: AI Image Generation & Cinematic Video Production (Part 2/9)

> Auto-generated copyright-safe bundle. Contains 4 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `15-ai-image-video/ai-video-editing-and-pacing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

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

---

## Skill: `15-ai-image-video/ai-voiceover-dialogue-and-lipsync/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

# AI Voiceover, Dialogue Direction & Lip-Sync Production

## When to Use
- Directing AI voiceovers (ElevenLabs, Edge-TTS, XTTS/Fish-Speech) or human mic narration, multi-speaker dialogues, and talking-head lip-sync for AI videos.
- Fixing robotic monotone TTS delivery, mispronounced names/Bangla words, or uncanny drifting lip-sync.

## When Not to Use
- Writing the underlying dramatic script or subtext itself (use dialogue-writing or av-script-narration-and-fact-citation-bridge).

## Purpose
Make every spoken word sound warm, human, paced with real breath, and tightly synchronized to on-screen mouths or editorial cuts—because viewers forgive average visuals faster than bad audio.

## Decision Rules
- **If** Directing AI TTS / Voice-Cloning narration -> **Then** Prep a dedicated **TTS Performance Script** separate from subtitle text: break long sentences into short rhythmic clauses, insert natural punctuation pauses (`...`, `—`, line breaks), write phonetic spellings for tricky proper nouns/years/Bangla loanwords, and generate in 2-4 sentence emotional takes (never dump a 1,500-word essay in one flat pass!).
- **If** Using Voice Cloning or AI Voice Talent -> **Then** STRICT CONSENT RULE: clone ONLY your own voice, explicitly licensed commercial voices, or stock voices with clear commercial rights—NEVER clone real celebrities or private individuals without documented permission.
- **If** Producing on-camera speaking characters (Lip-Sync vs Audio-Native Video) -> **Then** Keep lip-sync camera shots clean: front or slight 3/4 face well-lit, unobstructed mouth (no hands/mics covering lips), short crisp 2-4s utterances per cut, and cut away to reaction shots / B-roll on long monologues to hide subtle lip-sync fatigue.
- **If** Cleaning raw voiceover or recorded audio before mixing -> **Then** Apply gentle cleanup chain: High-pass filter at 80Hz (removes low rumble) -> light noise reduction (if human mic) -> gentle vocal compression (3:1, subtle) -> consistent 48kHz WAV export before mixing with music.

## Workflow
1. 1. Cast & Lock Voice Identity: Pick 1 consistent voice timbre per narrator/character matching genre tone (warm documentary baritone, crisp explainer, intimate storyteller); verify Bangla/English accent quality on a 10-second test sample FIRST.
2. 2. Prep TTS Performance Script: Tune pacing, emphasis, breath breaks, and phonetic fixes; split into clean labeled takes (`VO_S01_01.wav`, `VO_S01_02.wav`).
3. 3. Generate & Audition Takes: Pick takes with authentic emotional inflection; re-roll ONLY mispronounced/flat sentences and splice cleanly on silence gaps.
4. 4. Clean & Sync Dialogue: Apply 80Hz high-pass + gentle compression + exact 48kHz export; for on-screen speakers, run lip-sync on clean unobstructed head shots and verify mouth-closure sync on plosives (`P`, `B`, `M`).
5. 5. Export Clean Dry Vocal Stem: Deliver `04_audio/VO_STEM_CLEAN_48k.wav` ready for sound design and `-14 LUFS` mixing.

## Output Contract
- **voice_production_pack:**
  - Voice Casting & Accent Verification Note (plus Consent/License Check)
  - TTS-Optimized Performance Script (breath pauses + phonetic fixes)
  - Vocal Cleanup FFmpeg Command (`highpass=f=80`, gentle `acompressor`, 48kHz WAV)
  - Lip-Sync Shot Prep & Plosive Sync QA Checklist

## Failure Recovery
- **Failure:** AI lip-sync looks uncanny/wobbly on an intense close-up dialogue shot -> **Recovery:** Switch immediately to an Over-The-Shoulder (OTS) shot from behind the speaker's head or cut to the listener's silent reaction close-up while the clean audio plays—real films do this constantly and it eliminates 100% of uncanny lip-sync!

## Anti-Patterns
- Generating a 5-minute monotone voiceover in one giant unpunctuated paste with zero breathing pauses.
- Leaving obvious TTS mispronunciations of historical names, Bangla words, or numbers unfixed.
- Forcing a 15-second unbroken front-on AI lip-sync monologue instead of cutting to reaction/B-roll.
- Cloning real people's or celebrities' voices without explicit written permission.

## Worked Example
- **scenario:** FFmpeg vocal cleanup & 48kHz stem prep for narration.
- **command:** ffmpeg -y -i raw_vo.mp3 -af "highpass=f=80,acompressor=threshold=-18dB:ratio=3:attack=10:release=120,alimiter=limit=-1.5dB" -ar 48000 -ac 2 04_audio/VO_STEM_CLEAN_48k.wav

## Auto-Switch Triggers (Load Next Skill When)
- If Adding continuous room tone, foley, and transition SFX around voice -> load `cinematic-sound-design-and-foley`
- If Ducking music cleanly under voiceover to -14 LUFS -> load `music-scoring-and-audio-mixing`
- If Generating synced SRT/ASS subtitles from the clean vocal stem -> load `subtitles-captions-and-localization`

## Verification Checklist
- [ ] Voice tone, language/Bangla pronunciation, and commercial/consent rights verified on sample first.
- [ ] Narration carries natural pauses, emotional variation, and zero mispronounced proper nouns.
- [ ] Vocal stem is cleaned (80Hz high-pass, gentle compression, 48kHz WAV) with zero clipping.
- [ ] On-screen lip-sync shots keep mouths unobstructed and verified on P/B/M plosives.

---

## Skill: `15-ai-image-video/av-script-narration-and-fact-citation-bridge/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

# Timed 2-Column AV Script & Documentary Fact-Lock Bridge

## When to Use
- Converting a concept, documentary research pack, explainer outline, or short script into a shot-timed 2-column AV production script ready for storyboarding and voiceover.
- Binding every factual claim in non-fiction videos directly to verified primary sources.

## When Not to Use
- Traditional narrative feature spec screenplays (use screenplay-formatting).

## Purpose
Bridge writing and visual production seamlessly so every spoken sentence aligns to the exact second with a feasible visual beat, clean audio cue, and 100% verified fact trail.

## Decision Rules
- **If** Timing spoken narration to exact runtime -> **Then** Use realistic natural pace: English ~130-150 WPM (~2.2-2.5 w/s); Bangla ~115-135 WPM (~2.0-2.2 w/s)—ALWAYS leave 15-20% breathing pauses for visuals, SFX hits, and music swells.
- **If** Script makes ANY historical, scientific, statistical, or biographical claim -> **Then** Attach verified inline source tag ([SRC-01]) via fact-checking + source-verification, AND label visual rows clearly as [AI-RECONSTRUCTION] vs [ARCHIVAL / PRIMARY].
- **If** Writing Visual column alongside Audio column -> **Then** Tag EVERY row with Asset Tier (HERO-I2V | 4K-STILL-KB | MOTION-GFX | ARCHIVAL) and make visuals EXTEND or CONTRAST narration—never literal 'see-say' stock clichés.
- **If** Drafting Bangla or bilingual narration for AI TTS or voiceover -> **Then** Use short ear-friendly spoken clauses with explicit [PAUSE 0.8s] / [EMPHASIS] cues and phonetic clarity for acronyms/years.

## Workflow
1. 1. Lock Word Budget & Source Ledger: Compute target word count from runtime + language WPM; lock [SRC-01..N] for factual projects.
2. 2. Draft Spoken-First Audio Track: Crisp conversational sentences with intentional beats and transitions.
3. 3. Pair Visual & SFX Rows: Map each 3-6s beat to Shot ID (S01-SH01), Asset Tier, concrete visual action, on-screen text, and SFX/music cue.
4. 4. Audit 'See-Say' & Fact Parity: Eliminate literal redundant visuals and verify 0 unverified claims remain.
5. 5. Run Read-Aloud Timing Check: Confirm total word count + pause budget matches target runtime within +-5%.

## Output Contract
- **av_script_table:**
  - Script Header (Title | Language | Runtime | Word Budget | Source Ledger [SRC-01..N])
  - 2-Column Production Table (Timecode | Shot ID | Visual Beat + Asset Tier + Text | Spoken Audio + SFX/Music + [SRC])
  - Timing & Fact-Lock Sign-Off Summary

## Failure Recovery
- **Failure:** Narration exceeds target runtime by 40% -> **Recovery:** Cut redundant adjectives and verbal descriptions of visible action—never speed up voiceover to unnatural chipmunk pace.

## Anti-Patterns
- Dense written-essay sentences that sound robotic and breathless aloud.
- 'See-Say' literal visuals (say 'money' -> show coin; say 'clock' -> show clock).
- Slipping unverified viral myths or invented quotes into documentaries.
- Wall-to-wall narration with zero silence, SFX, or visual breath.

## Worked Example
- **scenario:** 2 rows from a timed documentary AV script.
- **rows:**
  - 0:00-0:05 | S01-SH01 | [HERO-I2V][AI-RECONSTRUCTION] Macro golden light across gossamer white muslin gliding through a brass ring. | SFX: delicate fabric whisper. VO: 'Two centuries ago, Bengal wove cotton so sheer Europeans called it woven air.' [SRC-01] [PAUSE 0.5s]
  - 0:05-0:10 | S01-SH02 | [MOTION-GFX] Parchment map tracing Sonargaon -> London trade route; text '1750s'. | MUSIC: low cello/tanpura enters. VO: 'A single yard sold for more than pure silver—until the craft vanished almost overnight.' [SRC-02]

## Auto-Switch Triggers (Load Next Skill When)
- If Auditing every factual claim before locking AV script -> load `fact-checking`
- If Breaking every AV row into numbered Storyboard shots -> load `cinematic-storyboarding-and-shot-list`
- If Producing natural AI voiceover and dialogue timing -> load `ai-voiceover-dialogue-and-lipsync`

## Verification Checklist
- [ ] Word count + pause budget matches target runtime and language WPM.
- [ ] Every factual claim maps to a verified [SRC] entry (zero fabricated quotes).
- [ ] Every row assigns Shot ID, Asset Tier, non-redundant visual beat, and SFX/music cue.
- [ ] Lines read smoothly aloud in natural spoken English or Bangla.

---

## Skill: `15-ai-image-video/character-sheet-and-visual-identity-lock/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

# Character Turnaround Sheets & Visual Identity Lock

## When to Use
- Creating recurring protagonists, hosts, mascots, products, or locations that MUST look identical across multiple AI images, storyboards, or video shots.
- Building master Character Reference Plates, Expression Sheets, and Environment Anchor Plates before launching I2V generation.

## When Not to Use
- Developing internal character psychology, backstory, and plot arcs first (use 08-storytelling/character-development).

## Purpose
Eliminate AI identity drift (changing faces, shifting clothes, morphing hairstyles/props) by locking visual identity BEFORE rendering scene shots.

## Decision Rules
- **If** A character appears in >=2 images or video shots -> **Then** BUILD MASTER IDENTITY PACK FIRST before scene shots: (1) Immutable CHAR_ID Text Token Block (exact age, face geometry, brow/eye/nose/skin tone, specific hairstyle, 1-2 memorable anchors), (2) Clean Neutral Turnaround Reference Sheet, (3) Key Expression Sheet.
- **If** Generating a Master Turnaround Sheet (Front / 3-Quarter / Side / Back) for reference locking (IP-Adapter, Kontext, Omni-Ref, FaceID, LoRA, I2V) -> **Then** Use flat even studio lighting, plain neutral mid-gray #808080 background, neutral expression, unobstructed clothing, and zero dramatic colored tinting.
- **If** Giving a character memorable visual continuity hooks -> **Then** Lock 2-3 unmistakable, easy-for-AI-to-hold VISUAL ANCHORS (distinct scarf/jacket color, silhouette hairstyle, round brass glasses, subtle scar)—avoid tiny intricate micro-plaid patterns that flicker across renders.
- **If** Same character enters a new shot with different lighting, pose, or emotion -> **Then** Keep verbatim CHAR_ID Token Block + Master Reference Image LOCKED and modify ONLY Pose, Expression, Environment, and Lighting slots.

## Workflow
1. 1. Author Immutable CHAR_ID Token Block: Crisp 35-55 word physical & wardrobe descriptor using concrete geometry.
2. 2. Generate Hero Portrait Anchor: Crisp neutral front-3/4 portrait under clean even light; pass Image QA strictly.
3. 3. Build Turnaround & Expression Sheets: Generate matching Front / 3-Quarter / Side / Back turnaround + 4 core expressions on neutral gray using Hero Portrait reference.
4. 4. Lock Hero Props & Location Plates: Generate 1 wide + 1 reverse establishing plate per recurring location plus isolated prop plates.
5. 5. Register in Master Visual Bible with deterministic IDs (assets/CHAR_01_turnaround_v1.png).

## Output Contract
- **identity_lock_pack:**
  - Immutable CHAR_ID Text Token Block (verbatim reuse string)
  - Master Turnaround Sheet Prompt (Front / 3-Quarter / Side / Back on neutral gray)
  - Expression Sheet Prompt (4 core emotions)
  - Recurring Prop & Environment Anchor Plate Prompts + Asset Naming Map

## Failure Recovery
- **Failure:** Character face drifts slightly on distant wide shots or side profiles -> **Recovery:** Anchor wide shots to Full-Body Turnaround Sheet for silhouette/wardrobe lock, use Face-Reference/Inpaint with Hero Portrait on medium/close-ups, and avoid unreferenced back-to-front reveals.

## Anti-Patterns
- Re-describing the character with shifting synonyms across prompts ('green coat' vs 'olive parka').
- Using a heavily neon-lit shadowed shot as primary reference plate (causes color bleed into daylight scenes).
- Putting tiny intricate patterns or complex jewelry text on recurring characters.
- Skipping master turnaround plates and hoping text alone keeps a face identical across 20 shots.

## Worked Example
- **scenario:** Immutable CHAR_01 Token Block + Turnaround Prompt for an investigative journalist.
- **pack:**
  - CHAR_01_TOKEN: '30-year-old Bangladeshi woman with warm medium-brown skin, oval face, defined dark eyebrows, expressive dark brown eyes, shoulder-length wavy black hair tied loosely back with a few stray strands, small silver stud earrings, wearing a crisp dark terracotta cotton kurta under a tailored charcoal linen blazer and carrying a worn tan leather satchel.'
  - Turnaround Prompt: 'Character model turnaround sheet showing three full-body views (front view, three-quarter view, side profile) of [CHAR_01_TOKEN], relaxed neutral posture, neutral expression, flat even soft studio lighting, seamless neutral mid-gray background, sharp photographic focus, identical clothing across all three views, 16:9.'

## Auto-Switch Triggers (Load Next Skill When)
- If Registering locked character/prop/location plates into full video continuity bible -> load `visual-bible-and-continuity-lock`
- If Animating locked still keyframes into motion cleanly via I2V -> load `image-to-video-and-keyframe-animation`
- If Repairing minor face or wardrobe drift via surgical inpainting -> load `image-editing-inpainting-upscaling-and-restoration`

## Verification Checklist
- [ ] Character traits and wardrobe are locked in one verbatim reusable Token Block.
- [ ] Master turnaround sheet uses flat neutral lighting on neutral gray background.
- [ ] 2-3 clear visual anchors exist without flicker-prone micro-patterns.
- [ ] Recurring props and location plates carry deterministic asset IDs.
