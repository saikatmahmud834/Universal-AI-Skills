---
name: technical-writing
description: Explain complex systems, APIs, architectures, and executable procedures clearly without sacrificing technical precision. Use when writing technical guides, specs, runbooks, tutorials, or engineering explainers.
---

# Technical Writing

## When to Use
- Writing runbooks, engineering explainers, concept guides, configuration specs, or multi-step technical procedures.
- Simplifying dense technical material while keeping commands, versions, units, and warnings exact.

**When Not to Use:** Writing repo-verified READMEs/user docs directly from source inspection (pair with `documentation-writing`) or creating blank doc skeletons (use `14-templates/documentation-template`).

## 1. Understand Audience & Accuracy First
- Match vocabulary to the reader's background; classify the piece (instructional, explanatory, or analytical).
- Verify claims against authoritative docs/code; preserve exact names, versions, commands, and units.
- Never invent benchmarks, specs, or compatibility promises; separate facts from assumptions.

## 2. Structure Clearly
Use: **Title & Purpose -> Scope & Prerequisites -> Main Explanation -> Procedures / Examples -> Limitations & Warnings -> References & Next Steps.**
- Introduce concepts before depending on them; define acronyms on first use.
- Use diagrams for flows/relationships and tables for real comparisons (labeling units and conditions).

## 3. Write Executable Instructions
- Order steps chronologically and name the required environment/shell.
- Show expected output so readers can verify success immediately.
- Warn explicitly before destructive or irreversible commands; mark placeholders vs. real credentials.

## Example: Before vs. After (Technical Procedure)
- **Before (vague):** "Configure the database migration properly and restart the service."
- **After (reproducible + verifiable):** Staging PostgreSQL 16. *Warning: brief lock on `orders`; run during maintenance window.* Run `cp .env.example .env` (fill `DB_URL` placeholder; never commit real credentials), then `npm run migrate:up`. Expected output: `Applied 20260105_add_order_idx in <2s`.

## Anti-Patterns & Common Mistakes
- **Curse of knowledge:** Skipping prerequisites, environment assumptions, or acronym definitions.
- **Unverifiable steps:** Giving commands without expected output or failure clues.
- **Invented specs/placeholders:** Passing guessed flags or version numbers off as verified behavior.
- **Buried destructive warnings:** Placing a data-loss caveat *after* the dangerous command block.

## Verification Checklist
- [ ] Audience level, prerequisites, OS/runtime versions, and scope are stated up front.
- [ ] Commands appear in executable order with expected output and clear placeholders.
- [ ] Destructive operations show warnings *before* the command.
- [ ] Acronyms are defined on first use; tables/diagrams match the prose exactly.
- [ ] Zero invented specs, benchmarks, or real secrets appear anywhere.

## Core Rule
Technical writing must be understandable without sacrificing technical accuracy.
