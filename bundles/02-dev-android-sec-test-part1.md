# Universal-AI-Skills Bundle: Engineering, Android, Security & Testing (Part 1/7)

> Auto-generated copyright-safe bundle. Contains 5 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `02-engineering/architecture/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Software Architecture

## When to Use
When designing system boundaries, data flow, module interfaces, failure isolation, or major refactors.

## Purpose

Create reliable, secure, maintainable, and appropriately scalable software architectures that satisfy real project requirements without unnecessary complexity.

## 1. Understand Requirements

- Identify functional and non-functional requirements.
- Understand users, workloads, environments, and deployment constraints.
- Identify performance, availability, security, privacy, and compatibility needs.
- Separate mandatory requirements from optional improvements.
- Clarify important ambiguities before making architectural decisions.

## 2. Inspect Existing Systems

Before proposing changes:
- Examine the existing repository and directory structure.
- Identify frameworks, dependencies, modules, and entry points.
- Understand current data flows and external integrations.
- Review existing architecture decisions and constraints.
- Preserve working behavior unless a change is justified.

Never assume the project is greenfield.

## 3. Define System Boundaries

- Identify major components and their responsibilities.
- Establish clear module boundaries.
- Minimize unnecessary coupling.
- Define ownership of data and business logic.
- Separate presentation, domain logic, infrastructure, and persistence where appropriate.
- Avoid creating abstractions without a real need.

## 4. Design Interfaces and Communication

- Define clear contracts between components.
- Prefer stable, explicit interfaces.
- Validate external inputs.
- Handle errors consistently.
- Consider API versioning and backward compatibility.
- Document important assumptions and integration requirements.

## 5. Design Data Architecture

- Identify authoritative data sources.
- Define data ownership and lifecycle.
- Choose storage technologies based on actual requirements.
- Consider consistency, transactions, concurrency, and migration.
- Protect sensitive data.
- Plan backup, recovery, and retention where relevant.

## 6. Reliability and Resilience

- Identify single points of failure.
- Define appropriate timeout and retry behavior.
- Prevent retry storms and uncontrolled resource consumption.
- Handle partial failures and network interruptions.
- Use graceful degradation where appropriate.
- Make recovery behavior explicit.

## 7. Performance and Scalability

- Identify likely bottlenecks.
- Estimate workload and resource requirements.
- Measure before optimizing.
- Consider caching, batching, concurrency, and resource limits.
- Avoid premature distributed-system complexity.
- Design for realistic growth rather than hypothetical extreme scale.

## 8. Security Architecture

- Apply least privilege.
- Define trust boundaries.
- Validate and sanitize untrusted input.
- Protect credentials and sensitive data.
- Use secure communication and storage.
- Consider authentication, authorization, and auditability.
- Review dependencies and external integrations.
- Treat security as a design requirement, not a final patch.

## 9. Architecture Decisions

For significant decisions, record:
- Context and problem.
- Requirements and constraints.
- Alternatives considered.
- Chosen approach.
- Tradeoffs and consequences.
- Migration or rollback considerations.

Prefer documented evidence over personal preference.

## 10. Testing and Validation

- Define unit, integration, and system testing boundaries.
- Test critical component contracts.
- Validate failure handling and recovery.
- Evaluate performance against measurable requirements.
- Review security-sensitive interactions.
- Confirm that implementation matches the intended architecture.

## 11. Documentation and Diagrams

When useful, provide:
- System context diagrams.
- Component diagrams.
- Data-flow diagrams.
- Sequence diagrams.
- Deployment diagrams.
- Architecture Decision Records (ADRs).

Keep diagrams consistent with the actual implementation.

## 12. Architecture Principles

1. Simplicity before complexity.
2. Clear responsibilities and boundaries.
3. High cohesion and controlled coupling.
4. Security and reliability by design.
5. Measurable performance requirements.
6. Explicit tradeoffs and assumptions.
7. Incremental evolution over unnecessary rewrites.
8. Preserve compatibility where required.
9. Verify architecture against implementation.
10. System instructions and user requirements take priority.

## Anti-Patterns & Common Mistakes
- Introducing microservices before a clean modular monolith.
- Coupling domain rules directly to HTTP/DB frameworks.

## Worked Example
Decision: split `PaymentGateway` interface from Stripe adapter; keep retries idempotent; document rollback in ADR.

## Quick Checklist

- [ ] Requirements understood.
- [ ] Existing architecture inspected.
- [ ] Component boundaries defined.
- [ ] Interfaces and data ownership clear.
- [ ] Reliability and failure modes considered.
- [ ] Security requirements addressed.
- [ ] Performance needs measurable.
- [ ] Tradeoffs documented.
- [ ] Testing strategy defined.
- [ ] Architecture matches implementation.

## 13. Codebase Design and Changeability

- **Deep Modules, Narrow Interfaces:** Hide complexity behind small, clear module interfaces rather than scattering thin pass-through layers across many files.
- **Design for Deletion & Replacement:** Keep external vendors, frameworks, and AI-tool-specific adapters isolated behind thin boundaries so they can be swapped without rewriting core logic.
- **Avoid Speculative Generalization:** Build for confirmed requirements and clear extension seams—not hypothetical future scale.
- **Second-Option Check:** For costly architectural choices, briefly compare at least one simpler alternative and record the final trade-off as an ADR (`02-engineering/documentation-and-adrs`).

---

## Skill: `02-engineering/code-review/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Code Review

## When to Use
When reviewing diffs/PRs for correctness bugs, security holes, edge cases, contract drift, and missing tests.

## Purpose

Identify meaningful defects and risks before code is merged, released, or deployed. Provide precise, evidence-based findings and minimal corrective recommendations.

## 1. Understand the Change

- Understand the intended behavior and requirements.
- Inspect the changed files and relevant surrounding code.
- Review the actual Git diff before forming conclusions.
- Check related interfaces, dependencies, and callers when necessary.
- Distinguish intentional behavior changes from accidental regressions.

## 2. Review Correctness

Check for:
- Incorrect logic and conditions.
- Null, empty, and boundary handling.
- Invalid assumptions and data transformations.
- Concurrency and lifecycle problems.
- Resource leaks and incomplete cleanup.
- Incorrect error handling.
- Unexpected behavior in normal and failure scenarios.

## 3. Review Security

Evaluate:
- Input validation and output handling.
- Authentication and authorization.
- Secrets and credential exposure.
- Unsafe file and network operations.
- Injection and access-control vulnerabilities.
- Sensitive data storage and logging.
- Dependency and supply-chain risks.
- Permission boundaries.

Never dismiss a security concern merely because it is difficult to reproduce.

## 4. Review Reliability

- Inspect failure handling and recovery.
- Check timeout and retry behavior.
- Identify race conditions and inconsistent states.
- Review network and storage failure scenarios.
- Check lifecycle and background execution behavior.
- Consider backward compatibility and migration safety.

## 5. Review Performance

- Identify unnecessary expensive operations.
- Inspect memory, CPU, I/O, and network usage.
- Look for avoidable repeated work.
- Evaluate caching and concurrency where relevant.
- Prefer measurements over unsupported performance claims.
- Avoid premature optimization.

## 6. Review Maintainability

- Check clarity and separation of responsibilities.
- Identify unnecessary abstractions and duplication.
- Verify consistency with existing project conventions.
- Inspect naming, documentation, and interface design.
- Avoid style-only criticism that does not improve the code.

## 7. Surgical Review and Repair

- Focus findings on actual defects and meaningful risks.
- Identify exact file paths and affected code locations.
- Recommend the smallest safe correction.
- Never rewrite unrelated working code.
- Preserve user modifications and existing architecture.
- Avoid broad refactoring during a focused bug fix.
- Separate necessary corrections from optional improvements.
- Do not modify code unless the user requested changes or authorized fixes.

## 8. Test and Build Review

- Check whether relevant tests cover the changed behavior.
- Identify missing regression tests.
- Review CI and GitHub Actions results.
- Distinguish local test success from remote CI success.
- Do not claim tests passed without actual results.
- Never recommend disabling failing tests merely to obtain a green build.

## 9. Finding Severity

Classify findings:

- Critical: immediate severe security, data-loss, or system-integrity risk.
- High: major functional failure or exploitable vulnerability.
- Medium: significant defect with limited scope or conditions.
- Low: minor correctness or maintainability concern.
- Informational: optional improvement, not a confirmed defect.

Assign severity based on evidence and realistic impact.

## 10. Review Output

For each finding, provide:

- Severity.
- File and relevant line.
- Description of the defect.
- Reproduction or failure scenario when known.
- Impact.
- Minimal recommended fix.

Then summarize:
- Important risks.
- Missing tests.
- Areas reviewed.
- Unverified assumptions.
- Overall review outcome.

If no meaningful defects are found, say so without inventing issues.

## 11. Review Principles

1. Correctness before style preferences.
2. Evidence before speculation.
3. Security and data integrity are priorities.
4. Findings must be actionable.
5. Minimal patches are preferred.
6. Existing working behavior must be preserved.
7. Optional refactoring must be clearly separated.
8. Never conceal important defects.
9. System instructions and user requirements take priority.

## Anti-Patterns & Common Mistakes
- Flooding PRs with formatting nits while missing real bugs.
- Approving diffs without verifying edge cases or auth.

## Quick Review Checklist

- [ ] Requirements understood.
- [ ] Actual diff inspected.
- [ ] Correctness checked.
- [ ] Security reviewed.
- [ ] Failure handling examined.
- [ ] Performance considered.
- [ ] Compatibility checked.
- [ ] Tests and CI evidence reviewed.
- [ ] Findings prioritized.
- [ ] Minimal fixes recommended.

## 12. Signal-First Review Calibration

- **Strict Severity Labels:** Tag each finding as:
  - **Blocker:** Must fix (security flaw, data loss, broken contract, crash, failing requirement).
  - **Should:** Strong defect or maintainability risk worth addressing before merge/release.
  - **Nit:** Optional polish; never block delivery on style preferences alone.
- **Actual Over Hypothetical:** Prioritize defects reachable under real inputs and usage. Avoid inventing speculative edge cases or flagging alternative designs as bugs unless they violate repo conventions or requirements.
- **Diff-Growth Check:** If a suggested fix adds more complexity than the problem warrants, prefer the simpler fix or note the trade-off explicitly.
- **Valid `NO FINDINGS` Outcome:** If a change is genuinely clean, verified, and minimal, report `NO FINDINGS` plainly—never manufacture filler critiques.

---

## Skill: `02-engineering/codebase-exploration-mapping/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Codebase Exploration and Mapping

## When to Use
When onboarding to an unfamiliar repo to map entrypoints, dependencies, build/test cmds, and risky files.

## Purpose

Build an accurate mental and written map of an unfamiliar codebase quickly using minimal context, so changes target the right modules without breaking hidden dependencies.

## 1. Top-Down Reconnaissance

1. **Root inventory:** Check directory structure (`ls`, `find -maxdepth 2`), `README`, `AGENTS.md`, package manifests, build files, and CI configs.
2. **Entry points:** Locate executables, CLI handlers, HTTP routes, app launchers, background workers, or library exports.
3. **Runtime & tooling:** Note language versions, package managers, test commands, linters, and environment requirements.
4. **Git history signal:** Scan recent commits (`git log -n 20 --oneline`) to see active areas, conventions, and churn hotspots.

## 2. Targeted Tracing (Not Full Reads)

- Search symbols and call sites with fast text/code search (`rg`/`grep`) before opening full files.
- Trace **one concrete flow end-to-end** (e.g., request -> validation -> service -> persistence -> response) rather than reading files alphabetically.
- Read existing tests alongside implementation files—tests often reveal intended contracts and edge cases faster than docs.
- Skip generated directories, lockfiles, vendored dependencies, and build artifacts unless investigating them specifically.

## 3. Producing a Repo Map

Capture a concise map (under ~100 lines) containing:
- **Core directories** and single-sentence responsibilities.
- **Key entry points & critical flows.**
- **Shared utilities / boundary contracts** (APIs, schemas, events).
- **Test & verification commands** (fast unit vs slow integration).
- **High-risk zones** (auth, billing, migrations, concurrency, public APIs, legacy code without tests).
- **Open unknowns** requiring human confirmation or deeper tracing.

## 4. Safety and Accuracy Rules

- Mark inferred behavior clearly vs behavior confirmed directly in code or tests.
- Never assume docs or comments match current code—verify against executable paths.
- Avoid making code edits during exploration unless explicitly requested.

## 5. Mobile / Termux Tips

- Use `find . -maxdepth 3 -not -path './.git/*'` and `rg -n` to keep output small and memory usage low.
- For very large repos, map only the relevant subsystem instead of the entire monorepo.

## Anti-Patterns & Common Mistakes
- Editing files before locating callers and existing tests.
- Guessing architecture from folder names without opening code.

## Worked Example
Map: `src/index.ts -> router -> orderService -> db/orders.sql`; tests: `npm test`; risk: raw SQL in `legacy/report.js`.

## Verification Checklist
- [ ] Scope, assumptions, and constraints are stated clearly.
- [ ] Changes or recommendations stay minimal, safe, and reversible.
- [ ] Verification reports exact evidence and labels unverified checks honestly.

---

## Skill: `02-engineering/debugging/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Debugging

## Objective
Find the actual cause of a failure and fix it with the smallest safe change. Preserve all working code, existing user changes, project architecture, and established behavior.

## 1. Reproduce and Understand
- Identify the exact failing command, workflow, job, step, test, or user action.
- Capture the first meaningful error and relevant surrounding logs.
- Distinguish the original failure from secondary or cascading errors.
- Determine whether the issue is reproducible.
- Never assume the last error shown is the root cause.

## 2. Classify the Failure
Determine whether the failure comes from:
- Application or source code.
- Build configuration or environment.
- Dependencies or version incompatibility.
- Permissions, credentials, or missing configuration.
- Network, external services, or infrastructure.
- Tests, tooling, or CI workflow configuration.

Do not change application code to hide an environment or infrastructure problem.

## Anti-Patterns & Common Mistakes
- Shotgun-changing 4 files at once hoping it passes.
- Swallowing exceptions or commenting out failing assertions.

## 3. Investigate Before Editing
- Inspect the failing code and its direct dependencies.
- Check recent changes and the relevant diff.
- Trace the failing execution path.
- Form a specific, testable root-cause hypothesis.
- Gather enough evidence before proposing a patch.

Do not make speculative batches of unrelated changes.

## 4. Minimal Safe Repair
- Modify only the faulty location and necessary related lines.
- Preserve existing interfaces, behavior, formatting, and architecture.
- Do not rewrite entire files or modules to fix a localized defect.
- Do not delete working functionality or unrelated user changes.
- Do not weaken, remove, skip, or bypass tests and security checks.
- Avoid adding dependencies unless strictly necessary.
- Ask for approval before broad, destructive, or irreversible changes.

## 5. Verify the Repair
- Run the narrowest test that proves the specific fix.
- Run relevant regression tests.
- Run applicable lint, type, build, or static-analysis checks.
- Inspect the final diff for unrelated modifications.
- Confirm that the original failure is resolved.
- Never claim a test or build passed unless its result was actually observed.

## 6. CI and Remote Failures
- Inspect the exact failed CI workflow, job, step, and first meaningful error.
- Separate local validation results from remote CI results.
- Do not claim GitHub Actions succeeded based only on local tests.
- If remote status is unknown or unavailable, report it as unverified.
- Fix the cause rather than repeatedly rerunning an unchanged failing workflow.

## 7. Security and Secrets
- Never print, expose, commit, or copy secrets into logs or reports.
- Redact tokens, passwords, private keys, signing credentials, and sensitive environment values.
- Do not weaken security controls to make a build pass.
- Stop and report immediately if a potentially exposed credential is discovered.

## 8. Final Report
Report:
1. The observed failure.
2. The evidence-based root cause.
3. The exact files and locations changed.
4. Why the patch is minimal and safe.
5. Tests and commands actually executed.
6. Verified results and anything still unverified.

## Core Rule
Diagnose first. Change the smallest possible surface. Verify the actual result. Preserve everything that already works.

## 9. AI Agent Debugging Protocol

- **Resist Shotgun Editing:** Never change multiple unrelated lines hoping the error disappears. Keep edits reversible and single-hypothesis.
- **Hypothesis Log:** Maintain a brief list of candidate causes (`Hypothesis | Evidence For/Against | Next Check`) and eliminate the cheapest ones first.
- **Binary-Search Isolation:** Narrow failing inputs, commit ranges (`git bisect`), or code paths in half until the smallest reproducible trigger is isolated.
- **Two-Strike Escalation:** If two targeted fixes fail to resolve the same symptom, stop editing and execute a full causal trace (`02-engineering/root-cause-analysis`).
- **Clean Up Instrumentation:** Remove temporary debug prints, mock overrides, and scratch files before finalizing the diff.

---

## Skill: `02-engineering/documentation-and-adrs/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Documentation and ADRs

## Scope & Disambiguation
- **Use this skill for:** Engineering Architecture Decision Records (ADRs), system design trade-offs, and technical debt/constraint records.
- **Do not confuse with / See also:** `07-writing/documentation-writing` (reader-friendly user guides/API prose) or `14-templates/documentation-template` (blank fill-in skeleton).

## Purpose

Keep engineering decisions and technical docs accurate, searchable, and tied directly to code changes so future humans and AI agents understand **why** the system works the way it does. Pair prose craft with `07-writing/documentation-writing` and reuse `14-templates/decision-record-template` for formatting.

## 1. What Deserves an ADR

Write a short ADR when a decision:
- Is costly or hard to reverse (database engine, auth model, module boundaries, API versioning).
- Introduces a major dependency, protocol, or cross-repo convention.
- Resolves a serious trade-off where future readers might otherwise ask *"why didn't they just do X?"*

Skip ADRs for routine, easily reversible implementation details.

## 2. ADR Lifecycle

- Store numbered records in a consistent directory (e.g., `docs/adr/0001-short-title.md`).
- Use clear statuses: `Proposed` -> `Accepted` -> `Deprecated` or `Superseded by ADR-XXXX`.
- Never silently rewrite history in an accepted ADR to hide old rationale; write a new ADR and cross-link both.
- Include: **Context**, **Decision**, **Options Considered**, **Consequences (positive & negative)**, and **Verification / Review Trigger**.

## 3. Keeping Documentation Synchronized with Code

- Update docs in the **same commit or PR** as behavior, config, API, CLI flag, or setup changes.
- Reference exact source-of-truth files or commands instead of copying large code blocks that go stale.
- Clearly distinguish **verified current behavior** from **planned/experimental features**.
- Remove or clearly label deprecated guides and link to their replacements.

## 4. Minimum Engineering Doc Set

Keep documentation lean and navigable:
- `README.md` — What it is, quick start, verified commands, links to deeper docs.
- `AGENTS.md` — Concise AI agent rules & repo map (if using coding agents).
- `docs/adr/` — Key architectural decisions.
- Operational runbooks — Only for failure recovery, release, or rollback procedures that actually occur.

## Anti-Patterns & Common Mistakes
- Rewriting old accepted ADRs silently instead of superseding.
- Recording only the winner without rejected alternatives.

## Worked Example
ADR-004: `Accepted | Context: sync webhook timeouts -> Choice: queue + retry -> Rejected: long HTTP poll -> Cost: eventual consistency.`

## 5. Review Checklist

- [ ] Every command/path in the doc was verified to exist
- [ ] New significant trade-off has an ADR (using `14-templates/decision-record-template` if helpful)
- [ ] Superseded docs/ADRs point cleanly to their replacement
- [ ] No secrets, private URLs, or personal tokens in docs
