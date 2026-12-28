---
name: integration-testing
description: Verify that connected modules, databases, services, queues, and external boundaries work correctly together.
---

# Integration Testing

## When to Use
When verifying real boundaries across services, repositories, queues, migrations, and DB constraints.

## 1. Objective
Find defects at boundaries between components that isolated unit tests cannot detect.

## 2. Identify Integration Boundaries
- Map the components involved.
- Identify databases, APIs, message queues, storage, and platform services.
- Understand data formats and interface contracts.
- Identify configuration and environment dependencies.

## 3. Test Environment
- Use controlled test infrastructure.
- Isolate test databases and external resources.
- Avoid production credentials and user data.
- Keep test configuration reproducible.
- Document required services and setup.

## 4. Integration Scenarios
Test:
- Successful communication between components.
- Invalid and unexpected responses.
- Timeouts and connection failures.
- Partial failures and retries.
- Transaction consistency.
- Duplicate and out-of-order events where relevant.

## 5. Data Integrity
- Verify persisted data and relationships.
- Check transaction boundaries.
- Confirm serialization and deserialization.
- Test migration and schema compatibility.
- Clean up temporary test data safely.

## 6. External Services
- Use provider sandboxes or controlled test doubles where practical.
- Verify request and response contracts.
- Test rate limits and unavailable services.
- Avoid uncontrolled calls to production systems.

## 7. Reliability
- Test cancellation and resource cleanup.
- Verify retry behavior is bounded.
- Check duplicate processing and idempotency.
- Ensure failures do not silently corrupt data.

## 8. Diagnosis
- Locate the first broken component boundary.
- Inspect request, response, and state transitions.
- Separate configuration failures from application defects.
- Apply minimal corrections.

## Anti-Patterns & Common Mistakes
- Mocking the very database/adapter you claim to integrate.
- Shared mutable test DB state leaking order-dependent flakes.

## Worked Example
Test `OrderRepo.create()` against real temp Postgres/SQLite container verifying unique constraint rollback & transaction atomicity.

## 9. Verification
- Run focused integration tests.
- Run relevant unit and regression tests.
- Record environment and service versions.
- Report unavailable external dependencies honestly.

## Core Rule
Verify real component interactions, data integrity, and failure handling in a controlled environment.
