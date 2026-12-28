---
name: documentation-template
description: "Reusable technical and project documentation template covering README files, setup guides, SOPs/runbooks, architecture overviews, and troubleshooting sections. Use when documenting repositories, tools, APIs, or repeatable workflows."
---

# Documentation Template

## Scope & Disambiguation
- **Use this skill for:** Copying a clean fill-in-the-blank documentation template structure.
- **Do not confuse with / See also:** `07-writing/documentation-writing` (clarity/editing craft) or `02-engineering/documentation-and-adrs` (engineering ADRs).

## When to Use
- Creating or updating a `README.md`, user guide, setup guide, or operational runbook.
- Documenting architecture, configuration, or repeatable procedures.
- Ensuring documentation matches the actual repository structure and commands.

## Instructions for AI Assistants
- Verify every path, command, flag, and directory against actual repository files.
- Never include real secrets, tokens, keys, or private credentials in examples (use placeholders like `YOUR_API_KEY`).
- Write copy-pasteable commands with expected outputs where helpful.
- Keep structure scannable with clear headings and concise steps.

## Template

```markdown
# [Project / Tool / Procedure Name]

[1–2 sentence summary of what this is and who it is for.]

## Overview
- **Purpose:** [What it solves]
- **Key Capabilities:** [Bullet list]
- **Status:** [Alpha / Beta / Stable / Deprecated]
- **License:** [License / TBD]

## Prerequisites
- [OS / runtime / tool version]
- [Required accounts or permissions — never include real secrets]

## Quick Start
1. **Install / Clone**
   ```bash
   [exact command]
   ```
2. **Configure**
   ```bash
   [config command or env var names with placeholder values]
   ```
3. **Run / Verify**
   ```bash
   [exact verification command]
   ```
   Expected result: `[brief expected output]`

## Project Structure / Key Components
```text
[actual directory tree or key files]
```

## Usage Examples
### [Common Task]
```bash
[command or snippet]
```
[Brief explanation of behavior and options.]

## Troubleshooting
| Symptom | Likely Cause | Fix |
|---|---|---|
| [Error message] | [Cause] | [Step to resolve] |

## Security Notes
- [Where secrets live (outside repo), permissions, safe defaults]

## Contributing & Maintenance
- [How to validate changes, run tests, and submit updates]
```

## Anti-Patterns & Common Mistakes
- **Placeholder drift:** Publishing unverified paths, invented CLI flags, or commands never run cleanly.
- **Real credentials in examples:** Leaving real keys or emails instead of `YOUR_API_KEY` placeholders.
- **Skipping troubleshooting:** Omitting the top 2–3 real failure symptoms and exact fixes.

## Quality Checklist
- [ ] All paths, names, and commands match real files.
- [ ] Zero real secrets or credentials appear in examples.
- [ ] Setup steps work from a clean environment.
- [ ] Troubleshooting covers the most likely failure modes.
