---
name: "goal-setting-execution"
description: "Turn ambitious aspirations into shipped results by capping active goals (<=3), pairing outcome lag metrics with controllable weekly lead behaviors, pre-committing obstacles (WOOP), and weekly scorecards."
license: "MIT"
---

# Goal Setting & Lead-Indicator Execution

## When to Use
- Setting quarterly/annual OKRs, personal/creator/career milestones, or rescuing stalled goals that stay stuck on wishlists.

## When Not to Use
- Day-to-day inbox triage (use task-management) or multi-team software delivery schedules (use project-management).

## Purpose
Close the gap between wishing and shipping by linking a tiny number of crystal-clear outcomes to controllable daily/weekly lead actions and regular cadence reviews.

## Decision Rules
- **If** User lists 8-12 simultaneous 'top priority' goals for one quarter -> **Then** Enforce FOCUS CAP immediately: pick at most 1-3 Active Goals (and explicitly park the rest in a 'Not This Quarter' list)—chasing 10 goals guarantees finishing 0.
- **If** A goal is purely an outcome you cannot directly command ('Get 100k YouTube subscribers') -> **Then** Pair the Lag Outcome with 1-2 CONTROLLABLE LEAD BEHAVIORS ('Publish 1 high-QA video + 3 Shorts/week with verified hooks & CTR review for 12 weeks').
- **If** Planning execution obstacles (WOOP / If-Then Plan) -> **Then** Pre-commit exact recovery rules ('IF work runs late on Tuesday -> THEN execute 20-min minimum-viable script edit at 9 PM instead of skipping the whole week').
- **If** Mid-quarter progress falls behind pace -> **Then** Diagnose honestly during weekly review: fix bottleneck OR deliberately descope—never quietly abandon the tracker out of guilt.

## Workflow
1. 1. Cap to 1-3 Meaningful Goals + Explicit Not-Now List.
2. 2. Define Exact Outcome (Lag) + 1-2 Controllable Weekly Lead Indicators + Finish Date.
3. 3. Break into 2-Week Shippable Milestones (first milestone starts within 48h).
4. 4. Write 2-3 Concrete If-Then Obstacle Recovery Rules (WOOP).
5. 5. Track Binary Weekly Scorecard (Green/Yellow/Red) during Weekly Review.

## Output Contract
- **goal_execution_card:**
  - Active Goal (<=3 max) & Explicit Not-Now List
  - Lag Outcome vs Controllable Weekly Lead Behaviors
  - Milestones & 48-Hour First Action
  - If-Then Obstacle Plans & Weekly Scorecard

## Failure Recovery
- **Failure:** Missed 2 consecutive weeks on a goal -> **Recovery:** Trigger 'Never Miss Twice' reset—shrink the weekly lead behavior by 50% to rebuild momentum immediately rather than quitting all-or-nothing.

## Anti-Patterns
- Vague wishes ('get better at AI', 'grow channel') with zero measurable lead behavior or finish date.
- Tracking 10 parallel goals at once.
- All-or-nothing perfectionism where one missed day kills the whole month.

## Worked Example
- **scenario:** Quarter Goal: Ship Universal-AI-Skills V2 + Launch 8 AI Cinema Videos.
- **card:** Lag: 195 JSON skills live + 8 published videos by Day 90 | Lead: Complete 2 domains/day until repo ships, then 1 full pipeline video/week | If-Then: If phone/Termux time is short -> finish 1 small 2-skill block so streak never breaks.

## Auto-Switch Triggers (Load Next Skill When)
- If Turning weekly lead behaviors into daily sustainable habits -> load `habit-energy-systems`
- If Reviewing weekly progress and adjusting bottlenecks -> load `weekly-review-reflection`

## Verification Checklist
- [ ] Active goals capped at <=3 with an explicit Not-Now list.
- [ ] Every lag outcome paired with controllable weekly lead actions.
- [ ] Concrete If-Then obstacle plans and 48-hour first step defined.
- [ ] Connected to a simple weekly review scorecard.
