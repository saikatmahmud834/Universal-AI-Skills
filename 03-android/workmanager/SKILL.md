---
name: "workmanager"
description: "Schedule guaranteed, battery-friendly, reboot-surviving Android background jobs with idempotent CoroutineWorkers, runAttemptCount retry caps, unique work policies, and OS constraints."
license: "MIT"
---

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
