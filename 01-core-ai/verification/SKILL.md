---
name: "verification"
description: "Enforce strict claim-to-evidence discipline before declaring any task done: run real checks, audit diffs, and report exact PASS / FAIL / NOT RUN / BLOCKED status truthfully."
license: "MIT"
---

# Evidence-Based Verification Gate

## When to Use
- Mandatory final gate before declaring ANY coding, research, audit, bundle build, or media task complete.
- Whenever validating fixes, generated files, JSON/YAML syntax, or environment commands.

## When Not to Use
- Never skipped on deliverables—only omitted during pure open-ended brainstorming where no claim of completion is made.

## Purpose
Eliminate false 'done' claims, silent regressions, and hallucinated test passes by requiring fresh, primary evidence for every completion claim.

## Decision Rules
- **If** A check was executed AFTER the final edit and exited cleanly -> **Then** Report PASS with the exact command and key observed output.
- **If** A check ran BEFORE the last edit -> **Then** Treat it as STALE—re-run it after the final edit or report it as NOT RUN (stale).
- **If** You are in Web AI or lack the required tool/runtime/network to run a check -> **Then** Never claim PASS—report NOT RUN or BLOCKED honestly with the exact command the user/CI should run.
- **If** A check fails even partially -> **Then** Report FAIL with exact error/exit code and stop—never rationalize failures away as 'probably unrelated' without proving why.

## Workflow
1. Map every deliverable claim to a concrete verification check (test, linter, json/schema check, diff inspection, or source cross-check).
2. Run the checks AFTER the final edit (never rely on pre-edit runs).
3. Inspect the actual diff/output line-by-line for regressions, leftover debug code, truncated files, or leaked secrets.
4. Emit a compact Verification Report tagging every item explicitly as PASS, FAIL, NOT RUN, or BLOCKED.

## Output Contract
- **verification_report_block:**
  - Checks Run: <exact command> -> PASS | FAIL (exit code + 1-line summary)
  - Not Run / Blocked: <check name> -> NOT RUN | BLOCKED (<exact reason>)
  - Diff / Artifact Audit: <verified clean or exact issue found>
  - Final Verdict: READY | NEEDS FIX | BLOCKED

## Failure Recovery
- **Failure:** A check fails during final gate -> **Recovery:** Fix the root cause cleanly and re-run the check from scratch; never silence or weaken assertions to force PASS.
- **Failure:** Output appears partially cut off or corrupted -> **Recovery:** Validate structure mechanically (e.g., json.loads / byte-size check) and regenerate cleanly.

## Anti-Patterns
- Saying 'all tests pass' without executing them after the final edit.
- Using hedge words ('should work', 'looks fine') as a substitute for running a real check.
- Claiming Web AI 'loaded all URLs' or 'verified locally' when a fetch failed or no shell exists.
- Ignoring warnings, partial failures, or dirty unintended files in git status.

## Worked Example
- **scenario:** Verifying Core AI JSON skill sync on Termux.
- **report:**
  - Checks Run: python3 scripts/sync_json_skills.py -> PASS (all JSON bundles <= 23000B).
  - Not Run: GitHub Actions gitleaks runner -> NOT RUN locally (runs automatically on PR/push).
  - Final Verdict: READY for domain commit & push.

## Auto-Switch Triggers (Load Next Skill When)
- If Verification caught a failing bug needing diagnosis -> load `root-cause-analysis`
- If Reviewing code quality and security before merge -> load `code-review`
- If Auditing AI-generated images or videos before delivery -> load `video-qa-defect-detection-and-delivery-gate`

## Verification Checklist
- [ ] Every completion claim maps to fresh post-edit evidence.
- [ ] Exact commands and exit statuses are reported honestly.
- [ ] Unrun or environment-blocked checks are explicitly marked NOT RUN / BLOCKED.
- [ ] Diff/artifacts checked for unintended edits, truncation, or leaked secrets.
