---
name: "domain-modeling"
description: "Model clean business concepts using Entities, Value Objects, Aggregates, and State Machines that make illegal states unrepresentable and isolate domain logic from DB/API DTOs."
license: "MIT"
---

# Domain Modeling & Invariant Design

## When to Use
- Designing core business models, workflows, status lifecycles, or pricing/permission rules.
- Fixing 'anemic' or bug-prone models plagued by primitive obsession, invalid flag combos, or leaked DB/JSON schemas.

## When Not to Use
- Simple pass-through CRUD forms with zero invariants or state transitions.
- Low-level infrastructure plumbing unrelated to business rules.

## Purpose
Encode business rules and valid state transitions directly into types and aggregates so bugs become compile-time or boundary errors instead of silent data corruption.

## Decision Rules
- **If** A concept has no identity of its own and is defined purely by its value (Money, Email, DateRange, ShotId) -> **Then** Model it as an immutable Value Object validating invariants on construction—never pass raw String/Int/Double everywhere.
- **If** Two boolean flags can form an impossible state (e.g., isPaid=true AND isCancelled=true) -> **Then** Replace booleans with an explicit State Machine / Sealed Type (Pending | Paid | Cancelled | Refunded) carrying only state-valid fields.
- **If** Multiple entities must change atomically to preserve an invariant -> **Then** Group them inside one Aggregate with a single Aggregate Root enforcing all mutations; reference other aggregates by ID only.
- **If** External API JSON or SQL/Room table shape differs from clean business logic -> **Then** Keep explicit DTO/Entity mappers at the boundary—never leak persistence or third-party JSON quirks into core domain models.

## Workflow
1. Capture exact Ubiquitous Language (terms domain experts actually use) and list hard business invariants.
2. Separate Entities (stable ID over time), Value Objects (immutable validated values), and Domain Events (facts that happened).
3. Design explicit State Machines / Sealed Types so illegal states cannot be constructed.
4. Define Aggregate boundaries around strict transactional consistency; keep aggregates small.
5. Place DTO/DB mappers strictly at infrastructure boundaries and write pure unit tests proving every invariant rejects invalid inputs.

## Output Contract
- **model_spec_fields:**
  - Ubiquitous Terms & Hard Invariants
  - Entities, Value Objects & Sealed State Transitions
  - Aggregate Boundaries & Ownership
  - Boundary Mappers (Domain <-> DB/API DTO)

## Failure Recovery
- **Failure:** An Aggregate grows huge and causes lock contention or slow loads -> **Recovery:** Split along true transactional invariants; keep only what MUST change atomically together and synchronize the rest via IDs or domain events.

## Anti-Patterns
- Primitive obsession (using raw Double for currency or raw String for status/IDs everywhere).
- Boolean explosion (isDraft, isPublished, isArchived, isDeleted all independent).
- Letting Room/SQL annotations or third-party API JSON fields dictate core business types.
- Mega-aggregates that load entire object graphs for a single field update.

## Worked Example
- **scenario:** Modeling an Order lifecycle in Kotlin.
- **design:**
  - Value Objects: Money(minorUnits: Long, currency: CurrencyCode) prevents float rounding; OrderId(value: String).
  - Sealed State: sealed interface OrderState { data object Draft; data class Paid(val txId: String, val paidAt: Instant); data class Refunded(val txId: String, val reason: String) }.
  - Invariant: Cannot refund a Draft order—impossible to represent at compile time.

## Auto-Switch Triggers (Load Next Skill When)
- If Mapping modeled aggregates into SQLite/Room tables -> load `room-database`
- If Validating module boundaries around bounded contexts -> load `architecture`
- If Writing pure invariant unit tests first -> load `tdd`

## Verification Checklist
- [ ] Domain terms match real business language (not DB table jargon).
- [ ] Illegal flag combinations are eliminated via sealed types/state machines.
- [ ] Critical values (money, IDs, ranges) are validated immutable Value Objects.
- [ ] Persistence/API DTOs are cleanly separated from core domain types.
