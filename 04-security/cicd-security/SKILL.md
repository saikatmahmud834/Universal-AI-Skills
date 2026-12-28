---
name: cicd-security
description: Secure CI/CD workflows, automation permissions, build validation, signing credentials, and release publication.
---

# CI/CD Release-Gate & Artifact Integrity

## Scope & Disambiguation
- **Use this skill for:** Release-gate & artifact integrity policy—dev-to-release promotion gates, commit provenance, APK/package signing verification, SHA-256 checksums, and fail-closed branch protection.
- **Do not confuse with / See also:** `04-security/cicd-pipeline-security` (use that for workflow YAML hardening, GitHub Actions permissions, PR triggers, and Action SHA pinning).
## 1. Pipeline Design
- Separate validation, testing, building, and publishing stages.
- Use explicit dependencies between stages.
- Apply least privilege to every workflow.
- Minimize external actions and executable scripts.
- Protect workflow configuration from unauthorized modification.

## Anti-Patterns & Common Mistakes
- Allowing manual prod deploys bypassing failed QA gates.
- Distributing unsigned artifacts or unverified commit builds.

## Worked Example
Release gate: build from protected tag -> verify `sha256sum -c` + APK/package signature -> block promote if any check fails.

## 2. Development Validation Gate
- Run secret scanning before sensitive build operations.
- Validate dependencies and build configuration.
- Run unit tests, lint, and required static checks.
- Build the development or debug target.
- Fail the workflow when any required check fails.
- Never treat skipped required checks as successful.

## 3. Release Gate
- Release generation must depend on successful development validation.
- Validate the exact source commit being released.
- Do not release from an unverified or failed commit.
- Require appropriate authorization for production publishing.
- Record source commit SHA and build provenance.

## 4. Secret Management
- Store signing passwords and private keys in secure secret storage.
- Never embed credentials in workflow YAML or repository files.
- Restrict secret access to trusted release jobs.
- Do not expose signing secrets to untrusted pull requests.
- Never print secrets or upload them as artifacts.

## 5. Workflow Permissions
- Set minimum required GITHUB_TOKEN permissions.
- Avoid broad write access.
- Pin sensitive third-party actions to verified immutable SHAs.
- Review external scripts and downloaded tools.
- Protect privileged workflow triggers.

## 6. Artifact Security
- Publish only artifacts from validated builds.
- Verify APK or package signatures.
- Generate SHA-256 checksums where appropriate.
- Avoid including debug symbols or sensitive configuration unintentionally.
- Preserve build metadata and provenance.

## 7. Failure Handling
- Stop release publication when validation fails.
- Inspect the first meaningful workflow error.
- Fix the actual cause with a minimal patch.
- Never disable mandatory checks to force a successful release.
- Distinguish local test success from remote CI success.

## 8. Verification
- Test workflow conditions and job dependencies.
- Confirm release jobs cannot bypass required validation.
- Review logs for secret exposure.
- Verify branch protection and required status checks.
- Report any enforcement that could not be confirmed.

## Core Rule
No unverified source reaches release. Protect credentials, restrict workflow permissions, and fail closed.
