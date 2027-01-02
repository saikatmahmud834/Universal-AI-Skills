---
name: "multi-agent-orchestration"
description: "Coordinate hub-and-spoke sub-agents cleanly using strict Task Packets, read-only parallel fan-out, serialized writes, conflict resolution, and failure circuit breakers."
license: "MIT"
---

# Multi-Agent Orchestration

## When to Use
- Large independent tasks where parallel read-only exploration, research, or multi-perspective review saves significant time.
- Separating specialized roles (explorer, reviewer, tester, writer) under one coordinating orchestrator.

## When Not to Use
- Small sequential tasks, single-file fixes, or tightly coupled edits where one focused agent is faster and less error-prone.

## Purpose
Gain parallelism without chaos, file collisions, or hallucinated consensus by enforcing narrow Task Packets, serialized writes, and evidence-based merging.

## Decision Rules
- **If** Subtasks are read-only and independent (e.g., auditing 3 modules or comparing 2 docs) -> **Then** Fan out in parallel with strict per-worker file/topic scope and concise output schema.
- **If** Multiple workers need to modify files -> **Then** Serialize writes through a single writer OR assign strictly disjoint file ownership with zero overlap.
- **If** Sub-Agent A and Sub-Agent B return contradictory findings -> **Then** Never average or guess—inspect the underlying primary file/command evidence directly to resolve the conflict.
- **If** A worker stalls, loops, or misses its output contract twice -> **Then** Terminate/discard that worker, narrow the packet, or complete the step directly in the orchestrator.

## Workflow
1. Confirm multi-agent overhead is genuinely justified over a single-agent pass.
2. Decompose work into independent units and issue each worker a strict Task Packet.
3. Run read-only exploration/review workers in parallel; keep writes serialized or strictly non-overlapping.
4. Collect worker results, verify key claims against primary files/outputs, and resolve conflicts by evidence.
5. Synthesize one coherent result or apply one verified patch, then run unified verification.

## Output Contract
- **worker_task_packet_schema:**
  - Role & Single Objective (1 sentence)
  - Exact Allowed Scope (files/URLs/tools permitted)
  - Read-Only or Owned Write Paths
  - Required Return Format (max bullets/JSON fields)
  - Stop Condition (when to halt and report blocked)

## Failure Recovery
- **Failure:** Two workers accidentally propose conflicting edits to the same file -> **Recovery:** Reject both raw merges; synthesize one clean patch in the orchestrator and re-run full verification.
- **Failure:** Worker returns verbose dump instead of structured findings -> **Recovery:** Extract only verified file:line evidence before merging into main context.

## Anti-Patterns
- Spawning 5 agents for a trivial 10-line bugfix.
- Letting two parallel agents edit the same files simultaneously.
- Trusting a sub-agent's 'looks good' claim without verifying primary evidence.
- Giving workers vague open-ended prompts with no scope or output cap.

## Worked Example
- **scenario:** Pre-release audit of a new Android sync feature.
- **orchestration:**
  - Parallel Read-Only Fan-Out: Worker A (security audit on auth/storage files) + Worker B (concurrency/edge-case review on WorkManager files).
  - Orchestrator verifies reported file:line issues directly and resolves 1 disagreement on retry backoff.
  - Single Writer applies one clean consolidated patch and runs ./gradlew :app:testDebugUnitTest :app:lintDebug.

## Auto-Switch Triggers (Load Next Skill When)
- If Breaking a complex feature into ordered vertical milestones first -> load `planning`
- If Keeping main orchestrator context lean while merging worker outputs -> load `context-management`
- If Final sign-off after merging agent outputs -> load `verification`

## Verification Checklist
- [ ] Multi-agent approach clearly beat single-agent execution for this task.
- [ ] Every worker received a bounded Task Packet with scope and output format.
- [ ] No parallel overlapping file writes occurred.
- [ ] All merged findings and final changes were verified against primary evidence.
