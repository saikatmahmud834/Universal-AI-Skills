# Universal-AI-Skills Bundle: AI Image Generation & Cinematic Video Production (Part 9/9)

> Auto-generated copyright-safe bundle. Contains 1 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `15-ai-image-video/visual-bible-and-continuity-lock/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** Universal-AI-Skills (Original)

# Master Visual Bible & Shot-to-Shot Continuity Lock

## When to Use
- Before generating scene keyframes or video clips for any multi-shot AI video, series, documentary, or animated short.
- Auditing a video project to eliminate wardrobe shifts, flipped lighting direction, morphing props, or chaotic asset files.

## When Not to Use
- Tracking narrative story plot-holes and character secrets (use 08-storytelling/continuity-canon-management).
- Generating initial neutral turnaround sheets themselves (use character-sheet-and-visual-identity-lock).

## Purpose
Make every shot look filmed on the exact same set with identical cast, wardrobe, props, and color science—zero unapproved visual drift.

## Decision Rules
- **If** Starting visual production on any multi-shot project (Reference Lock Rule) -> **Then** Freeze the Master Visual Bible BEFORE Shot 1 renders: every Character (CHAR_01), Outfit (OUT_01A), Location (LOC_01), Prop (PROP_01), and STYLE_LOCK gets a permanent ID + approved reference image—no prompt may mutate a locked attribute without a Bible Revision.
- **If** Transitioning between consecutive shots inside the same scene -> **Then** Verify the 6-Point Shot Continuity Contract: (1) Key-Light Direction (L vs R), (2) Screen Direction & 180-Degree Line, (3) Wardrobe/Wet/Damage State, (4) Prop Hand & Position, (5) Background Weather/Geography, (6) Lens Grain & Color Temp.
- **If** Organizing generated assets across PC, Termux, or cloud -> **Then** Enforce deterministic naming (01_bible/, 02_keyframes/S01_SH01_v2_APPROVED.png, 03_clips/S01_SH01_i2v_v1.mp4, 04_audio/, 05_exports/) so FFmpeg/editors never grab rejected drafts.
- **If** Character changes outfit, gets rain-soaked, or suffers damage mid-story -> **Then** Register a new explicit sub-state (OUT_01B_RAIN_SOAKED) with exact Scene/Shot trigger point.

## Workflow
1. 1. Lock Global Look: Define verbatim STYLE_LOCK, Master Color Palette, Lens/Grain Baseline, and Aspect Ratio(s).
2. 2. Register Entity Plates: Catalog every CHAR_ID, OUT_ID, LOC_ID, and PROP_ID linking verbatim text tokens to approved reference PNGs.
3. 3. Map Scene Continuity States: Record Time of Day, Weather, Key-Light Side, Active Wardrobe IDs, and Prop positions per scene.
4. 4. Initialize Clean Project Tree: Create 01_bible/, 02_keyframes/, 03_clips/, 04_audio/, 05_exports/ + asset manifest.
5. 5. Enforce Pre-Generation Check: Every keyframe and video prompt pulls verbatim tokens + plate IDs strictly from the Bible.

## Output Contract
- **visual_bible_schema:**
  - Global STYLE_LOCK, Palette, Aspect Ratio & Film/Grain Spec
  - Entity Registry (ID | Verbatim Prompt Token | Approved Reference File Path)
  - Scene Continuity Table (Scene | Time/Weather | Key-Light Side | Active CHAR/OUT/PROP IDs)
  - Deterministic Asset Folder & _APPROVED Naming Standard

## Failure Recovery
- **Failure:** Shot 9 shifted jacket color or flipped light direction from left to right -> **Recovery:** Reject at QA Gate; regenerate anchored directly to LOC_ID + CHAR_ID plate (or flip horizontally ONLY if zero asymmetric text/scars exist and axis stays valid).

## Anti-Patterns
- Writing fresh improvised character/room descriptions in every shot prompt.
- Saving 40 files named final_clip2_new_REAL.mp4 in one flat Downloads folder.
- Letting rain, injuries, or dusk lighting vanish randomly in the next shot.
- Mixing photorealistic 35mm clips with glossy 3D Pixar-like clips unintentionally.

## Worked Example
- **scenario:** Visual Bible header for 2-min short 'THE LAST SEAT'.
- **bible:**
  - STYLE_LOCK: '35mm Kodak Vision3 500T film still, warm tungsten train interior vs cool indigo night window reflections, candid realism, subtle film grain'.
  - CHAR_01 (Nurse): 01_bible/CHAR_01_turnaround_APPROVED.png | OUT_01A: faded teal scrub top under wrinkled beige cardigan.
  - PROP_01: hand-folded white notebook-paper origami crane (01_bible/PROP_01_bird.png).
  - Scene 01 Continuity: Train moves L->R; warm overhead key; Nurse wears scarf until S01-SH11 when she wraps it around Boy.

## Auto-Switch Triggers (Load Next Skill When)
- If Generating neutral character turnarounds and prop plates -> load `character-sheet-and-visual-identity-lock`
- If Tracking plot timeline, secrets, and narrative canon -> load `continuity-canon-management`
- If Checking continuity breaks during final video QA -> load `video-qa-defect-detection-and-delivery-gate`

## Verification Checklist
- [ ] Global STYLE_LOCK, palette, and lens/grain baseline are frozen verbatim.
- [ ] Every recurring character, outfit state, location, and prop has an ID and locked plate.
- [ ] Scene table locks lighting side, weather, and wardrobe/prop transitions.
- [ ] Deterministic folder and _APPROVED naming prevent asset mix-ups.
