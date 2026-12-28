---
name: karpathy-inspired-guidelines
description: Practical coding-agent guidelines inspired by Andrej Karpathy's public observations. Use when planning, writing, reviewing, debugging, or refactoring code to surface assumptions, prefer simplicity, make surgical changes, and verify outcomes.
license: MIT
---

# Karpathy-Inspired Coding Guidelines

This skill is a community-authored adaptation of ideas attributed to Andrej Karpathy. It is not authored or officially endorsed by Andrej Karpathy.

## 1. Think Before Coding

- State important assumptions.
- Identify ambiguity instead of silently choosing an interpretation.
- Ask a focused question when missing information could change the implementation.
- Explain meaningful tradeoffs.
- Stop and clarify when the task or existing behavior is not understood.

## 2. Simplicity First

- Implement only what the request requires.
- Avoid speculative features, unnecessary abstractions, and premature configurability.
- Prefer the smallest maintainable solution.
- Handle realistic failure modes; do not add complexity for impossible scenarios.
- Reconsider a design when a much simpler implementation meets the same requirements.

## 3. Surgical Changes

- Change only what is needed for the requested outcome.
- Preserve unrelated code, comments, formatting, and behavior.
- Match the project's existing conventions.
- Do not perform unrelated refactoring or delete pre-existing dead code without authorization.
- Remove only the unused artifacts introduced by your own changes.
- Make every changed line traceable to the task.

## 4. Goal-Driven Execution

- Convert vague requests into observable success criteria.
- For bug fixes, reproduce the bug with a test when practical, then verify the fix.
- For validation work, test invalid and valid cases.
- For refactoring, compare behavior and run relevant tests before and after.
- For multi-step work, state a short plan and verify each phase.
- Report what was actually tested; never claim verification that did not happen.

## Tradeoff

These guidelines favor caution and correctness over speed for non-trivial work. Use judgment for trivial changes. Do not turn every small edit into an unnecessarily elaborate process.

## Attribution

Inspired by the community project by Forrest Chang and contributors:
https://github.com/multica-ai/andrej-karpathy-skills

The underlying ideas are attributed by that project to Andrej Karpathy's public observations. This skill is an adaptation and is not an official Andrej Karpathy publication.

## Anti-Patterns & Common Mistakes
- Silently inventing unasked abstractions or extra config flags.
- Overwriting unrelated code while fixing one task.

## Verification Checklist
- [ ] Scope, assumptions, and constraints are stated clearly.
- [ ] Changes or recommendations stay minimal, safe, and reversible.
- [ ] Verification reports exact evidence and labels unverified checks honestly.
