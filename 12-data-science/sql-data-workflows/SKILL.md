---
name: "sql-data-workflows"
description: "Write crystal-clear, dialect-aware, bug-free SQL queries and transformations using modular CTEs, strict join-grain checks, window functions, safe NULL/date handling, and indexed execution plans."
license: "MIT"
---

# Correct, Fast & Maintainable SQL Data Workflows

## When to Use
- Writing analytical SQL, ETL/dbt transforms, cohort/funnel queries, reporting tables, or debugging slow/inflated SQL aggregations.

## When Not to Use
- Android Room Kotlin DAO/Migration APIs specifically (use 03-android/room-database).

## Purpose
Eliminate silent join fan-out (double-counted revenue!), NULL traps, and slow full-table scans by enforcing grain-first modular SQL and EXPLAIN verification.

## Decision Rules
- **If** Joining two or more tables before aggregating (`SUM`/`COUNT`) -> **Then** Verify the EXACT GRAIN (1:1, N:1, N:M) first and assert `COUNT(*) before join == expected count after join`—aggregate many-side tables inside a CTE BEFORE joining to prevent silent fan-out double-counting!
- **If** Writing multi-step analytics or transformations -> **Then** Use readable named CTEs (`WITH raw_orders AS (...), order_totals AS (...)`), explicit column lists (NEVER `SELECT *` in production pipelines), and standard `CASE`/window functions (`ROW_NUMBER()`, `LAG()`, `SUM() OVER`).
- **If** Filtering nullable columns or comparing `NOT IN (SELECT ...)` -> **Then** Remember SQL 3-valued NULL logic: NEVER use `NOT IN` on a nullable subquery (returns 0 rows if any NULL exists!)—use `NOT EXISTS` or `LEFT JOIN ... WHERE right.id IS NULL`.
- **If** A query runs slow on large tables -> **Then** Inspect `EXPLAIN (ANALYZE)` first, keep predicates sargable (`created_at >= '2026-01-01'` instead of `YEAR(created_at) = 2026`), filter early before joins, and partition/index hot filter keys.

## Workflow
1. 1. Lock Exact SQL Dialect (Postgres/BigQuery/Snowflake/SQLite/DuckDB) & Output Grain.
2. 2. Inspect Table Primary Keys, Join Cardinality & Timezone Conventions.
3. 3. Build Modular CTEs (Filter Early -> Pre-Aggregate Many-Sides -> Join -> Window/Final Projection).
4. 4. Run Sanity Checks (row-count conservation, NULL/zero-division `NULLIF`, duplicate PK check, total reconciliation).
5. 5. Check `EXPLAIN` Plan & Document Assumptions.

## Output Contract
- **sql_deliverable:**
  - Pinned SQL Dialect & Output Grain
  - Clean Modular CTE Query (explicit columns, zero fan-out)
  - Reconciliation / Data-Quality Check Queries

## Failure Recovery
- **Failure:** Revenue SUM doubles after adding a LEFT JOIN to shipments or coupons -> **Recovery:** Inspect 1:N multiplicity on the joined table (`GROUP BY order_id HAVING COUNT(*) > 1`), pre-aggregate the child table to 1 row per `order_id` inside a CTE, then re-join and confirm totals match.

## Anti-Patterns
- Joining two 1:N tables directly and summing revenue (silent catastrophic inflation).
- Using `NOT IN (subquery)` when the subquery can contain NULLs.
- Wrapping indexed timestamp columns in functions (`DATE(created_at) = ...`) destroying index usage.
- Using `SELECT *` or unguarded division (`/ total` without `NULLIF(total, 0)`).

## Worked Example
- **scenario:** Preventing fan-out & division-by-zero in monthly cohort revenue (Postgres).
- **sql:** WITH item_rev AS (SELECT order_id, SUM(amount) AS rev FROM order_items GROUP BY 1), paid_orders AS (SELECT o.user_id, DATE_TRUNC('month', o.created_at) AS mo, r.rev FROM orders o JOIN item_rev r USING (order_id) WHERE o.status = 'paid') SELECT mo, COUNT(DISTINCT user_id) AS buyers, SUM(rev) / NULLIF(COUNT(DISTINCT user_id), 0) AS arpu FROM paid_orders GROUP BY 1 ORDER BY 1;

## Auto-Switch Triggers (Load Next Skill When)
- If Analyzing cleaned SQL outputs for trends and anomalies -> load `data-analysis-fundamentals`
- If Optimizing slow DB indexes and server query latency -> load `performance-optimization`

## Verification Checklist
- [ ] Exact SQL dialect and output row grain stated explicitly.
- [ ] Join cardinality verified with zero silent fan-out double-counting.
- [ ] NULL traps (`NOT EXISTS`, `COALESCE`) and zero-division (`NULLIF`) guarded.
- [ ] Predicates stay sargable; `EXPLAIN` and total reconciliation checked.
