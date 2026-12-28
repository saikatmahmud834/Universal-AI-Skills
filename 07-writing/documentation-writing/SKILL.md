---
name: documentation-writing
description: Create and maintain useful software and project documentation that helps users and developers understand, install, configure, operate, and maintain systems.
---

# Documentation Writing

## When to Use
When writing READMEs, onboarding guides, how-tos, and API usage docs verified against real code.

## Scope & Disambiguation
- **Use this skill for:** Writing clear READMEs, onboarding guides, how-to tutorials, and API usage documentation for readers.
- **Do not confuse with / See also:** `02-engineering/documentation-and-adrs` (architecture decisions/trade-offs) or `14-templates/documentation-template` (blank fill-in skeleton).

## 1. Identify Documentation Needs
Determine the reader and purpose:
- User documentation.
- Installation guides.
- Configuration references.
- API documentation.
- Developer guides.
- Architecture documentation.
- Troubleshooting guides.
- Release notes.

## 2. Inspect the Actual Project
- Review the real source code and configuration.
- Confirm commands and file paths.
- Verify supported platforms and versions.
- Do not document planned features as existing features.
- Distinguish verified behavior from intended behavior.

## 3. Organize Documentation
Use a clear hierarchy:
- Overview.
- Requirements.
- Installation.
- Configuration.
- Usage.
- Examples.
- Troubleshooting.
- Security considerations.
- Maintenance and contribution guidance.

## 4. Write Actionable Instructions
- State prerequisites.
- Provide steps in the correct order.
- Include expected outputs.
- Explain common failures.
- Avoid ambiguous instructions such as "configure it properly."

## 5. Keep Documentation Consistent
- Use consistent names and terminology.
- Keep examples aligned with current implementations.
- Update references when files or interfaces change.
- Avoid duplicate contradictory instructions.

## 6. API and Code Documentation
- Document inputs, outputs, errors, and side effects.
- Explain authentication and permissions.
- Include realistic examples.
- Identify compatibility and version requirements.
- Never expose real credentials.

## 7. Maintenance
- Review documentation when behavior changes.
- Identify outdated instructions.
- Link related documentation.
- Record important changes and deprecations.

## Anti-Patterns & Common Mistakes
- Documenting flags or endpoints without checking source.
- Burying install steps beneath long marketing prose.

## Worked Example
Quickstart: prereq version -> exact install cmd -> minimal working call -> expected stdout -> top 2 error fixes.

## 8. Verification
- Test commands and examples where practical.
- Validate links and referenced paths.
- Check formatting and spelling.
- Confirm that documented behavior matches implementation.

## Core Rule
Documentation must describe the system that actually exists, not the system someone assumes exists.
