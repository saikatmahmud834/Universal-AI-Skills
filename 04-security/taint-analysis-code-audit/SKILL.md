---
name: "taint-analysis-code-audit"
description: "Trace untrusted inputs systematically from Sources through Transformations and Sanitizers to dangerous Sinks (SQL, shell, path, SSRF, HTML, deserialization) with exact file:line proof."
license: "Apache-2.0"
---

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
