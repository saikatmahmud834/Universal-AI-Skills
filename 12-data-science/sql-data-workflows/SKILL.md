---
name: sql-data-workflows
description: "Analytical SQL writing, CTE structuring, window functions, safe joins, fan-out prevention, query validation, and readable production-grade data transformations."
---

# SQL and Data Workflows

## When to Use
When writing, debugging, optimizing, and validating analytical SQL queries, joins, CTEs, and window functions. **When not to use:** Statistical hypothesis testing (`statistics-inference`).

Use this skill when writing, debugging, reviewing, or optimizing analytical SQL queries (PostgreSQL, BigQuery, Snowflake, DuckDB, SQLite, MySQL) and building maintainable transformation layers.

## Core Principles

- **Correctness before cleverness:** Readable CTEs beat deeply nested subqueries.
- **Know the grain of every CTE:** Each step should have an explicit, intentional uniqueness key.
- **Prevent silent duplication:** Most analytical SQL bugs come from many-to-many joins, `NULL` semantics, or bad date boundaries.
- **Respect SQL dialect differences:** Verify dialect-specific date, JSON, division, and window functions before outputting executable SQL.

## Step-by-Step Workflow

### 1. State Grain, Dialect, and Output Contract
Before writing SQL:
- Confirm target SQL dialect (e.g., Postgres vs BigQuery vs SQLite).
- List input tables and their expected primary keys (grain).
- Define exact output grain, columns, filters, and timezone/date-boundary rules.

### 2. Structure Queries with Modular CTEs
Organize logically from raw to final:
1. `base_*` / `src_*`: Select needed columns, cast types, apply scope filters early, normalize names.
2. `deduped_*`: Resolve ingestion duplicates explicitly using `ROW_NUMBER()`.
3. `agg_*`: Pre-aggregate child tables to the target join key *before* joining.
4. `joined`: Combine tables cleanly using explicit `INNER` or `LEFT JOIN`.
5. `final`: Compute derived metrics, safe ratios, and final ordering/selection.

### 3. Write Safe Joins & Aggregations
- **Prevent fan-out:** Never join two 1-to-many tables together directly before aggregating them separately.
- **Avoid accidental INNER JOIN conversion:** Filtering on a `LEFT JOIN`ed table's column inside `WHERE` removes unmatched rows; put that filter inside the `ON` clause (or handle `NULL` explicitly).
- **Guard against integer division and division by zero:**
  ```sql
  CAST(conversions AS DOUBLE PRECISION) / NULLIF(visits, 0) AS conversion_rate
  ```
- **Handle `NULL` explicitly:** Remember `x != 'foo'` drops `NULL` rows; use `COALESCE(x, '') != 'foo'` or `x IS DISTINCT FROM 'foo'`. Never use `NOT IN (SELECT ...)` if the subquery can contain `NULL`—use `NOT EXISTS`.
- **Use half-open date ranges:** Prefer `[start, end)` so timestamps at `23:59:59.999` are never missed or double-counted:
  ```sql
  WHERE created_at >= DATE '2026-01-01'
    AND created_at <  DATE '2026-02-01'
  ```

### 4. Use Window Functions Cleanly
- Deduplicate deterministically (always include a unique tie-breaker in `ORDER BY`):
  ```sql
  SELECT *
  FROM (
      SELECT
          *,
          ROW_NUMBER() OVER (
              PARTITION BY order_id
              ORDER BY updated_at DESC, event_id DESC
          ) AS rn
      FROM raw_orders
  ) t
  WHERE rn = 1
  ```
- Check default window frames: `SUM(...) OVER (ORDER BY dt)` defaults to `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` (ties grouped together). Specify explicit `ROWS BETWEEN ...` frames for rolling windows and `LAST_VALUE` calculations.
- For sparse time series, generate a complete date spine before computing rolling sums or `LAG()` deltas so missing days aren't skipped.

### 5. Validate Query Output
Run targeted sanity checks:
- Row count matches expected output grain (`COUNT(*) = COUNT(DISTINCT primary_key)`).
- Control totals reconcile against a simple direct query on the source table.
- Ratio metrics lie within valid bounds (e.g., `[0, 1]`).
- Spot-check 2–5 individual entities end-to-end by hand.

### 6. Performance Hygiene
- Filter early on partitioned/clustered date columns (avoid wrapping indexed columns in functions like `WHERE DATE(ts) = ...` when range predicates work).
- Select explicit columns instead of `SELECT *` in final models.
- Replace correlated subqueries on large tables with joins or window functions.
- Inspect `EXPLAIN` / query plan when optimizing slow queries.

## Common Pitfalls

- `COUNT(col)` ignores `NULL`s while `COUNT(*)` counts all rows.
- Joining on non-unique keys and summing revenue twice.
- Using `BETWEEN` on timestamps instead of `>=` and `<`.
- Sorting by unrounded strings or ambiguous column aliases.
- Using `UNION` (deduplicates, slower) when `UNION ALL` is intended and safe.

## Completion Checklist

- [ ] Target SQL dialect is confirmed or clearly labeled.
- [ ] Every CTE has a clear grain and explicit column names.
- [ ] Joins avoid fan-out and preserve intended `LEFT JOIN` behavior.
- [ ] `NULL`, division-by-zero, and half-open date ranges are handled safely.
- [ ] Reconciliation checks for row counts and totals are provided.
