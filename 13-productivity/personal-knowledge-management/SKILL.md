---
name: personal-knowledge-management
description: "Organize notes, references, and learnings for fast retrieval and reuse using lightweight folder/link structures, atomic notes, progressive summarization, and hygiene reviews."
---

# Personal Knowledge Management (PKM)

## When to Use
When structuring capture, atomic notes, tags, linking, and retrieval workflows. **When not to use:** Engineering repo ADRs (`02-engineering/documentation-and-adrs`).

Use this skill when designing a note-taking system, organizing research/bookmarks/technical notes, turning raw highlights into reusable knowledge, or cleaning up a cluttered digital archive.

## Core Principles

- **Design for retrieval and output, not hoarding:** Saving an article you never find or apply is digital clutter.
- **Keep structure shallow and boring:** Clear filenames, light folders, and search beat complex nested taxonomies.
- **Write in your own words:** Copying full articles creates bulk; distilling 3–5 clear takeaways creates understanding.
- **Separate active projects from reference archives:** Keep current working material visible and move finished material out of sight.

## Step-by-Step Workflow

### 1. Choose a Simple Top-Level Architecture
A clean baseline (inspired by PARA + Evergreen notes):
- `00-Inbox/` — Unsorted quick captures (emptied weekly).
- `01-Projects/` — Notes tied to active deadlines/outcomes.
- `02-Areas/` — Ongoing responsibilities (health, finances, career, dev workflow).
- `03-Resources/` — Reusable topic references, cheat sheets, guides, templates.
- `04-Archive/` — Completed projects and inactive material (searchable, out of active view).

### 2. Apply Consistent Naming & Minimal Metadata
- Use descriptive, searchable titles (e.g., `sql-window-function-patterns.md` or `2026-12-26-project-kickoff.md`).
- Keep YAML/frontmatter lean (only fields you actually filter by, e.g., `tags`, `updated`, `status`, `source`).
- Prefer **3–5 stable topic tags** per note over inventing near-duplicate synonyms (`js`, `javascript`, `JS-notes`).

### 3. Capture & Distill Notes Effectively
Apply **progressive summarization** only when a note proves useful:
1. **Raw capture:** Key excerpts + exact source URL/title/date.
2. **Distill:** Bold the essential passages or rules.
3. **Summarize:** Add a 2–5 bullet `TL;DR` in your own words at the top.
4. **Atomic note (optional):** When one concept is broadly reusable, extract it as a standalone single-idea note and link it to related notes.
5. **Apply:** Reference the note in an actual project, decision, doc, or skill.

### 4. Make Connections Without Over-Engineering
- Link notes meaningfully ("builds on", "contradicts", "used in") rather than dumping random link lists.
- Maintain short **Index / Map of Content (MOC)** notes only when a topic grows past ~10–15 notes.
- Store checklists, runbooks, and reusable templates separately from raw journals or fleeting thoughts.

### 5. Prevent Note Rot (Maintenance)
- **Weekly (5–10 min):** Process `00-Inbox/`—distill, file, link, or delete.
- **Monthly/Quarterly:** Move finished items from `01-Projects/` to `04-Archive/`; update or delete outdated instructions/broken snippets; merge duplicate notes.
- **Security rule:** Never store passwords, API keys, tokens, or recovery codes in plain-text PKM notes—use a dedicated password manager.

## Common Pitfalls

- Spending hours tweaking plugins, themes, and graph views instead of creating or using notes.
- Clipping hundreds of full web pages with zero personal summary.
- Storing secrets/credentials in synced markdown folders.
- Nesting 6+ folder levels so nothing can be found quickly.

## Worked Example
Note title: 'SQL JOIN fanout corrupts sums' -> 2-line fix + 1 query link + tag `#sql`. Test: retrievable in <10s.

## Completion Checklist

- [ ] Top-level categories distinguish active work, ongoing areas, references, and archives.
- [ ] Naming and metadata are consistent, minimal, and searchable.
- [ ] Important notes include a concise own-words summary and source citation.
- [ ] `Inbox` processing and archive maintenance have a clear cadence.
- [ ] Zero secrets or credentials are stored in the note system.
