---
name: "operations-management"
description: "Design reliable, lean operational workflows by mapping value streams, fixing Theory-of-Constraints bottlenecks, writing executable SOPs/SLAs, controlling quality root causes, and planning disruption resilience."
license: "MIT"
---

# Operations, SOPs, Bottlenecks & SLA Resilience

## When to Use
- Mapping SOPs, fixing recurring delivery delays/rework, setting SLAs, planning capacity, managing supplier risk, or building operational continuity plans.

## When Not to Use
- Choosing corporate market positioning (use business-strategy) or one-off finite project schedules (use project-management).

## Purpose
Deliver consistent quality on time at sustainable cost by eliminating real workflow bottlenecks and handoff friction rather than automating broken processes.

## Decision Rules
- **If** Improving a slow or error-prone operational workflow -> **Then** Map the CURRENT end-to-end process and measure wait vs work time FIRST (Theory of Constraints)—optimize ONLY the true bottleneck, never non-bottleneck steps.
- **If** Tempted to automate a chaotic manual workflow immediately -> **Then** SIMPLIFY and STANDARDIZE the process first (clear intake, single owner, checklist)—automating a broken process just creates faster chaos.
- **If** Writing an SOP or operational checklist -> **Then** Keep it runnable by a new operator under pressure: Trigger -> Exact Numbered Steps -> Owner -> Expected SLA -> Escalation/Fallback path.
- **If** One vendor, tool, or single team member is a Single Point of Failure -> **Then** Flag concentration risk immediately and establish cross-training, backup vendor/tool, and recovery priority RTO/RPO.

## Workflow
1. 1. Define Operating Model & Customer SLA Promises.
2. 2. Map Value Stream (steps, handoffs, queues, rework loops, owners).
3. 3. Measure Baseline (cycle time, wait time, first-pass yield, defect rate).
4. 4. Fix #1 Bottleneck via controlled PDCA trial & measure delta.
5. 5. Standardize Runnable SOP + Backup/Resilience Controls.

## Output Contract
- **ops_pack:**
  - Process & Bottleneck Map (Work vs Wait Time)
  - Baseline vs Target SLA Metrics
  - Runnable SOP (Trigger | Steps | Owner | Escalation)
  - Single-Point-of-Failure & Continuity Plan

## Failure Recovery
- **Failure:** Team ignores a 15-page SOP because it is too slow to follow -> **Recovery:** Compress into a 1-page executable checklist embedded right inside the actual tool/form they already use.

## Anti-Patterns
- Optimizing a fast upstream step that only piles bigger queues onto the real bottleneck.
- Automating an unclear broken workflow.
- Measuring busyness/utilization while customer delivery SLAs slip.

## Worked Example
- **scenario:** Support tickets wait 18h in triage before a 15m fix.
- **fix:** Bottleneck is untriaged intake, not engineer speed -> Added 3-category intake form + auto-routing template + clear SLA owner -> cut triage wait 18h -> 2h without hiring.

## Auto-Switch Triggers (Load Next Skill When)
- If Investigating recurring defect root causes deeply -> load `root-cause-analysis`
- If Automating a now-standardized workflow cleanly -> load `workflow-automation`

## Verification Checklist
- [ ] Current workflow mapped and true bottleneck proven by wait/defect data.
- [ ] Process simplified before automation.
- [ ] SOP has clear trigger, owner, SLA, and escalation path.
- [ ] Single points of failure and disruption fallbacks documented.
