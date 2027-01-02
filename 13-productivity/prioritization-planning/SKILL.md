---
name: "prioritization-planning"
description: "Select the highest-leverage work under real capacity limits using Impact/Effort/Urgency triage, WIP caps (<=3 Must-Dos), explicit 'Not Now' parking, and honest deadline sequencing."
license: "MIT"
---

# Ruthless Prioritization & Trade-Off Planning

## When to Use
- Sorting an overloaded backlog, choosing daily/weekly top priorities, or pushing back cleanly when everything is labeled 'urgent'.

## When Not to Use
- Multi-quarter software architecture planning (use 01-core-ai/planning) or team product PRDs (use product-management).

## Purpose
Replace anxiety-driven busywork with focused execution on the 1-3 tasks that actually move outcomes—while explicitly parking lower-value work.

## Decision Rules
- **If** User has 15+ items all marked 'High Priority / Urgent' -> **Then** Force a HARD CAP: pick strictly <=3 Must-Dos (Now), move next 3-5 to Next, and explicitly park the rest under Deferred / Drop—if everything is #1, nothing is #1.
- **If** Choosing a triage lens -> **Then** Use Eisenhower (Urgent vs Important) for daily fire-fighting; use Impact vs Effort + Cost of Delay for weekly/project backlogs; do quick <2-min hygiene tasks in ONE batch rather than interrupting deep work.
- **If** A new urgent request arrives mid-week when capacity is already full -> **Then** Never silently pile it on top—state the explicit TRADE-OFF: 'To ship X by Thursday, we pause Y until next week; confirm which takes priority.'
- **If** Ranking tasks with hidden prerequisites -> **Then** Sequence blocking prerequisites and highest-uncertainty risks FIRST so downstream work does not stall.

## Workflow
1. 1. Dump Every Active Commitment + Hard Deadlines + True Available Hours (budget <=70% for planned work, leave 30% buffer).
2. 2. Score Transparently on Impact, Real Deadline, Dependencies & Effort.
3. 3. Enforce 4-Bucket Sort: Now (<=3) | Next | Later/Parked | Drop/Delegate.
4. 4. Sequence Today's #1 Most Important Task into Peak Energy Window.
5. 5. Re-Triage Briefly at Weekly Review or When Major Priorities Shift.

## Output Contract
- **priority_plan:**
  - Capacity Reality Check (Available Hours vs Demand)
  - Now (<=3 Ranked Must-Dos + Why)
  - Next | Parked/Deferred | Dropped
  - Explicit Trade-Off Notes

## Failure Recovery
- **Failure:** Constant reactive pings derail the top 3 priorities every day -> **Recovery:** Protect one non-negotiable 90-minute morning block for Priority #1 BEFORE opening chat/email, and batch reactive checks into two scheduled windows.

## Anti-Patterns
- Marking 12 items P0 simultaneously.
- Clearing 15 easy low-value inbox tasks all day while avoiding the 1 hard high-impact task.
- Accepting new urgent work without stating what gets displaced.

## Worked Example
- **scenario:** Overloaded solo founder Monday triage (6 real focus hours available).
- **plan:** NOW (Top 2): (1) Fix checkout crash blocking paid pilot [3h], (2) Send 5 pilot follow-ups [1h]. NEXT: Update landing headline [1h]. PARKED: Redesign logo & dark mode (zero revenue impact this week). Buffer: 1h.

## Auto-Switch Triggers (Load Next Skill When)
- If Turning prioritized items into clean next-action task lists -> load `task-management`
- If Blocking calendar focus time around top priorities -> load `time-management-focus`

## Verification Checklist
- [ ] Now list strictly capped at <=3 Must-Dos with real capacity realism.
- [ ] Explicit Next / Parked / Dropped trade-offs documented.
- [ ] Blocking dependencies and real deadlines respected.
- [ ] Zero fake 'everything is P0' illusion.
