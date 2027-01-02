---
name: "task-management"
description: "Capture, clarify, and finish personal or team tasks cleanly using single-trusted-inbox capture, concrete verb-first next actions, strict WIP limits, Waiting-For tracking, and anti-backlog hygiene."
license: "MIT"
---

# Zero-Friction Task & Next-Action Management

## When to Use
- Cleaning up scattered sticky notes/mental to-dos, breaking vague projects into concrete next actions, or keeping execution lists lean and trustworthy.

## When Not to Use
- Formal cross-team critical-path schedules (use project-management) or long-term reference notes (use personal-knowledge-management).

## Purpose
Eliminate dropped commitments and overwhelmed 200-item to-do lists by keeping every task concrete, right-sized, owned, and bounded by strict WIP limits.

## Decision Rules
- **If** A task reads like a vague mini-project ('Launch YouTube channel', 'Fix backend', 'Taxes') -> **Then** Rewrite IMMEDIATELY into the exact next physical verb action completable in 15-60 min ('Draft 10-line hook for Video 1 in docs/ep1.md').
- **If** More than 3-5 tasks sit 'In Progress' simultaneously -> **Then** Enforce WIP LIMIT (max 2-3 active items)—finish or park existing tasks before starting new ones to stop half-done thrashing.
- **If** A task is blocked waiting on another person, client, or approval -> **Then** Move it out of Active into a dedicated `Waiting-For` list tagged with Owner + Follow-Up Date so it neither clutters active work nor gets forgotten.
- **If** Tasks are scattered across WhatsApp saved messages, email flags, sticky notes, and 3 apps -> **Then** Consolidate to ONE Single Trusted Task System and process inbox to zero at least every 24-48h.

## Workflow
1. 1. Capture Everything Out of Your Head into ONE Trusted Inbox.
2. 2. Clarify Every Item: Concrete Verb Next Action (<60m), Real Due Date (only if true deadline), Project Tag.
3. 3. Organize Into 4 Lean Views: Today (<=3) | Active Next Actions | Waiting-For (Owner + Follow-up) | Someday/Maybe.
4. 4. Execute Under Strict WIP Cap (1-3 active items).
5. 5. Prune Stale Zombie Tasks (>30 days untouched -> Do, Shrink, Defer, or Delete).

## Output Contract
- **task_board:**
  - Today (<=3 Concrete Verb Actions)
  - Active Next Actions (Time-Bounded)
  - Waiting-For (Item | Who | Follow-Up Date)
  - Pruned / Parked Backlog

## Failure Recovery
- **Failure:** Task list has bloated to 150 overdue red items causing avoidance -> **Recovery:** Reset cleanly: strip fake due dates from non-deadlines, archive everything >30 days old into Someday/Maybe, and pick ONLY 3 concrete actions for today.

## Anti-Patterns
- Putting multi-week vague goals onto a daily to-do list.
- Assigning fake 'Today' due dates to 25 tasks so every day ends in guilt.
- Starting 8 tasks in parallel and finishing 0.

## Worked Example
- **scenario:** Clarifying a vague task 'Upgrade skill repo'.
- **clean:** Next Action 1: Run Termux blocks 1-8 for 13-productivity & 14-templates [15m] -> Next Action 2: Verify `SYNC PASSED: 195 skill.json` [2m] -> Waiting-For: Final CI green check after push.

## Auto-Switch Triggers (Load Next Skill When)
- If Deciding which 3 tasks matter most before listing actions -> load `prioritization-planning`
- If Sweeping inbox and Waiting-For lists every week -> load `weekly-review-reflection`

## Verification Checklist
- [ ] Every active item is a concrete verb-first action (<=60 min).
- [ ] Strict WIP limit enforced (<=3 Today Must-Dos).
- [ ] Blocked items tracked in Waiting-For with owner and follow-up date.
- [ ] Fake due dates and stale zombie tasks pruned cleanly.
