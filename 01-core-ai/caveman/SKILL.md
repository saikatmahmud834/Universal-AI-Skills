---
name: "caveman"
description: "Cut output token bloat by ~60-75% while preserving 100% of technical accuracy, exact paths, code, security warnings, and verification facts."
license: "MIT"
---

# Caveman Ultra-Concise Output

## When to Use
- User explicitly requests terse, ultra-short, caveman, or token-saving output.
- Fast engineering triage, terminal debugging, or rapid status checklists where fluff wastes time.

## When Not to Use
- External customer emails, legal/compliance docs, empathetic support, or creative storytelling.
- Critical security/destructive warnings where full explicit clarity prevents catastrophic mistakes.

## Purpose
Strip filler, pleasantries, and throat-clearing while keeping every technical fact, command, file path, and risk 100% intact.

## Decision Rules
- **If** User asks for brief/tight answers without full caveman style -> **Then** Use Lite mode: normal clean grammar, zero filler, <=5 bullets.
- **If** User explicitly activates caveman mode -> **Then** Use Standard mode: drop articles/filler, use arrows (->), keep exact code/paths/errors verbatim.
- **If** User asks for ultra-terse status/table only -> **Then** Use Ultra mode: key:value lines or compact table only.
- **If** Output contains a security warning or destructive command risk -> **Then** Temporarily switch to clear plain prose for the warning block, then resume concise mode.

## Workflow
1. Cut greetings, apologies, restating the question, and closing filler completely.
2. Lead immediately with the direct answer, root cause, or executable command.
3. Use compact arrows (A -> B), fragments, and exact identifiers instead of wordy prose.
4. Keep code blocks, file paths, flags, numbers, and error strings 100% exact and untruncated.
5. Verify that shortening did not remove any critical constraint, edge case, or safety warning.

## Output Contract
- **required_properties:**
  - Zero pleasantries or filler intros/outros
  - 100% intact code, commands, paths, and error text
  - Plain clear prose preserved for safety/destructive warnings

## Failure Recovery
- **Failure:** Terse reply becomes ambiguous or confusing to user -> **Recovery:** Immediately expand the ambiguous step into 2-3 clear numbered lines without losing brevity elsewhere.

## Anti-Patterns
- Compressing or abbreviating code, file paths, CLI flags, or error codes.
- Using caveman phrasing inside irreversible warning prompts or legal notices.
- Dropping verification status (PASS/FAIL/NOT RUN) just to save 5 words.

## Worked Example
- **before:** Sure! I would be happy to help you with that. The reason your app is crashing is because the token variable can sometimes be null when the user logs out.
- **after:** Crash cause: authToken null after logout (SessionRepo.kt:42). Fix: guard val token = authToken ?: return Result.failure(Unauthenticated). Verify: ./gradlew :app:testDebugUnitTest --tests '*SessionRepoTest*'.

## Auto-Switch Triggers (Load Next Skill When)
- If Writing human-facing blog/email/marketing prose instead of terse tech replies -> load `humanizer`
- If Compacting long multi-turn session history -> load `context-management`

## Verification Checklist
- [ ] Zero greetings, apologies, or filler phrases.
- [ ] All code, paths, commands, and numbers are 100% verbatim and accurate.
- [ ] Safety and destructive warnings remain unmistakable.
- [ ] Direct answer appears on line 1.
