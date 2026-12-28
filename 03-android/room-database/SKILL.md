---
name: room-database
description: Design, implement, migrate, and test reliable local Android databases using Room.
---

# Room Database

## When to Use
When modeling Room entities, DAOs, Flow queries, transactions, indexes, and tested schema migrations.

## 1. Inspect Existing Database
- Inspect Room and SQLite versions.
- Review entities, DAOs, database configuration, and migrations.
- Understand existing schema and stored user data.
- Check destructive migration settings.
- Never assume the database can safely be recreated.

## 2. Entity Design
- Define explicit primary keys.
- Use appropriate column types and constraints.
- Add indexes for frequently queried fields when justified.
- Model relationships carefully.
- Avoid storing unnecessary sensitive information.

## 3. DAO Design
- Use clear query methods.
- Prefer parameterized queries.
- Use transactions for logically related operations.
- Handle empty results and nullable values correctly.
- Avoid unnecessary database calls.

## 4. Database Architecture
- Keep database access behind appropriate repository boundaries.
- Avoid accessing the database directly from UI components.
- Use suspend functions or Flow appropriately.
- Respect coroutine cancellation.
- Avoid blocking the main thread.

## 5. Migrations
- Increase database version when the schema changes.
- Provide explicit migrations for existing installations.
- Preserve existing user data.
- Test migrations from every supported historical schema.
- Never use destructive migration as a shortcut for production data.

## 6. Transactions and Consistency
- Use transactions for multi-step updates.
- Prevent partial writes where consistency matters.
- Handle constraint violations.
- Verify relationships and cascading behavior.

## 7. Performance
- Avoid loading unnecessarily large datasets.
- Use pagination when appropriate.
- Inspect query plans for expensive queries.
- Add indexes based on measured query patterns.
- Close or release resources according to lifecycle requirements.

## 8. Security and Privacy
- Do not store passwords or secrets in plaintext.
- Apply encryption when sensitive stored data requires it.
- Protect database backups and exports.
- Avoid logging private database contents.

## 9. Testing
- Test DAO queries and edge cases.
- Test transactions and relationships.
- Test migrations with existing database fixtures.
- Verify persistence across app restarts.
- Test concurrent access where relevant.

## 10. Safe Changes
- Preserve existing data and schema compatibility.
- Make targeted changes.
- Never delete user data without explicit authorization.
- Verify migration and regression behavior.

## Core Rule
Treat local databases as durable user data. Protect schema compatibility, preserve existing records, and test migrations.

## Anti-Patterns & Common Mistakes
- Enabling `fallbackToDestructiveMigration()` on production user data.
- Running queries without indexes or blocking main thread.

## Worked Example
Migration: export schema JSON -> write `Migration(1, 2)` SQL -> verify upgrade path with `MigrationTestHelper` before release.

## Verification Checklist
- [ ] Scope, threat/runtime constraints, and verification method are explicit.
- [ ] High-risk failure paths, auth/edge cases, and rollback notes are covered.
- [ ] Claims distinguish inspected/tested proof from unverified assumptions.
