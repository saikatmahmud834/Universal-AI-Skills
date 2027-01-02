---
name: "purple-team-detection"
description: "Pair confirmed security flaws or abuse patterns with behavior-based telemetry, low-noise detection rules, safe positive/benign validation tests, and triage playbooks."
license: "Apache-2.0"
---

# Purple-Team Detection Engineering & Validation

## When to Use
- Converting a confirmed vulnerability, audit finding, or past incident into durable runtime monitoring and alerts.
- Validating that security logs and alerts fire accurately on attacks with minimal false-positive fatigue.

## When Not to Use
- Unauthorized offensive attacks or noisy testing against live production (verify scope via authorized-scope-evidence).

## Purpose
Close the loop between fixing flaws and detecting future abuse via behavior-based, validated, low-noise telemetry and responder playbooks.

## Decision Rules
- **If** Authoring a detection rule -> **Then** Target invariant attacker BEHAVIOR (e.g., high 403 ratio across distinct object IDs by one actor) rather than brittle single IPs or PoC regex strings.
- **If** Adding security telemetry logs -> **Then** Log actor ID, resource ID, action, allow/deny outcome, and correlation ID—NEVER log passwords, JWTs, API keys, or PII.
- **If** Shipping any new alert -> **Then** Validate BOTH a safe synthetic positive test AND a realistic benign traffic test before enabling pages.
- **If** Alert lacks a clear responder action -> **Then** Attach a 3-line triage/containment playbook first or downgrade to dashboard telemetry.

## Workflow
1. 1. Define Threat Behavior: Capture exact observable invariant of the abuse class.
2. 2. Verify Telemetry: Confirm redacted structured security logs carry actor, action, target, decision, request ID.
3. 3. Write Rule: Clear query, correlation window, threshold, and severity.
4. 4. Validate Safely: Run non-destructive synthetic positive trigger + benign check.
5. 5. Attach Playbook: Document exact verification query and containment step.

## Output Contract
- **detection_spec:**
  - Behavior Invariant
  - Redacted Telemetry Schema
  - Rule/Threshold Query
  - Positive + Benign Validation Proof
  - Triage Playbook

## Failure Recovery
- **Failure:** Alert causes false-positive fatigue -> **Recovery:** Switch to shadow mode, inspect benign triggers, tighten behavioral correlation (distinct-resource + auth state), and re-verify.

## Anti-Patterns
- Brittle signature alerts tied to one User-Agent, IP, or sample PoC string.
- Logging raw Authorization headers or passwords for monitoring.
- Shipping untested alerts or paging without a triage playbook.

## Worked Example
- **scenario:** Detecting IDOR object enumeration on `/api/invoices/{id}`.
- **rule:** Alert [MEDIUM] when 1 `actor_id` hits >=15 distinct `target_id` 403 denials in 5 min (telemetry excludes tokens/PII). Validated with synthetic 16-hit sweep (fires <60s) vs benign single 403 (0 alerts).

## Auto-Switch Triggers (Load Next Skill When)
- If Confirming authorization scope and redaction rules -> load `authorized-scope-evidence`
- If Executing live containment when an alert fires -> load `incident-response`

## Verification Checklist
- [ ] Rule targets invariant attacker behavior (not brittle single strings/IPs).
- [ ] Logs contain correlation fields and zero secrets/PII.
- [ ] Both positive trigger and benign false-positive checks validated safely.
- [ ] Actionable triage & containment playbook attached.
