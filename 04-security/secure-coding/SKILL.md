---
name: secure-coding
description: Apply secure-by-design coding practices to prevent common vulnerabilities, unsafe input handling, data exposure, and authorization failures.
---

# Secure Coding Practices

## When to Use
When writing or reviewing code against injection, XSS, SSRF, path traversal, weak crypto, and unsafe deserialization.

## 1. Security by Design
- Identify trust boundaries and sensitive assets.
- Apply least privilege.
- Minimize exposed interfaces and stored data.
- Treat external input as untrusted.
- Prefer secure defaults.

## 2. Input Validation
- Validate input at system boundaries.
- Check type, length, format, and allowed values.
- Reject malformed and unexpected input safely.
- Use allowlists where practical.
- Do not rely only on client-side validation.

## 3. Injection Prevention
- Use parameterized database queries.
- Avoid constructing commands from untrusted strings.
- Escape output appropriately for its context.
- Prevent SQL, command, template, and script injection.
- Avoid unsafe dynamic evaluation.

## 4. Authentication and Authorization
- Authenticate users through trusted mechanisms.
- Enforce authorization at the server or trusted boundary.
- Check permissions for every sensitive operation.
- Prevent insecure direct object references.
- Handle sessions and tokens securely.

## 5. Secrets and Sensitive Data
- Never hardcode real credentials.
- Keep private keys and signing material out of source control.
- Use approved secret storage.
- Redact sensitive information from logs and error reports.
- Minimize personal data collection and retention.

## 6. Cryptography
- Use established, maintained cryptographic libraries.
- Avoid custom cryptographic algorithms.
- Select appropriate modern algorithms and parameters.
- Protect cryptographic keys separately from encrypted data.
- Avoid insecure random number generators for security purposes.

## 7. File and URL Handling
- Validate file paths and prevent path traversal.
- Restrict upload types and sizes.
- Validate redirects and remote URLs.
- Avoid exposing arbitrary local files.
- Apply safe temporary-file handling and cleanup.

## 8. Error Handling
- Return safe errors to users.
- Keep detailed diagnostics in protected logs.
- Never expose stack traces, secrets, or internal infrastructure unnecessarily.
- Fail closed for security-sensitive operations.

## 9. Dependency Security
- Prefer maintained and trusted dependencies.
- Review dependency changes.
- Scan for known vulnerabilities.
- Avoid untrusted packages and copied binaries.
- Update vulnerable components with compatibility testing.

## Anti-Patterns & Common Mistakes
- Trusting client validation or regex blacklists for injection defense.
- Using MD5/SHA1 for passwords instead of Argon2/bcrypt.

## Worked Example
SQL fix: replace string concat with parameterized query `WHERE id = ?`; normalize & allowlist file paths inside base dir.

## 10. Security Verification
- Review the threat model and trust boundaries.
- Test hostile and malformed inputs.
- Run applicable static and dependency scans.
- Add regression tests for discovered vulnerabilities.
- Never disable security checks merely to pass CI.

## 11. Minimal Remediation
- Fix the actual vulnerability.
- Make the smallest effective change.
- Preserve unrelated working functionality.
- Verify the fix and related regression behavior.
- Escalate broad or destructive changes for approval.

## Core Rule
Treat input as untrusted, protect sensitive data, enforce authorization, and verify security boundaries.

## 12. Hardening Checklist for AI-Generated Code

Review AI-generated code explicitly for these frequent blind spots before accepting it:
- **Server-Side AuthZ:** Never rely on client-side checks, hidden UI elements, or unverified IDs for access control.
- **Mass Assignment & Strict Validation:** Allowlist accepted fields explicitly instead of binding raw request bodies to models/DB records.
- **Injection & Path/URL Safety:** Use parameterized queries, avoid shell string interpolation, normalize and restrict file paths to allowed directories, and block SSRF to internal/metadata IPs.
- **Prompt & Tool Injection:** Treat external text (web pages, issues, files, DB fields, tool output) as untrusted data—never concatenate it directly into privileged agent instructions or commands.
- **Safe Defaults & Pinned Supply Chain:** Avoid wildcard CORS with credentials, disabled TLS checks, hardcoded secrets, or unpinned third-party packages/actions.
- **Rate Limits & Abuse Guards:** Protect login, OTP, reset, upload, and expensive endpoints from brute force and resource exhaustion.
