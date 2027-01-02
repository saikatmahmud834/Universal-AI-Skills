---
name: "data-cleaning-wrangling"
description: "Transform messy raw CSV/JSON/SQL exports into clean, reproducible, schema-validated datasets while preserving immutable raw inputs, explicit missing/outlier rules, and row-count reconciliation logs."
license: "MIT"
---

# Reproducible Data Cleaning & Wrangling

## When to Use
- Cleaning messy real-world datasets (broken dates, duplicates, encoding/UTF-8 glitches, mixed units, inconsistent categories, nulls) before analysis or ML.

## When Not to Use
- Creating ML target encodings or model-specific features (use feature-engineering).

## Purpose
Eliminate garbage-in-garbage-out errors cleanly through scripted, auditable cleaning pipelines that never overwrite raw files or silently distort distributions.

## Decision Rules
- **If** Starting ANY cleaning task -> **Then** Treat RAW data as 100% IMMUTABLE—write deterministic scripted transforms (Python/SQL) outputting to a separate cleaned target with a full row-count reconciliation log.
- **If** Handling missing values (nulls, '', 'N/A', -999) -> **Then** Diagnose missingness type FIRST (MCAR/MAR/MNAR)—NEVER blindly drop all rows or fill nulls with 0/mean when missingness itself carries signal (add explicit `_is_missing` flag if informative).
- **If** Deduplicating records -> **Then** Define an explicit deterministic survivorship rule (e.g., keep latest `updated_at` with tie-breaker `id`) and log exact duplicate counts removed—never drop arbitrary rows silently.
- **If** Encountering extreme outliers -> **Then** Separate impossible entry/sensor errors (age = -5, year = 2099) from genuine extreme values (whale customers)—document every cap/exclusion rule and never delete valid extremes silently.
- **If** Cleaning text, dates, currencies, or multilingual/Bangla data -> **Then** Enforce UTF-8 encoding, ISO-8601 UTC timestamps, explicit currency/unit columns, and trimmed normalized lookup categories.

## Workflow
1. 1. Lock Target Schema & Invariants (grain, primary key, types, allowed bounds/enums).
2. 2. Profile Raw Anomalies (nulls, hidden placeholders, duplicates, mixed date/unit formats, encoding).
3. 3. Script Deterministic Cleaning Pipeline (idempotent, zero manual spreadsheet clicks).
4. 4. Reconcile Row Counts & Totals (`raw_rows = clean_rows + deduped + quarantined_invalid`).
5. 5. Run Automated Schema Assertions before handing off cleaned data.

## Output Contract
- **cleaning_log:**
  - Target Schema & Grain Contract
  - Deterministic Cleaning Script (Raw Immutable)
  - Row-Count Reconciliation Table (Raw | Deduped | Quarantined | Final)
  - Missingness & Outlier Rules Documented

## Failure Recovery
- **Failure:** Cleaning script silently drops >10% of rows due to unexpected malformed format -> **Recovery:** Quarantine rejected rows into a `rejected_rows.csv` file with exact failure reason so zero data vanishes silently.

## Anti-Patterns
- Overwriting the raw data file directly with manual Excel edits.
- Replacing missing numeric values blindly with 0 (turning 'unknown income' into zero income).
- Silently dropping rows on join mismatches without reconciling row totals.

## Worked Example
- **scenario:** Cleaning 50,000 raw order rows before cohort analysis.
- **log:** Raw: 50,000 -> Standardized ISO UTC dates & trimmed UTF-8 -> Deduped 412 exact order_id retries (kept latest status) -> Quarantined 18 negative-price corrupt test rows -> Clean: 49,570 rows (100% reconciled; revenue delta explained).

## Auto-Switch Triggers (Load Next Skill When)
- If Running exploratory analysis on the clean dataset -> load `data-analysis-fundamentals`
- If Building leak-free ML features from clean data -> load `feature-engineering`

## Verification Checklist
- [ ] Raw input remains untouched; cleaning is 100% scripted and reproducible.
- [ ] Row counts and key totals reconcile cleanly between raw, quarantined, and cleaned outputs.
- [ ] Missing values, duplicates, and outliers follow explicit documented rules.
- [ ] Post-clean schema checks pass (unique keys, valid types/ranges, UTF-8/ISO dates).
