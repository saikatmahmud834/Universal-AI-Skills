---
name: "ux-writing"
description: "Write crystal-clear, helpful, accessible in-app microcopy—buttons, labels, empty states, error messages, onboarding, and destructive modals—built for zero user blame and localization."
license: "MIT"
---

# UX Writing & Product Interface Microcopy

## When to Use
- Writing or auditing in-app UI strings: buttons, labels, helper text, empty states, errors, tooltips, permissions, and confirmation modals.
- Replacing confusing developer-jargon UI strings across Android, iOS, or web apps.

## When Not to Use
- Long marketing landing pages (use copywriting) or external help docs (use documentation-writing).

## Purpose
Eliminate user hesitation and accidental destructive clicks by making every screen self-explanatory, calm under errors, screen-reader accessible, and translation-safe (Bangla/English).

## Decision Rules
- **If** Writing a button or modal action -> **Then** Use specific Verb + Object labels ('Delete note', 'Export CSV', 'Keep editing')—NEVER vague 'OK / Cancel / Yes' on destructive actions.
- **If** Writing ANY error or validation message -> **Then** Apply the 3-Part Constructive Error Rule: (1) Plainly what happened, (2) Why (if useful), (3) Exact next step to fix—NEVER blame the user ('Invalid input!') or expose raw stack/SQL errors.
- **If** Writing an empty state (0 items, 0 results, offline) -> **Then** Explain why in 1 short line + give 1 clear primary action button ('Create your first note' / 'Clear filters')—never leave a dead-end 'No data found'.
- **If** Writing strings for mobile or multi-language localization (English <-> Bangla) -> **Then** Keep labels ultra-short (leave +30-40% expansion room), avoid idioms/puns, keep one consistent UI glossary, and provide clear screen-reader semantics.

## Workflow
1. 1. Map Exact User State (rushed, stuck on error, first-time) and UI space cap.
2. 2. Cut Filler: Front-load action words ('Click here to save' -> 'Save').
3. 3. Lock UI Glossary: One term everywhere (never mix 'Sign in / Log in' or 'Remove / Delete').
4. 4. Harden Destructive & Error Flows: State consequence + specific verb button + calm recovery action.
5. 5. Check Accessibility & Localization: Small-screen truncation, Bangla/English expansion, contentDescriptions.

## Output Contract
- **microcopy_table:**
  - UI Surface (Button | Modal | Error | Empty State)
  - Final String
  - Screen-Reader Hint
  - Localization/Truncation Note

## Failure Recovery
- **Failure:** Backend only returns one generic error code with no detail -> **Recovery:** Write calm honest recovery copy ('Couldn't sync right now. Check your connection and try again.') with a direct Retry button rather than inventing a specific false cause.

## Anti-Patterns
- Destructive confirmation modals with vague '[Yes] [No]' or '[OK] [Cancel]' buttons.
- Exposing raw exceptions ('ERR_SQLITE_CONSTRAINT_UNIQUE') or scolding users.
- Cute jokes or sarcasm inside billing, error, or data-loss flows.

## Worked Example
- **scenario:** Destructive delete modal in an Android Notes app.
- **before:** Warning! Are you sure you want to proceed? [Cancel] [OK]
- **after:** Delete this note? 'Project Ideas' will be permanently removed from this device and can't be undone. [Keep note] [Delete note]

## Auto-Switch Triggers (Load Next Skill When)
- If Implementing accessible labels in Android Compose -> load `jetpack-compose`
- If Auditing WCAG contrast and screen-reader accessibility -> load `accessibility-design`

## Verification Checklist
- [ ] Buttons use specific Verb + Object labels (zero ambiguous OK/Yes on destructive dialogs).
- [ ] Errors explain what happened + exact recovery calmly with zero blame or raw jargon.
- [ ] Empty states guide users to one clear primary action.
- [ ] Glossary is consistent, concise, accessible, and safe for Bangla/English text expansion.
