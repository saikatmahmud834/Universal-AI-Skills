---
name: data-cleaning-wrangling
description: "Reproducible data cleaning, schema validation, missing-value handling, deduplication, outlier treatment, and raw-to-clean transformation pipelines."
---

# Data Cleaning and Wrangling

## When to Use
When fixing missing values, duplicates, schema mismatches, outliers, encoding, and timezone issues before analysis or modeling. **When not to use:** Selecting final chart types (`data-visualization`).

Use this skill when preparing messy raw datasets for analysis, reporting, SQL modeling, or machine learning, or when building repeatable validation and transformation steps.

## Core Principles

- **Never overwrite raw data:** Keep raw inputs immutable and write cleaned outputs separately.
- **Document every mutation:** Track what rows/values were dropped, imputed, capped, or remapped and why.
- **Validate before and after:** Every transformation step should preserve or intentionally adjust row counts and invariants.
- **Treat missingness as information:** Understand *why* data is missing before filling it.

## Step-by-Step Workflow

### 1. Audit Schema & Raw Quality
Inspect every column for:
- Name consistency, data type, units, and allowed domain/range.
- Null counts, blank strings, whitespace, and disguised nulls (`"null"`, `"none"`, `"-"`, `0`, `1970-01-01`).
- Encoding issues (UTF-8 vs Latin-1, broken characters, mixed line endings).
- Exact duplicate rows and near-duplicate entity keys (e.g., same email with different casing).
- Referential integrity across joined tables (orphan foreign keys).

### 2. Standardize Structure & Types
- Normalize column names consistently (typically `snake_case`).
- Parse dates/timestamps explicitly with timezone handling (store canonical UTC when possible).
- Normalize numeric strings (strip currency symbols, commas, percent signs) and record original unit conversions.
- Trim whitespace and standardize categorical casing/synonyms using an explicit mapping dictionary.
- Reject or quarantine unparseable values rather than silently coercing everything to `NaN` or `0`.

### 3. Handle Duplicates Safely
- Distinguish **true duplicates** (exact retry/ingestion duplicates) from **valid multi-row records** (multiple line items, status history).
- Define a deterministic deduplication key and ordering rule (e.g., latest valid `updated_at`, then tie-breaker `id`).
- Log exact counts removed and verify sample dropped rows.

### 4. Handle Missing Values Deliberately
Classify the mechanism where possible:
- **Structural / Not Applicable:** Use an explicit category (`"not_applicable"`) or preserve null when appropriate.
- **Random / Sparse:** Impute only if downstream consumers require non-null values (median/mode for simple cases, model-based or group-level where justified).
- **Systematic / Informative:** Preserve a binary missingness indicator (`is_<col>_missing`) before imputing, or investigate upstream capture failure.
- **Critical identifier/target missing:** Do not fabricate primary keys or labels; quarantine or drop and report impact.

For machine learning pipelines, fit all imputation parameters strictly on the **training split** to prevent leakage.

### 5. Address Outliers & Invalid Values
Separate:
- **Impossible values** (negative age, end date before start date, probability > 1): fix from source if unambiguous, else null/quarantine.
- **Valid extreme values** (enterprise account revenue, viral spike): keep intact for totals/audits; consider capping (winsorizing), log transforms, or robust statistics (median/IQR) only for specific modeling or visualization steps.

### 6. Add Automated Data Quality Assertions
Enforce explicit checks in code or SQL:
- Uniqueness of primary keys.
- Non-null constraints on required columns.
- Range and enum checks on key fields.
- Row-count reconciliation (`raw_rows = kept_rows + quarantined_rows + deduplicated_rows`).
- Monotonic/logical rules (e.g., `created_at <= updated_at`).

### 7. Deliver a Cleaning Log
Summarize:
- Input and output shapes (rows, columns).
- Exact rules applied per column.
- Counts and percentages modified, imputed, deduplicated, or dropped.
- Any unresolved anomalies requiring domain-owner confirmation.

## Common Pitfalls

- Silently dropping rows with `dropna()` without inspecting how much data or which segments disappeared.
- Imputing before train/test splitting (data leakage).
- Filling missing numeric measurements with `0` when `0` means a real measurement.
- Mixing currencies, timezones, or decimal separators without explicit conversion.
- Using non-reproducible manual spreadsheet edits with no audit trail.

## Worked Example
**Illustrative Example — Clean Audit Log:** Raw rows: 50,000 -> drop exact dupes (49,210) -> flag 140 negative prices for review (never silently zero them) -> coerce UTC timestamps -> save cleaned table separately from raw source.

## Completion Checklist

- [ ] Raw data remains untouched and transformations are reproducible.
- [ ] Row counts reconcile before and after cleaning.
- [ ] Types, units, timezones, and categorical labels are standardized.
- [ ] Duplicates and outliers follow explicit, justified rules.
- [ ] Automated quality assertions and a cleaning summary are included.
