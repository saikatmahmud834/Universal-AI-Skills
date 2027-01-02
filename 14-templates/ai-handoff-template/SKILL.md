---
name: "ai-handoff-template"
description: "Ready-to-fill structured template for transferring active AI/coding/research sessions cleanly across chats, agents, or teammates with verified/unverified tags, dirty files, dead-ends, and exact first next action."
license: "MIT"
---

# Reusable AI Session Handoff Template

## When to Use
- Generating a standardized copy-paste handoff document when pausing a session, switching AI tools, or handing work to another engineer/agent.

## When Not to Use
- Learning handoff judgment rules deeply (pair with 01-core-ai/handoff) or kicking off a brand-new unstarted plan (use project-planning-template).

## Purpose
Provide one crisp, zero-bloat, fill-in-the-blank handoff schema that enforces epistemic honesty (`[Verified]` vs `[Unverified]`), preserves exact paths/SHAs, and prevents repeated dead-ends.

## Decision Rules
- **If** Filling ANY section of this template -> **Then** Delete unused placeholder hints, NEVER leave empty vague 'TBD' on critical branch/file/next-action fields, and scrub all secrets/tokens.
- **If** A test or file check was NOT freshly observed before handoff -> **Then** Tag it strictly `[Unverified]` or `NOT RUN`—never upgrade memory to `[Verified]`.

## Workflow
1. 1. Copy exact template schema below.
2. 2. Populate verified live state (Branch, HEAD, Files, Checks, Dead-Ends).
3. 3. Tag every claim `[Verified]`, `[Inferred]`, or `[Unverified]`.
4. 4. Verify First Next Action is immediately executable and zero secrets remain.

## Output Contract
- **template_markdown:**
  - # AI Session Handoff — <Task / Feature>
  - - **Date (UTC):** YYYY-MM-DD HH:MM | **Repo / Branch / HEAD:** `<repo>` | `<branch>` | `<sha>`
  - - **Objective (1 line):** <exact measurable goal>
  - - **Completed [Verified]:** <exact files/outputs confirmed>
  - - **In-Progress / Dirty Files:** <path — complete or mid-edit>
  - - **Locked Decisions & Dead-Ends NOT to Repeat:** <key choices + failed paths>
  - - **Verification Status:** `<cmd>` -> PASS | FAIL | NOT RUN | BLOCKED (<reason>)
  - - **Open Blockers / Risks:** <list or None>
  - - **Exact First Next Action:** <exact file/skill/command to execute on resume>

## Failure Recovery
- **Failure:** Chat-only Web AI session has no git repo/SHA -> **Recovery:** Replace Repo/Branch/HEAD cleanly with `Session Scope & Loaded Bundles` while keeping every other field intact.

## Anti-Patterns
- Leaving raw placeholder brackets or vague 'almost done' statements.
- Omitting dirty uncommitted files or failed attempts.
- Pasting API keys, cookies, or private credentials into the template.

## Worked Example
- **scenario:** Mid-upgrade handoff at 180/195 skills.
- **filled:** Repo/Branch/HEAD: Universal-AI-Skills | upgrade/json-v2-suite | 20ae70a | Completed [Verified]: 180/195 skill.json synced & pushed | Next Action: Apply final 15 skills (13-productivity 5 + 14-templates 10) and run `python3 scripts/sync_json_skills.py`.

## Auto-Switch Triggers (Load Next Skill When)
- If Applying full session-handoff discipline and edge rules -> load `handoff`
- If Running final claim-to-evidence verification -> load `verification`

## Verification Checklist
- [ ] All template placeholders replaced with real verified facts (or explicit NOT RUN/None).
- [ ] Every factual claim tagged Verified/Inferred/Unverified.
- [ ] First Next Action is immediately executable.
- [ ] Zero secrets or credentials included.
