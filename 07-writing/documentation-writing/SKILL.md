---
name: "documentation-writing"
description: "Write clear, task-oriented user guides, quickstarts, tutorials, FAQs, and reference manuals using the Diataxis framework so users succeed on the first try."
license: "MIT"
---

# Product & User Documentation (Diataxis)

## When to Use
- Writing user-facing product guides, onboarding quickstarts, tutorials, how-to guides, help-center articles, or public READMEs.
- Restructuring confusing documentation into fast scannable pages.

## When Not to Use
- Internal engineering ADRs (use 02-engineering/documentation-and-adrs).
- Formal developer RFCs/API specs (use technical-writing).

## Purpose
Help real users finish tasks accurately by separating learning tutorials, goal-driven how-tos, exact lookup references, and conceptual explanations.

## Decision Rules
- **If** Structuring any doc page (Diataxis Rule) -> **Then** Commit to ONE primary mode: Tutorial (learning step-by-step), How-To Guide (solve 1 concrete task), Reference (exact lookup table), or Explanation (conceptual 'why')—do not mash all 4 chaotically.
- **If** Writing a Quickstart or How-To -> **Then** List exact prerequisites upfront, use numbered imperative steps (1 action/step), show expected output checkpoints, and include Troubleshooting for top 2-3 errors.
- **If** Documenting CLI commands, paths, or UI button labels -> **Then** Verify every label and flag against live code/UI; tag unverified steps explicitly.
- **If** Guide grows past 1,000 words mixing theory and setup -> **Then** Split into a 5-min Quickstart + focused How-To pages + clean Reference index.

## Workflow
1. 1. Pick Diataxis Mode & Audience.
2. 2. State Prerequisites & Expected Outcome in opening 2 lines.
3. 3. Write Numbered Imperative Steps with copy-paste blocks and expected output checks.
4. 4. Add Top 2-3 Troubleshooting Fixes.
5. 5. Dry-Run from a fresh beginner mental state to catch skipped assumptions.

## Output Contract
- **howto_doc:**
  - Clear Goal (1 line)
  - Prerequisites
  - Numbered Steps + Exact Commands/Labels + Expected Output
  - Troubleshooting & Next Links

## Failure Recovery
- **Failure:** Existing docs are bloated and mixed -> **Recovery:** Extract a 5-minute Quickstart first, move specs to Reference tables, and link clearly from the top index.

## Anti-Patterns
- Dumping long theory into the middle of a Quickstart setup guide.
- Hand-waving prerequisites with 'simply configure X' or 'just run it'.
- Omitting expected outputs or leaving broken outdated commands.

## Worked Example
- **scenario:** Termux Quickstart for syncing JSON skills.
- **doc:** Goal: Sync skill.json -> SKILL.md + <=23KB bundles-json/. Prereqs: `pkg install python`, inside `~/Universal-AI-Skills`. Step 1: `python3 scripts/sync_json_skills.py` -> Expected: `SYNC PASSED`. Troubleshooting: `FileNotFoundError` -> run `pwd` to confirm repo root.

## Auto-Switch Triggers (Load Next Skill When)
- If Writing internal engineering ADRs -> load `documentation-and-adrs`
- If Writing formal API/protocol specs -> load `technical-writing`

## Verification Checklist
- [ ] Follows one clear Diataxis mode without chaotic mixing.
- [ ] Prerequisites, verified commands/UI labels, and expected outputs included.
- [ ] Zero hand-wavy 'simply/just' skipped steps.
- [ ] Top troubleshooting errors paired with exact fixes.
