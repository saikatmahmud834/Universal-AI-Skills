---
name: "business-writing"
description: "Write crisp, decision-ready memos, briefs, executive summaries, and status updates using Bottom Line Up Front (BLUF), plain concrete verbs, and explicit owners/deadlines."
license: "MIT"
---

# Executive Business Writing (BLUF)

## When to Use
- Writing executive memos, decision briefs, stakeholder updates, SOPs, or project status reports.
- Turning messy technical/analytical details into scannable business communication.

## When Not to Use
- Persuasive ad/landing copy (use copywriting) or short 1-to-1 emails (use professional-email-writing).

## Purpose
Respect busy decision-makers' time by putting the verdict, status, or ask in the first 2 sentences backed by tight jargon-free evidence.

## Decision Rules
- **If** Writing any business memo, update, or brief -> **Then** Lead with BLUF: put the exact decision needed, status (GREEN/YELLOW/RED), or headline outcome in the opening 2 sentences BEFORE backstory.
- **If** Draft contains corporate buzzwords ('synergy', 'leverage', 'circle back', 'paradigm shift') -> **Then** Replace every buzzword with plain concrete verbs, numbers, and named owners.
- **If** Requesting budget or approval -> **Then** Lead with recommended option, show 1-2 realistic alternatives with cost/risk tradeoffs, and specify exact decision deadline.
- **If** Document exceeds 250 words -> **Then** Use bold scannable headings, tight bullets (<=2 lines), and compact tables for 20-second executive scanning.

## Workflow
1. 1. Lock Audience & Ask (who decides, what exact action/approval is needed).
2. 2. Lead with 2-3 sentence BLUF Executive Summary.
3. 3. Support tightly: Context -> Key Evidence/Options -> Risks/Mitigations -> Next Steps (Owner + Date).
4. 4. Cut 25% fluff, passive voice, and corporate jargon.
5. 5. Verify all metrics, dates, and commitments honestly.

## Output Contract
- **memo_structure:**
  - BLUF Executive Summary (outcome + exact ask)
  - Key Evidence / Options Tradeoffs
  - Risks & Mitigations
  - Action Items (Owner | Deliverable | Exact Date)

## Failure Recovery
- **Failure:** Key metrics or dates are missing from user notes -> **Recovery:** Insert explicit `[INSERT METRIC / DATE]` placeholders instead of fabricating business numbers.

## Anti-Patterns
- Burying the actual ask or bad news in paragraph 5.
- Hiding delays behind vague optimism instead of clear YELLOW/RED status + recovery plan.
- Ending without named owners or decision deadlines.

## Worked Example
- **scenario:** Delayed mobile release executive update.
- **bluf:** Status: YELLOW — Android v2.4 shifts 3 days (Oct 14 -> Oct 17) to fix a staging Room migration crash. Zero customer impact. Decision needed: approve Oct 17 rollout by 5 PM today (Owner: Release Lead).

## Auto-Switch Triggers (Load Next Skill When)
- If Writing client/project proposals and pricing tiers -> load `proposal-writing`
- If Writing long analytical/audit reports -> load `report-writing`

## Verification Checklist
- [ ] Bottom line, status, or explicit ask appears in sentences 1-3 (BLUF).
- [ ] Zero corporate buzzwords, filler, or invented metrics remain.
- [ ] Scannable in 20 seconds with clear headings and tight bullets.
- [ ] Every action item carries an explicit owner and deadline.
