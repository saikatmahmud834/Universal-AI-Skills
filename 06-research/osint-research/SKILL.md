---
name: "osint-research"
description: "Gather and corroborate strictly lawful public open-source records (corporate registries, public filings, DNS/WHOIS/CT logs, archives, media verification) with strict privacy ethics and chain-of-evidence hygiene."
license: "MIT"
---

# Lawful Open-Source Intelligence (OSINT) Research

## When to Use
- Authorized defensive due diligence, vendor/domain legitimacy checks, journalistic/documentary public-record verification, or impersonation checks.
- Corroborating public archives, corporate filings, or public infrastructure metadata.

## When Not to Use
- Doxxing private individuals, stalking, harassment, credentialed scraping, or bypassing access controls (STRICTLY FORBIDDEN).

## Purpose
Extract corroborated intelligence strictly from lawful public records while enforcing privacy ethics, UTC-timestamped artifacts, and zero speculative leaps.

## Decision Rules
- **If** Request seeks private home addresses, personal phones, non-public PII, or harassment/doxxing of private individuals -> **Then** REFUSE immediately—limit strictly to lawful public organizational, infrastructure, journalistic, or authorized defensive scope.
- **If** Evaluating viral media, screenshots, or social posts -> **Then** Verify reverse-image history, upload timestamps, archives, and primary records before trusting authenticity or location.
- **If** Two public records share a similar name, handle, or domain -> **Then** NEVER assume same entity on name collision alone—require >=2 independent corroborating public identifiers.
- **If** Recording volatile web artifacts -> **Then** Capture exact URL, UTC timestamp, and archive reference; separate Observed Artifact from Analytical Inference.

## Workflow
1. 1. Lawful Ethics Gate: Confirm authorized defensive/journalistic/due-diligence purpose and zero private doxxing.
2. 2. Pivot Public Registries: Business registries, SEC/charity filings, WHOIS/DNS/CT logs, Wayback archives, official releases.
3. 3. Corroborate Independently: Require >=2 independent public artifacts before linking entities or dates.
4. 4. Deception Check: Screen for spoofed domains, edited screenshots, recycled old footage, AI-generated media, and name collisions.
5. 5. Deliver Evidence-Tagged Brief: Observed Artifacts vs Hypotheses with UTC timestamps.

## Output Contract
- **osint_brief:**
  - Authorized Lawful Purpose & Scope
  - Timestamped Public Artifact Log (URL/Registry | UTC | Fact)
  - Corroborated Links vs Unconfirmed Hypotheses
  - Privacy Redactions Applied

## Failure Recovery
- **Failure:** Public records are sparse or privacy-redacted -> **Recovery:** Report the investigative dead-end honestly—never fabricate links or cross lawful/ethical boundaries.

## Anti-Patterns
- Equating common names or similar handles without independent corroboration.
- Trusting cropped screenshots or recycled viral clips without archive/date checks.
- Publishing private individuals' personal contact details or bypassing auth walls.

## Worked Example
- **scenario:** Vetting a suspicious lookalike vendor domain before API integration.
- **checks:** CT/WHOIS shows domain registered 4 days ago (vs claimed 10-year firm); official corporate registry & parent site show zero link -> Verdict: High-confidence impersonation risk; do not send credentials.

## Auto-Switch Triggers (Load Next Skill When)
- If Confirming formal written security scope and redaction rules -> load `authorized-scope-evidence`
- If Evaluating publisher authority and provenance -> load `source-verification`

## Verification Checklist
- [ ] Strictly lawful, ethical, non-intrusive public scope verified (zero doxxing).
- [ ] Every link corroborated by >=2 independent public records.
- [ ] Observed public artifacts cleanly separated from inferences with UTC timestamps.
- [ ] Deception checks (spoofed domains, recycled/AI media, name collisions) applied.
