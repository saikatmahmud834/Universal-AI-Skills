---
name: vuln-class-checklist
description: Perform structured defensive reviews across high-level vulnerability classes including injection, access control, resource boundaries, cryptography, and lifecycle exposure.
---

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
