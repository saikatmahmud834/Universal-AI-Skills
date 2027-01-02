---
name: "hooks-and-automation"
description: "Design fast, deterministic, portable pre-tool, post-edit, git, and completion hooks with explicit exit-code contracts and loop-prevention guardrails."
license: "MIT"
---

# Hooks and Automation

## When to Use
- Configuring deterministic guardrails (secret-write blockers, post-edit formatters/linters, git pre-commit hooks, stop-time checks).
- Replacing fragile prompt reminders with automated mechanical enforcement.

## When Not to Use
- One-off manual scripts or slow multi-minute CI/CD deployment pipelines (use cicd-pipeline-security).
- Soft subjective style advice that cannot be checked deterministically.

## Purpose
Enforce safety and code quality automatically across CLI, IDE, and Termux with fast, idempotent, auditable hooks that never freeze sessions or hide failures.

## Decision Rules
- **If** AI agent might violate a boundary mid-session (editing .env, running rm -rf) -> **Then** Use an Agent PreToolUse hook that fails closed (exit 2).
- **If** Rule must apply equally to humans and all AI tools before commit -> **Then** Use a version-controlled Git pre-commit hook.
- **If** Check takes >10 seconds or requires clean runners -> **Then** Place it in CI pipeline, not in PreToolUse/PostToolUse.
- **If** Rule requires human judgment (naming, architecture) -> **Then** Keep it in AGENTS.md prompt rules, not a hook.

## Workflow
1. Select the right enforcement layer (Agent Hook vs Git Hook vs CI vs Prompt Rule).
2. Define exit-code contract: 0 = pass (quiet), 2 = policy block, 1 = runtime error; emit <=3 actionable lines on failure ([WHAT] | [TARGET] | [FIX]).
3. Enforce latency (<3s) and hard timeout (<10s) plus 1-pass auto-fix cap to prevent infinite PostToolUse loops.
4. Write POSIX-portable script inside scripts/hooks/ (compatible with Linux, macOS, Termux) with zero network mutations.
5. Test both pass and block cases explicitly before enabling.

## Output Contract
- **required_artifacts:**
  - Version-controlled portable hook script under scripts/hooks/
  - Documented exit-code contract and timeout/fail-closed policy
  - Verified pass + block test cases

## Failure Recovery
- **Failure:** Hook causes a false-positive block -> **Recovery:** Narrow the exact matcher in version control with a reason comment; never disable security hooks globally.
- **Failure:** Required scanner binary is missing locally -> **Recovery:** Security hooks MUST fail closed with BLOCKED: missing <tool>; optional formatters may warn and pass.

## Anti-Patterns
- Running 2-minute test suites inside PostToolUse on every single edit.
- Dumping 300 lines of linter noise into hook stdout and poisoning context.
- Allowing auto-fix hooks to loop infinitely when two rules conflict.
- Swallowing security check failures with '|| true' or running git push inside hooks.

## Worked Example
- **scenario:** POSIX Pre-Edit Secret Guard (scripts/hooks/guard-secrets.sh).
- **script_lines:**
  - #!/usr/bin/env sh
  - case "${1:-}" in *.env|*.env.*|*.pem|*.key|*.keystore|*google-services.json)
  -   echo "BLOCKED: sensitive path ${1:-} | FIX: edit .env.example or ask human" >&2; exit 2 ;;
  - esac; exit 0

## Auto-Switch Triggers (Load Next Skill When)
- If Hardening full GitHub Actions or CI/CD pipelines -> load `cicd-pipeline-security`
- If Auditing secrets across git commits and configs -> load `secrets-protection`

## Verification Checklist
- [ ] Correct enforcement layer selected (Agent Hook vs Git Hook vs CI vs Prompt).
- [ ] Script is POSIX-portable, version-controlled, fast (<3s), and idempotent.
- [ ] Pass output is quiet; block output gives exact fix in <=3 lines.
- [ ] Security hooks fail closed; auto-fix hooks cap retries against infinite loops.
- [ ] Zero network mutations or unapproved destructive actions inside hooks.
