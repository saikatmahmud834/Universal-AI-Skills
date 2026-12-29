# Universal-AI-Skills Bundle: Engineering, Android, Security & Testing (Part 7/8)

> Auto-generated copyright-safe bundle. Contains 7 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `04-security/taint-analysis-code-audit/SKILL.md`
- **License:** `Apache-2.0`
- **Attribution:** Conceptual adaptation for read-only taint-analysis code review (inspired by BitterSecurity/Decepticon, Apache-2.0)
- **Source:** https://github.com/BitterSecurity/Decepticon

# Taint Analysis Code Audit

## When to Use
When auditing source code (backend, Android/Kotlin, CLI, or AI apps) to verify whether untrusted data can reach sensitive operations without effective validation or authorization.

## 1. Enumerate Untrusted Sources
- List external entry points: HTTP params/headers/bodies, deep links, Intent extras, ContentResolver/SAF URIs, IPC boundaries, webhooks, and LLM user prompts.
- Mark third-party API responses and persisted user-generated fields as untrusted when reused in privileged contexts.

## 2. Trace Data Propagation
- Follow assignments, wrapper helpers, DTO mappers, serialization, background workers, and local caches.
- Note transformations that preserve risk (string formatting, partial filtering, lossy decoding).

## 3. Inspect Sensitive Sinks
- Review database queries, filesystem path joins, outbound HTTP clients, dynamic code/shell execution, crypto routines, WebView/HTML renderers, and privilege-bearing state changes.

## 4. Verify Boundary Controls
- Confirm allowlists, parameterized bindings, canonical path checks, authz enforcement, or context-aware encoding execute on *every* code branch reaching the sink.
- Check fail-closed behavior when validation errors or returns null/empty.

## 5. Eliminate False Positives
- Discard or downgrade findings when input is strictly constant, unreachable, gated by an unbypassable upstream check, or lacks realistic impact in context.
- Separate real control gaps from stylistic warnings.

## 6. Calibrate Severity
- Classify findings at a high level (Critical / High / Medium / Low / Informational) based on exposure, required privileges, and confidentiality/integrity/availability impact.

## Anti-Patterns & Common Mistakes
- Flagging every sink keyword via regex without tracing whether untrusted data actually reaches it.
- Treating regex blocklists or client-side checks as sufficient sanitization.
- Reporting theoretical issues without checking authorization and deployment context.

## Worked Example
During an Android review, trace `intent.getStringExtra("name")` → helper `buildTarget(baseDir, name)` → file write sink. If `buildTarget` lacks canonical root-directory verification, report a Path Boundary flaw with exact `file:line`, and fix it using filename sanitization plus `canonicalPath.startsWith(baseDir.canonicalPath)`.

## Core Rule
Trace source to sink across every branch, verify real boundary controls, eliminate false positives, and recommend minimal root-cause fixes.

---

## Skill: `04-security/threat-modeling/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Threat Modeling

## When to Use
When mapping trust boundaries, assets, attacker paths (STRIDE), abuse cases, and mitigations before coding.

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

## Anti-Patterns & Common Mistakes
- Drawing pretty diagrams with no trust boundaries or abuse cases.
- Treating threat modeling as a post-launch paperwork checkbox.

## Worked Example
Boundary: Mobile client -> Public API (untrusted). Threat: token theft/IDOR -> Control: short TTL JWT + server ownership check.

## Verification Checklist
- [ ] Scope, threat/runtime constraints, and verification method are explicit.
- [ ] High-risk failure paths, auth/edge cases, and rollback notes are covered.
- [ ] Claims distinguish inspected/tested proof from unverified assumptions.

---

## Skill: `04-security/vuln-class-checklist/SKILL.md`
- **License:** `Apache-2.0`
- **Attribution:** Conceptual adaptation for defensive vulnerability checklist reviews (inspired by BitterSecurity/Decepticon, Apache-2.0)
- **Source:** https://github.com/BitterSecurity/Decepticon

# Vulnerability Class Review Checklist

## When to Use
When conducting systematic security reviews of pull requests, new features, APIs, mobile modules, or AI agent integrations.

## 1. Injection (SQL / Command / Markup / Prompt)
- Check for untrusted strings concatenated into DB queries, shell commands, templates, WebView markup, or privileged LLM instructions.
- Mitigate with parameterized queries, avoiding shell wrappers, context-aware output encoding, and strict instruction/data separation.

## 2. Broken Access Control & Authentication
- Check for missing per-resource ownership checks, client-only authorization, overly broad exported interfaces, or stale session tokens.
- Mitigate with boundary-level authz on every sensitive action, least privilege, session revocation on logout/wipe, and device/MFA gating where needed.

## 3. Resource & Path Boundaries (SSRF / Traversal)
- Check for unvalidated outbound URLs, unsafe redirects, or raw filenames joined onto storage paths and multipart headers.
- Mitigate with HTTPS + host allowlists, strict redirect rules, path canonicalization inside a fixed base directory, and CRLF/control-char stripping.

## 4. Cryptography & Data Handling
- Check for unauthenticated encryption, reused nonces/IVs, weak KDF settings, committed secrets, or unsafe deserialization.
- Mitigate with AEAD (e.g., AES-GCM) using unique nonces, strong salted KDFs, platform keystores, CI secret scanning, and strict schema validation.

## 5. Sensitive Data & Lifecycle Exposure
- Check for plaintext temp artifacts left on disk, secrets written to logs/analytics, or private scopes leaking into shared views/caches.
- Mitigate with streaming crypto where feasible, guaranteed cleanup in `finally`/teardown hooks, isolated vault queries, and minimal release logging.

## Anti-Patterns & Common Mistakes
- Relying on a generic checklist without inspecting actual repository trust boundaries and runtime platforms.
- Fixing one endpoint while leaving sibling helpers with the same insecure pattern.

## Worked Example
While reviewing a temporary file-share helper, verify three controls: (1) filename strips `\r\n"` to prevent header injection, (2) returned URL passes `https://` + valid host validation, and (3) temporary decrypted file is deleted inside `finally` and UI teardown.

## Core Rule
Audit the highest-impact parent vulnerability classes systematically, verify real mitigations in code, and close sister gaps consistently.

---

## Skill: `04-security/vulnerability-assessment/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Vulnerability Assessment

## When to Use
When triaging CVEs/findings by real exploitability, exposure, asset criticality, and remediation priority.

## 1. Authorization and Scope
- Assess only systems within the user's authorized scope.
- Identify assets, environments, and exclusions.
- Avoid destructive or disruptive testing.
- Protect personal data and confidential information.

## 2. Asset and Attack Surface Review
- Inventory exposed interfaces and components.
- Identify dependencies and external services.
- Review authentication, authorization, storage, and network boundaries.
- Identify sensitive data and privileged operations.

## 3. Vulnerability Discovery
- Review source code and configuration.
- Use appropriate static and dependency scanners.
- Inspect platform permissions and exposed services.
- Review relevant security advisories.
- Record evidence without exposing secrets.

## 4. Validate Findings
- Reproduce suspected issues safely where authorized.
- Distinguish confirmed vulnerabilities from scanner warnings.
- Identify affected versions and configurations.
- Determine realistic exploitability and impact.
- Do not claim a vulnerability is confirmed without sufficient evidence.

## 5. Risk Prioritization
Evaluate:
- Potential confidentiality impact.
- Potential integrity impact.
- Potential availability impact.
- Exploitability and attack prerequisites.
- Exposure and affected users.
- Existing mitigations.

Use a recognized severity framework such as CVSS when appropriate. Explain contextual adjustments.

## 6. Remediation
- Prioritize critical and high-risk verified issues.
- Apply the smallest effective correction.
- Preserve unrelated working functionality.
- Avoid disabling security checks or features to hide findings.
- Coordinate disruptive changes with the system owner.

## Anti-Patterns & Common Mistakes
- Panicking over raw CVSS scores while ignoring reachability.
- Claiming 'fixed' without verifying patched version + repro test.

## Worked Example
Triage: Critical RCE on public endpoint = P0 patch now; low CVE in dev-only unused test helper = P3 tracked upgrade.

## 7. Verification
- Re-test the original vulnerability.
- Run relevant regression tests.
- Confirm the correction does not create new weaknesses.
- Document remaining exposure and limitations.

## 8. Reporting
For each finding include:
- Identifier and title.
- Affected component and version.
- Severity and rationale.
- Evidence and impact.
- Recommended remediation.
- Verification status.
- Remaining uncertainty.

Never include working credentials or sensitive personal data in reports.

## Core Rule
Assess within authorization, validate before classifying, prioritize by evidence, and verify remediation.

---

## Skill: `05-testing/api-testing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# API Testing

## When to Use
When testing REST/GraphQL endpoints for status codes, schemas, authz, edge inputs, and error contracts.

## 1. Understand the Contract
- Inspect API documentation and schemas.
- Identify methods, paths, parameters, headers, and response formats.
- Understand authentication and authorization requirements.
- Identify versioning and compatibility expectations.

## 2. Positive Testing
- Verify valid requests.
- Check response status codes and schemas.
- Validate returned data and side effects.
- Confirm expected persistence and state transitions.

## 3. Negative Testing
- Test missing and malformed parameters.
- Test invalid data types and boundary values.
- Test unsupported methods and content types.
- Verify consistent and safe error responses.
- Ensure internal secrets and stack traces are not exposed.

## 4. Authentication and Authorization
- Test missing, invalid, expired, and revoked credentials.
- Verify role and resource ownership restrictions.
- Test unauthorized access to protected operations.
- Confirm authorization is enforced by the trusted service.

## 5. Security Testing
- Test input validation and injection defenses.
- Check rate limiting and abuse controls.
- Validate redirect and URL handling.
- Ensure sensitive fields are not leaked.
- Never use real credentials in test fixtures.

## 6. Reliability
- Test timeouts and unavailable services.
- Verify retry and idempotency behavior.
- Test duplicate requests where relevant.
- Check pagination and large responses.
- Verify appropriate error handling for partial failures.

## 7. Compatibility
- Validate documented API versions.
- Check backward compatibility for existing clients.
- Review schema changes.
- Verify serialization and date/time formats.
- Do not silently break established contracts.

## 8. Automation
- Use repeatable test collections or contract tests.
- Keep environments and test data isolated.
- Avoid arbitrary sleeps.
- Store test credentials securely.
- Redact tokens and personal information from logs.

## 9. Diagnosis and Repair
- Locate the failing request-response boundary.
- Separate server defects, client defects, and environment issues.
- Fix only the verified cause.
- Preserve unrelated code and API behavior.

## 10. Reporting
Record endpoint, scenario, expected response, actual response, evidence, security impact, and verification status.

## Core Rule
Test API contracts, access boundaries, errors, and compatibility with repeatable requests and evidence.

## Anti-Patterns & Common Mistakes
- Testing only HTTP 200 happy paths.
- Skipping negative authz, pagination, and rate-limit cases.

## Worked Example
Assert `POST /orders` without auth -> `401`; with user A token on user B ID -> `403/404`; invalid qty `-1` -> `400` + schema check.

## Verification Checklist
- [ ] Scope, inputs, and pass/fail criteria are explicit.
- [ ] Edge cases and failure paths are verified.
- [ ] Output/test evidence is reported honestly (never claim unrun checks passed).

---

## Skill: `05-testing/end-to-end-testing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# End-to-End Testing

## When to Use
When verifying critical user journeys across UI, API, and DB in a browser/device harness.

## 1. Objective
Verify that complete user workflows behave as expected from entry point to final outcome.

## 2. Define User Journeys
- Identify critical user workflows.
- Define expected starting conditions and final states.
- Include important success and failure paths.
- Prioritize workflows based on user impact.

## 3. Environment Preparation
- Use dedicated test environments.
- Use synthetic accounts and data.
- Control external dependencies where possible.
- Avoid production credentials and personal data.
- Ensure test environments can be reset safely.

## 4. Test Execution
- Exercise workflows through realistic interfaces.
- Verify visible state and persisted outcomes.
- Validate navigation and transitions.
- Check loading, empty, error, and success states.
- Verify permissions and authentication boundaries.

## 5. Reliability
- Avoid arbitrary timing delays.
- Prefer explicit state and condition waits.
- Make test setup and cleanup repeatable.
- Prevent tests from depending on execution order.
- Handle external service instability explicitly.

## 6. Coverage
Prioritize:
- Registration and authentication.
- Critical transactions.
- Data creation and retrieval.
- File upload and download.
- Background processing.
- Recovery and cancellation.
- Logout and access revocation.

Use only workflows relevant to the application.

## 7. Failure Diagnosis
- Identify the first failed user action or assertion.
- Capture safe diagnostic logs and screenshots where useful.
- Trace the failure across application and service boundaries.
- Separate environment failures from product defects.

## 8. Safe Repair
- Fix only the verified defect.
- Preserve unrelated working functionality.
- Do not weaken user-journey assertions to force a pass.
- Re-run the original scenario after correction.

## Anti-Patterns & Common Mistakes
- Hard `sleep(5000)` waits causing flaky CI runs.
- Duplicating 100 unit checks as slow brittle E2E specs.

## Worked Example
Flow: signup -> add item -> mock payment success -> verify order row + confirmation email state; use `data-testid` selectors.

## 9. Verification Report
Record test environment, user journey, steps, expected and actual results, evidence, and unresolved limitations.

## Core Rule
Validate complete user-visible workflows, not just isolated functions, and report only observed outcomes.

---

## Skill: `05-testing/integration-testing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Integration Testing

## When to Use
When verifying real boundaries across services, repositories, queues, migrations, and DB constraints.

## 1. Objective
Find defects at boundaries between components that isolated unit tests cannot detect.

## 2. Identify Integration Boundaries
- Map the components involved.
- Identify databases, APIs, message queues, storage, and platform services.
- Understand data formats and interface contracts.
- Identify configuration and environment dependencies.

## 3. Test Environment
- Use controlled test infrastructure.
- Isolate test databases and external resources.
- Avoid production credentials and user data.
- Keep test configuration reproducible.
- Document required services and setup.

## 4. Integration Scenarios
Test:
- Successful communication between components.
- Invalid and unexpected responses.
- Timeouts and connection failures.
- Partial failures and retries.
- Transaction consistency.
- Duplicate and out-of-order events where relevant.

## 5. Data Integrity
- Verify persisted data and relationships.
- Check transaction boundaries.
- Confirm serialization and deserialization.
- Test migration and schema compatibility.
- Clean up temporary test data safely.

## 6. External Services
- Use provider sandboxes or controlled test doubles where practical.
- Verify request and response contracts.
- Test rate limits and unavailable services.
- Avoid uncontrolled calls to production systems.

## 7. Reliability
- Test cancellation and resource cleanup.
- Verify retry behavior is bounded.
- Check duplicate processing and idempotency.
- Ensure failures do not silently corrupt data.

## 8. Diagnosis
- Locate the first broken component boundary.
- Inspect request, response, and state transitions.
- Separate configuration failures from application defects.
- Apply minimal corrections.

## Anti-Patterns & Common Mistakes
- Mocking the very database/adapter you claim to integrate.
- Shared mutable test DB state leaking order-dependent flakes.

## Worked Example
Test `OrderRepo.create()` against real temp Postgres/SQLite container verifying unique constraint rollback & transaction atomicity.

## 9. Verification
- Run focused integration tests.
- Run relevant unit and regression tests.
- Record environment and service versions.
- Report unavailable external dependencies honestly.

## Core Rule
Verify real component interactions, data integrity, and failure handling in a controlled environment.
