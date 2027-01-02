# Universal-AI-Skills Bundle: Engineering, Android, Security & Testing (Part 6/8)

> Auto-generated copyright-safe bundle. Contains 6 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `04-security/purple-team-detection/SKILL.md`
- **License:** `Apache-2.0`
- **Attribution:** Conceptual adaptation for defensive detection engineering (inspired by BitterSecurity/Decepticon, Apache-2.0)
- **Source:** https://github.com/BitterSecurity/Decepticon

# Purple-Team Detection Engineering & Validation

## When to Use
- Converting a confirmed vulnerability, audit finding, or past incident into durable runtime monitoring and alerts.
- Validating that security logs and alerts fire accurately on attacks with minimal false-positive fatigue.

## When Not to Use
- Unauthorized offensive attacks or noisy testing against live production (verify scope via authorized-scope-evidence).

## Purpose
Close the loop between fixing flaws and detecting future abuse via behavior-based, validated, low-noise telemetry and responder playbooks.

## Decision Rules
- **If** Authoring a detection rule -> **Then** Target invariant attacker BEHAVIOR (e.g., high 403 ratio across distinct object IDs by one actor) rather than brittle single IPs or PoC regex strings.
- **If** Adding security telemetry logs -> **Then** Log actor ID, resource ID, action, allow/deny outcome, and correlation ID—NEVER log passwords, JWTs, API keys, or PII.
- **If** Shipping any new alert -> **Then** Validate BOTH a safe synthetic positive test AND a realistic benign traffic test before enabling pages.
- **If** Alert lacks a clear responder action -> **Then** Attach a 3-line triage/containment playbook first or downgrade to dashboard telemetry.

## Workflow
1. 1. Define Threat Behavior: Capture exact observable invariant of the abuse class.
2. 2. Verify Telemetry: Confirm redacted structured security logs carry actor, action, target, decision, request ID.
3. 3. Write Rule: Clear query, correlation window, threshold, and severity.
4. 4. Validate Safely: Run non-destructive synthetic positive trigger + benign check.
5. 5. Attach Playbook: Document exact verification query and containment step.

## Output Contract
- **detection_spec:**
  - Behavior Invariant
  - Redacted Telemetry Schema
  - Rule/Threshold Query
  - Positive + Benign Validation Proof
  - Triage Playbook

## Failure Recovery
- **Failure:** Alert causes false-positive fatigue -> **Recovery:** Switch to shadow mode, inspect benign triggers, tighten behavioral correlation (distinct-resource + auth state), and re-verify.

## Anti-Patterns
- Brittle signature alerts tied to one User-Agent, IP, or sample PoC string.
- Logging raw Authorization headers or passwords for monitoring.
- Shipping untested alerts or paging without a triage playbook.

## Worked Example
- **scenario:** Detecting IDOR object enumeration on `/api/invoices/{id}`.
- **rule:** Alert [MEDIUM] when 1 `actor_id` hits >=15 distinct `target_id` 403 denials in 5 min (telemetry excludes tokens/PII). Validated with synthetic 16-hit sweep (fires <60s) vs benign single 403 (0 alerts).

## Auto-Switch Triggers (Load Next Skill When)
- If Confirming authorization scope and redaction rules -> load `authorized-scope-evidence`
- If Executing live containment when an alert fires -> load `incident-response`

## Verification Checklist
- [ ] Rule targets invariant attacker behavior (not brittle single strings/IPs).
- [ ] Logs contain correlation fields and zero secrets/PII.
- [ ] Both positive trigger and benign false-positive checks validated safely.
- [ ] Actionable triage & containment playbook attached.

---

## Skill: `04-security/secrets-protection/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Secrets Protection & Credential Lifecycle

## When to Use
- Designing or auditing storage, injection, scanning, and rotation of API keys, DB passwords, JWT secrets, OAuth keys, or signing keystores.
- Responding to or preventing credential exposure.

## When Not to Use
- User personal data/PII retention and consent policies (use privacy-data-protection).

## Purpose
Ensure zero live credentials ever enter git, client binaries, logs, or AI prompts—and every secret is least-privilege, rotatable without downtime, and fast to revoke.

## Decision Rules
- **If** A mobile APK or web SPA needs a paid/privileged third-party API -> **Then** NEVER embed the private API key in client binaries—proxy through a backend or issue short-lived scoped tokens.
- **If** Authenticating CI/cloud services -> **Then** Prefer short-lived OIDC federation over static long-lived keys whenever supported.
- **If** Storing local dev secrets -> **Then** Keep real values strictly in gitignored `.env`/OS keychain; commit only `.env.example` with obvious non-secret placeholders.
- **If** Rotating a live secret with zero downtime -> **Then** Use dual-key overlap: add Key B -> migrate consumers to B -> verify zero traffic on A -> revoke A.
- **If** A live secret is exposed in git, logs, or chat -> **Then** Revoke and rotate IMMEDIATELY first—never assume deleting the line suffices.

## Workflow
1. 1. Eliminate Static Secrets: Prefer OIDC/IAM roles; narrow remaining keys to minimal scopes & TTL.
2. 2. Isolate Storage: Dedicated secret manager / protected CI env / Android Keystore+Tink.
3. 3. Automate Scanning: Pre-commit + CI gitleaks + log redaction.
4. 4. Verify Rotation: Confirm dual-key rotation and emergency revoke runbooks.
5. 5. Audit Exclusions: Verify `.env*`, `*.pem`, `*.key`, `*.keystore`, `google-services.json` are gitignored.

## Output Contract
- **secrets_audit:**
  - Secret Inventory (Name | Scope | Storage | Rotation — ZERO real values)
  - Leak Vectors Checked
  - Remediation & Rotation Plan

## Failure Recovery
- **Failure:** Scanner flags a synthetic test dummy string -> **Recovery:** Replace with obvious dummy (`test-dummy-not-a-secret`) or narrow path+rule allowlist—never disable secret scanning globally.

## Anti-Patterns
- Committing `.env`, `.keystore`, or service-account JSON keys to git.
- Reusing one wildcard admin key across dev, staging, and production.
- Printing `env` or config objects in CI logs or AI chat prompts.

## Worked Example
- **scenario:** Zero-downtime rotation of webhook HMAC secret.
- **steps:** Add `WEBHOOK_SECRET_NEXT` -> verify against EITHER current or next (constant-time) -> switch sender to `NEXT` -> confirm 0 traffic on `CURRENT` -> delete `CURRENT`.

## Auto-Switch Triggers (Load Next Skill When)
- If Hardening git .gitignore, branch protection, and history cleanup -> load `git-repository-security`
- If Handling an active production key leak -> load `incident-response`

## Verification Checklist
- [ ] Zero live secrets exist in source, git, client binaries, CI logs, or chat.
- [ ] Least-privilege scopes, external secret stores/OIDC, and `.env.example` used.
- [ ] Pre-commit and CI gitleaks pass cleanly.
- [ ] Rotation/revocation path documented for every critical credential.

---

## Skill: `04-security/secure-coding/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Secure Coding & Trust-Boundary Defense

## When to Use
- Writing or auditing code handling untrusted inputs, SQL, OS commands, file paths, outbound URLs, HTML templates, or deserialization.
- Fixing injection, XSS, SSRF, path traversal, or unsafe deserialization.

## When Not to Use
- Pre-code architecture threat modeling (use threat-modeling) or CI YAML audits (use cicd-pipeline-security).

## Purpose
Eliminate entire classes of injection, traversal, XSS, SSRF, and unsafe-default bugs directly at code boundaries.

## Decision Rules
- **If** Constructing SQL/NoSQL/LDAP queries with user data -> **Then** ALWAYS use parameterized queries/bound placeholders—NEVER string interpolation or concatenation.
- **If** Invoking an OS CLI tool (git, ffmpeg, imagemagick) -> **Then** Pass explicit argv array (`shell=False`) and validate inputs—NEVER pass user data to `shell=True` or `eval`/`exec`.
- **If** Resolving user filenames or archive entries on disk -> **Then** Resolve canonical `Path.resolve()` and enforce `target.is_relative_to(base)`—reject `..` and symlink escapes.
- **If** Fetching user-supplied URLs server-side (SSRF) -> **Then** Enforce HTTPS, domain allowlists where possible, block private/loopback/metadata IPs (127/8, 10/8, 169.254.169.254, ::1), and re-check redirects.
- **If** Deserializing untrusted data -> **Then** Use strict JSON or `yaml.safe_load()`—NEVER `pickle`, unsafe `yaml.load()`, or Java native deserialization.

## Workflow
1. 1. Mark Trust Boundaries: HTTP params, headers, files, deep links, webhooks, external LLM/MCP outputs.
2. 2. Validate Strictly: Type, length, range, allowlists; reject unknown fields (block mass assignment).
3. 3. Use Safe Sinks Only: Parameterized SQL, auto-escaping templates, `shell=False` argv, canonical path confinement, SSRF IP checks, safe parsers.
4. 4. Fail Closed: Generic client errors with zero stack-trace/SQL leaks.
5. 5. Negative Tests: Prove payloads (`../etc/passwd`, `' OR 1=1--`, `<script>`, `169.254.169.254`) are rejected cleanly.

## Output Contract
- **secure_code_guarantees:**
  - Boundary Allowlist Validation
  - Safe Sinks Across SQL/Exec/Path/SSRF/HTML/Parsers
  - Fail-Closed Generic Errors
  - Negative Attack Unit Tests

## Failure Recovery
- **Failure:** Dynamic SQL column name needed for ORDER BY -> **Recovery:** Map input through a strict hardcoded allowlist dict (`{'date': 'created_at', 'name': 'title'}`) and reject anything unmapped.

## Anti-Patterns
- String-formatted SQL or `shell=True` with untrusted inputs.
- Naive blocklists (`replace('../','')`) instead of canonical `resolve().is_relative_to(base)`.
- Using `yaml.load()`, `pickle.loads()`, `eval()`, or raw `innerHTML` on untrusted data.

## Worked Example
- **scenario:** Safe file export path confinement in Python.
- **code:** base = Path('/srv/exports').resolve(); target = (base / fname).resolve(); assert target.is_relative_to(base) and target.is_file() — unit tests reject '../../etc/passwd' and symlinks.

## Auto-Switch Triggers (Load Next Skill When)
- If Tracing untrusted sources to dangerous sinks -> load `taint-analysis-code-audit`
- If Running broad 7-class vulnerability sweep -> load `vuln-class-checklist`

## Verification Checklist
- [ ] All untrusted inputs validated with strict schemas/allowlists at boundaries.
- [ ] Zero string-concat SQL, `shell=True` with user data, or unsafe deserializers.
- [ ] Canonical path confinement and SSRF protections enforced where applicable.
- [ ] Errors fail closed with zero internal stack leaks; negative tests pass.

---

## Skill: `04-security/security-audit-compliance/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Security Audit & Compliance Control Mapping

## When to Use
- Preparing for a security review, customer questionnaire, pre-release compliance check, or internal control gap audit.
- Mapping actual enforced technical controls (auth, encryption, CI gates, logs) to verifiable evidence.

## When Not to Use
- Line-by-line taint hunting (use taint-analysis-code-audit) or active breach response (use incident-response).

## Purpose
Replace checkbox compliance theater with evidence-backed control verification separating enforced protections from unverified claims or gaps.

## Decision Rules
- **If** Grading any security control -> **Then** Classify strictly as [VERIFIED ENFORCED] (live config/code/CI proof), [PARTIAL/MANUAL], [GAP], or [NOT CHECKED]—never mark PASS from verbal claims.
- **If** Auditing a small team or indie app -> **Then** Prioritize high-leverage technical controls first (MFA, least-privilege IAM, secret scanning, TLS/encryption, backups, audit logs).
- **If** Collecting evidence from configs/logs -> **Then** Record config paths and dates while redacting all real secrets and customer PII.
- **If** User asks for formal legal certification -> **Then** Provide technical readiness/gap mapping honestly and state clearly that formal SOC2/GDPR/HIPAA sign-off requires qualified legal counsel or accredited auditors.

## Workflow
1. 1. Lock Scope & Baseline (OWASP ASVS / CIS / Privacy / Internal Policy).
2. 2. Collect Primary Evidence from live code, CI YAMLs, IAM/branch settings, encryption, and retention jobs.
3. 3. Score Every Control Honestly with evidence pointers.
4. 4. Prioritize Gaps into Immediate (0-7d), Short-term (30d), and Planned.
5. 5. Re-Verify Closed Gaps with fresh post-fix proof.

## Output Contract
- **audit_matrix:**
  - Scope, Baseline & Date
  - Control Matrix (ID | Status | Primary Evidence | Gap)
  - Prioritized Remediation Plan
  - Unchecked Areas & Disclaimers

## Failure Recovery
- **Failure:** No primary config/log proof exists for a claimed control -> **Recovery:** Tag as [UNVERIFIED / EVIDENCE MISSING] rather than PASS and list exact proof needed.

## Anti-Patterns
- Marking controls Compliant from written policy docs without verifying technical enforcement.
- Claiming formal legal certification from an internal self-audit.
- Dumping live credentials or PII into audit bundles.

## Worked Example
- **scenario:** Pre-release baseline audit for mobile + API repo.
- **matrix:** CTRL-01 Secret Scan -> [VERIFIED ENFORCED] (quality.yml gitleaks) | CTRL-02 Main Protection -> [NOT CHECKED] | CTRL-03 PII Log Redaction -> [GAP] (orders.py:88 logs raw body).

## Auto-Switch Triggers (Load Next Skill When)
- If Confirming authorization scope and redaction rules -> load `authorized-scope-evidence`
- If Auditing PII minimization and retention TTLs -> load `privacy-data-protection`

## Verification Checklist
- [ ] Every control backed by primary proof or honestly tagged NOT CHECKED / GAP.
- [ ] Technical readiness separated clearly from formal legal certification.
- [ ] Zero live secrets or PII in evidence artifacts.
- [ ] Gaps prioritized by real risk with concrete verification checks.

---

## Skill: `04-security/taint-analysis-code-audit/SKILL.md`
- **License:** `Apache-2.0`
- **Attribution:** Conceptual adaptation for read-only taint-analysis code review (inspired by BitterSecurity/Decepticon, Apache-2.0)
- **Source:** https://github.com/BitterSecurity/Decepticon

# Taint Analysis & Source-to-Sink Code Audit

## When to Use
- Auditing source code for SQLi, Command Injection, SSTI, XSS, Path Traversal, SSRF, Open Redirect, or Unsafe Deserialization.
- Verifying whether a SAST scanner alert is genuinely reachable from untrusted input.

## When Not to Use
- Pre-code architecture threat modeling (use threat-modeling) or pure authz logic audits (use authentication-authorization).

## Purpose
Prove or disprove real exploitability surgically by tracing exact Source -> Hop -> Sanitizer -> Sink data flows directly in code.

## Decision Rules
- **If** Starting a taint audit -> **Then** Work BOTH directions: enumerate dangerous Sinks first (`execute`, `subprocess`, `open/Path`, `requests/fetch`, `innerHTML`, `yaml.load`, `pickle`), then trace backward to untrusted Sources.
- **If** A sanitizer or validator exists on the path -> **Then** Verify exact sink context match (HTML escaping does NOT stop SQLi; naive `replace('../','')` is bypassed by `....//`; unanchored regexes fail).
- **If** Data enters via DB columns, webhooks, uploaded archive entries, deep links, or external API/MCP outputs -> **Then** Treat it as SECOND-ORDER untrusted taint unless strictly validated or confined at the sink.
- **If** Sink is reached only by hardcoded constants with zero external input -> **Then** Classify as Not Reachable / Defense-in-Depth—do not inflate into a Critical finding.

## Workflow
1. 1. Enumerate Sinks: SQL, OS exec, file/archive paths, outbound HTTP/SSRF, HTML/templates, deserializers.
2. 2. Enumerate Sources: HTTP params/headers/body, deep links, uploads, webhooks, external tool outputs.
3. 3. Trace Exact Hops: Record file:line across variable assignments and helper functions.
4. 4. Inspect Controls: Verify parameterized queries, argv arrays, canonical confinement, or strict allowlists break taint.
5. 5. Report & Fix: Output Source->Sink chain, confirmed vs static tag, safe-sink fix, and negative unit test.

## Output Contract
- **taint_trace:**
  - Sink Class & file:line
  - Source Entry file:line
  - Propagation Hops
  - Sanitizer Gap Analysis
  - Safe-Sink Fix + Negative Test

## Failure Recovery
- **Failure:** Dynamic dispatch or DI hides an intermediate hop -> **Recovery:** Inspect framework routing/DI config directly, confirm via unit test, and tag any unresolved branch [Inferred].

## Anti-Patterns
- Marking a sink Critical without proving any untrusted Source reaches it.
- Trusting one sanitizer across mismatched contexts or proposing brittle regex blocklists.
- Ignoring second-order taint from ZIP filenames, webhooks, or DB records.

## Worked Example
- **scenario:** Command injection in an FFmpeg render helper.
- **trace:** Source: query param `title` (render.py:24) -> Sink: `os.system(f'ffmpeg ... title={title}')` (ffmpeg.py:19). Fix: `subprocess.run(['ffmpeg', ..., f'title={safe_title}'], shell=False)` + strict allowlist.

## Auto-Switch Triggers (Load Next Skill When)
- If Applying safe-sink coding patterns to fix confirmed flows -> load `secure-coding`
- If Checking remaining parent vulnerability classes -> load `vuln-class-checklist`

## Verification Checklist
- [ ] Both untrusted Sources (including second-order) and high-risk Sinks were mapped.
- [ ] Every finding shows an exact file:line Source -> Sink trace.
- [ ] Sanitizers checked for sink-context match and bypass resistance.
- [ ] Fixes use structural safe sinks rather than brittle blocklists.

---

## Skill: `04-security/threat-modeling/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Practical Threat Modeling (DFD + STRIDE)

## When to Use
- Before building a new feature, auth flow, payment/export pipeline, AI agent/MCP integration, or external API.
- Whenever a major architecture change introduces new trust boundaries, storage, or untrusted inputs.

## When Not to Use
- Patching a localized already-confirmed code bug (use surgical-code-repair or secure-coding).

## Purpose
Catch costly architectural security flaws on paper in 20 minutes instead of discovering them after launch as breaches or rewrites.

## Decision Rules
- **If** Starting a threat model -> **Then** Answer the 4 questions in order: (1) What are we building? (DFD + Assets + Boundaries), (2) What can go wrong? (STRIDE + Abuse), (3) What are we doing about it? (Mitigations + Tests), (4) Did we verify controls?
- **If** Data crosses a trust boundary (Browser->API, DeepLink->Android, LLM->Tool, Fork PR->CI) -> **Then** Concentrate 80% of analysis on boundary crossings rather than trusted internal memory.
- **If** Prioritizing threats -> **Then** Rank by Impact x Exposure; every High/Critical threat MUST have a concrete technical control or explicit risk-acceptance owner.
- **If** System uses AI agents, MCP servers, or external web/user text -> **Then** Model Indirect Prompt Injection, tool-privilege escalation, and untrusted output execution as first-class threats.

## Workflow
1. 1. Map Assets & Actors: Crown jewels (PII, tokens, keys, funds, integrity) and realistic attackers.
2. 2. Build Compact DFD & Trust Boundaries: Entry Points -> Processes -> Stores -> External Calls.
3. 3. Apply STRIDE at Every Boundary: Spoofing, Tampering, Repudiation, Info Disclosure, DoS, Elevation of Privilege (+ Business Logic / Prompt Injection).
4. 4. Assign Concrete Mitigations + Abuse-Case Tests per High/Medium threat.
5. 5. Store alongside design/ADR and revisit whenever a new boundary appears.

## Output Contract
- **threat_model_brief:**
  - Assets & Trust Boundaries (compact DFD)
  - STRIDE Threat Table (ID | Boundary | Threat | Severity | Mitigation | Verify Test)
  - Accepted Residual Risks

## Failure Recovery
- **Failure:** Threat list balloons into 50 unrealistic theoretical scenarios -> **Recovery:** Trim strictly to realistic attacker capabilities for the system's actual exposure so the top 5-8 real risks get mitigated.

## Anti-Patterns
- Drawing architecture boxes with zero explicit trust boundaries.
- Listing vague threats ('hacker attacks') and vague fixes ('use good security').
- Ignoring authenticated horizontal escalation (IDOR) or malicious PR forks in CI.

## Worked Example
- **scenario:** Threat model for an AI agent connected to GitHub + DB MCP servers.
- **threats:** [CRITICAL] Indirect Prompt Injection via issue comment triggering DB writes -> Mitigation: read-only DB token + human confirmation gate on writes. [HIGH] `.env` exfiltration -> Mitigation: PreToolUse secret guard hook + Gitleaks CI.

## Auto-Switch Triggers (Load Next Skill When)
- If Designing underlying module boundaries -> load `architecture`
- If Translating threats into runtime detection alerts -> load `purple-team-detection`

## Verification Checklist
- [ ] Assets, actors, data flows, and explicit trust boundaries mapped.
- [ ] All 6 STRIDE categories (plus business logic / prompt injection where relevant) checked at boundaries.
- [ ] Every High/Critical threat paired with a concrete control and test.
- [ ] Residual accepted risks documented transparently.
