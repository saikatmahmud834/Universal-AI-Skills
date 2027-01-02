# Universal-AI-Skills Bundle: Research, Writing, Storytelling & Scriptwriting (Part 9/10)

> Auto-generated copyright-safe bundle. Contains 5 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `09-scriptwriting/screenplay-formatting/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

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

---

## Skill: `09-scriptwriting/screenwriting-fundamentals/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Screenwriting Architecture & Visual Drama

## When to Use
- Developing a screenplay concept from scratch: logline -> beat sheet -> sequence outline -> scene pages.
- Diagnosing macro structural issues (weak Act 1 hook, drifting Act 2, passive climax, flat character arc).

## When Not to Use
- Formatting polish alone (use screenplay-formatting) or 1-5 min ultra-compact shorts (use short-film-writing).

## Purpose
Build cinema-native scripts where visual action externalizes character psychology, every sequence escalates stakes, and runtime pacing stays taut.

## Decision Rules
- **If** Starting a screenplay before writing page 1 -> **Then** Lock a 1-sentence Logline (Flawed Protagonist + Inciting Incident + Active Goal + Antagonist/Obstacle + Personal Stakes) and test whether it promises clear visual scenes.
- **If** Act 2 drags between pages 30 and 90 (or middle 50% of runtime) -> **Then** Divide Act 2 into 4 escalating mini-sequences pivoting around a game-changing Midpoint and a devastating All-Is-Lost low point.
- **If** A scene explains character motive purely through talking -> **Then** Ask: 'What visible action, prop, or dilemma can PROVE this motive silently?'—cinema is visual behavior under pressure.
- **If** Ending feels abrupt or preachy -> **Then** Ensure the climax forces a costly choice proving (or tragically failing) the protagonist's internal arc, followed by a brief crisp resonant final image mirroring the opening.

## Workflow
1. 1. Lock Logline, Genre Promise, Theme-as-Question & Opening/Closing Image Pair.
2. 2. Build Beat Sheet: Opening Image -> Inciting Incident -> Break into Act 2 -> Fun & Games/Complications -> Midpoint Shift -> Escalation -> All-Is-Lost -> Active Climax -> Final Image.
3. 3. Expand into Scene Cards (every card checked for a Value Polarity Flip).
4. 4. Draft Screenplay Pages in lean visual present tense.
5. 5. Rewrite Pass: Cut 15% fat, sharpen character voices, verify setup-to-payoff links.

## Output Contract
- **screenplay_package:**
  - 1-Sentence Visual Logline & Genre Promise
  - Full Beat Sheet with Midpoint & Climax
  - Scene-Card Spine (Start/End Polarity)
  - Drafted Formatted Script Pages

## Failure Recovery
- **Failure:** Protagonist only reacts passively through Act 1 and Act 2 -> **Recovery:** Give them a concrete proactive decision at the Act 1 turn AND a bolder counter-plan at the Midpoint.

## Anti-Patterns
- Starting page 1 without knowing the Midpoint, Climax, or Protagonist's flaw.
- Writing 'talky radio plays' where characters sit in rooms discussing off-screen drama.
- Inciting incident arriving too late (past first 12-15% of runtime).

## Worked Example
- **scenario:** Opening vs Closing Image mirror for a courier thriller.
- **mirror:** Opening Image: Lone courier locks himself inside his cramped dark room ignoring a neighbor's knock. Closing Image: Same courier opens his door to daylight, handing over the stolen medicine box despite the sirens approaching.

## Auto-Switch Triggers (Load Next Skill When)
- If Applying strict industry formatting -> load `screenplay-formatting`
- If Designing individual high-impact scenes -> load `scene-construction`

## Verification Checklist
- [ ] Logline carries active protagonist, clear goal, strong opposition, and personal stakes.
- [ ] Inciting incident, Act 1 turn, Midpoint, All-Is-Lost, and active Climax land on rhythm.
- [ ] Story communicates visually via behavior under pressure rather than talky exposition.
- [ ] Opening and closing images reflect meaningful character transformation.

---

## Skill: `09-scriptwriting/script-treatment-pitch/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Script Treatments, Pitch Decks & Series Bibles

## When to Use
- Pitching a film, short film, web series, documentary, or AI video project to producers, clients, collaborators, or funders.
- Writing a tight 1-5 page story treatment before investing weeks in a full script.

## When Not to Use
- Formatting full scene-by-scene screenplay pages (use screenplay-formatting).

## Purpose
Make readers FEEL the movie's tone, visual hook, stakes, and emotional payoff in 3 minutes so they eagerly greenlight the script or production.

## Decision Rules
- **If** Writing a Treatment vs a Synopsis -> **Then** Use active PRESENT TENSE narrative prose capturing tone, visual atmosphere, and key dramatic turns—NEVER write dry bullet lists ('Then they fight. Then he wins.') and NEVER hide the ending (producers MUST see how you stick the landing!).
- **If** Building a Pitch Deck or Series Bible -> **Then** Cover 7 crisp pillars: (1) Title + Hook Logline, (2) Comp Titles & Tone ('X meets Y with a fresh twist'), (3) World & Visual Style, (4) Core Characters (Want/Flaw), (5) Story Arc / Season Engine, (6) Why Now / Target Audience, (7) Production Scope & Feasibility.
- **If** Naming Comparable Titles ('Comps') -> **Then** Choose 2 accurate, recent, audience-relevant comps showing Tone + Commercial Hook—never claim 'Bigger than Avatar meets Titanic'.
- **If** Pitching an indie or AI-assisted project -> **Then** Include realistic runtime, location/cast discipline, and delivery format (YouTube 16:9 + Shorts 9:16) so feasibility inspires instant confidence.

## Workflow
1. 1. Nail the 1-Sentence Logline + 1-Line Emotional/Visual Hook.
2. 2. Define Tone, Genre Promise, Accurate Comps & Audience.
3. 3. Write Vivid Present-Tense Treatment (Act 1 -> Midpoint -> Climax -> Final Resonance — spoil the ending!).
4. 4. Add Crisp Character Thumbnails (2-3 lines each: Want, Flaw, Visual Energy) + Visual/Audio Mood Notes.
5. 5. Close with Scope/Feasibility & Next Step.

## Output Contract
- **pitch_package:**
  - Title, Logline & Accurate Comps
  - Tone & Visual World Brief
  - Character Thumbnails
  - Present-Tense Treatment (Full Arc Including Ending)
  - Target Audience & Production Scope

## Failure Recovery
- **Failure:** Treatment reads like a vague movie-trailer blurb ('Will he survive? Tune in to find out!') -> **Recovery:** Delete teaser questions immediately—state the actual concrete Act 2 reversals and exact Climax payoff cleanly.

## Anti-Patterns
- Withholding the ending in a treatment like a marketing blurb (instant red flag for producers).
- Overstuffing a 2-page treatment with 20 minor character names and sub-scene trivia.
- Delusional comps or promising impossible $100M VFX on a tiny budget.

## Worked Example
- **scenario:** Pitching a 3-min AI-animated historical sci-fi short 'The Last Muslin Loom'.
- **hook:** Logline: In a flooded 2090 Dhaka, a blind weaver's granddaughter races a rising storm to salvage the last living Phuti Karpas seed from a sunken colonial vault. Tone: Love, Death & Robots meets warm South Asian magical realism. Scope: 1 hero, 3 locked locations, 28 shots.

## Auto-Switch Triggers (Load Next Skill When)
- If Developing the full multi-episode series structure -> load `tv-web-series-writing`
- If Turning the approved pitch into a visual style & art direction guide -> load `visual-style-and-art-direction`

## Verification Checklist
- [ ] Logline immediately hooks with protagonist, conflict, stakes, and genre.
- [ ] Treatment uses vivid present tense and reveals the complete arc including ending.
- [ ] Comps, visual tone, and production scope are grounded and realistic.
- [ ] Character summaries highlight dramatic engine (Want/Flaw), not trivia.

---

## Skill: `09-scriptwriting/short-film-writing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# High-Impact Short Film Scriptwriting (1–15 Min)

## When to Use
- Writing 1-15 minute narrative short films, AI cinematic shorts, YouTube narrative films, or festival scripts.
- Compressing sprawling feature-sized ideas into tight, producible single-premise gems.

## When Not to Use
- 90-120 min multi-subplot features (use screenwriting-fundamentals) or episodic shows (use tv-web-series-writing).

## Purpose
Deliver maximum emotional or ironic punch in minimal runtime by focusing ruthlessly on one character, one urgent dilemma, one escalation, and one unforgettable payoff.

## Decision Rules
- **If** Scoping a short film (especially 1-5 min or AI-produced) -> **Then** Enforce strict ECONOMY: 1-2 core characters, 1-2 locations, 1 continuous time window, and ZERO B-plots—a short film is a punch, not a shrunk feature.
- **If** Opening the first 10-20 seconds (Page 1) -> **Then** Hook immediately in media res with a striking visual question, urgent task, or unsettling contrast—zero slow morning-routine montages.
- **If** Designing the ending -> **Then** Build toward ONE sharp reversal, ironic payoff, or quiet emotional gut-punch that reframes everything seen earlier—and CUT TO BLACK immediately on the resonance beat.
- **If** Dialogue threatens to eat over 50% of a 3-min short -> **Then** Cut half the lines and tell the core turn visually—the best shorts travel globally across languages.

## Workflow
1. 1. Lock Single Premise: 1 Protagonist + 1 Urgent Goal/Dilemma + 1 Sharp Turn/Ending.
2. 2. Constrain Scope: 1-2 locations, 1-2 main actors, tight shot/runtime budget.
3. 3. Build Compact 4-Beat Arc: Instant Hook (10%) -> Escalating Obstacle (45%) -> Irreversible Choice/Reveal (30%) -> Punchy Payoff & Cut (15%).
4. 4. Maximize Visual Storytelling (passes mute test).
5. 5. Trim Ruthlessly: Cut every line, beat, or scene that doesn't sharpen the final punch.

## Output Contract
- **short_film_pack:**
  - Single-Premise Hook & Runtime/Asset Cap
  - 4-Beat Compact Arc
  - Formatted Short Script (Visual-First + Unforgettable Ending)

## Failure Recovery
- **Failure:** Idea keeps needing 6 scenes of backstory to make sense -> **Recovery:** It is a feature premise—either start strictly at the final 5-minute crisis or pick a cleaner single-dilemma hook.

## Anti-Patterns
- Cramming a 2-hour movie plot (with 10 locations and 3 subplots) into 4 rushed minutes.
- Wasting the first 45 seconds on someone waking up, brushing teeth, and commuting.
- Trailing off with no decisive ending turn, or over-explaining a twist after it lands.

## Worked Example
- **scenario:** 2-minute sci-fi/emotional short 'Battery 2%'.
- **arc:** Hook (0:00-0:15): Power outage city; woman guards an old phone at 2% battery playing a looping 6-second voice note of her late mother -> Escalation (0:15-1:15): Neighbor bangs needing flashlight/emergency call for sick child -> Choice (1:15-1:45): She hesitates, then dials emergency; screen drops to 1% as ambulance confirms -> Payoff (1:45-2:00): Screen goes black; she holds the dead phone to her ear and quietly recites her mother's 6 words herself from memory. Cut.

## Auto-Switch Triggers (Load Next Skill When)
- If Turning the short script into an AI-feasible shot list and storyboard -> load `cinematic-storyboarding-and-shot-list`
- If Locking visual story economy and mute-test clarity -> load `visual-storytelling`

## Verification Checklist
- [ ] Built on ONE crisp dramatic premise with zero B-plot clutter.
- [ ] Cast (1-2) and locations (1-2) stay tightly producible.
- [ ] Hooks within the first 10-20 seconds and plays cleanly on mute.
- [ ] Ends on an earned reversal or emotional punch and cuts immediately.

---

## Skill: `09-scriptwriting/tv-web-series-writing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# TV & Web Series Episodic Architecture

## When to Use
- Creating a TV pilot, multi-episode web series, animated serial, or recurring YouTube narrative channel.
- Balancing standalone episodic satisfaction with serialized season-long hooks.

## When Not to Use
- Standalone single short films (use short-film-writing) or one-off features (use screenwriting-fundamentals).

## Purpose
Build a sustainable Series Engine capable of generating fresh, escalating episodes week after week while keeping audiences eager to click 'Next Episode'.

## Decision Rules
- **If** Designing a new series concept -> **Then** Verify the SERIES ENGINE first: can this core cast + central friction cleanly power 10-30 distinct episodes without exhausting the premise in Episode 2?
- **If** Writing Episode 1 (The Pilot) -> **Then** Deliver ALL 4 Pilot jobs cleanly: (1) Hook tone/world in first 2 min (Cold Open), (2) Establish core protagonist Want/Flaw + key ensemble dynamic, (3) Deliver a satisfying Episode-1 mini-story, (4) Ignite the Season-Long Question/Twist at the end.
- **If** Structuring episodes for Web/YouTube (5-15 min) vs Streaming/TV (30-60 min) -> **Then** Web/YouTube = tight A-plot + tiny B-beat (zero bloat, fast 15s Cold Open); TV/Streaming = A-plot (main conflict) + B-plot (emotional/relationship mirror) + optional C-runner weaving thematically.
- **If** Ending an episode with a cliffhanger -> **Then** Resolve the episode's immediate A-goal FIRST (so viewers feel satisfied, not cheated), THEN drop a sharp new revelation or complication pulling straight into Ep N+1.

## Workflow
1. 1. Lock Series Engine, Format Runtime & Standalone-vs-Serialized Ratio.
2. 2. Design Ensemble Friction Matrix (every character pair has a built-in spark or value clash).
3. 3. Map Season Arc (Ep 1 Pilot -> Mid-Season Reversal -> Penultimate Crisis -> Season Finale + Season 2 seed).
4. 4. Build Episode Beat Sheet (Cold Open -> A/B Intercut -> Act Turns -> Satisfying Resolution + Next-Ep Hook).
5. 5. Log Canon & Continuity Checkpoints across episodes.

## Output Contract
- **series_pack:**
  - Series Engine & Tone Statement
  - Ensemble Friction Matrix
  - Season Episode-by-Episode Arc Map
  - Pilot Cold Open + A/B Beat Sheet

## Failure Recovery
- **Failure:** Premise feels like a stretched 2-hour movie with no repeatable engine -> **Recovery:** Introduce an ongoing arena, rotating case/dilemma engine, or deep multi-faction power struggle that continuously produces new weekly conflicts.

## Anti-Patterns
- Spending the entire Pilot on slow setup with zero standalone payoff until Episode 4.
- Cheap fake-out cliffhangers that cheat viewers and resolve trivially in 5 seconds next episode.
- B-plots totally unrelated thematically to the episode's A-plot.

## Worked Example
- **scenario:** 6-episode 8-min YouTube thriller web series 'Night Shift Dispatch'.
- **engine:** Arena: 1 overnight emergency dispatcher + 1 rookie field courier -> Every episode = 1 high-stakes standalone midnight call (A-plot) while slowly uncovering a connected citywide smuggling conspiracy (Serialized Season Arc).

## Auto-Switch Triggers (Load Next Skill When)
- If Tracking secrets, clues, and canon across episodes -> load `continuity-canon-management`
- If Packaging the series into a producer pitch bible -> load `script-treatment-pitch`

## Verification Checklist
- [ ] Series Engine clearly sustains multiple distinct episodes.
- [ ] Pilot delivers tone, cast friction, standalone Ep-1 payoff, and season hook.
- [ ] A/B plots intercut smoothly and reinforce theme.
- [ ] Episode endings satisfy immediate tension before launching the next hook.
