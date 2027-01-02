---
name: "cicd-security"
description: "Enforce fail-closed release gates, protected deployment environments, deterministic signed artifacts, SHA-256 checksums, OIDC publishing, and safe rollback readiness."
license: "MIT"
---

# CI/CD Release Integrity & Artifact Provenance

## When to Use
- Designing or auditing release pipelines, production promotion gates, APK/package signing, artifact checksums, and provenance.
- Ensuring shipped artifacts trace cleanly to audited commits on protected tags/main.

## When Not to Use
- Hardening PR trigger YAMLs and Action SHA pinning (use cicd-pipeline-security).
- Local pre-commit or agent hooks (use hooks-and-automation).

## Purpose
Guarantee only verified, reproducible, signed artifacts built from approved commits reach production with a tested rollback path.

## Decision Rules
- **If** Publishing a release (Play Store, npm, PyPI, GitHub Release) -> **Then** Build ONLY from protected main or signed tags inside a protected Deployment Environment with required human approval.
- **If** Shipping downloadable binaries, APKs, or bundles -> **Then** Emit verified SHA-256 checksums and cryptographic signatures directly from clean CI—never upload hand-built laptop binaries.
- **If** Handling release signing keys or publish tokens -> **Then** Prefer short-lived OIDC Trusted Publishing; isolate keystores strictly to the release environment and shred temp files in `if: always()`.
- **If** Any release quality, test, license, or secret gate fails -> **Then** Fail closed and block promotion.

## Workflow
1. 1. Lock Release Source: Restrict release builds to protected tags/main with passing checks.
2. 2. Isolate Release Secrets: Bind signing keys/OIDC strictly to protected Environment with reviewers.
3. 3. Build & Sign Cleanly: Deterministic build from lockfiles, sign artifact, emit SHA256SUMS.txt.
4. 4. Verify Before Upload: Confirm signature (`apksigner verify` / cosign) and checksums match.
5. 5. Confirm Rollback: Document exact staged-rollout halt, version revert, or package yank command.

## Output Contract
- **release_gate:**
  - Protected Source & Approval Check
  - Signing/OIDC Isolation
  - SHA-256 & Signature Proof
  - Rollback Procedure

## Failure Recovery
- **Failure:** Shipped release has critical bug or bad artifact -> **Recovery:** Halt staged rollout immediately, ship patched higher version or yank broken artifact, preserve logs, run root-cause-analysis.

## Anti-Patterns
- Uploading manually built laptop release APKs/packages.
- Using debug keys in production or sharing release secrets with PR jobs.
- Static forever-lived publish tokens when OIDC Trusted Publishing exists.

## Worked Example
- **scenario:** Android Release AAB/APK GitHub Release pipeline.
- **controls:** Triggers strictly on tag `v*` inside `production` env (human reviewer), decodes keystore to temp runner path, signs, verifies `apksigner verify`, shreds temp keystore in `if: always()`, publishes `SHA256SUMS.txt`.

## Auto-Switch Triggers (Load Next Skill When)
- If Hardening CI workflow YAMLs and PR triggers -> load `cicd-pipeline-security`
- If Auditing lockfiles and third-party package supply chain -> load `dependency-supply-chain`

## Verification Checklist
- [ ] Releases build strictly from protected branches/tags with human environment approval.
- [ ] Signing secrets/OIDC isolated from PR and non-release jobs.
- [ ] Every shipped artifact carries verified SHA-256 checksums and signatures.
- [ ] Release gates fail closed with a clear rollback procedure.
