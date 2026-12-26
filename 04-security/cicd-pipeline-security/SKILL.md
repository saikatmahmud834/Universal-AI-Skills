---
name: cicd-pipeline-security
description: Secure CI/CD workflows, automation permissions, build environments, secrets, artifact handling, and release approvals.
---

# CI/CD Pipeline Security

## 1. Workflow Inspection
- Identify triggers, jobs, dependencies, and permissions.
- Review every action and external script.
- Understand which branches and events can execute workflows.
- Identify which jobs can access secrets or publish artifacts.

## 2. Least-Privilege Permissions
- Set explicit workflow and job permissions.
- Grant only required repository scopes.
- Avoid unnecessary write access.
- Separate validation permissions from release permissions.
- Restrict privileged jobs to trusted events and branches.

## 3. Third-Party Actions
- Prefer trusted and maintained actions.
- Pin actions to verified full commit SHAs where practical.
- Review source code and release history.
- Avoid executing untrusted pull-request code with privileged secrets.
- Monitor action updates and vulnerabilities.

## 4. Secret Protection
- Use GitHub Actions secrets or approved secret managers.
- Never hardcode credentials in workflow files.
- Never print secret values.
- Prevent secrets from reaching untrusted jobs and artifacts.
- Rotate credentials after confirmed exposure.

## 5. Pull Request Safety
- Treat external pull-request content as untrusted.
- Avoid privileged pull_request_target patterns that execute untrusted code.
- Separate untrusted validation from trusted deployment.
- Require review for sensitive workflow modifications.

## 6. Development Validation Gate
Required development checks should include applicable:
- Secret scanning.
- Unit tests.
- Static analysis and lint.
- Debug build.
- Dependency security checks.

A failed, skipped, or missing required check must not be treated as success.

## 7. Release Gate
- Release must depend on successful development validation.
- Validate the exact source commit being released.
- Keep signing credentials restricted to trusted release jobs.
- Prevent unvalidated commits from producing publishable releases.
- Record source commit identity and build provenance.
- Verify release artifacts before publication.

## 8. Artifact Security
- Avoid uploading credentials, keystores, or sensitive temporary files.
- Restrict artifact access and retention.
- Verify artifact integrity.
- Generate checksums when appropriate.
- Avoid publishing debug or intermediate artifacts unintentionally.

## 9. Failure Handling
- Inspect the exact failed job and first meaningful error.
- Fix the actual cause with a minimal patch.
- Do not disable required checks to make workflows green.
- Rerun and verify the relevant workflow.
- Distinguish local success from remote CI success.

## 10. Final Report
Report workflow permissions, checks, secret handling, release dependencies, artifact controls, and verified enforcement status.

## Core Rule
Untrusted code must not gain privileged access. Development validation must succeed before release is permitted.
