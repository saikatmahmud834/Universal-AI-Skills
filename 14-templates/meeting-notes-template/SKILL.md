---
name: meeting-notes-template
description: "Structured meeting agenda, notes, decisions, and action-item template for syncs, planning sessions, retrospectives, and stakeholder reviews. Use to capture clear outcomes, owners, deadlines, and unresolved questions."
---

# Meeting Notes Template

## When to Use
- Preparing an agenda before a meeting or review.
- Turning raw transcripts or rough notes into structured decisions and action items.
- Following up asynchronously with teammates who missed the discussion.

## Instructions for AI Assistants
- Extract **decisions** and **action items** separately from general discussion.
- Never assign an owner or deadline unless stated in the source notes; otherwise write `TBD`.
- Keep summaries neutral, concise, and faithful to what was actually discussed.
- Flag unresolved disagreements or blocked items prominently.

## Template

```markdown
# Meeting Notes: [Meeting Title]

**Date / Time:** [YYYY-MM-DD HH:MM TZ]
**Facilitator:** [Name / TBD]
**Attendees:** [List]
**Goal:** [One-line purpose of the meeting]

## 1. Agenda
1. [Topic 1 — timebox]
2. [Topic 2 — timebox]

## 2. Key Discussion Summary
### [Topic 1]
- [Key points, facts shared, concerns raised]

## 3. Decisions Made
| ID | Decision | Rationale / Context | Owner |
|---|---|---|---|
| D1 | [Exact decision] | [Brief reason] | [Name / TBD] |

## 4. Action Items
- [ ] **[Action]** — Owner: [Name / TBD] — Due: [YYYY-MM-DD / TBD] — Status: [Open]

## 5. Open Questions & Parking Lot
- [Deferred topic or unanswered question — who will follow up]

## 6. Next Meeting
- **Date:** [YYYY-MM-DD / TBD]
- **Carry-over items:** [List]
```

## Anti-Patterns & Common Mistakes
- **Mixing ideas with decisions:** Logging casual brainstorm comments inside the Decisions table.
- **Invented owners/dates:** Guessing a teammate's name or due date instead of writing `TBD`.
- **Transcript dumping:** Copying raw rambling chatter instead of crisp conclusions and action verbs.

## Quality Checklist
- [ ] Decisions are explicitly separated from opinions or brainstorm ideas.
- [ ] Every action item starts with a verb and lists an owner (or `TBD`).
- [ ] Unresolved items are captured in Open Questions.
- [ ] No fabricated owners, dates, or commitments appear.
