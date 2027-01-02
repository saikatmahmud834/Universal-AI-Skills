---
name: "secure-coding"
description: "Write exploit-resistant code across languages using allowlist validation, parameterized SQL, safe process/path/URL handling, safe serialization, and fail-closed defaults."
license: "MIT"
---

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
