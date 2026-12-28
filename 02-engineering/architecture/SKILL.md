---
name: software-architecture
description: Design, evaluate, and improve software architecture, system boundaries, APIs, data flows, scalability, reliability, security, and maintainability.
---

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
