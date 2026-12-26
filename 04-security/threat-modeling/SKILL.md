---
name: threat-modeling
description: Identify assets, trust boundaries, attacker capabilities, abuse cases, and security mitigations before and during system design.
---

# Threat Modeling

## 1. Define the System
- Identify system boundaries and major components.
- Map users, services, external systems, and data flows.
- Identify deployment and execution environments.
- Record assumptions and exclusions.

## 2. Identify Assets
Consider:
- Credentials and cryptographic keys.
- Personal and confidential data.
- User accounts and authorization state.
- Source code and build pipelines.
- Release artifacts.
- Critical business operations.

## 3. Identify Trust Boundaries
- Locate transitions between trusted and untrusted components.
- Identify external inputs and outputs.
- Examine client-server boundaries.
- Review privileged operations and administrative interfaces.
- Identify where data changes trust level.

## 4. Identify Threat Actors and Capabilities
Consider realistic capabilities and access:
- Unauthenticated external users.
- Authenticated but malicious users.
- Compromised dependencies or services.
- Malicious insiders.
- Compromised automation credentials.

Avoid speculative assumptions about specific individuals.

## 5. Analyze Threats
Use suitable frameworks such as STRIDE:
- Spoofing.
- Tampering.
- Repudiation.
- Information disclosure.
- Denial of service.
- Elevation of privilege.

Also consider abuse cases and business-specific threats.

## 6. Evaluate Risk
Assess:
- Likelihood.
- Impact.
- Exploit prerequisites.
- Exposure.
- Existing mitigations.
- Potential consequences to users and systems.

Explain uncertainty instead of inventing precise risk values.

## 7. Select Mitigations
- Apply least privilege.
- Validate untrusted input.
- Enforce authorization at trusted boundaries.
- Protect secrets and sensitive data.
- Add monitoring and safe failure behavior.
- Prefer established security mechanisms.

## 8. Validate Mitigations
- Create tests for important threats.
- Review whether controls actually enforce the intended boundary.
- Test failure and abuse scenarios safely.
- Reassess residual risk.

## 9. Maintain the Model
Update the threat model when architecture, dependencies, permissions, data flows, or deployment environments change.

## 10. Final Report
Document system scope, assets, trust boundaries, threats, mitigations, residual risks, and validation evidence.

## Core Rule
Model realistic threats around valuable assets and trust boundaries, then verify that mitigations actually work.
