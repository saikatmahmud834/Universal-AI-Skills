---
name: "meeting-communication-efficiency"
description: "Cut wasted meeting hours cleanly via async-first triage, crisp pre-reads and timed agendas, focused facilitation, and action-owner-deadline recaps sent within 15 minutes."
license: "MIT"
---

# High-Signal Meetings & Async Communication

## When to Use
- Deciding whether a meeting is actually needed, preparing tight agendas/pre-reads, running focused team discussions, or turning messy calls into clear action recaps.

## When Not to Use
- Long formal executive reports (use report-writing) or solo time blocking (use time-management-focus).

## Purpose
Make every synchronous minute count—moving routine status updates async and ensuring live meetings produce unmistakable decisions, named owners, and hard deadlines.

## Decision Rules
- **If** About to schedule a meeting -> **Then** Run the ASYNC-FIRST GATE: if the goal is one-way status sharing, simple FYI, or clear single-question approval -> CANCEL the meeting and send a crisp async update/Loom/doc instead. Meet ONLY for live debate, complex alignment, creative unblock, or sensitive 1:1s.
- **If** A meeting IS genuinely required -> **Then** Enforce 'No Agenda / No Goal = No Meeting': share 1-line Objective, desired Decision, timed agenda (default 25 or 50 min, not 30/60), and short pre-read >=4-24h ahead; invite ONLY decision-makers and essential contributors.
- **If** Discussion drifts into a tangent or 2-person deep dive during a group call -> **Then** Log it in a visible PARKING LOT with owner + time, and steer the room back to the agenda decision immediately.
- **If** Ending any meeting -> **Then** Reserve the final 5 minutes to read back Decisions Locked + Action Items (`Who | Does What | By Exact Date`) and post the written recap in chat/email immediately.

## Workflow
1. 1. Async Gate: Confirm live sync genuinely beats an async message/doc.
2. 2. Prep Lean Agenda: Objective, Decision Needed, Essential Attendees, Timed Blocks, Pre-Read.
3. 3. Facilitate Tightly: Start on time, silence 3-min pre-read if needed, park tangents, call out decisions explicitly.
4. 4. Close with 5-Min Readback: Owner + Deliverable + Exact Deadline per action.
5. 5. Send 10-Line Written Recap immediately (and prune stale recurring meetings quarterly).

## Output Contract
- **meeting_recap:**
  - Meeting Goal & Date
  - Decisions Locked (bullet list)
  - Action Items Table (Owner | Specific Action | Exact Due Date)
  - Parking Lot / Open Questions

## Failure Recovery
- **Failure:** Key decision-maker arrives unprepared or absent -> **Recovery:** Take 3 silent minutes to read the 1-page brief live if they are present; if absent, capture factual options async and end early rather than burning 45 minutes speculating.

## Anti-Patterns
- Recurring 1-hour status meetings where 8 people recite what could be a 5-line chat post.
- Meetings ending with 'great talk!' and zero named owners or dates.
- Inviting 12 'just in case' spectators who stay silent.

## Worked Example
- **scenario:** 25-min Launch Go/No-Go Sync Agenda.
- **agenda:** Goal: Decide Thu v2.4 launch. (0-5m) Silent brief read + crash metrics -> (5-18m) Debate Room migration risk -> (18-22m) Explicit Go/No-Go vote -> (22-25m) Lock Owners & Deadlines + post 6-line recap in Slack.

## Auto-Switch Triggers (Load Next Skill When)
- If Writing crisp async memos instead of calling a meeting -> load `business-writing`
- If Formatting standardized reusable meeting notes -> load `meeting-notes-template`

## Verification Checklist
- [ ] Passed Async-First gate (genuinely needs live sync).
- [ ] Clear objective, essential attendees only, and timed 25/50m agenda.
- [ ] Tangents parked cleanly without derailing core decision.
- [ ] Recap locks Decisions + single-Owner Action Items + exact Due Dates.
