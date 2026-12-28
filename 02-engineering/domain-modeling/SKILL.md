---
name: domain-modeling
description: Model software domains with clear ubiquitous language, bounded contexts, entities, value objects, aggregates, invariants, and state transitions before designing schemas or APIs.
---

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
