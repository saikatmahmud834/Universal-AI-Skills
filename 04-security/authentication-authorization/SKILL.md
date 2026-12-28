---
name: authentication-authorization
description: Design and review secure identity verification, session management, permissions, access control, and authorization boundaries.
---

# Secure Authentication and Authorization

## When to Use
When implementing or reviewing login, sessions, JWT/OAuth, MFA, RBAC, and object-level access checks.

## 1. Separate Authentication and Authorization
- Authentication establishes who or what is making a request.
- Authorization determines which actions that identity may perform.
- Never treat successful authentication as automatic permission for every action.
- Enforce authorization at the trusted service or data boundary.

## Anti-Patterns & Common Mistakes
- Relying on client-side hidden buttons for authz.
- Accepting `alg: none`, hardcoded JWT secrets, or missing expiry.

## Worked Example
Server rule: check `order.owner_id == req.user.id || role=='admin'` on every read/write—never trust client `role` flags.

## 2. Identity Verification
- Use established identity protocols and maintained libraries.
- Prefer platform-supported authentication mechanisms.
- Avoid custom password or token protocols.
- Validate identity assertions, issuers, audiences, and expiration where applicable.
- Protect account recovery and enrollment flows.

## 3. Password Handling
- Never store plaintext passwords.
- Use a modern password-hashing function designed for password storage.
- Use unique salts and suitable parameters.
- Avoid reversible encryption as a substitute for password hashing.
- Protect reset and recovery tokens.

## 4. Session Management
- Generate unpredictable session identifiers.
- Set appropriate expiration and revocation behavior.
- Rotate sessions after privilege changes or authentication events when appropriate.
- Protect session tokens in storage and transit.
- Avoid exposing tokens in URLs, logs, or analytics.

## 5. Authorization Design
- Apply least privilege.
- Define roles and permissions explicitly.
- Verify ownership and access rights for each protected resource.
- Prevent insecure direct object references.
- Deny access by default.
- Avoid relying exclusively on client-side permission checks.

## 6. Token Security
- Validate signatures and required claims.
- Check expiration and intended audience.
- Define refresh and revocation behavior.
- Store tokens securely.
- Never place long-lived credentials in public client code.
- Do not log bearer tokens.

## 7. Brute Force and Abuse Protection
- Apply proportionate rate limits.
- Detect suspicious authentication activity.
- Use secure account recovery.
- Avoid user-enumeration leaks.
- Do not implement lockout policies that unnecessarily enable denial of service.

## 8. Android Considerations
- Use Android Keystore for suitable cryptographic key protection.
- Prefer platform credential and biometric APIs where appropriate.
- Request only necessary permissions.
- Do not store authentication secrets in plaintext preferences.
- Treat the mobile client as an untrusted environment.

## 9. Testing
- Test unauthorized and insufficiently privileged requests.
- Test expired, revoked, malformed, and replayed tokens.
- Test ownership and role boundaries.
- Test session termination and recovery.
- Verify both successful and denied access paths.

## 10. Reporting and Remediation
Document the affected boundary, evidence, impact, correction, and test results. Fix the smallest effective area without weakening access controls.

## Core Rule
Verify identity, authorize every sensitive action, protect sessions, and deny access unless permission is established.
