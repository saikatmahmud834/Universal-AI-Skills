---
name: "video-project-and-shot-budgeting"
description: "Plan realistic AI video timelines, exact shot counts, retry reserves, and smart hybrid asset mixes (I2V video vs animated 4K stills vs motion graphics) to maximize cinema quality per dollar or free-tier quota."
license: "MIT"
---

# Video Project Planning & Shot/Credit Budgeting

## When to Use
- Before generating a single image or video clip—calculating exact shot count, clip lengths, credit/quota cost, and production milestones.
- Cutting AI generation costs by 50-70% without losing cinematic quality.

## When Not to Use
- Pure software sprint planning unrelated to media (use planning or project-management).

## Purpose
Prevent burning all free/paid credits on Scene 1 by locking exact shot budgets, hybrid visual tiers, and retry reserves upfront.

## Decision Rules
- **If** Estimating total shot count for a target runtime -> **Then** Use realistic pace math: Shorts/Reels (avg 2.5-3.5s/shot -> ~18-24 shots/min); YouTube Cinema/Documentary (avg 4.0-6.0s/shot -> ~10-15 shots/min) + mandatory 25-35% Retry Reserve.
- **If** Budget or free-tier daily credits are limited -> **Then** Apply the Smart 40/40/20 Hybrid Rule: ~40% Hero AI Video (I2V for peak emotional/action beats), ~40% 4K AI Stills with smooth FFmpeg Ken-Burns pan/zoom (10x cheaper, 0% morphing!), and ~20% Clean Motion Graphics/Maps/Archival.
- **If** Planning clip durations -> **Then** Target reliable 4-to-5 second clips (peak temporal coherence) instead of risky 10-15s continuous takes that morph after second 5.
- **If** Quoting tool credit costs -> **Then** Consult 15-ai-image-video/tool-registry.md or user-confirmed live quotas—tag unverified quotas [VERIFY CURRENT QUOTA].

## Workflow
1. 1. Lock Deliverables: Exact runtime(s), pace tier, and available free/paid/local GPU budget.
2. 2. Compute Shot Budget: Base Shots + 30% Retry Reserve, assigning every shot an Asset Tier (HERO-I2V | STILL-KB | ARCHIVAL/GFX).
3. 3. Plan Multi-Format Reuse: Identify 16:9 hero shots reusable in the 9:16 Short to avoid double spend.
4. 4. Batch Production Order: Script -> Bible/Refs -> All Keyframes Batch -> Hero I2V Batch -> Audio -> Edit/QA.
5. 5. Enforce Spend Caps: Hard 3-strike retry cap per shot before swapping to 4K animated still fallback.

## Output Contract
- **shot_budget_sheet:**
  - Target Runtime, Pace (avg sec/shot) & Base Shots + 30% Retry Reserve
  - Hybrid Tier Split (HERO-I2V | 4K STILL-KB | GFX/Archival)
  - Estimated Generation Units (Images + Video Clips) & Tool-Tier Map
  - Batch Schedule & Hard 3-Strike Spend Guardrail

## Failure Recovery
- **Failure:** Free credits run out mid-project -> **Recovery:** Lock ALL 4K keyframes first, assemble full timed animatic with voiceover & music to prove pacing, then spend fresh credits strictly on the top 10 highest-impact hero shots.

## Anti-Patterns
- Generating 100% full AI video for maps and establishing narration bridges where 4K stills look sharper and cost 1/10th.
- Budgeting zero retry buffer and stalling at 60% completion.
- Attempting risky 12-second continuous generations that waste 3x credits.
- Generating randomly shot-by-shot instead of clean batch stages.

## Worked Example
- **scenario:** Shot Budget for a 2-minute (120s) Science Explainer on free/low budget.
- **budget:** Pace 4.5s/shot -> 27 base shots = 10 Hero I2V clips + 12 4K Ken-Burns Stills + 5 Motion-Graphics diagrams. With 30% retry reserve: ~30 Still Images + ~14 Video Clips (saves >60% video credits).

## Auto-Switch Triggers (Load Next Skill When)
- If Coordinating the master 7-stage loop -> load `ai-video-director-orchestrator`
- If Mapping budgeted shots into a numbered Storyboard -> load `cinematic-storyboarding-and-shot-list`
- If Selecting optimal free/paid/local models per tier -> load `ai-image-and-video-model-adapter`

## Verification Checklist
- [ ] Shot count matches target runtime and pace with 25-35% retry reserve.
- [ ] Hybrid mix (Hero I2V vs 4K Still vs GFX) maximizes quality per credit.
- [ ] Clips stay in reliable 4-5s coherence windows with a 3-strike retry cap.
- [ ] Tool quotas are verified or explicitly tagged [VERIFY CURRENT QUOTA].
