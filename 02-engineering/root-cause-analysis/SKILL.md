---
name: "root-cause-analysis"
description: "Investigate recurring bugs, multi-component failures, or outages using evidence timelines, competing hypotheses, 5-Whys, blast-radius analysis, and systemic preventions."
license: "MIT"
---

# Deep Root Cause Analysis (RCA)

## When to Use
- When live debugging hits the 2-failure circuit breaker or a bug recurs after quick fixes.
- Post-incident investigations, outages, data corruption, or cross-service failures.

## When Not to Use
- Simple localized crash with an obvious immediate fix (use debugging or surgical-code-repair).

## Purpose
Uncover the true systemic technical and process causes so fixes eliminate the entire failure class permanently rather than patching symptoms.

## Decision Rules
- **If** Only one hypothesis is being considered -> **Then** Force 2-3 competing hypotheses and list evidence that would falsify each before concluding.
- **If** Analysis stops at 'human error' or 'bad config' -> **Then** Apply 5-Whys—ask why the system lacked validation, hooks, or rollback to stop that error causing harm.
- **If** Incident is still active and harming users -> **Then** Stabilize blast radius FIRST (rollback/kill-switch), preserve logs/evidence, THEN run full RCA.
- **If** Root cause is confirmed in one spot -> **Then** Sweep sibling modules/endpoints/scripts for the exact same failure pattern.

## Workflow
1. 1. Preserve Evidence & Timeline: Exact timestamps, logs, deploys, metrics, and blast radius.
2. 2. Separate Symptom -> Proximate Trigger -> Underlying Root Cause (5-Whys).
3. 3. Test Competing Hypotheses: Prove causal chain with primary evidence and rule out alternatives.
4. 4. Plan 3-Layer Fixes: Containment + permanent root fix + automated guardrail (test/hook/monitor).
5. 5. Blameless Report: Output factual timeline, proven cause, sibling audit, and owned preventions.

## Output Contract
- **rca_report:**
  - Impact & Blast Radius
  - UTC Timeline
  - Proximate vs Root Cause (Evidence)
  - Ruled-Out Hypotheses
  - Fix + Automated Guardrail + Sibling Audit

## Failure Recovery
- **Failure:** Logs lack proof for definitive root cause -> **Recovery:** Separate Proven vs Inferred clearly, add safe targeted logging, and mark cause provisional until confirmed.

## Anti-Patterns
- Stopping at surface symptom ('OOM crash') without asking why memory grew unbounded.
- Blaming a person instead of fixing missing guardrails.
- Writing vague follow-ups ('be careful') instead of concrete automated checks.

## Worked Example
- **scenario:** Recurring silent JSON truncation when Web AI fetched large skill bundles.
- **rca:** Symptom: missed QA checklists -> Proximate: 40KB bundle clipped mid-fetch -> Root: no hard byte cap in builder -> Guardrail: fail-closed MAX_BUNDLE_BYTES=23000 in sync_json_skills.py.

## Auto-Switch Triggers (Load Next Skill When)
- If Active security breach or live outage containment -> load `incident-response`
- If Applying minimal verified code patch once cause is proven -> load `surgical-code-repair`
- If Adding automated hook/CI prevention -> load `hooks-and-automation`

## Verification Checklist
- [ ] Timeline and root cause backed by primary evidence (zero speculation).
- [ ] At least 2 competing hypotheses evaluated honestly.
- [ ] Proximate trigger separated from systemic root cause.
- [ ] Automated preventive guardrail and sibling audit included.
