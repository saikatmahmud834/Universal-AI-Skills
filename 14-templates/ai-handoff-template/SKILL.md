---
name: ai-handoff-template
description: "Portable AI assistant handoff template for transferring project state, working rules, verified outputs, known issues, pending tasks, and exact next actions between sessions or assistants (ChatGPT, Gemini, Claude, DeepSeek, Kimi)."
---

# AI Handoff Template

## When to Use
- Switching between AI assistants or starting a fresh chat/session.
- Pausing a complex multi-phase project so work can resume accurately.
- Preventing duplicate work, lost context, or unintended overwrites.

## Instructions for AI Assistants
- Keep the handoff self-contained: assume the next assistant has zero prior context.
- Clearly separate **Verified**, **Unverified**, **Blocked**, **Failed**, and **Pending** items.
- Record exact paths, branches, commit hashes, and command outputs.
- Never paste secrets, tokens, passwords, or private signing keys.
- End with one concrete **Immediate Next Action**.

## Template

```markdown
# [Project Name] — AI Handoff

**Date:** [YYYY-MM-DD]
**Repository / Location:** [URL or path]
**Branch / Commit:** [branch @ hash / uncommitted changes present]
**Environment:** [OS, runtime, device, key tools]

## 1. Project Goal
[2–4 sentences describing the end goal and quality bar.]

## 2. Critical Working Rules
1. [e.g., Preserve existing uncommitted changes.]
2. [e.g., Do not commit or push without explicit approval.]
3. [e.g., Complete one phase before starting the next.]
4. [e.g., Never claim a check passed without actual output.]
5. [e.g., Never expose secrets or credentials.]

## 3. Current Status Summary
| Phase / Area | Status | Notes / Evidence |
|---|---|---|
| [Area 1] | [Complete / In Progress / Pending / Blocked] | [Commit, test result, or blocker] |

## 4. Completed & Verified
- [Item] — verified by `[command or output summary]`.

## 5. Issues, Conflicts & Limitations
- **[Issue]:** [Exact evidence, impact, and constraint — do not guess fix]

## 6. Uncommitted / Local State
```text
[Output of `git status --short` or file inventory]
```

## 7. Remaining Roadmap
1. [Next phase/task]
2. [Following phase/task]

## 8. Immediate Next Action
[Exact single step to run first, including copy-pasteable command if applicable.]

## 9. Restrictions
- [Explicit "Do NOT" list: no overwrite, no history rewrite, no commit/push, etc.]
```

## Anti-Patterns & Common Mistakes
- **Vague status claims:** Writing "almost done" or "tests pass" without exact commit hash, file path, or command output.
- **Dropping uncommitted work:** Omitting `git status --short` so the next AI silently overwrites local edits.
- **Leaking secrets:** Pasting `.env` values, tokens, or signing keys into the handoff document.
- **Missing next action:** Ending with a wish list instead of one exact immediate command/step.

## Quality Checklist
- [ ] A brand-new AI assistant can resume immediately without asking basic context questions.
- [ ] Every "Complete" or "Passed" claim cites actual evidence.
- [ ] Local/uncommitted files and conflicts are accurately listed.
- [ ] Zero secrets, tokens, or sensitive credentials are included.
