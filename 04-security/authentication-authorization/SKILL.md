---
name: "authentication-authorization"
description: "Design and audit hardened login, Argon2id/bcrypt password hashing, session/JWT lifecycles, deny-by-default server-side RBAC/ownership checks, and brute-force defenses."
license: "MIT"
---

# Authentication, Sessions & Authorization Security

## When to Use
- Implementing or auditing login, OAuth/OIDC, JWT/cookie sessions, MFA, password resets, RBAC, or per-resource ownership checks.
- Fixing broken access control (IDOR/BOLA), token replay, or session fixation.

## When Not to Use
- Android client Keystore/manifest hardening alone (pair with android-security).

## Purpose
Enforce server-side deny-by-default authorization and secure credential/session lifecycles so attackers cannot impersonate users or bypass ownership rules.

## Decision Rules
- **If** Storing passwords -> **Then** Use Argon2id (preferred) or bcrypt/scrypt with unique per-user salt—NEVER MD5, SHA-1, SHA-256, or plaintext.
- **If** Choosing browser session storage -> **Then** Prefer HttpOnly, Secure, SameSite=Lax/Strict cookies or short-lived access tokens with rotating refresh tokens—avoid long-lived tokens in localStorage.
- **If** Verifying JWTs -> **Then** Pin allowed algorithms explicitly (block 'alg: none' and alg confusion), and validate signature, iss, aud, exp, and nbf on every request.
- **If** Handling any protected resource -> **Then** Enforce server-side auth AND per-resource ownership/role check (deny by default)—never trust client-sent userId/role fields.
- **If** Building login, OTP, or password reset -> **Then** Enforce rate limiting/backoff, generic errors (prevent enumeration), short-lived single-use reset tokens, and revoke active sessions on password change.

## Workflow
1. 1. Audit Credentials: Argon2id/bcrypt hashing, constant-time token compare, rate-limited login/reset.
2. 2. Audit Sessions/JWTs: Short TTLs, secure cookie flags, token rotation, logout & password-change revocation.
3. 3. Audit Server-Side AuthZ: Map every route to explicit Role + Resource Ownership check.
4. 4. Negative Tests: Verify missing token -> 401, non-owner/wrong role -> 403/404, expired/tampered token -> 401.
5. 5. Log Hygiene: Confirm zero passwords, JWTs, cookies, or OTPs enter logs.

## Output Contract
- **auth_audit_matrix:**
  - Endpoint | Auth | Role/Ownership Rule | Negative Tests
  - Hashing/TTL/Rotation Controls
  - Abuse & Enumeration Controls

## Failure Recovery
- **Failure:** JWT signing key or session secret leaked -> **Recovery:** Rotate signing key immediately (invalidating leaked tokens), force re-auth for affected users, and audit access logs via incident-response.

## Anti-Patterns
- Enforcing roles only in frontend/mobile UI while leaving backend routes open.
- Accepting userId or isAdmin directly from request body instead of verified server session.
- Using == instead of constant-time comparison for API keys or HMACs.

## Worked Example
- **scenario:** Securing DELETE /api/projects/{projectId}.
- **fix:** Validate pinned RS256 JWT -> query `owner_id` -> if missing or `owner_id != authUserId && !isOrgAdmin` return 403 -> tests verify 401/403/204.

## Auto-Switch Triggers (Load Next Skill When)
- If Hardening Android Keystore/Tink token storage -> load `android-security`
- If Writing negative auth API tests -> load `api-testing`

## Verification Checklist
- [ ] Passwords use Argon2id/bcrypt; secrets use constant-time compare.
- [ ] Every protected route enforces server-side auth AND ownership (deny by default).
- [ ] Tokens have short TTLs, secure flags, and revocation on logout/password reset.
- [ ] Negative auth tests (401/403/expired/IDOR) pass cleanly.
