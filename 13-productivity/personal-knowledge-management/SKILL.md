---
name: "personal-knowledge-management"
description: "Build a lean, retrieval-first personal knowledge system (PARA + atomic notes + fast capture + synthesis) that fuels real output instead of turning into a bloated collector's graveyard."
license: "MIT"
---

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
