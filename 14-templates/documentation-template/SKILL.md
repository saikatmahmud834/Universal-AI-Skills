---
name: "documentation-template"
description: "Ready-to-fill Markdown templates for Quickstarts/How-To Guides, Reference Pages, Runbooks, and READMEs ensuring verified prerequisites, exact commands, expected outputs, and troubleshooting."
license: "MIT"
---

# Reusable Diataxis Documentation Template Pack

## When to Use
- Spinning up consistent READMEs, setup quickstarts, operational runbooks, or feature guides across repositories.

## When Not to Use
- Formal normative API/RFC specs (use technical-spec-template) or long analytical reports (use report-template).

## Purpose
Standardize documentation structure so users and operators get verified prerequisites, exact copy-paste steps, expected output checkpoints, and fast troubleshooting every time.

## Decision Rules
- **If** Selecting a doc skeleton from this pack -> **Then** Pick strictly ONE matching template: (A) Quickstart / How-To Guide, (B) Operational Runbook, or (C) Project README—trim unused sections instead of leaving empty stubs.
- **If** Filling commands, paths, or UI labels -> **Then** Verify against real live configs/files or explicitly tag `[VERIFY LOCALLY]`—zero invented flags.

## Workflow
1. 1. Select matching template (Quickstart | Runbook | README).
2. 2. Fill Goal, Prerequisites, Verified Steps & Expected Output Checkpoints.
3. 3. Add Top 2-3 Real Troubleshooting Fixes + Support/Ownership Links.
4. 4. Delete all unused placeholder lines and verify Markdown/links.

## Output Contract
- **quickstart_template:**
  - # <Task / Guide Title>
  - **Goal:** <1 sentence outcome> | **Last Verified:** YYYY-MM-DD
  - ## Prerequisites: <exact OS/tool versions & permissions>
  - ## Steps: 1. <Action + exact cmd> -> Expected Output: `<snippet>`
  - ## Verification: <how to confirm complete success>
  - ## Troubleshooting: - **Error:** `<msg>` -> **Fix:** `<exact action>`
  - ## Related Links: <next guide / reference>

## Failure Recovery
- **Failure:** Doc grows beyond 1,000 words mixing concepts and setup steps -> **Recovery:** Keep the Quickstart focused on steps only and link conceptual background to a separate Explanation page.

## Anti-Patterns
- Leaving empty 'Coming soon' template headings in published docs.
- Omitting prerequisites or expected outputs.
- Including unverified guessed CLI flags or hardcoded private URLs/secrets.

## Worked Example
- **scenario:** Filled Termux Skill Sync Quickstart.
- **filled:** Goal: Sync all skill.json -> SKILL.md + <=23KB JSON bundles. Prereqs: Termux + `pkg install python git`. Step 1: `python3 scripts/sync_json_skills.py` -> Expected: `SYNC PASSED`. Troubleshooting: `ValueError: exceeds 23000 bytes` -> trim oversized skill JSON.

## Auto-Switch Triggers (Load Next Skill When)
- If Applying full Diataxis clarity and editing craft -> load `documentation-writing`
- If Writing strict API/schema specs -> load `technical-spec-template`

## Verification Checklist
- [ ] Matched single clear doc mode (Quickstart / Runbook / README).
- [ ] Exact prerequisites, verified commands, and expected outputs filled.
- [ ] Top troubleshooting errors included; zero empty placeholder stubs.
- [ ] Zero secrets or fabricated flags.
