# Universal-AI-Skills Bundle: Engineering, Android, Security & Testing (Part 3/8)

> Auto-generated copyright-safe bundle. Contains 6 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `02-engineering/surgical-code-repair/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Surgical Minimal-Diff Code Repair

## When to Use
- Hotfixes, regressions, or repairs in fragile/legacy/production code where wide refactors carry high risk.
- When minimal blast radius and clean instant reversibility are top priorities.

## When Not to Use
- Structural cleanup with no active defect (use refactoring).
- Greenfield feature architecture (use architecture or superpowers).

## Purpose
Repair confirmed bugs cleanly and reversibly with minimal lines changed, zero collateral noise, and proof that neighbors remain unbroken.

## Decision Rules
- **If** Root cause is NOT yet verified with primary evidence -> **Then** STOP—load debugging or root-cause-analysis first.
- **If** Messy unrelated code sits next to the bug -> **Then** Leave unrelated lines untouched—zero drive-by formatting or renames.
- **If** Fix touches a shared utility called by multiple modules -> **Then** Audit ALL callers before editing so fixing Caller A never breaks Caller B.
- **If** Patch exceeds ~40 lines or touches schemas -> **Then** Pause and confirm—it is no longer a simple surgical patch.

## Workflow
1. 1. Confirm Exact Fault: Read failing lines, broken invariant, and all direct callers.
2. 2. Lock Reproduction: Run tightest failing test proving the bug.
3. 3. Apply Minimal Patch: Edit only lines strictly needed, matching surrounding style.
4. 4. Verify Target & Neighbors: Run new regression test + sibling tests.
5. 5. Line-by-Line Diff Audit: Confirm every changed line is essential and cleanly reversible.

## Output Contract
- **repair_summary:**
  - Confirmed Fault (file:line)
  - Minimal Diff Rationale
  - Regression & Neighbor Test Results

## Failure Recovery
- **Failure:** Minimal edit breaks another caller's contract -> **Recovery:** Revert shared-helper change; guard at the true boundary or escalate to planned multi-file fix.

## Anti-Patterns
- Reformatting whole files or renaming unrelated variables during a hotfix.
- Slapping on a catch-all try/catch that swallows errors instead of restoring the invariant.
- Modifying shared helpers without checking callers.

## Worked Example
- **scenario:** NullPointerException in DiscountCalc.kt when promoCode is null.
- **repair:** Added failing testNullPromoCodeReturnsZero() -> 1-line guard `val code = promoCode?.trim().orEmpty(); if (code.isEmpty()) return Money.ZERO` -> 2 lines changed, 18/18 tests PASS.

## Auto-Switch Triggers (Load Next Skill When)
- If Fault location is still unknown -> load `debugging`
- If Repair reveals deeper debt needing separate cleanup -> load `refactoring`
- If Final pre-commit proof check -> load `verification`

## Verification Checklist
- [ ] Exact fault and all direct callers verified before patching.
- [ ] Zero unrelated formatting, refactors, or debug prints in diff.
- [ ] Regression test proves fix and neighbor tests remain green.
- [ ] Patch is cleanly reversible in one revert.

---

## Skill: `02-engineering/tdd/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Test-Driven Development (Red-Green-Refactor)

## When to Use
- Implementing business logic, parsers, state machines, APIs, or fixing any reproducible bug.
- Whenever high confidence and zero untested boundary cases matter.

## When Not to Use
- Throwaway exploratory spikes (convert proven logic to TDD before merge).

## Purpose
Ensure every behavior is verified before production code exists, preventing hollow tests, overengineering, and regressions.

## Decision Rules
- **If** Building a new behavior or fixing a bug -> **Then** Write the smallest failing test FIRST and confirm it fails for the EXPECTED behavioral reason (not a typo/compile error).
- **If** Test passes before writing production code -> **Then** STOP—fix the test so it genuinely reproduces the missing behavior.
- **If** Test needs 5 mocks of private internals -> **Then** Refactor design to inject clean interfaces/pure functions and test observable input->output with fakes.
- **If** In Refactor phase -> **Then** Clean duplication/naming ONLY while tests stay green—never add untested behavior.

## Workflow
1. 1. List Cases: Happy path, boundaries (0, empty, max), invalid inputs, errors.
2. 2. RED: Write ONE failing test -> run -> verify expected failure reason.
3. 3. GREEN: Write simplest code to pass -> run -> PASS.
4. 4. REFACTOR: Clean production + test code while green.
5. 5. Repeat one small case at a time.

## Output Contract
- **tdd_evidence:**
  - Behavior Case List
  - Confirmed RED -> GREEN Proof
  - Clean Refactored Suite

## Failure Recovery
- **Failure:** Legacy code is too coupled to unit-test directly -> **Recovery:** Add characterization test at nearest seam, extract pure core, then run strict TDD on core.

## Anti-Patterns
- Writing production code first and adding weak tests that never failed.
- Asserting private method call counts instead of observable outcomes.
- Leaving uninjected clocks, randoms, or real network calls in unit tests.

## Worked Example
- **scenario:** TDD for RFC-4180 CSV escaping with Bangla UTF-8.
- **cycle:** RED: testEscapesQuotes('a"b') failed -> GREEN: quote doubling + wrapping -> RED/GREEN: Bangla UTF-8 test -> REFACTOR: extracted pure needsQuoting() -> 6/6 PASS.

## Auto-Switch Triggers (Load Next Skill When)
- If Structuring unit test suites cleanly -> load `unit-testing`
- If Writing Android Coroutines/Compose/Room tests -> load `android-testing`

## Verification Checklist
- [ ] Every behavior/fix started with a verified RED failure for the right reason.
- [ ] Tests check observable outcomes and boundaries, not private internals.
- [ ] Time, randomness, I/O, and dispatchers are injected cleanly.
- [ ] Full suite stays green after Refactor.

---

## Skill: `03-android/android-performance/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Android Performance & Smoothness Optimization

## When to Use
- Fixing slow cold/warm app startup, dropped frames/jank, ANRs, high RAM/OOM crashes, or excess battery drain.
- Optimizing Compose lists, image loading, Room queries, or release build performance.

## When Not to Use
- Pure backend/server SQL tuning (use performance-optimization).

## Purpose
Keep Android apps smooth within frame budgets (16.6ms @ 60Hz / 8.3ms @ 120Hz), fast to start, lean in RAM, and battery-friendly.

## Decision Rules
- **If** Measuring startup or scroll jank -> **Then** ALWAYS profile a minified Release/Profileable build (R8 enabled)—never trust Debug build timings.
- **If** Disk, Room, SharedPrefs, JSON parse, or bitmap decode runs on main thread -> **Then** Move immediately to Dispatchers.IO/Default and verify with StrictMode in debug.
- **If** Compose LazyColumn/LazyRow drops frames -> **Then** Add stable keys (key={it.id}), contentType, @Immutable models, derivedStateOf, and viewport-sized Coil/Glide requests.
- **If** Cold startup exceeds ~500ms-1s -> **Then** Defer non-critical Application.onCreate() init, ship Baseline Profiles, enable R8 + resource shrinking.

## Workflow
1. 1. Measure First: Perfetto/Profiler/Macrobenchmark baseline in profileable release build.
2. 2. Kill Main-Thread I/O: Move DB, disk, crypto, and heavy parse off Main.
3. 3. Fix UI & Leaks: Stabilize Compose recompositions, size bitmaps, check Activity/Context leaks with LeakCanary.
4. 4. Tune Startup & Battery: Trim Application.onCreate(), ship Baseline Profiles, batch sync with WorkManager constraints.
5. 5. Re-Measure: Compare BEFORE vs AFTER startup ms, frame p95, and heap MB.

## Output Contract
- **android_perf_report:**
  - Profileable Build & Device
  - BEFORE vs AFTER (startup ms, frame p95, heap MB)
  - Hotspots Fixed
  - Regression Guard

## Failure Recovery
- **Failure:** No physical device/emulator locally (e.g., Termux) -> **Recovery:** Run static audit for main-thread I/O, missing Lazy keys, unstable params, and large bitmaps; mark runtime profiling NOT RUN.

## Anti-Patterns
- Benchmarking on Debug builds.
- Running Room, SharedPrefs commit(), or heavy JSON parsing on Dispatchers.Main.
- Omitting stable keys or passing unstable mutable collections to Compose Lazy lists.
- Static references to Activity/View/Context causing memory leaks.

## Worked Example
- **scenario:** Compose feed janks at 29ms p95 frame time.
- **fix:** Added key={it.id}, contentType, @Immutable model, derivedStateOf for scroll FAB, and viewport-sized Coil requests -> p95 dropped 29ms to 7.4ms on profileable release build.

## Auto-Switch Triggers (Load Next Skill When)
- If Fixing Compose state hoisting or recomposition design -> load `jetpack-compose`
- If Indexing slow Room SQLite queries -> load `room-database`
- If Batching battery-friendly background sync -> load `workmanager`

## Verification Checklist
- [ ] Measured on profileable/release build with R8 (or marked NOT RUN honestly).
- [ ] Zero blocking disk/DB/compute calls on Dispatchers.Main.
- [ ] Lazy lists use stable keys, immutable models, and sized image requests.
- [ ] Zero Activity/Context leaks or unnecessary background wakeups.

---

## Skill: `03-android/android-security/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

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

---

## Skill: `03-android/android-testing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Android Testing Strategy & Deterministic Suites

## When to Use
- Writing or fixing Android unit tests, ViewModel/Flow tests, Room DAO/migration tests, or Compose UI tests.
- Eliminating flaky instrumented tests or setting up fast CI/Termux test pyramids.

## When Not to Use
- Non-Android web/API testing (use unit-testing or api-testing).

## Purpose
Catch Android regressions fast and deterministically via JVM unit tests, controlled Coroutine dispatchers/Turbine, and lean semantic UI tests.

## Decision Rules
- **If** Testing domain logic, ViewModels, repos, or mappers -> **Then** Run as fast JVM unit tests (src/test/) with injected dispatchers, runTest, and lightweight fakes—skip slow emulators.
- **If** Testing Kotlin Flows or ViewModel UiState -> **Then** Use StandardTestDispatcher + runTest + Turbine test {}—NEVER use Thread.sleep().
- **If** Testing Compose UI -> **Then** Query by accessible semantics (onNodeWithContentDescription, onNodeWithText, stable testTag) and Compose idling.
- **If** Bumping Room DB version -> **Then** ALWAYS write MigrationTestHelper tests against exported schema JSONs (vN -> vN+1).
- **If** Running on Termux without emulator -> **Then** Run ./gradlew :app:testDebugUnitTest and report connectedDebugAndroidTest honestly as NOT RUN.

## Workflow
1. 1. Pick Fastest Layer: JVM Unit (70-80%) -> Room/Robolectric Integration (15-20%) -> Focused Compose Smoke (5-10%).
2. 2. Inject Dependencies: CoroutineDispatcher, Clock, and Repo interfaces.
3. 3. Assert Behavior: Loading -> Success/Error states, edge inputs, config survival, accessibility semantics.
4. 4. Remove Flakes: Replace Thread.sleep() and wall-clock checks with advanceUntilIdle().
5. 5. Run & Report Honestly: Separate JVM PASS from Instrumented NOT RUN.

## Output Contract
- **android_test_suite:**
  - JVM Unit Tests (Domain + ViewModel)
  - Room Migration / Compose Semantics Tests
  - Exact Gradle PASS/FAIL/NOT RUN Output

## Failure Recovery
- **Failure:** Coroutine test hangs or misses StateFlow emission -> **Recovery:** Confirm MainDispatcherRule is installed, call advanceUntilIdle(), and launch infinite collectors in backgroundScope.

## Anti-Patterns
- Using Thread.sleep(2000) to wait for coroutines or UI.
- Hardcoding Dispatchers.IO/Main inside ViewModels.
- Skipping Room migration tests on DB version bumps.

## Worked Example
- **scenario:** Deterministic ViewModel Flow test.
- **pattern:** MainDispatcherRule(StandardTestDispatcher()) + FakeNoteRepo -> inside runTest collect uiState with Turbine -> assert Loading -> call load() -> assert Success -> PASS in <1s on JVM.

## Auto-Switch Triggers (Load Next Skill When)
- If Driving implementation with Red-Green-Refactor -> load `tdd`
- If Testing Room SQLite migrations -> load `room-database`
- If Designing testable stateless Compose screens -> load `jetpack-compose`

## Verification Checklist
- [ ] Domain and ViewModels tested on fast JVM with injected dispatchers.
- [ ] Zero Thread.sleep() or flaky wall-clock dependencies.
- [ ] Room bumps verified with MigrationTestHelper.
- [ ] Compose tests assert accessible semantics; Gradle results reported truthfully.

---

## Skill: `03-android/jetpack-compose/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Jetpack Compose Modern UI Architecture

## When to Use
- Building or refactoring Android screens, reusable components, or navigation in Jetpack Compose.
- Fixing recomposition bugs, lost state on rotation/process death, or side-effect leaks.

## When Not to Use
- Legacy XML View/RecyclerView maintenance unrelated to Compose.

## Purpose
Keep Compose UI declarative, fast, previewable, and accessible via UDF, clean hoisting, safe effect APIs, and lifecycle-aware Flows.

## Decision Rules
- **If** Collecting ViewModel StateFlow in Compose on Android -> **Then** Use collectAsStateWithLifecycle()—avoid raw collectAsState().
- **If** Deciding state ownership -> **Then** Business/screen state -> ViewModel StateFlow; ephemeral UI surviving rotation/process death -> rememberSaveable; local animation/toggle -> remember.
- **If** Running suspend work or listeners from Compose -> **Then** Use keyed LaunchedEffect, DisposableEffect (with onDispose), or rememberUpdatedState—NEVER run side-effects inside the Composable body.
- **If** Rendering LazyColumn/LazyRow -> **Then** Provide stable key={it.id}, contentType, and @Immutable UI models.
- **If** Creating interactive icons/controls -> **Then** Add contentDescription/semantics and >=48dp touch targets.

## Workflow
1. 1. Define @Immutable UiState + Event sealed interface.
2. 2. Split Route (connects ViewModel + collectAsStateWithLifecycle) from Stateless Screen (state, onEvent, modifier=Modifier).
3. 3. Guard Side-Effects & Recomposition: Key effects cleanly, use derivedStateOf for scroll/input state.
4. 4. Verify Dark Mode, font scaling, >=48dp touch targets, Previews, and semantics tests.

## Output Contract
- **compose_contract:**
  - @Immutable UiState + Event
  - Thin Route + Stateless Previewable Screen
  - Lifecycle-safe Flow & accessible semantics

## Failure Recovery
- **Failure:** One-shot snackbar/navigation event replays after rotation -> **Recovery:** Model as consumed state field with explicit onEventConsumed callback or lifecycle-aware buffered Channel.

## Anti-Patterns
- Passing ViewModel into reusable child Composables.
- Launching coroutines or mutating state directly inside Composable body.
- Using plain collectAsState() or omitting LazyColumn keys.

## Worked Example
- **scenario:** Stateless NotesScreen with scroll-to-top FAB.
- **structure:** NotesRoute collects vm.uiState.collectAsStateWithLifecycle() -> NotesScreen(state, onEvent, modifier) uses LazyColumn(key={it.id}) + derivedStateOf { listState.firstVisibleItemIndex > 3 }.

## Auto-Switch Triggers (Load Next Skill When)
- If Profiling Compose frame drops -> load `android-performance`
- If Writing Compose semantics UI tests -> load `android-testing`
- If Auditing accessibility contrast and screen readers -> load `accessibility-design`

## Verification Checklist
- [ ] ViewModel Flows collected via collectAsStateWithLifecycle().
- [ ] Screen Composable is stateless and accepts Modifier = Modifier.
- [ ] Zero side-effects inside composition body.
- [ ] Lazy lists use stable keys + immutable models; touch targets >=48dp.
