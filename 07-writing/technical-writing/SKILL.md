---
name: "technical-writing"
description: "Author unambiguous engineering specs, API references, RFCs, SDK guides, and JSON schemas using exact normative language, tested runnable examples, parameter/error tables, and pinned versions."
license: "MIT"
---

# Precision Technical & API Specification Writing

## When to Use
- Writing REST/GraphQL/CLI/SDK API references, RFCs, JSON schemas, migration guides, or system contracts.
- Removing ambiguity from specs where vague prose causes implementation bugs.

## When Not to Use
- Beginner onboarding tutorials or help-center guides (use documentation-writing).
- Internal architectural decision records (use 02-engineering/documentation-and-adrs).

## Purpose
Deliver exact, testable, zero-ambiguity technical specs that engineers and machines can implement identically on the first try.

## Decision Rules
- **If** Specifying mandatory vs optional rules -> **Then** Use explicit normative terms (MUST / MUST NOT / SHOULD / MAY) and exact data types, units, encodings (UTF-8, ISO-8601 UTC, bytes vs KB), bounds, and defaults.
- **If** Documenting an API endpoint, CLI command, or schema -> **Then** Include ALL 5 elements: (1) Signature/Schema, (2) Parameter Table (Name | Type | Req | Default | Bounds), (3) Minimal runnable Request/Cmd, (4) Exact Success Output, (5) Error Codes & Failure Modes table.
- **If** Writing code or CLI examples -> **Then** Verify every flag and field against real source or `--help`—never invent undocumented flags.
- **If** Documenting breaking changes -> **Then** Pin exact version (`Since v2.0`, `Deprecated in v2.1`) with explicit Before -> After migration diffs.

## Workflow
1. 1. Inspect Ground Truth (source code, schemas, CLI parsers, RFCs).
2. 2. Pin Versions, Units, Encodings, Auth Preconditions & Non-Goals.
3. 3. Author Precision Reference Tables, Error Contracts & Minimal Runnable Examples.
4. 4. Replace vague words ('fast', 'large', 'handles properly') with measurable specs ('<=23,000 UTF-8 bytes', 'exits 2').
5. 5. Syntactically validate every JSON/YAML/CLI example against code.

## Output Contract
- **tech_spec:**
  - Version, Units & Auth Preconditions
  - Schema/Signature + Parameter Table
  - Verified Minimal Request & Success Example
  - Error Codes & Edge Cases Table
  - Migration/Compatibility Notes

## Failure Recovery
- **Failure:** Source code is unavailable to verify an exact API field or CLI flag -> **Recovery:** Document known contract cleanly and mark unverified fields `[VERIFY AGAINST SOURCE]` rather than guessing.

## Anti-Patterns
- Vague prose ('returns an error if invalid') instead of exact HTTP/exit code and JSON error shape.
- Omitting units, timezones, nullability, defaults, or byte caps.
- Broken pseudo-code examples with invented flags or missing error handling.

## Worked Example
- **scenario:** Specifying the `skill.json` contract for `sync_json_skills.py`.
- **spec:** UTF-8 RFC-8259 JSON; bundle MUST NOT exceed 23,000 UTF-8 bytes; 16 required keys; missing key, duplicate `id`, or oversized bundle MUST raise ValueError and exit non-zero (fail-closed).

## Auto-Switch Triggers (Load Next Skill When)
- If Researching exact upstream SDK/CLI versions first -> load `technical-research`
- If Testing documented API contracts and error envelopes -> load `api-testing`

## Verification Checklist
- [ ] Exact types, units, defaults, versions, and error contracts specified unambiguously.
- [ ] All code/CLI/JSON snippets verified against source or tagged `[VERIFY]`.
- [ ] Normative wording separates mandatory from optional behavior.
- [ ] Zero marketing fluff or vague hand-waving.
