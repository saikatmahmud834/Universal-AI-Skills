---
name: "room-database"
description: "Design fast, zero-data-loss Room databases on Android with exported JSON schemas, MigrationTestHelper tests, SQLite @Index annotations, Flow queries, and Entity/Domain separation."
license: "MIT"
---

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
