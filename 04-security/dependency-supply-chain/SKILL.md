---
name: dependency-supply-chain-security
description: Secure software dependencies, build inputs, package sources, and release provenance against supply-chain compromise.
---

# Dependency and Supply Chain Security

## When to Use
When auditing lockfiles, CVEs, typosquatting, transitive packages, licenses, and upgrade safety.

## 1. Dependency Inventory
- Identify direct and transitive dependencies.
- Inspect package manifests, lockfiles, repositories, and versions.
- Identify abandoned, unmaintained, or suspicious packages.
- Prefer trusted and official package sources.

## 2. Vulnerability Monitoring
- Use maintained dependency scanning tools.
- Check known vulnerabilities and security advisories.
- Evaluate severity, exploitability, and actual project exposure.
- Do not assume every scanner finding is exploitable.

## 3. Version Management
- Pin or lock dependencies where appropriate.
- Review automated update pull requests.
- Test compatibility before upgrading.
- Avoid unnecessary major-version upgrades.
- Do not downgrade security-sensitive dependencies without justification.

## 4. Supply Chain Integrity
- Verify package provenance and publisher identity.
- Prefer signed releases and verified checksums when available.
- Avoid downloading executable dependencies from unknown sources.
- Investigate unexpected dependency changes.
- Generate software bills of materials (SBOMs) when appropriate.

## 5. Build System Protection
- Protect build scripts and dependency configuration.
- Review Gradle plugins, GitHub Actions, and external build tools.
- Pin high-risk CI actions to verified immutable commit SHAs where practical.
- Restrict unnecessary network and filesystem permissions.

## 6. Automated Controls
- Enable Dependabot or an equivalent update service.
- Run dependency scanning in CI.
- Fail required security checks for confirmed policy violations.
- Review exceptions and document their expiration.

## 7. Safe Remediation
- Identify the vulnerable dependency and affected usage.
- Upgrade to a supported secure version when compatible.
- Apply the smallest necessary dependency change.
- Run tests and builds after updates.
- Do not blindly update the entire dependency tree.

## 8. Reporting
Report affected packages, versions, advisory references, severity, remediation, and verification results.

## Core Rule
Trust dependencies only after reviewing their source, integrity, maintenance, and security impact.

## Anti-Patterns & Common Mistakes
- Blindly installing unmaintained or typo-named packages.
- Deleting lockfiles or skipping hash verification in CI.

## Worked Example
Upgrade check: pin exact lockfile -> inspect changelog/diff -> run `npm audit`/OSV check -> verify CI & smoke tests.

## Verification Checklist
- [ ] Scope, threat/runtime constraints, and verification method are explicit.
- [ ] High-risk failure paths, auth/edge cases, and rollback notes are covered.
- [ ] Claims distinguish inspected/tested proof from unverified assumptions.
