---
name: technical-research
description: Research software, hardware, protocols, APIs, engineering methods, and technical systems using specifications, documentation, experiments, and reproducible evidence.
---

# Technical Research

## When to Use
When comparing frameworks, APIs, benchmarks, RFCs, CVEs, or runtime compatibility from official docs.

## 1. Define the Technical Question
- Identify the system, component, or technology.
- Specify versions, platforms, constraints, and intended use.
- Separate functional, performance, compatibility, and security questions.
- Define measurable acceptance criteria.

## 2. Prioritize Technical Sources
Prefer:
- Official specifications and standards.
- Vendor documentation and release notes.
- Original research papers.
- Source code and maintained repositories.
- Reproducible benchmarks and issue discussions.

Treat marketing claims as claims requiring verification.

## 3. Version and Compatibility Analysis
- Record exact versions and supported platforms.
- Check deprecations and breaking changes.
- Verify minimum requirements and dependencies.
- Distinguish documented support from assumed compatibility.

## 4. Implementation Inspection
When source code is available:
- Trace relevant execution paths.
- Inspect interfaces, dependencies, and configuration.
- Identify actual behavior rather than inferring from names.
- Check tests and known limitations.
- Avoid claiming code was executed when it was only inspected.

## 5. Experimental Validation
- Design a controlled experiment.
- Establish a baseline.
- Change one relevant variable at a time.
- Record environment and test data.
- Repeat measurements when variability matters.
- Preserve reproducible commands and results.

## 6. Technical Comparisons
Compare equivalent versions and workloads.
Consider:
- Correctness.
- Reliability.
- Performance.
- Security.
- Compatibility.
- Maintenance.
- Cost and operational complexity.

Do not compare unrelated benchmarks as if they were equivalent.

## 7. Risk and Limitations
- Identify unsupported assumptions.
- Examine security and operational risks.
- Distinguish theoretical capability from verified behavior.
- Document unresolved questions.

## 8. Reporting
Include the question, environment, versions, sources, methodology, findings, evidence, limitations, and recommendation when requested.

## Core Rule
A technical conclusion must be traceable to documentation, source inspection, or reproducible evidence.

## Anti-Patterns & Common Mistakes
- Trusting outdated forum answers over current official docs.
- Citing vendor micro-benchmarks as universal speed truth.

## Worked Example
Eval matrix: `Lib/Version | Official doc date | Maintenance signal | Known limit | Benchmark workload caveat`.

## Verification Checklist
- [ ] Claims match verified/supplied facts; unknowns are flagged clearly.
- [ ] Scope, constraints, and audience fit the brief.
- [ ] Sources, caveats, and counter-evidence are represented honestly.
