---
name: "dependency-supply-chain"
description: "Prevent supply-chain attacks, typosquatting, vulnerable transitives, and license violations using frozen lockfiles, digest pinning, reachability triage, and minimal dependencies."
license: "MIT"
---

# Dependency & Software Supply-Chain Security

## When to Use
- Adding, upgrading, or auditing third-party libraries, Gradle/npm/PyPI packages, container base images, or CI Actions.
- Triaging CVE alerts (Dependabot/SCA) or checking open-source license compatibility.

## When Not to Use
- Auditing custom first-party code logic (use taint-analysis-code-audit or secure-coding).

## Purpose
Keep the dependency surface minimal, reproducible, copyright-safe, and resilient against malicious packages or reachable CVEs.

## Decision Rules
- **If** Adding a library for a trivial <30-line helper -> **Then** Write the clean small helper yourself instead of pulling a deep transitive tree.
- **If** Installing packages in CI or builds -> **Then** Enforce frozen lockfiles (`npm ci`, `pip --require-hashes`, Gradle lockfiles) and pin Docker base images by `@sha256:...` digest.
- **If** SCA flags multiple CVEs -> **Then** Triage by production REACHABILITY first—patch reachable Critical/High immediately; group dev-only updates cleanly without blind breakage.
- **If** Evaluating a new package -> **Then** Verify exact spelling (typosquatting check), maintainer health, install scripts, and license compatibility (MIT/Apache vs GPL/unknown) before adding.

## Workflow
1. 1. Minimize & Vet: Confirm necessity, exact spelling, maintenance, and compatible license.
2. 2. Lock & Pin: Commit lockfiles, enforce frozen CI installs, pin Actions/containers by SHA/digest.
3. 3. Scan Transitives & Licenses: Run SCA/audit tools and license allowlists.
4. 4. Triage by Reachability: Prioritize reachable production Critical/High CVEs and test upgrades.
5. 5. Automate Safely: Enable Dependabot/Renovate PRs gated by CI tests.

## Output Contract
- **supply_chain_audit:**
  - Lockfile & Digest Pin Status
  - Reachable vs Dev-Only CVE Triage
  - License Compatibility Check
  - Upgrade Plan + Verify Cmds

## Failure Recovery
- **Failure:** Critical CVE sits in transitive dep with no upstream fix -> **Recovery:** Apply safe version override if compatible; otherwise disable/isolate affected path, add compensating control, and replace abandoned parent library.

## Anti-Patterns
- Running unpinned `pip install pkg` or `npm install` without lockfiles in CI.
- Pulling massive frameworks for a 10-line helper.
- Ignoring typosquatting or `postinstall` scripts on unfamiliar packages.

## Worked Example
- **scenario:** Triaging 2 Dependabot alerts in Python + CI repo.
- **triage:** Alert 1: PyYAML unsafe load CVE -> repo uses `yaml.safe_load` only, still bump pinned version + hash. Alert 2: Dev linter ReDoS -> zero prod exposure, batch in weekly test-gated bump.

## Auto-Switch Triggers (Load Next Skill When)
- If Pinning GitHub Actions SHAs in workflows -> load `cicd-pipeline-security`
- If Auditing AI/media asset copyright licenses -> load `ai-media-copyright-license-and-disclosure`

## Verification Checklist
- [ ] Lockfiles committed and enforced in CI; Actions/base images digest-pinned.
- [ ] New deps vetted for necessity, exact spelling, maintenance, and license.
- [ ] CVEs triaged by production reachability.
- [ ] Full tests pass after dependency upgrades.
