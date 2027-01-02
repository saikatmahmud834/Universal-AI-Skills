# Universal-AI-Skills Bundle: Engineering, Android, Security & Testing (Part 4/8)

> Auto-generated copyright-safe bundle. Contains 6 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `03-android/kotlin/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Idiomatic Kotlin & Structured Concurrency

## When to Use
- Writing, reviewing, or refactoring Kotlin for Android, KMP, or JVM backend.
- Designing Coroutines, Flows, sealed error models, and safe domain types.

## When Not to Use
- Compose-specific UI rules (use jetpack-compose) or Room SQLite specifics (use room-database).

## Purpose
Eliminate NPEs, leaked coroutines, broken cancellation, and exposed mutable state via modern idiomatic Kotlin standards.

## Decision Rules
- **If** Tempted to use non-null assertion (!!) in production code -> **Then** FORBIDDEN—use safe call (?.), Elvis (?:), requireNotNull() at boundary, or non-null types.
- **If** Catching Exception/Throwable inside a suspend function -> **Then** ALWAYS rethrow CancellationException (`if (e is CancellationException) throw e`) so cancellation never breaks silently.
- **If** Launching coroutines -> **Then** Bind to lifecycle-aware scope (viewModelScope/coroutineScope/supervisorScope) with injected dispatchers—NEVER GlobalScope.
- **If** Choosing Flow type -> **Then** StateFlow for current UI state, SharedFlow for broadcast events, cold Flow for streams/DB queries.
- **If** Modeling finite states or domain errors -> **Then** Use sealed interface/class with exhaustive when (no catch-all else hiding new cases).

## Workflow
1. 1. Prefer val, immutable collections, data class, value class (typed IDs), and sealed interfaces.
2. 2. Zero !! assertions; return sealed Result/DomainError cleanly.
3. 3. Enforce structured concurrency, injected dispatchers, and CancellationException rethrow.
4. 4. Keep MutableStateFlow private; expose read-only StateFlow; apply flowOn(ioDispatcher) upstream.
5. 5. Verify exhaustive when and zero main-thread runBlocking.

## Output Contract
- **kotlin_guarantees:**
  - Zero !! or GlobalScope
  - CancellationException always rethrown
  - Private MutableStateFlow -> public StateFlow
  - Injected dispatchers

## Failure Recovery
- **Failure:** One child coroutine failure cancels unrelated siblings -> **Recovery:** Use supervisorScope/SupervisorJob at the intentional failure boundary and handle each child error explicitly.

## Anti-Patterns
- Using !! in production code.
- Swallowing CancellationException inside generic catch (e: Exception).
- Using GlobalScope.launch or main-thread runBlocking.
- Exposing MutableStateFlow or MutableList publicly.

## Worked Example
- **scenario:** Cancellation-safe suspend repo fetch.
- **code:** suspend fun fetchProfile(id: UserId) = withContext(ioDispatcher) { try { Success(api.get(id.value)) } catch (e: CancellationException) { throw e } catch (e: IOException) { NetError(e.message.orEmpty()) } }

## Auto-Switch Triggers (Load Next Skill When)
- If Modeling rich aggregates and invariants -> load `domain-modeling`
- If Testing suspend functions and Flows -> load `android-testing`

## Verification Checklist
- [ ] Zero !! assertions, GlobalScope, or main-thread runBlocking.
- [ ] Every suspend catch rethrows CancellationException.
- [ ] Public state exposes immutable types / read-only StateFlow.
- [ ] Sealed types use exhaustive when.

---

## Skill: `03-android/room-database/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Room Persistence & Safe SQLite Migrations

## When to Use
- Designing Room entities, DAOs, relations, FTS search, or bumping Room DB versions.
- Fixing slow SQLite queries or migration crash risks on Android.

## When Not to Use
- Small key-value preferences or encrypted tokens (use DataStore + Tink/Keystore via android-security).
- Server analytics SQL (use sql-data-workflows).

## Purpose
Guarantee zero user data loss across app updates and fast offline-first speed via tested migrations, indexed queries, and atomic transactions.

## Decision Rules
- **If** Bumping @Database version in a released app -> **Then** Export schema JSON, write explicit Migration(old, new) or AutoMigration, and verify via MigrationTestHelper—NEVER fallbackToDestructiveMigration() in production.
- **If** Running multi-step writes or @Relation queries -> **Then** Annotate DAO method with @Transaction.
- **If** Filtering (WHERE), sorting (ORDER BY), or declaring Foreign Keys -> **Then** Add explicit @Index on those columns to avoid full table scans.
- **If** Returning live UI data vs writes -> **Then** Use Flow<List<T>> for reactive reads and suspend/@Upsert for writes; NEVER allowMainThreadQueries().
- **If** Separating DB from business/UI layers -> **Then** Keep @Entity classes in data/db/ and map to pure domain models at Repository boundary.

## Workflow
1. 1. Design normalized @Entity tables with Foreign Keys + @Index annotations.
2. 2. Enable schemaLocation export and commit versioned schemas/*.json in git.
3. 3. Author parameterized Flow/suspend DAOs with @Transaction boundaries.
4. 4. Write explicit Migration(vN, vN+1) + MigrationTestHelper asserting old data survives intact.
5. 5. Use Paging 3 for large lists (>500 rows) and keep all DB access off Main.

## Output Contract
- **room_deliverables:**
  - Indexed @Entity + Domain Mappers
  - Parameterized Flow/suspend @Transaction DAO
  - Exported Schema JSON + Migration + MigrationTestHelper

## Failure Recovery
- **Failure:** SQLite ALTER TABLE cannot drop or change column type -> **Recovery:** Use 4-step table rebuild in Migration: CREATE new -> INSERT SELECT -> DROP old -> RENAME new -> recreate indexes.

## Anti-Patterns
- fallbackToDestructiveMigration() in production (silently wipes all user data).
- allowMainThreadQueries() or unpaged thousands-of-rows UI queries.
- Missing @Index on foreign key columns or leaking @Entity into Compose UI.

## Worked Example
- **scenario:** Safe Room Migration v3 -> v4 adding non-null priority column + index.
- **sql:** ALTER TABLE tasks ADD COLUMN priority INTEGER NOT NULL DEFAULT 1; CREATE INDEX IF NOT EXISTS index_tasks_priority ON tasks(priority); verified via MigrationTestHelper.

## Auto-Switch Triggers (Load Next Skill When)
- If Designing pure domain models separate from DB entities -> load `domain-modeling`
- If Writing MigrationTestHelper and DAO tests -> load `android-testing`

## Verification Checklist
- [ ] Zero fallbackToDestructiveMigration() or allowMainThreadQueries() in production.
- [ ] Schema JSON exported/committed and every version bump tested with MigrationTestHelper.
- [ ] Foreign keys and hot filter/sort columns have explicit @Index.
- [ ] Multi-step writes and @Relation queries use @Transaction; entities mapped cleanly to domain.

---

## Skill: `03-android/workmanager/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Android WorkManager Reliable Background Work

## When to Use
- Implementing deferrable, guaranteed Android background jobs surviving app exit or reboot (offline sync, uploads, backups, periodic cleanup).
- Fixing duplicate sync jobs, infinite retry battery drain, or unreliable background work.

## When Not to Use
- Immediate in-app work while screen is open (use ViewModel coroutines).
- Exact-second alarms (AlarmManager) or continuous live media/navigation (Foreground Service).

## Purpose
Guarantee reliable background completion across Doze and restarts without duplicating server records, draining battery, or crashing on 10KB WorkData limits.

## Decision Rules
- **If** Implementing Worker doWork() -> **Then** Make it 100% IDEMPOTENT using client UUID idempotency keys or Room upserts (workers may run more than once).
- **If** Handling transient vs permanent errors -> **Then** Cap retries explicitly (`if (runAttemptCount >= MAX_RETRIES) return Result.failure()`) with exponential backoff; return Result.failure() immediately on permanent 4xx errors.
- **If** Scheduling sync or periodic jobs -> **Then** ALWAYS use enqueueUniqueWork / enqueueUniquePeriodicWork with intentional ExistingWorkPolicy (KEEP / REPLACE / UPDATE).
- **If** Job needs internet or battery safety -> **Then** Attach Constraints (NetworkType.CONNECTED, setRequiresBatteryNotLow(true)).
- **If** Passing inputs to Worker -> **Then** Pass only lightweight IDs in WorkData (strict <=10 KB limit); store payloads in Room or app files.

## Workflow
1. 1. Confirm WorkManager fit (deferrable + guaranteed).
2. 2. Build idempotent CoroutineWorker with CancellationException rethrow and MAX_RETRIES cap.
3. 3. Schedule via unique work name + ExistingWorkPolicy + Constraints + BackoffPolicy.EXPONENTIAL.
4. 4. Use setExpedited()/setForeground() with getForegroundInfo() for urgent or long transfers.
5. 5. Test with WorkManagerTestInitHelper + TestListenableWorkerBuilder (success, permanent fail, retry cap, idempotency).

## Output Contract
- **workmanager_deliverables:**
  - Idempotent CoroutineWorker with retry cap
  - Unique work scheduler with Constraints + Backoff
  - TestListenableWorkerBuilder unit tests

## Failure Recovery
- **Failure:** Worker hits 10-min OS limit or Doze interruption on large sync -> **Recovery:** Chunk sync batches with persisted Room cursor checkpoints so next run resumes cleanly without repeating finished items.

## Anti-Patterns
- Returning Result.retry() infinitely on permanent 4xx errors.
- Enqueueing non-unique work on every Activity.onCreate(), spawning duplicate jobs.
- Passing large JSON blobs through WorkData (>10 KB crash).
- Writing non-idempotent uploads that duplicate records on retry.

## Worked Example
- **scenario:** Offline note sync CoroutineWorker.
- **design:** enqueueUniqueWork('sync_notes', KEEP, Constraints(CONNECTED), EXPONENTIAL 30s). Worker uploads with client UUID idempotency key; 4xx -> Result.failure(); 5xx/IO -> if (runAttemptCount >= 4) failure else retry.

## Auto-Switch Triggers (Load Next Skill When)
- If Persisting resumable sync outbox state in SQLite -> load `room-database`
- If Handling coroutine cancellation cleanly -> load `kotlin`

## Verification Checklist
- [ ] Worker logic is 100% idempotent under duplicate/interrupted runs.
- [ ] runAttemptCount retry cap prevents infinite retry loops.
- [ ] Scheduled via unique work name + ExistingWorkPolicy + Constraints.
- [ ] WorkData stays well under 10 KB; tested via TestListenableWorkerBuilder.

---

## Skill: `04-security/application-security-testing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Application Security Testing (SAST / DAST / AuthZ)

## When to Use
- Testing web apps, APIs, or mobile backends for broken access control, injection, session flaws, or misconfigurations within authorized scope.
- Combining static checks (SAST), dependency audits (SCA), and safe dynamic checks (DAST) before release.

## When Not to Use
- Unauthorized third-party targets (strictly forbidden—verify scope first via authorized-scope-evidence).
- Pure functional QA without security focus (use api-testing or end-to-end-testing).

## Purpose
Uncover real exploitable application vulnerabilities safely in controlled environments and pair every confirmed flaw with a minimal fix and regression test.

## Decision Rules
- **If** Scope or written authorization is unclear or target is live production -> **Then** STOP immediately—confirm scope via authorized-scope-evidence and test only against isolated staging/local targets.
- **If** Automated scanner emits 30 warnings -> **Then** Verify reachability, auth preconditions, and real impact before reporting—never dump unverified noise as confirmed flaws.
- **If** Testing authorization boundaries -> **Then** Explicitly test horizontal (User A -> User B IDOR/BOLA) and vertical (regular user -> admin) privilege boundaries.
- **If** A vulnerability is confirmed -> **Then** Add an automated security regression test proving fail-closed behavior; redact all real secrets/PII from PoCs.

## Workflow
1. 1. Lock Scope & Safety: Confirm authorized targets, synthetic test accounts, and non-destructive boundaries.
2. 2. Static & Dependency Pass: Run SAST, secret, and dependency scans first.
3. 3. Boundary & AuthZ Verification: Test unauthenticated access, tampered tokens, IDOR/BOLA, mass assignment, SSRF, traversal, and injection safely.
4. 4. Triage & Prioritize: Separate confirmed exploitable flaws from false positives by blast radius.
5. 5. Patch & Sweep Siblings: Fix root issue plus sibling routes and verify regression tests pass.

## Output Contract
- **appsec_report:**
  - Authorized Scope & Env
  - Confirmed Findings (Severity | file:line | Safe Repro | Fix)
  - Unverified Warnings Separated
  - Post-Fix Regression Status

## Failure Recovery
- **Failure:** No staging server or DAST runner available locally -> **Recovery:** Run static code/config/taint checks and unit security tests; mark live DAST explicitly as NOT RUN.

## Anti-Patterns
- Running destructive payloads against live production or unauthorized hosts.
- Reporting raw scanner alerts without verifying reachability.
- Testing happy-path login while skipping cross-user IDOR and role checks.

## Worked Example
- **scenario:** Safe IDOR check on GET /api/v1/invoices/{id}.
- **check:** Synthetic User A hits User B invoice #102 in test DB -> returned 200 -> Confirmed [HIGH] IDOR. Fix: scope query by `WHERE id=? AND owner_id=?` + regression test asserting 404.

## Auto-Switch Triggers (Load Next Skill When)
- If Confirming authorization scope and evidence format -> load `authorized-scope-evidence`
- If Tracing untrusted inputs to dangerous code sinks -> load `taint-analysis-code-audit`

## Verification Checklist
- [ ] Authorization and non-destructive isolated environment confirmed.
- [ ] Horizontal (IDOR) and vertical privilege boundaries explicitly tested.
- [ ] Confirmed flaws separated from unverified scanner alerts.
- [ ] Zero real secrets or production PII in PoCs.

---

## Skill: `04-security/authentication-authorization/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Authentication, Sessions & Authorization Security

## When to Use
- Implementing or auditing login, OAuth/OIDC, JWT/cookie sessions, MFA, password resets, RBAC, or per-resource ownership checks.
- Fixing broken access control (IDOR/BOLA), token replay, or session fixation.

## When Not to Use
- Android client Keystore/manifest hardening alone (pair with android-security).

## Purpose
Enforce server-side deny-by-default authorization and secure credential/session lifecycles so attackers cannot impersonate users or bypass ownership rules.

## Decision Rules
- **If** Storing passwords -> **Then** Use Argon2id (preferred) or bcrypt/scrypt with unique per-user salt—NEVER MD5, SHA-1, SHA-256, or plaintext.
- **If** Choosing browser session storage -> **Then** Prefer HttpOnly, Secure, SameSite=Lax/Strict cookies or short-lived access tokens with rotating refresh tokens—avoid long-lived tokens in localStorage.
- **If** Verifying JWTs -> **Then** Pin allowed algorithms explicitly (block 'alg: none' and alg confusion), and validate signature, iss, aud, exp, and nbf on every request.
- **If** Handling any protected resource -> **Then** Enforce server-side auth AND per-resource ownership/role check (deny by default)—never trust client-sent userId/role fields.
- **If** Building login, OTP, or password reset -> **Then** Enforce rate limiting/backoff, generic errors (prevent enumeration), short-lived single-use reset tokens, and revoke active sessions on password change.

## Workflow
1. 1. Audit Credentials: Argon2id/bcrypt hashing, constant-time token compare, rate-limited login/reset.
2. 2. Audit Sessions/JWTs: Short TTLs, secure cookie flags, token rotation, logout & password-change revocation.
3. 3. Audit Server-Side AuthZ: Map every route to explicit Role + Resource Ownership check.
4. 4. Negative Tests: Verify missing token -> 401, non-owner/wrong role -> 403/404, expired/tampered token -> 401.
5. 5. Log Hygiene: Confirm zero passwords, JWTs, cookies, or OTPs enter logs.

## Output Contract
- **auth_audit_matrix:**
  - Endpoint | Auth | Role/Ownership Rule | Negative Tests
  - Hashing/TTL/Rotation Controls
  - Abuse & Enumeration Controls

## Failure Recovery
- **Failure:** JWT signing key or session secret leaked -> **Recovery:** Rotate signing key immediately (invalidating leaked tokens), force re-auth for affected users, and audit access logs via incident-response.

## Anti-Patterns
- Enforcing roles only in frontend/mobile UI while leaving backend routes open.
- Accepting userId or isAdmin directly from request body instead of verified server session.
- Using == instead of constant-time comparison for API keys or HMACs.

## Worked Example
- **scenario:** Securing DELETE /api/projects/{projectId}.
- **fix:** Validate pinned RS256 JWT -> query `owner_id` -> if missing or `owner_id != authUserId && !isOrgAdmin` return 403 -> tests verify 401/403/204.

## Auto-Switch Triggers (Load Next Skill When)
- If Hardening Android Keystore/Tink token storage -> load `android-security`
- If Writing negative auth API tests -> load `api-testing`

## Verification Checklist
- [ ] Passwords use Argon2id/bcrypt; secrets use constant-time compare.
- [ ] Every protected route enforces server-side auth AND ownership (deny by default).
- [ ] Tokens have short TTLs, secure flags, and revocation on logout/password reset.
- [ ] Negative auth tests (401/403/expired/IDOR) pass cleanly.

---

## Skill: `04-security/authorized-scope-evidence/SKILL.md`
- **License:** `Apache-2.0`
- **Attribution:** Conceptual adaptation for authorized defensive audits (inspired by BitterSecurity/Decepticon, Apache-2.0)
- **Source:** https://github.com/BitterSecurity/Decepticon

# Authorized Scope & Evidence Reporting

## When to Use
- Mandatory gate before starting any security audit, config review, or vulnerability assessment.
- Structuring defensive findings with redacted, verifiable primary evidence.

## When Not to Use
- Never skipped on security work; unneeded for non-security creative/writing tasks.

## Purpose
Guarantee every security review stays authorized, non-destructive, privacy-safe, and anchored in reproducible primary evidence.

## Decision Rules
- **If** Target lacks explicit ownership or written authorization -> **Then** REFUSE active testing immediately—require explicit scope confirmation first.
- **If** Finding involves tokens, keys, passwords, or real PII -> **Then** Redact all sensitive values (show only key name + file:line)—NEVER paste live secrets into reports.
- **If** Flaw was spotted statically without runtime execution -> **Then** Tag explicitly as [Static / Runtime Unverified] rather than claiming confirmed exploitation.
- **If** Reporting any security finding -> **Then** Include Severity, file:line, Category, 1-2 line Observation, Impact, Minimal Fix, and Verification step.

## Workflow
1. 1. Confirm Scope: Record exact in-scope repos/hosts and out-of-scope boundaries.
2. 2. Stay Non-Destructive: Prefer read-only static inspection and isolated unit tests.
3. 3. Redact Secrets/PII: Mask all credentials and personal records before logging.
4. 4. Report Precisely: Cite exact file:line, confirmed vs inferred tag, minimal fix, and verify check.

## Output Contract
- **finding_schema:**
  - [SEVERITY] file:line — Category
  - Factual Observation (Verified vs Static)
  - Impact
  - Minimal Fix + Verification Check

## Failure Recovery
- **Failure:** Accidental real secret pasted in diagnostic notes -> **Recovery:** Scrub immediately, never commit/share, and trigger key rotation via secrets-protection.

## Anti-Patterns
- Probing third-party hosts without explicit written approval.
- Filing vague complaints ('auth feels weak') with no file:line or verify step.
- Pasting live keys, cookies, or user PII into audit reports.

## Worked Example
- **scenario:** Reporting an Android SAF URI permission bug.
- **finding:** [HIGH] SettingsViewModel.kt:412 — Access Control. Persists SAF URI before confirming takePersistableUriPermission() succeeded. Fix: save only on verified grant; verify via non-persistable URI unit test.

## Auto-Switch Triggers (Load Next Skill When)
- If Running systematic 7-class vulnerability sweep -> load `vuln-class-checklist`
- If Tracing untrusted sources to sensitive sinks -> load `taint-analysis-code-audit`

## Verification Checklist
- [ ] Authorization and in-scope/out-of-scope boundaries confirmed.
- [ ] All checks remained non-destructive and isolated from live user data.
- [ ] Zero live secrets or PII appear in notes or findings.
- [ ] Every finding cites file:line, verified vs static tag, fix, and verify step.
