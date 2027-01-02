---
name: "meeting-notes-template"
description: "Concise, decision-focused meeting agenda and recap template capturing objective, locked decisions, single-owner action items with due dates, and parked tangents—zero raw transcript bloat."
license: "MIT"
---

# Reusable Action-First Meeting Notes Template

## When to Use
- Preparing a crisp pre-meeting agenda or capturing high-signal meeting notes and follow-up recaps immediately after a call.

## When Not to Use
- Deciding whether a meeting should be canceled/async or coaching facilitation (use meeting-communication-efficiency).

## Purpose
Guarantee every meeting leaves an unmistakable 1-page record of WHAT WAS DECIDED and WHO OWES WHAT BY WHEN.

## Decision Rules
- **If** Recording action items in this template -> **Then** Every single row MUST have 1 named Owner, 1 concrete Verb Deliverable, and 1 exact Due Date—reject vague 'Team will look into X soon'.
- **If** Summarizing discussion points -> **Then** Capture ONLY decisions, rationale, blockers, and open questions (<=1 line per bullet)—NEVER transcribe meandering banter verbatim.

## Workflow
1. 1. Fill Pre-Meeting Header (Goal, Attendees, Timed Agenda, Pre-Read link).
2. 2. Capture Decisions, Key Blockers & Parking Lot live.
3. 3. Read back Action Items table in final 5 minutes.
4. 4. Distribute clean 1-page recap immediately with zero placeholder clutter.

## Output Contract
- **template_markdown:**
  - # Meeting Notes: <Topic> — YYYY-MM-DD
  - - **Objective:** <1 line> | **Attendees:** <names> | **Facilitator:** <name>
  - ## Decisions Locked: - [DECISION] <what + brief why>
  - ## Action Items: | Owner | Action Deliverable | Due Date | Status |
  - ## Key Context / Blockers: <<=5 crisp bullets>
  - ## Parking Lot / Open Questions: <owner + follow-up venue>

## Failure Recovery
- **Failure:** Messy raw transcript has unclear owners or unresolved debates -> **Recovery:** Separate clear decisions from `[UNRESOLVED — NEEDS OWNER]` items and ask the organizer to assign owners before circulating.

## Anti-Patterns
- 3-page play-by-play transcripts burying 2 actual decisions.
- Action items with multiple owners ('Engineering/Design') or missing due dates.
- Never sending the recap so attendees walk away with conflicting memories.

## Worked Example
- **scenario:** Filled Release Sync Recap.
- **filled:** Decision: Ship v2.4 Thu 10:00 UTC pending Room migration test green. Actions: | Saikat | Run MigrationTest + post PASS log | Wed 18:00 UTC | Open | | Ops | Prepare Play Console 10% staged rollout | Thu 08:00 UTC | Open |.

## Auto-Switch Triggers (Load Next Skill When)
- If Improving async-first meeting hygiene and facilitation -> load `meeting-communication-efficiency`
- If Sending a clean follow-up email recap -> load `professional-email-writing`

## Verification Checklist
- [ ] Objective and locked decisions appear right at the top.
- [ ] Every action item has 1 named owner, concrete verb, and exact date.
- [ ] Tangents isolated in Parking Lot; zero raw transcript bloat.
- [ ] Zero unreplaced template placeholders remain.
