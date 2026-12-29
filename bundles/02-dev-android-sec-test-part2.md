# Universal-AI-Skills Bundle: Engineering, Android, Security & Testing (Part 2/8)

> Auto-generated copyright-safe bundle. Contains 6 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `02-engineering/domain-modeling/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Domain Modeling

## Purpose

Represent business rules accurately in software so invalid states are hard to express, naming matches how users think, and future changes stay localized. Distinct from business-strategy modeling (`10-business/business-model-design`).

## 1. Establish Ubiquitous Language

- Collect core terms from domain experts, specs, and existing code.
- Create a brief glossary resolving synonyms and overloaded words (e.g., `Account` vs `User` vs `Customer`).
- Use the same terms consistently across code, database schemas, API payloads, tests, and docs.

## 2. Identify Boundaries and Building Blocks

- **Bounded Contexts:** Separate subsystems where the same word has different meanings (e.g., Billing `Order` vs Shipping `Order`).
- **Entities:** Objects defined by stable identity over time (e.g., `Invoice`, `Ticket`).
- **Value Objects:** Immutable concepts defined purely by their attributes (e.g., `Money`, `DateRange`, `EmailAddress`).
- **Aggregates:** Small consistency boundaries ensuring related data changes atomically.
- **Domain Events:** Meaningful past-tense facts that trigger side effects across boundaries (e.g., `OrderPaid`).

## 3. Capture Invariants and State Transitions

- List rules that must **always** hold (e.g., balance cannot go negative without credit; end date >= start date).
- Express lifecycles as explicit state machines rather than loosely coupled boolean flags (`isPending`, `isCancelled`, `isDone`).
- List forbidden transitions explicitly and define how violations fail (validation error, conflict error, compensation).
- Represent currency, units, and timestamps explicitly (avoid bare floats for money or ambiguous local timestamps).

## 4. Translate Carefully to Storage and APIs

- Enforce critical invariants at the domain boundary (and reinforce with DB constraints where appropriate).
- Keep persistence models and external DTOs decoupled from core domain logic when their lifecycles diverge.
- Avoid over-modeling: start with the simplest model that enforces real invariants—do not invent abstractions for hypothetical future rules.

## 5. Validation Tests

- Write focused tests for invalid states, boundary values, duplicate operations (idempotency), and illegal state transitions.
- Walk through 2–3 real-world edge scenarios (refund after partial shipment, concurrent update, timezone rollover) to stress-test the model.

## Anti-Patterns & Common Mistakes
- Primitive obsession (bare strings/ints everywhere).
- Allowing impossible states via loose independent booleans.

## Worked Example
Invariant: `OrderStatus` allows `Draft -> Paid -> Shipped` only; `Money(amount, currency)` blocks adding USD + BDT.

## Verification Checklist
- [ ] Scope, assumptions, and constraints are stated clearly.
- [ ] Changes or recommendations stay minimal, safe, and reversible.
- [ ] Verification reports exact evidence and labels unverified checks honestly.

---

## Skill: `02-engineering/multi-file-code-editing/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Multi-File Code Editing

## When to Use
When applying coordinated changes across types, callers, migrations, configs, and tests without drift.

## Purpose

Perform coordinated changes across multiple files safely without leaving broken imports, partial migrations, or mixed conventions. For isolated single-bug fixes, prefer `02-engineering/surgical-code-repair`.

## 1. Pre-Edit Impact Analysis

- Confirm a clean working tree (`git status`) or create a safe checkpoint branch/commit before large edits.
- Search **all** references to the changed symbol, contract, config key, or file path:
  - Implementation files and re-exports
  - Unit, integration, and fixture tests
  - Docs, schemas, migrations, CI configs, and templates
- Classify consumers as **internal** (can update atomically) vs **external/public** (may need compatibility shims or deprecation).

## 2. Choose the Safest Change Strategy

- **Small atomic change (≤ 5 tightly coupled files):** Update definition and all callers together, then verify immediately.
- **Large cross-cutting change:** Use **expand -> migrate -> contract**:
  1. **Expand:** Add the new interface/field while keeping the old one working.
  2. **Migrate:** Update callers in small, verifiable batches.
  3. **Contract:** Remove the old interface only after zero remaining references are confirmed.
- Avoid mixing behavioral changes with pure formatting/rename commits—keep diffs reviewable.

## 3. Execution Discipline

- Edit definitions and schemas first, then callers, then tests/docs—keeping types/contracts coherent.
- Respect existing formatting, naming, and import conventions in each file.
- Do not perform blind global regex find-and-replace without inspecting matched lines and word boundaries.
- Leave unrelated files untouched even if minor improvements look tempting.

## Anti-Patterns & Common Mistakes
- Updating a function signature and forgetting indirect callers/mocks.
- Mixing unrelated style reformats into functional diffs.

## Worked Example
Plan: rename `userId -> accountId` -> update schema, repo, API DTO, callers, tests -> grep leftover refs -> run suite.

## 4. Verification and Diff Audit

1. Re-run the exact symbol search to confirm no stale references remain.
2. Run type-check/compile, linter, and targeted tests covering every affected boundary.
3. Inspect `git diff --stat` and review the full diff line by line for accidental edits, stray files, or logic drift.
4. Confirm rollback path (`git checkout -- <path>` or revert commit) if verification fails unexpectedly.

## 5. Checklist

- [ ] Clean baseline or checkpoint recorded
- [ ] All callers, tests, configs, and docs searched
- [ ] Strategy chosen (atomic vs expand-migrate-contract)
- [ ] No stale references left
- [ ] Relevant checks passed after final edit
- [ ] Diff reviewed for scope discipline

---

## Skill: `02-engineering/performance-optimization/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# General Performance Optimization

## When to Use
When diagnosing measured latency, CPU, memory, N+1 query, or bundle bottlenecks and verifying gains.

## Purpose

Improve speed, memory, battery, throughput, or cost based on **evidence rather than guesses**. Complements `03-android/android-performance` (Android-specific) and `05-testing/performance-load-testing` (load-testing methodology).

## 1. Golden Rule: Measure Before Changing

- Define the exact metric and target (e.g., p95 latency, startup time, peak RAM, bundle size, query count, build duration).
- Capture a reproducible **baseline** using realistic data volume and environment—never optimize purely on tiny toy inputs.
- Confirm the optimization actually matters to users or costs before adding complexity.

## 2. Locate the Real Bottleneck

Check the highest-leverage layers first:
- **Algorithmic / Work elimination:** Redundant loops, N+1 queries, repeated parsing, unnecessary serialization, missing early exits.
- **I/O & Network:** Chatty requests, missing batching, unbounded payloads, synchronous blocking on hot paths, unindexed DB queries.
- **Memory & Allocation:** Unbounded caches, huge full-file reads instead of streaming, object churn causing GC pauses.
- **Concurrency & Contention:** Lock contention, oversubscribed thread pools, uncancelled background work.
- **Frontend / Payload:** Oversized assets, unnecessary re-renders, blocking scripts, layout thrashing.

## 3. Apply One Targeted Change at a Time

1. Form a falsifiable hypothesis: *"Changing X should reduce Y because Z."*
2. Make **one isolated optimization** without mixing unrelated refactors.
3. Re-measure under identical conditions (watch out for cold vs warm cache bias).
4. Keep the change only if the measured gain justifies the added complexity and maintenance cost.
5. Verify correctness—faster wrong answers are regressions.

## 4. Guard Against Regressions

- Add a lightweight benchmark, query-count assertion, bundle-size budget, or CI check where practical.
- Document trade-offs clearly (e.g., memory used to buy latency, cache invalidation rules, TTL limits).
- Revisit optimizations when dependencies, hardware, or traffic patterns change.

## 5. Optimization Anti-Patterns

- Micro-optimizing cold paths while ignoring I/O or N+1 queries.
- Adding caching without defining invalidation, memory bounds, and staleness tolerance.
- Dropping validation, error handling, or security checks just to gain speed.

## Verification Checklist
- [ ] Scope, assumptions, and constraints are stated clearly.
- [ ] Changes or recommendations stay minimal, safe, and reversible.
- [ ] Verification reports exact evidence and labels unverified checks honestly.

---

## Skill: `02-engineering/refactoring/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Refactoring

## When to Use
When improving readability, cohesion, and changeability while preserving exact external behavior.

## 1. Purpose
Improve internal code quality without changing externally observable behavior unless explicitly requested.

## 2. Understand Before Changing
- Inspect the target code and its callers.
- Understand existing architecture, interfaces, and dependencies.
- Identify current behavior and relevant tests.
- Check for uncommitted user changes.
- Establish a clear reason for every proposed refactor.

## 3. Scope Control
- Refactor only the requested or demonstrably problematic area.
- Prefer small, incremental changes.
- Preserve unrelated working code.
- Avoid rewriting entire files or modules without strong justification.
- Do not combine unrelated cleanup with a bug fix.
- Avoid unnecessary dependencies, abstractions, and new configuration.

## 4. Preserve Behavior
- Preserve public APIs and compatibility unless a change is authorized.
- Preserve data formats, persistence behavior, and error semantics.
- Preserve security checks and permission boundaries.
- Do not silently remove features or edge-case handling.
- Treat existing tests and documented behavior as compatibility constraints.

## Anti-Patterns & Common Mistakes
- Mixing bug fixes and feature changes inside a refactor PR.
- Over-abstracting tiny code used in only one place.

## 5. Improve Code Quality
Where justified:
- Remove genuine duplication.
- Clarify naming and control flow.
- Reduce unnecessary complexity.
- Improve cohesion and separation of responsibilities.
- Simplify error handling without hiding failures.
- Improve testability and maintainability.
- Keep abstractions proportionate to actual needs.

## 6. Safe Refactoring Process
1. Identify the specific improvement.
2. Inspect affected code and dependencies.
3. Confirm baseline behavior with relevant tests where practical.
4. Make one logical change at a time.
5. Run targeted tests after each meaningful change.
6. Inspect the diff for unintended modifications.
7. Run relevant regression and build checks.

## 7. Prohibited Shortcuts
- Do not remove failing tests to obtain a green build.
- Do not disable lint, validation, or security checks to hide problems.
- Do not change behavior under the label of refactoring.
- Do not perform speculative large-scale rewrites.
- Do not overwrite user modifications.
- Do not claim behavior is preserved without appropriate verification.

## 8. When Broader Changes Are Justified
A broader refactor may be appropriate when:
- The existing structure prevents a safe correction.
- Repeated defects demonstrate a systemic design problem.
- The user explicitly requests architectural restructuring.

Explain the reason, scope, risks, and verification plan. Obtain approval when the change is substantial or destructive.

## 9. Final Report
Report:
- Why the refactor was necessary.
- Which files and components changed.
- What structural improvements were made.
- Whether observable behavior was intended to remain unchanged.
- Tests, builds, and checks actually completed.
- Any remaining risks or unverified behavior.

## Core Rule
Improve structure without unnecessary behavior changes. Make the smallest maintainable refactor and verify that existing functionality still works.

## 10. Code Simplification and Complexity Reduction

- **Subtract Before Adding:** Look for dead code, unused flags, duplicate helpers, and redundant wrappers to remove before introducing new abstractions.
- **Flatten Complexity:** Replace deep nesting with early returns, clear guard clauses, and cohesive named steps—only extract a helper when it genuinely improves clarity or removes real duplication.
- **Strict Behavior Parity:** Keep refactoring separate from feature or bug-fix edits whenever possible so diffs stay easy to verify and revert.
- **Readability Over Cleverness:** Favor explicit, boring code that future humans and AI agents can trace accurately over terse one-liners or premature generic frameworks.

---

## Skill: `02-engineering/root-cause-analysis/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Root Cause Analysis

## 1. Define the Problem
- Describe the observed failure precisely.
- Identify expected versus actual behavior.
- Record the affected component, environment, and conditions.
- Separate confirmed facts from assumptions.

## 2. Collect Evidence
- Inspect relevant logs, error messages, stack traces, and test results.
- Identify the earliest meaningful failure.
- Review recent code, dependency, configuration, and environment changes.
- Inspect the failing execution path and its dependencies.
- Protect sensitive values; never expose credentials in evidence.

## 3. Trace Causal Dependencies
- Follow the failure through the relevant components.
- Identify which conditions must be true for the failure to occur.
- Distinguish direct causes, contributing factors, and unrelated symptoms.
- Check whether multiple failures share one underlying cause.
- Do not assume temporal sequence proves causation.

## 4. Test Root-Cause Hypotheses
- Form explicit hypotheses supported by evidence.
- Prefer the simplest explanation consistent with the observations.
- Test hypotheses with targeted, reversible checks.
- Change one relevant variable at a time where practical.
- Reject hypotheses that fail to explain the evidence.
- Do not invent certainty when evidence is incomplete.

## 5. Identify the Correct Fix
- Address the verified underlying cause, not merely its visible symptom.
- Prefer the smallest change that resolves the cause.
- Preserve working code, user modifications, interfaces, and architecture.
- Avoid broad rewrites for localized problems.
- Do not suppress errors, weaken tests, or disable safeguards.
- Request approval before destructive or irreversible remediation.

## Anti-Patterns & Common Mistakes
- Blaming individuals instead of fixing missing guardrails.
- Stopping at the first symptom ('restarted pod, closed').

## Worked Example
5-Whys: Job failed -> OOM -> loaded full CSV -> no stream limit -> missing batch test; Fix: streaming + memory alert.

## 6. Verify Causality
- Confirm the proposed cause explains the original failure.
- Apply the minimal correction.
- Re-run the failing test or reproduce the original scenario.
- Run relevant regression checks.
- Confirm that the fix does not introduce new failures.
- Distinguish verified outcomes from assumptions or untested scenarios.

## 7. Prevent Recurrence
When useful, recommend proportionate prevention:
- Regression tests.
- Input validation and error handling.
- Monitoring and diagnostic logging without secrets.
- Configuration or dependency safeguards.
- Documentation of important operational assumptions.

Do not add unnecessary systems or complexity.

## 8. Final Analysis
Report:
1. Observed symptoms.
2. Evidence collected.
3. Verified root cause or remaining uncertainty.
4. Contributing factors.
5. Minimal corrective change.
6. Verification results.
7. Practical prevention measures, if justified.

## Core Rule
Follow evidence from symptom to cause. Verify the cause before changing code. Fix only what is necessary and preserve what works.

## 9. Symptom, Trigger, and Blast-Radius Check

- **Distinguish Three Layers:** Clearly separate the *symptom* (what broke visually/in logs), the *trigger* (the input/sequence that activated it), and the *root cause* (the flawed invariant or assumption that allowed it).
- **Regression Proof First:** Capture a failing test or minimal deterministic reproduction before applying the fix whenever feasible.
- **Blast-Radius Sweep:** After finding the root cause, search for sibling locations sharing the same flawed pattern, helper, or assumption.
- **Preserve Falsified Hypotheses:** Note ruled-out causes briefly in the report so future engineers do not re-investigate dead ends.

---

## Skill: `02-engineering/superpowers/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Structured Software Development

## When to Use
When running disciplined spec -> plan -> TDD -> verification engineering workflows on complex tasks.

## 1. Understand the Task
- Restate the requested outcome.
- Identify acceptance criteria and constraints.
- Inspect the existing repository before proposing changes.
- Identify relevant project instructions and existing conventions.
- Ask only for essential missing information.

## 2. Plan Before Implementation
- Break complex work into small verifiable tasks.
- Identify dependencies, risks, and affected components.
- Define the verification strategy.
- Prefer incremental delivery over large unverified changes.

## 3. Inspect Existing Code
- Read relevant source files and configuration.
- Understand interfaces and dependency relationships.
- Check Git status before editing.
- Preserve unrelated user modifications.
- Do not assume a repository is clean.

## 4. Implement Carefully
- Make the smallest complete change.
- Follow established project conventions.
- Avoid unnecessary dependencies and abstractions.
- Keep security, privacy, and compatibility requirements intact.
- Do not replace working code without evidence and justification.

## 5. Debug Systematically
- Inspect the first meaningful error.
- Reproduce the failure where practical.
- Identify the root cause before editing.
- Apply a targeted correction.
- Never hide errors by disabling validation or tests.

## Anti-Patterns & Common Mistakes
- Jumping straight to big edits skipping plan/verification.
- Reporting 'done' before running checks on the final diff.

## 6. Verify Continuously
- Run focused tests after relevant changes.
- Run regression tests and applicable static checks.
- Build the affected target.
- Inspect the final diff.
- Distinguish local success from remote CI success.

## 7. Git and Delivery
- Keep changes organized and reviewable.
- Never commit or push without authorization.
- Never include secrets or signing credentials.
- Do not bypass branch protection or required checks.
- Report the exact commit or CI state only when verified.

## 8. Failure Recovery
- Stop when evidence indicates an unsafe or destructive operation.
- Preserve logs and relevant diagnostic evidence without secrets.
- Fix the actual cause instead of repeatedly retrying unchanged failures.
- Explain blockers and request approval when necessary.

## 9. User Control
- Do not make irreversible changes without approval.
- Do not silently expand task scope.
- Explain important trade-offs.
- Keep progress reports concise and factual.

## 10. Completion Criteria
A task is complete only when its acceptance criteria are met and the required verification has actually succeeded. Clearly identify anything not verified.

## Core Rule
Understand, plan, inspect, implement, verify, and report. Preserve working code throughout.

## 11. Spec-Driven and Incremental Agentic Delivery

- **Spec -> Acceptance Criteria First:** Before coding from a spec or feature prompt, extract explicit acceptance criteria, edge cases, and non-goals (pair with `14-templates/technical-spec-template`). Call out contradictions or missing constraints before writing code.
- **Incremental Vertical Delivery:** Implement one small, testable slice at a time instead of generating large unverified batches across many files.
- **Per-Slice Verification:** Compile/lint/test each slice before starting the next. Keep working tree diffs small enough to inspect line by line.
- **Checkpoint Discipline:** Summarize completed slices cleanly with verified evidence so progress survives session resets or handoffs.
- **Spec Sync:** If implementation uncovers a necessary change to the original spec, pause, flag the trade-off, and update the spec/plan rather than diverging silently.
