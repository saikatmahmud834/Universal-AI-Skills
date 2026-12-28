---
name: api-testing
description: Validate API contracts, authentication, authorization, input handling, error responses, reliability, and backward compatibility.
---

# API Testing

## When to Use
When testing REST/GraphQL endpoints for status codes, schemas, authz, edge inputs, and error contracts.

## 1. Understand the Contract
- Inspect API documentation and schemas.
- Identify methods, paths, parameters, headers, and response formats.
- Understand authentication and authorization requirements.
- Identify versioning and compatibility expectations.

## 2. Positive Testing
- Verify valid requests.
- Check response status codes and schemas.
- Validate returned data and side effects.
- Confirm expected persistence and state transitions.

## 3. Negative Testing
- Test missing and malformed parameters.
- Test invalid data types and boundary values.
- Test unsupported methods and content types.
- Verify consistent and safe error responses.
- Ensure internal secrets and stack traces are not exposed.

## 4. Authentication and Authorization
- Test missing, invalid, expired, and revoked credentials.
- Verify role and resource ownership restrictions.
- Test unauthorized access to protected operations.
- Confirm authorization is enforced by the trusted service.

## 5. Security Testing
- Test input validation and injection defenses.
- Check rate limiting and abuse controls.
- Validate redirect and URL handling.
- Ensure sensitive fields are not leaked.
- Never use real credentials in test fixtures.

## 6. Reliability
- Test timeouts and unavailable services.
- Verify retry and idempotency behavior.
- Test duplicate requests where relevant.
- Check pagination and large responses.
- Verify appropriate error handling for partial failures.

## 7. Compatibility
- Validate documented API versions.
- Check backward compatibility for existing clients.
- Review schema changes.
- Verify serialization and date/time formats.
- Do not silently break established contracts.

## 8. Automation
- Use repeatable test collections or contract tests.
- Keep environments and test data isolated.
- Avoid arbitrary sleeps.
- Store test credentials securely.
- Redact tokens and personal information from logs.

## 9. Diagnosis and Repair
- Locate the failing request-response boundary.
- Separate server defects, client defects, and environment issues.
- Fix only the verified cause.
- Preserve unrelated code and API behavior.

## 10. Reporting
Record endpoint, scenario, expected response, actual response, evidence, security impact, and verification status.

## Core Rule
Test API contracts, access boundaries, errors, and compatibility with repeatable requests and evidence.

## Anti-Patterns & Common Mistakes
- Testing only HTTP 200 happy paths.
- Skipping negative authz, pagination, and rate-limit cases.

## Worked Example
Assert `POST /orders` without auth -> `401`; with user A token on user B ID -> `403/404`; invalid qty `-1` -> `400` + schema check.

## Verification Checklist
- [ ] Scope, inputs, and pass/fail criteria are explicit.
- [ ] Edge cases and failure paths are verified.
- [ ] Output/test evidence is reported honestly (never claim unrun checks passed).
