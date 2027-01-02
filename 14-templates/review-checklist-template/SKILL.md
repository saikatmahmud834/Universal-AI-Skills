---
name: "review-checklist-template"
description: "Structured pre-merge, pre-publish, or pre-delivery QA checklist template using binary PASS/FAIL/N/A items, severity-ranked findings (`[BLOCKER]`/`[MAJOR]`/`[NIT]`), and explicit sign-off evidence."
license: "MIT"
---

# Reusable Multi-Domain Review & QA Checklist Template

## When to Use
- Running structured code reviews, release readiness checks, document/script QA, or media delivery sign-offs with consistent severity standards.

## When Not to Use
- Deep domain review methodology itself (pair with code-review, security-audit-compliance, or video-qa-defect-detection-and-delivery-gate).

## Purpose
Turn subjective 'looks fine' reviews into auditable binary pass/fail gates with exact evidence pointers and clear merge/ship verdicts.

## Decision Rules
- **If** Marking ANY checklist row -> **Then** Use strictly 4 statuses: `PASS` (verified with evidence), `FAIL` (concrete defect logged), `NOT RUN` (tool/access missing), or `N/A` (with 1-line reason)—NEVER silently tick PASS without checking.
- **If** Logging discovered defects -> **Then** Assign exact severity: `[BLOCKER]` (must fix before ship/merge), `[MAJOR]` (high risk/quality gap), `[NIT]` (optional polish), plus exact location (`file:line` / `Shot ID` / `Section`) and concrete fix.

## Workflow
1. 1. Select Applicable Review Domains (Correctness, Security/Rights, Edge Cases/QA, Performance/Size, Verification).
2. 2. Audit Every Item Against Real Primary Artifact (diff, file, build output, video frame).
3. 3. Log Every `FAIL` With Severity, Exact Location & Concrete Fix.
4. 4. Issue Final Sign-Off Verdict: `APPROVE` | `REQUEST CHANGES` | `BLOCKED` (0 Blockers required to Approve).

## Output Contract
- **template_markdown:**
  - # Review & QA Checklist: <PR / Release / Deliverable>
  - - **Reviewer:** <name/AI> | **Date:** YYYY-MM-DD | **Target Ref:** `<commit/version>`
  - ## Gate Matrix: | Area | Check | Status (PASS/FAIL/NOT RUN/N/A) | Evidence |
  - ## Findings: - **[BLOCKER|MAJOR|NIT]** `<location>` — <impact> -> **Fix:** <exact action>
  - ## Unchecked Scope: <explicit list or None>
  - ## Final Verdict: APPROVE | REQUEST CHANGES | BLOCKED

## Failure Recovery
- **Failure:** Required automated test or visual check could not be run -> **Recovery:** Mark item `NOT RUN (<exact reason>)` in Gate Matrix and include exact command for human/CI to finish before final approval.

## Anti-Patterns
- Blanket-checking all 15 boxes PASS without reading the actual diff or running checks.
- Approving a deliverable while an unresolved `[BLOCKER]` remains open.
- Vague findings ('code feels messy') with zero location or concrete fix.

## Worked Example
- **scenario:** Pre-merge review gate for `upgrade/json-v2-suite`.
- **filled:** Schema/JSON Sync: PASS (`195 skill.json <=23KB`) | YAML Frontmatter/Index CI: PASS (`quality.yml` local parity) | Gitleaks Secret Scan: NOT RUN locally (runs on GitHub push) | Blockers: 0 | Verdict: READY FOR MERGE PENDING CI GITLEAKS.

## Auto-Switch Triggers (Load Next Skill When)
- If Conducting deep code/security diff review -> load `code-review`
- If Running final claim-to-evidence verification gate -> load `verification`

## Verification Checklist
- [ ] Every gate row marked honestly as PASS, FAIL, NOT RUN, or N/A with evidence.
- [ ] All findings tagged `[BLOCKER]`/`[MAJOR]`/`[NIT]` with exact location and fix.
- [ ] Unchecked areas stated transparently.
- [ ] Final Verdict aligns strictly with blocker count (0 Blockers = Approve).
