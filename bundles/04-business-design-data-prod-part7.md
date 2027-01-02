# Universal-AI-Skills Bundle: Business, Design, Data Science & Productivity (Part 7/8)

> Auto-generated copyright-safe bundle. Contains 6 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `13-productivity/meeting-communication-efficiency/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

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

---

## Skill: `13-productivity/personal-knowledge-management/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Actionable Personal Knowledge Management (PKM)

## When to Use
- Organizing study/research notes, code snippets, prompt libraries, creator research, or Obsidian/Notion/Markdown vaults for rapid reuse.

## When Not to Use
- Team engineering repo ADRs (use documentation-and-adrs) or daily deadline lists (use task-management).

## Purpose
Ensure every note you save can be found in <15 seconds and reused directly to write, code, decide, or create—zero hoarding or endless folder-tweaking.

## Decision Rules
- **If** Organizing a personal vault or folder tree (PARA Principle) -> **Then** Organize primarily by ACTIONABILITY, not abstract academic taxonomy: `01-Projects` (active deadline), `02-Areas` (ongoing roles), `03-Resources` (topics/snippets), `04-Archives` (inactive)—keep folder depth <=2-3 levels.
- **If** Capturing an article, video, or idea -> **Then** NEVER copy-paste full articles unread ('collector's fallacy')—capture ONLY key excerpts + 2-3 lines in YOUR OWN WORDS explaining why it matters + source URL/date.
- **If** Designing note titles and links -> **Then** Use clear searchable titles (`ffmpeg-youtube-14lufs-loudnorm` instead of `notes-3`), minimal consistent tags (<=5-10 core tags), and link only genuinely related concepts.
- **If** Spending >10% of time tweaking plugins, themes, or nested folder taxonomies -> **Then** STOP tool-fiddling immediately—measure PKM strictly by real outputs shipped (articles, code, videos, decisions).

## Workflow
1. 1. Single Low-Friction Inbox (one quick capture spot on phone/PC).
2. 2. Process Weekly (delete 70% noise, distill 30% into atomic own-words notes with source links).
3. 3. File by Actionability (PARA) with clean searchable filenames and minimal tags.
4. 4. Synthesize Evergreen Index Notes (MOCs) only once a topic accumulates >=5 useful notes.
5. 5. Archive Finished Projects & Keep Plain Portable Markdown/JSON Files.

## Output Contract
- **pkm_blueprint:**
  - Lean Capture Inbox & Weekly Triage Cadence
  - PARA Folder & Naming Standard (depth <=3)
  - Atomic Note Template (Own-Words Summary + Source + Action Link)
  - Retrieval & Archive Hygiene Rules

## Failure Recovery
- **Failure:** Existing vault has 1,500 messy unread bookmarks and orphan notes -> **Recovery:** Declare 'Note Bankruptcy': move everything into `04-Archives/legacy-dump` today, start fresh with clean PARA for active projects, and pull old notes forward ONLY when you actually search and need them.

## Anti-Patterns
- Hoarding 500 unread PDFs/bookmarks and calling it 'learning'.
- Spending weekends customizing Obsidian plugins/graph colors instead of creating output.
- Deep 7-level nested folders where notes disappear forever.
- Saving quotes with zero source URL, date, or own-words context.

## Worked Example
- **scenario:** Creator + Developer PKM Vault layout.
- **tree:** `00-Inbox/` (daily quick capture) | `01-Projects/youtube-muslin-doc/` | `02-Areas/android-dev/` | `03-Resources/ffmpeg-recipes/` (atomic note: `ffmpeg-loudnorm-youtube.md` with exact tested cmd + date) | `04-Archives/`.

## Auto-Switch Triggers (Load Next Skill When)
- If Processing inbox notes during a weekly cadence -> load `weekly-review-reflection`
- If Managing active project action items cleanly -> load `task-management`

## Verification Checklist
- [ ] Organizes notes by actionability (PARA) with shallow <=3 folder depth.
- [ ] Notes distilled into own words with source URLs/dates (zero raw hoarding).
- [ ] Portable plain Markdown/JSON with clean searchable naming.
- [ ] Measured by fast retrieval (<15s) and real creative/engineering output.

---

## Skill: `13-productivity/prioritization-planning/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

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

---

## Skill: `13-productivity/task-management/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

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

---

## Skill: `13-productivity/time-management-focus/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Time Blocking & Deep-Work Focus Protection

## When to Use
- Structuring a daily or weekly calendar, protecting uninterrupted coding/writing/study blocks, or eliminating chronic distraction and time fragmentation.

## When Not to Use
- Deciding strategic goals first (use goal-setting-execution) or fixing recurring team meeting culture (use meeting-communication-efficiency).

## Purpose
Turn fragmented, notification-driven days into calm, high-output deep-work sessions with realistic slack for real-world interruptions.

## Decision Rules
- **If** Scheduling complex cognitive work (coding, architecture, scriptwriting, studying) -> **Then** Assign dedicated 60-90 minute UNINTERRUPTED Deep-Work Blocks during peak energy with notifications silenced—NEVER scatter hard work into 15-minute gaps between pings.
- **If** Planning a daily or weekly calendar -> **Then** Book at most 65-75% of waking work hours and leave 25-35% explicit Overflow / Transition Buffer—zero-buffer back-to-back schedules shatter on the very first unexpected interruption.
- **If** Handling routine email, Slack/WhatsApp, and admin chores -> **Then** Batch ALL shallow comms into 2-3 fixed 20-minute windows per day instead of keeping tabs/notifications open continuously.
- **If** Feeling blocked or procrastinating at the start of a deep block -> **Then** Run a 15-minute Friction-Free Starter Sprint (single visible micro-step, phone out of reach, close unrelated tabs) to cross the activation threshold cleanly.

## Workflow
1. 1. Audit Real Fixed Commitments & Peak Energy Window.
2. 2. Place 1-2 Protected Deep-Work Blocks (60-90m) FIRST for Today's Top Priorities.
3. 3. Cluster Shallow Admin, Messages & Calls into Dedicated Low-Energy Batch Windows.
4. 4. Leave 25-30% Explicit Buffer + Short Breaks (5-10m away from screens).
5. 5. Run 3-Minute Shutdown Ritual (note tomorrow's #1 block, close open loops).

## Output Contract
- **daily_time_plan:**
  - Protected Deep-Work Blocks (Single Clear Deliverable each)
  - Batched Shallow/Comms Windows
  - Explicit Buffer & Recovery Breaks
  - Distraction Guardrails (Phone/Notification Policy)

## Failure Recovery
- **Failure:** An urgent midday emergency blows up the morning schedule -> **Recovery:** Absorb into the planned overflow buffer first; if larger, calmly shift ONE lower-priority block to tomorrow rather than panicking or working exhausted into midnight.

## Anti-Patterns
- Back-to-back 100%-packed minute-by-minute calendars with zero slack.
- Leaving messaging apps, email badges, and phone pings active during deep work.
- Multitasking across 4 open projects inside a single hour.

## Worked Example
- **scenario:** Realistic 6-hour maker day schedule.
- **blocks:** 08:30-10:00 Deep Block 1 (Write core module, phone in other room) | 10:00-10:15 Walk/water break | 10:15-10:45 Comms Batch 1 | 10:45-12:15 Deep Block 2 (Tests + diff review) | 12:15-13:15 Lunch | 13:15-14:15 Overflow Buffer | 14:15-14:45 Comms Batch 2 + Shutdown.

## Auto-Switch Triggers (Load Next Skill When)
- If Matching daily focus blocks to energy and habits -> load `habit-energy-systems`
- If Choosing which 1-3 tasks earn deep blocks -> load `prioritization-planning`

## Verification Checklist
- [ ] Top priorities hold protected 60-90m distraction-free blocks.
- [ ] Shallow comms/admin batched into separate low-energy windows.
- [ ] 25-35% realistic buffer and short breaks built in.
- [ ] Single-tasking and notification boundaries explicitly set.

---

## Skill: `13-productivity/weekly-review-reflection/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# 30-Minute Weekly Review & Course-Correction

## When to Use
- At the end of every work/study week (or after a chaotic sprint) to regain total clarity, catch slipping commitments, and tune next week's plan.

## When Not to Use
- Deep incident software postmortems (use incident-response) or quarterly strategy redesigns (use goal-setting-execution).

## Purpose
Keep your entire task, calendar, and goal system 100% trustworthy through a lightweight weekly loop that converts messy weeks into crisp adjustments.

## Decision Rules
- **If** A weekly review feels heavy and keeps getting skipped -> **Then** Shrink strictly to a 20-30 minute 4-Step Reset (Clear Inboxes -> Look Back 5m -> Look Ahead 10m -> Lock Top 3)—consistency beats elaborate 2-hour journaling.
- **If** Evaluating missed goals or bad days during reflection -> **Then** Diagnose SYSTEMS and FRICTION objectively ('Why did Block 2 keep slipping? Unbatched pings!')—ZERO guilt or emotional self-punishment.
- **If** Looking ahead at next week's calendar -> **Then** Check deadlines, meetings, travel, and energy FIRST, then pre-block deep time for ONLY <=3 Big Wins + prune/follow up on every Waiting-For item.
- **If** Closing the review -> **Then** Extract exactly ONE concrete small experiment to improve next week (not 8 simultaneous life overhauls).

## Workflow
1. 1. Sweep & Clear (10m): Empty notes/downloads/chat inboxes into task system or archive; audit Waiting-For list.
2. 2. Look Back (5m): Record 3 concrete Wins + 1-2 Friction Points / Bottlenecks objectively.
3. 3. Goal & Calendar Check (10m): Grade weekly lead indicators (Green/Yellow/Red) and scan next 14 days of calendar.
4. 4. Lock Next Week (5m): Commit to Top <=3 Weekly Outcomes + 1 System Experiment + Monday's First Deep Block.

## Output Contract
- **weekly_review_card:**
  - 3 Shipped Wins
  - Top 1-2 Friction/System Lessons (No Self-Blame)
  - Inbox & Waiting-For Sweep Status
  - Next Week's Top <=3 Outcomes + 1 Small Improvement Experiment

## Failure Recovery
- **Failure:** Missed 3 weekly reviews in a row and backlog feels overwhelming -> **Recovery:** Run a 15-minute 'Fresh-Start Reset': archive stale clutter, write down ONLY active deadlines for the next 7 days, pick Top 3, and restart clean.

## Anti-Patterns
- Skipping reviews whenever a week went poorly (when you need a reset most).
- Writing 3 pages of vague venting with zero concrete adjustment for Monday.
- Carrying over 15 untouched tasks week after week without pruning or shrinking them.

## Worked Example
- **scenario:** Friday 25-min Weekly Reset.
- **card:** Wins: Upgraded 60 skills to JSON v2; zero CI breaks; walked 4/5 days. Friction: Phone copy-paste slowed large scripts -> Experiment: keep all Termux blocks strictly <=2 skills each. Next Week Top 3: (1) Finish 195/195 skills, (2) Pass quality.yml & merge main, (3) Test Pillar 01 Image Engine on 3 real prompts.

## Auto-Switch Triggers (Load Next Skill When)
- If Clearing captured inbox notes into PARA vault -> load `personal-knowledge-management`
- If Adjusting quarterly goals if off-track for 3+ weeks -> load `goal-setting-execution`

## Verification Checklist
- [ ] Inboxes, calendar (+14 days), and Waiting-For items swept cleanly.
- [ ] Includes honest wins plus objective system-friction diagnosis.
- [ ] Next week locked to <=3 clear outcomes and exactly 1 improvement experiment.
- [ ] Fits comfortably inside a repeatable 20-45 minute cadence.
