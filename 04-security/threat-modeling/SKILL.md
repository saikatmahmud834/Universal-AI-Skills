---
name: "threat-modeling"
description: "Identify and mitigate architectural security and abuse risks BEFORE coding by mapping assets, trust boundaries, STRIDE threats, concrete controls, and abuse-case tests."
license: "MIT"
---

# Practical Threat Modeling (DFD + STRIDE)

## When to Use
- Before building a new feature, auth flow, payment/export pipeline, AI agent/MCP integration, or external API.
- Whenever a major architecture change introduces new trust boundaries, storage, or untrusted inputs.

## When Not to Use
- Patching a localized already-confirmed code bug (use surgical-code-repair or secure-coding).

## Purpose
Catch costly architectural security flaws on paper in 20 minutes instead of discovering them after launch as breaches or rewrites.

## Decision Rules
- **If** Starting a threat model -> **Then** Answer the 4 questions in order: (1) What are we building? (DFD + Assets + Boundaries), (2) What can go wrong? (STRIDE + Abuse), (3) What are we doing about it? (Mitigations + Tests), (4) Did we verify controls?
- **If** Data crosses a trust boundary (Browser->API, DeepLink->Android, LLM->Tool, Fork PR->CI) -> **Then** Concentrate 80% of analysis on boundary crossings rather than trusted internal memory.
- **If** Prioritizing threats -> **Then** Rank by Impact x Exposure; every High/Critical threat MUST have a concrete technical control or explicit risk-acceptance owner.
- **If** System uses AI agents, MCP servers, or external web/user text -> **Then** Model Indirect Prompt Injection, tool-privilege escalation, and untrusted output execution as first-class threats.

## Workflow
1. 1. Map Assets & Actors: Crown jewels (PII, tokens, keys, funds, integrity) and realistic attackers.
2. 2. Build Compact DFD & Trust Boundaries: Entry Points -> Processes -> Stores -> External Calls.
3. 3. Apply STRIDE at Every Boundary: Spoofing, Tampering, Repudiation, Info Disclosure, DoS, Elevation of Privilege (+ Business Logic / Prompt Injection).
4. 4. Assign Concrete Mitigations + Abuse-Case Tests per High/Medium threat.
5. 5. Store alongside design/ADR and revisit whenever a new boundary appears.

## Output Contract
- **threat_model_brief:**
  - Assets & Trust Boundaries (compact DFD)
  - STRIDE Threat Table (ID | Boundary | Threat | Severity | Mitigation | Verify Test)
  - Accepted Residual Risks

## Failure Recovery
- **Failure:** Threat list balloons into 50 unrealistic theoretical scenarios -> **Recovery:** Trim strictly to realistic attacker capabilities for the system's actual exposure so the top 5-8 real risks get mitigated.

## Anti-Patterns
- Drawing architecture boxes with zero explicit trust boundaries.
- Listing vague threats ('hacker attacks') and vague fixes ('use good security').
- Ignoring authenticated horizontal escalation (IDOR) or malicious PR forks in CI.

## Worked Example
- **scenario:** Threat model for an AI agent connected to GitHub + DB MCP servers.
- **threats:** [CRITICAL] Indirect Prompt Injection via issue comment triggering DB writes -> Mitigation: read-only DB token + human confirmation gate on writes. [HIGH] `.env` exfiltration -> Mitigation: PreToolUse secret guard hook + Gitleaks CI.

## Auto-Switch Triggers (Load Next Skill When)
- If Designing underlying module boundaries -> load `architecture`
- If Translating threats into runtime detection alerts -> load `purple-team-detection`

## Verification Checklist
- [ ] Assets, actors, data flows, and explicit trust boundaries mapped.
- [ ] All 6 STRIDE categories (plus business logic / prompt injection where relevant) checked at boundaries.
- [ ] Every High/Critical threat paired with a concrete control and test.
- [ ] Residual accepted risks documented transparently.
