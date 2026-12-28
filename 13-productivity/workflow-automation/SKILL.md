---
name: workflow-automation
description: "Identify high-ROI manual workflows, simplify before automating, design reliable triggers and failure handling, ensure idempotency, and document maintainable automations."
---

# Workflow Automation

Use this skill when deciding what to automate, designing scripts/shortcuts/no-code flows/CI steps, replacing repetitive manual tasks, or auditing fragile automations.

## Core Principles

- **Simplify and eliminate before automating:** Automating a bad or unnecessary process just creates faster waste.
- **Automate proven, stable repetition:** Do a task manually a few times first so edge cases are understood before coding it.
- **Fail loudly and safely:** Silent automation failures corrupt data or miss deadlines unnoticed.
- **Design for idempotency:** Re-running an automation on the same input should not duplicate messages, charges, or records.

## Step-by-Step Workflow

### 1. Screen Automation Candidates
Prioritize tasks that are:
- **Frequent & predictable** (daily/weekly, consistent input-output structure).
- **Error-prone when done manually** (copy-pasting, formatting, renaming, checklist checks).
- **Low-ambiguity** (clear rules rather than nuanced judgment calls).
- **High net ROI:** Compare `(time saved + errors avoided) per year` vs `(build time + debugging + ongoing maintenance)`.

Skip automating rare one-off chores that take less time manually than maintaining a script.

### 2. Map the Manual Process First
Write down clearly:
- **Trigger:** What starts the workflow (schedule, file arrival, webhook, command)?
- **Inputs & schema:** Where data comes from, formats, and required fields.
- **Decision rules:** Exact branching conditions and defaults.
- **Outputs & side effects:** Files created, messages sent, records updated.
- **Exceptions:** Missing inputs, duplicates, API downtime, unexpected formats.

Delete redundant steps before implementing.

### 3. Build Safely in Small Slices
1. **Dry-run / preview mode:** Log planned actions before deleting, overwriting, emailing, or pushing externally.
2. **Idempotency keys / duplicate checks:** Check whether an item was already processed before acting.
3. **Least-privilege credentials:** Store secrets in environment variables, OS keychains, or CI secret stores—never hard-code tokens in scripts or workflow files.
4. **Input validation & timeouts:** Reject malformed input early; bound retries with backoff for transient network failures.
5. **Human-in-the-loop gate:** Require explicit confirmation for irreversible, external, or financial side effects (e.g., publishing, deleting, sending bulk messages, pushing to `main`).

### 4. Add Observability & Failure Handling
- Write clear, concise logs (timestamp, input identifier, action taken, status, error detail—no secrets).
- Notify on failure (exit non-zero, alert, or summary report) rather than swallowing exceptions silently.
- Define rollback/recovery steps if a run stops halfway.

### 5. Document & Maintain
Attach a short README/header covering:
- Purpose & owner
- Trigger & dependencies
- Required env vars/secrets (names only, never values)
- How to run manually, test safely, and disable quickly

Review automations periodically to remove dead flows and rotate expiring credentials.

## Common Pitfalls

- Automating an unstable workflow whose requirements change every week.
- Hard-coding API keys or passwords inside scripts/YAML.
- Swallowing errors (`|| true`, empty `catch`) so failures stay invisible for months.
- Building brittle UI click-macros when a clean CLI, API, or file-based trigger exists.
- Creating undocumented "mystery scripts" nobody remembers how to pause or fix.

## Worked Example
Trigger: weekly CSV drop -> Validate headers -> Dedup -> Slack alert on failure (manual fallback documented).

## Completion Checklist

- [ ] ROI justifies building and maintaining the automation.
- [ ] Manual steps were simplified and edge cases mapped first.
- [ ] Safe dry-run, input checks, and idempotency protections exist.
- [ ] Secrets are stored outside code with least-privilege permissions.
- [ ] Failures notify clearly and recovery/disable steps are documented.
