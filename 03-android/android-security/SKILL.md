---
name: "android-security"
description: "Protect Android apps against data leaks, component hijacking, insecure WebViews, cleartext traffic, secret extraction, and broken IPC using Keystore/Tink and least-privilege defaults."
license: "MIT"
---

# Android Application Security Hardening

## When to Use
- Implementing or auditing Android token storage, WebViews, deep links, Intents, Manifest components, TLS config, or release hardening.

## When Not to Use
- Backend API server auth/SQLi audits (use authentication-authorization or secure-coding).

## Purpose
Eliminate high-impact Android flaws (exposed components, insecure storage, WebView RCE/XSS, MITM, hardcoded secrets) via modern Android security defaults.

## Decision Rules
- **If** Storing auth tokens or sensitive PII locally -> **Then** Use Android Keystore + Tink (or Tink-encrypted DataStore)—avoid deprecated EncryptedSharedPreferences and NEVER use plain SharedPrefs or external storage.
- **If** Declaring any Activity, Service, Receiver, or Provider in AndroidManifest.xml -> **Then** Set android:exported='false' by default; validate all incoming Intent/URI/extras strictly when exported='true'.
- **If** Creating any PendingIntent -> **Then** Use PendingIntent.FLAG_IMMUTABLE by default; if mutable is strictly needed, require an explicit ComponentName.
- **If** Using WebView -> **Then** Disable allowFileAccess/allowContentAccess, keep JS off unless needed, enforce HTTPS origin allowlists, never expose @JavascriptInterface to untrusted pages.
- **If** Handling private API keys in Android -> **Then** Treat everything inside an APK (BuildConfig, strings.xml, .so) as public—keep real secrets on a backend server.

## Workflow
1. 1. Manifest Audit: exported=false default, deep-link validation, allowBackup/dataExtractionRules, debuggable=false.
2. 2. Storage & Logs: Keystore + Tink/encrypted DataStore; zero tokens/OTP/PII in Logcat or external storage.
3. 3. Network & WebView: cleartextTrafficPermitted=false in network_security_config.xml, zero trust-all TrustManagers, hardened WebViews.
4. 4. IPC & UI: Strict App Links/URI checks, FLAG_IMMUTABLE PendingIntents, FLAG_SECURE on PIN/OTP screens.
5. 5. Release Hygiene: R8 enabled, debug logs stripped, repo scanned for keystores/secrets.

## Output Contract
- **android_security_audit:**
  - Manifest/IPC Exposure
  - Storage/Crypto/Log Findings
  - Network/WebView Findings
  - Prioritized Fixes ([CRITICAL]/[HIGH]/[MEDIUM])

## Failure Recovery
- **Failure:** Legacy app uses deprecated EncryptedSharedPreferences -> **Recovery:** Plan tested one-time startup migration into Keystore + Tink DataStore, then securely delete legacy prefs.

## Anti-Patterns
- Custom X509TrustManager or HostnameVerifier trusting all certificates.
- Hardcoding private backend/LLM/payment API keys inside BuildConfig or strings.xml.
- Logging JWTs, OTPs, passwords, or PII in Logcat.
- Passing unvalidated deep-link URLs straight to WebView.loadUrl().

## Worked Example
- **scenario:** Hardening an exported deep-link Activity opening WebView.
- **fix:** Restricted to verified App Links HTTPS host allowlist (scheme=='https' && host=='app.example.com'), disabled allowFileAccess/allowContentAccess, blocked non-allowlisted redirects in shouldOverrideUrlLoading.

## Auto-Switch Triggers (Load Next Skill When)
- If Auditing backend token/RBAC logic -> load `authentication-authorization`
- If Protecting signing keystores and repo secrets -> load `secrets-protection`

## Verification Checklist
- [ ] Components default to exported=false; exported ones validate all Intents/URIs.
- [ ] Sensitive storage uses Keystore + Tink/encrypted DataStore with zero Logcat leaks.
- [ ] Cleartext HTTP blocked and zero trust-all TLS overrides exist.
- [ ] WebViews disable file/content access and enforce HTTPS origin allowlists.
- [ ] Zero private secrets or keystores committed in git or APK.
