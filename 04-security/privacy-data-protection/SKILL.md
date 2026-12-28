---
name: privacy-data-protection
description: Protect personal and sensitive information through data minimization, secure processing, retention controls, privacy reviews, and responsible disclosure.
---

# Privacy and Data Protection

## When to Use
When minimizing PII collection, enforcing consent/retention/deletion rules, and protecting user data flows.

## 1. Privacy by Design
- Consider privacy requirements from the beginning of development.
- Identify personal, sensitive, and confidential data.
- Collect only information necessary for a defined purpose.
- Avoid collecting data merely because it may be useful later.
- Make privacy-preserving defaults the standard.

## 2. Data Classification
Classify information according to sensitivity:
- Public information.
- Internal information.
- Confidential business information.
- Personal information.
- Highly sensitive credentials or regulated data.

Apply appropriate access, storage, and retention controls.

## 3. Data Collection and Consent
- Explain what information is collected and why.
- Obtain legally appropriate consent where required.
- Avoid misleading permission requests.
- Do not collect information unrelated to the feature.
- Provide meaningful user choices where applicable.

## 4. Storage and Transmission
- Use secure storage appropriate to data sensitivity.
- Encrypt sensitive information in transit and at rest where appropriate.
- Protect backups, exports, and temporary files.
- Restrict access through least privilege.
- Avoid exposing private data in logs, analytics, or crash reports.

## 5. Data Retention and Deletion
- Define retention periods based on legitimate requirements.
- Delete information when it is no longer needed.
- Handle deletion requests through authorized processes.
- Consider backups, caches, replicas, and derived data.
- Do not claim complete deletion without verifying all relevant storage locations.

## 6. Third-Party Data Sharing
- Identify external services receiving user data.
- Share only the minimum necessary information.
- Review provider security and privacy practices.
- Avoid sending sensitive information to untrusted services.
- Document important data transfers.

## 7. Privacy-Safe Development
- Use synthetic data in tests and examples.
- Redact identifiers and secrets in diagnostic output.
- Do not copy private user data into public issues or repositories.
- Restrict access to production datasets.
- Avoid embedding personal information in source code.

## 8. Privacy Review
Review:
- Data collection and purpose.
- Permissions and access.
- Storage and transmission.
- Third-party sharing.
- Retention and deletion.
- User transparency and control.

## 9. Incident Handling
- Escalate suspected personal-data exposure.
- Preserve evidence securely.
- Limit further exposure.
- Follow applicable notification and legal requirements.
- Never reproduce exposed personal information in reports.

## 10. Final Report
Describe data categories, processing purposes, risks, safeguards, retention, unresolved gaps, and verification evidence.

## Core Rule
Collect less, protect what is necessary, restrict access, and never expose personal data unnecessarily.

## Anti-Patterns & Common Mistakes
- Logging raw passwords, tokens, or national IDs in crash reports.
- Keeping user data forever with no delete path.

## Worked Example
Log scrub: replace email/phone/IP with masked or hashed ID before logging; set explicit retention TTL per table.
