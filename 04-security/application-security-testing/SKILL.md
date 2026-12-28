---
name: application-security-testing
description: Test applications for security weaknesses using threat modeling, static analysis, dynamic testing, and verified remediation.
---

# Application Security Testing

## When to Use
When planning or running authorized SAST/DAST/manual security checks across inputs, authz, sessions, and APIs.

## 1. Scope and Authorization
- Test only systems and applications the user owns or is authorized to assess.
- Define application scope, assets, trust boundaries, and testing limitations.
- Avoid destructive tests against production systems.

## 2. Threat Modeling
- Identify sensitive assets and entry points.
- Map trust boundaries and data flows.
- Consider authentication, authorization, storage, networking, and external dependencies.
- Prioritize realistic threats based on impact and likelihood.

## 3. Static Application Security Testing
- Inspect source code for insecure patterns.
- Use maintained SAST tools where appropriate.
- Review input validation, access control, cryptography, and error handling.
- Investigate findings instead of blindly trusting scanner output.

## 4. Dynamic Security Testing
- Test application behavior in an authorized environment.
- Check authentication and authorization boundaries.
- Test malformed inputs and unexpected states.
- Inspect session handling, file operations, and network behavior.
- Avoid exposing real user data.

## 5. API Security
- Verify authentication and authorization on sensitive endpoints.
- Test object-level and function-level access controls.
- Validate request schemas and input sizes.
- Check rate limiting and abuse protections.
- Prevent sensitive information from appearing in responses.

## 6. Mobile Application Security
- Inspect exported Android components and permissions.
- Review deep links, WebViews, local storage, and backup behavior.
- Verify secure network communication.
- Check debug settings and release configuration.

## 7. Findings and Remediation
- Record affected component, evidence, impact, and severity.
- Separate confirmed vulnerabilities from suspected issues.
- Recommend the smallest effective correction.
- Preserve unrelated working code.
- Never weaken security controls to silence findings.

## Anti-Patterns & Common Mistakes
- Testing unauthorized targets without written scope.
- Reporting scanner noise without verifying exploitability.

## Worked Example
IDOR test: swap `order_id=101` with user B's `102` using user A JWT -> expect `403/404`, zero leaked fields.

## 8. Verification
- Re-test the original finding after remediation.
- Run relevant regression tests.
- Confirm that the vulnerability is no longer reproducible.
- Record any limitations or untested areas.

## Core Rule
Use authorized testing, evidence-based findings, minimal remediation, and repeatable verification.

## 9. Evidence-Based Finding Validation

- **Proof of Reachability:** Record the exact entry point, data flow, precondition, and affected boundary for every reported vulnerability.
- **Filter False Positives:** Distinguish safe defaults, test-only fixtures, and dead code from production-reachable flaws before raising blocker findings.
- **Isolated Testing Only:** Never run untrusted exploit payloads or third-party scanners directly against production systems or host machines containing real secrets.
- **Boundary & Negative Cases:** Explicitly test unauthenticated access, cross-tenant IDs (IDOR), malformed payloads, missing headers, expired tokens, and oversized inputs.
