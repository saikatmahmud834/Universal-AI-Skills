---
name: data-research
description: Find, evaluate, collect, analyze, and interpret datasets while maintaining data provenance, quality, privacy, and reproducibility.
---

# Data Research

## When to Use
When finding authoritative public datasets, definitions, units, collection dates, and licensing terms.

## 1. Define the Research Objective
- Translate the question into measurable data requirements.
- Identify the population, variables, time period, and geographic scope.
- Determine whether existing datasets can answer the question.
- Define expected outputs and limitations.

## 2. Discover Data Sources
Prioritize:
- Official statistical agencies.
- Government open-data portals.
- Research institutions.
- Peer-reviewed supplementary datasets.
- Reputable international organizations.
- Documented public APIs.

Record dataset ownership, publication date, update frequency, license, and access conditions.

## Anti-Patterns & Common Mistakes
- Blending incompatible units or survey definitions.
- Treating scraped unsourced spreadsheets as primary data.

## Worked Example
Metadata check: source org, coverage period, denominator/units, update cadence, license, missing-data caveat.

## 3. Evaluate Data Quality
Check:
- Completeness.
- Accuracy.
- Consistency.
- Validity.
- Timeliness.
- Representativeness.
- Missing values and duplicates.
- Collection methodology.

Do not assume a large dataset is automatically reliable.

## 4. Data Provenance
- Preserve original source references.
- Record download or access dates.
- Document transformations and filters.
- Keep raw data separate from processed data.
- Track dataset versions where possible.

## 5. Analysis
- Inspect distributions and outliers.
- Select methods appropriate to the data.
- Identify sampling bias and confounding variables.
- Distinguish correlation from causation.
- Avoid unsupported extrapolation.
- Quantify uncertainty where possible.

## 6. Reproducibility
- Document queries, scripts, tools, and parameters.
- Use consistent units and definitions.
- Make transformations repeatable.
- Validate important calculations independently.

## 7. Privacy and Ethics
- Use only data collected and shared lawfully.
- Minimize personal data.
- Do not attempt to re-identify anonymized individuals.
- Respect dataset licenses and restrictions.
- Protect sensitive records.

## 8. Reporting
Include the question, sources, dataset versions, methods, quality issues, results, uncertainty, and limitations.

## Core Rule
A data conclusion is only as reliable as its source, methodology, and reproducibility.
