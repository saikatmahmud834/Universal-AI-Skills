---
name: "technical-research"
description: "Research frameworks, APIs, SDKs, standards, and bugs from version-pinned official docs, source code, release notes, and issue trackers—zero hallucinated flags or deprecated APIs."
license: "MIT"
---

# Technical Documentation & Engineering Research

## When to Use
- Evaluating libraries, SDKs, CLI flags, cloud limits, API breaking changes, or unfamiliar technical errors.
- Verifying exact syntax or behavior for a specific pinned runtime/library version.

## When Not to Use
- Exploring your own local repo files (use codebase-exploration-mapping) or non-technical market research (use market-research).

## Purpose
Eliminate stale training-memory hallucinations (invented CLI flags, deprecated APIs, wrong defaults) by anchoring answers to version-exact official sources.

## Decision Rules
- **If** Answering any API, CLI, SDK, or library question -> **Then** Pin the EXACT version in use (e.g., Python 3.12, Room 2.7, FFmpeg 7.x) and verify against official docs, changelogs, or source—never mix v1 and v3 syntax.
- **If** Evaluating a library for production adoption -> **Then** Audit 6 concrete signals: active maintenance, open critical issues, breaking-change cadence, license (MIT/Apache vs GPL), footprint/deps, and real failure modes—not just GitHub stars.
- **If** Blog or StackOverflow conflicts with official docs or source -> **Then** Trust version-matched official docs/source/repro FIRST.
- **If** Cannot access docs or `--help` to confirm an obscure flag -> **Then** State [Unverified Flag — Check `<tool> --help` or Official Docs] rather than guessing plausible options.

## Workflow
1. 1. Pin Environment & Exact Version (OS, ARM64/Termux, minSdk, runtime).
2. 2. Inspect Primary Technical Sources (official docs, RFCs, changelogs, source code).
3. 3. Check Breaking Changes, Deprecations, Rate/Memory Limits & Known Regressions.
4. 4. Compare top 2-3 viable options fairly across complexity, maintenance, and lock-in.
5. 5. Deliver Verified Spec: Exact commands/signatures, version tag, gotchas, and test command.

## Output Contract
- **tech_research_brief:**
  - Pinned Version & Env Constraints
  - Verified API/CLI Syntax (with Official Source)
  - Limits, Deprecations & Gotchas
  - Tradeoff Recommendation + Verify Cmd

## Failure Recovery
- **Failure:** Official docs lag behind latest release -> **Recovery:** Read upstream GitHub release notes, source code, and test files directly—source is ground truth.

## Anti-Patterns
- Inventing plausible CLI flags or API params from fuzzy memory.
- Copying deprecated 2021 tutorial APIs without checking current release notes.
- Picking libraries by star count while ignoring license or ARM/Termux compatibility.

## Worked Example
- **scenario:** Checking FFmpeg loudness normalization flags for YouTube -14 LUFS.
- **brief:** Official FFmpeg `loudnorm` docs: target `I=-14:TP=-1.0:LRA=11` (2-pass for accuracy). Gotcha: `loudnorm` upsamples to 192kHz internally—pass `-ar 48000` explicitly for YouTube compliance.

## Auto-Switch Triggers (Load Next Skill When)
- If Turning technical research into system architecture or ADR -> load `architecture`
- If Auditing package license and CVE supply-chain risk -> load `dependency-supply-chain`

## Verification Checklist
- [ ] Exact tool/library version and platform constraints pinned.
- [ ] Commands, flags, and signatures verified against official primary docs/source (or tagged Unverified).
- [ ] Deprecations, limits, licenses, and platform gotchas checked.
- [ ] Concrete verification command included.
