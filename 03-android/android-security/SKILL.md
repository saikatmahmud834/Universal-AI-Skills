---
name: android-security
description: Design, review, and harden Android applications using platform security practices, secure storage, safe networking, and privacy protection.
---

# Android Security

## When to Use
When hardening manifests, exported components, WebViews, TLS/network config, Keystore storage, and backups.

## 1. Security Baseline
- Follow current Android platform security guidance.
- Inspect minSdk, targetSdk, compileSdk, and supported device requirements.
- Understand the app architecture and threat model.
- Apply least privilege.
- Avoid collecting or retaining unnecessary sensitive data.

## 2. Secrets and Signing
- Never hardcode API keys, passwords, tokens, or signing credentials.
- Keep keystores and private keys outside source control.
- Use secure CI secret storage for release signing.
- Exclude sensitive files through repository rules.
- Scan changes and Git history for exposed credentials.
- Rotate any credential confirmed exposed.
- Never print secret values in logs.

## 3. Android Components
- Export components only when required.
- Protect sensitive activities, services, receivers, and providers.
- Validate intents and incoming extras.
- Use explicit intents where appropriate.
- Apply appropriate permissions and component access restrictions.
- Review deep links and app links for unsafe input.

## 4. Storage and Data Protection
- Use internal app storage for private data.
- Apply appropriate encryption for sensitive stored information.
- Use Android Keystore for cryptographic key protection.
- Avoid unsafe external storage access.
- Protect backups and exported files.
- Do not log personal data or credentials.

## 5. Network Security
- Prefer HTTPS.
- Validate server certificates normally; never disable certificate validation.
- Avoid trusting arbitrary user-provided URLs.
- Protect against SSRF, unsafe redirects, and private-network access where relevant.
- Configure cleartext traffic restrictions.
- Apply safe WebView settings.
- Do not expose JavaScript bridges to untrusted content without strict controls.

## 6. Authentication and Authorization
- Validate identity and permissions at the appropriate trust boundary.
- Do not treat client-side checks as server-side authorization.
- Handle tokens securely.
- Apply safe session expiration and logout behavior.
- Avoid leaking authentication details through logs or errors.

## 7. Dependencies and Build
- Review third-party libraries and update security-sensitive dependencies.
- Avoid untrusted repositories and unknown binary artifacts.
- Inspect manifest permissions and exported components.
- Keep debug-only functionality out of production builds.
- Secure CI workflows and release artifacts.

## 8. Security Testing
- Test authorization boundaries.
- Test malformed and hostile input.
- Test deep links, file handling, WebViews, and network failures.
- Review backup, storage, and permission behavior.
- Use static analysis and dependency scanning where available.

## 9. Safe Remediation
- Fix the exact vulnerability with the smallest effective change.
- Preserve unrelated functionality.
- Do not weaken security controls to make tests pass.
- Verify the fix and relevant regression behavior.

## 10. Reporting
Report findings, severity, affected components, evidence, remediation, verification, and unresolved risks. Redact all sensitive values.

## Core Rule
Apply least privilege, protect secrets, validate trust boundaries, and verify security controls rather than assuming they work.

## Anti-Patterns & Common Mistakes
- Embedding server API secrets inside `BuildConfig` or strings.
- Shipping `allowBackup='true'` with sensitive auth tokens.

## Worked Example
Manifest check: `android:exported='false'` unless intent needed; Keystore-backed prefs; disable cleartext & JS bridge unless scoped.

## Verification Checklist
- [ ] Scope, threat/runtime constraints, and verification method are explicit.
- [ ] High-risk failure paths, auth/edge cases, and rollback notes are covered.
- [ ] Claims distinguish inspected/tested proof from unverified assumptions.
