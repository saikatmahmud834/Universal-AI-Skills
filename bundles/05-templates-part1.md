# Universal-AI-Skills Bundle: Templates (Part 1/2)

> Auto-generated copyright-safe bundle. Contains 8 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `14-templates/ai-handoff-template/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# AI Handoff Template

## When to Use
- Switching between AI assistants or starting a fresh chat/session.
- Pausing a complex multi-phase project so work can resume accurately.
- Preventing duplicate work, lost context, or unintended overwrites.

## Instructions for AI Assistants
- Keep the handoff self-contained: assume the next assistant has zero prior context.
- Clearly separate **Verified**, **Unverified**, **Blocked**, **Failed**, and **Pending** items.
- Record exact paths, branches, commit hashes, and command outputs.
- Never paste secrets, tokens, passwords, or private signing keys.
- End with one concrete **Immediate Next Action**.

## Template

```markdown
# [Project Name] — AI Handoff

**Date:** [YYYY-MM-DD]
**Repository / Location:** [URL or path]
**Branch / Commit:** [branch @ hash / uncommitted changes present]
**Environment:** [OS, runtime, device, key tools]

## 1. Project Goal
[2–4 sentences describing the end goal and quality bar.]

## 2. Critical Working Rules
1. [e.g., Preserve existing uncommitted changes.]
2. [e.g., Do not commit or push without explicit approval.]
3. [e.g., Complete one phase before starting the next.]
4. [e.g., Never claim a check passed without actual output.]
5. [e.g., Never expose secrets or credentials.]

## 3. Current Status Summary
| Phase / Area | Status | Notes / Evidence |
|---|---|---|
| [Area 1] | [Complete / In Progress / Pending / Blocked] | [Commit, test result, or blocker] |

## 4. Completed & Verified
- [Item] — verified by `[command or output summary]`.

## 5. Issues, Conflicts & Limitations
- **[Issue]:** [Exact evidence, impact, and constraint — do not guess fix]

## 6. Uncommitted / Local State
```text
[Output of `git status --short` or file inventory]
```

## 7. Remaining Roadmap
1. [Next phase/task]
2. [Following phase/task]

## 8. Immediate Next Action
[Exact single step to run first, including copy-pasteable command if applicable.]

## 9. Restrictions
- [Explicit "Do NOT" list: no overwrite, no history rewrite, no commit/push, etc.]
```

## Anti-Patterns & Common Mistakes
- **Vague status claims:** Writing "almost done" or "tests pass" without exact commit hash, file path, or command output.
- **Dropping uncommitted work:** Omitting `git status --short` so the next AI silently overwrites local edits.
- **Leaking secrets:** Pasting `.env` values, tokens, or signing keys into the handoff document.
- **Missing next action:** Ending with a wish list instead of one exact immediate command/step.

## Quality Checklist
- [ ] A brand-new AI assistant can resume immediately without asking basic context questions.
- [ ] Every "Complete" or "Passed" claim cites actual evidence.
- [ ] Local/uncommitted files and conflicts are accurately listed.
- [ ] Zero secrets, tokens, or sensitive credentials are included.

---

## Skill: `14-templates/decision-record-template/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Decision Record (ADR) Template

## When to Use
- Making a hard-to-reverse technical, structural, or process decision.
- Comparing two or more viable options with meaningful trade-offs.
- Preserving *why* a choice was made so future contributors or AI assistants do not revisit settled decisions blindly.

## Instructions for AI Assistants
- Describe the real constraints driving the decision.
- Include at least two realistic options (including "do nothing / keep status quo" when relevant).
- Document both positive and negative consequences honestly.
- Never alter historical ADRs silently; supersede them with a new record.

## Template

```markdown
# Decision Record [ADR-XXXX]: [Short Decision Title]

**Date:** [YYYY-MM-DD]
**Status:** [Proposed / Accepted / Rejected / Superseded by ADR-YYYY]
**Decision Makers:** [Names / Roles]

## 1. Context
[What situation, problem, or constraint forces a decision now?]

## 2. Decision
[State the exact choice clearly in 1–3 sentences.]

## 3. Options Considered
### Option A — [Name]
- **Pros:** [Key benefits]
- **Cons:** [Costs, risks, or limitations]

### Option B — [Name]
- **Pros:** [Key benefits]
- **Cons:** [Costs, risks, or limitations]

## 4. Rationale
[Why was the chosen option selected over the alternatives? Reference criteria.]

## 5. Consequences
- **Positive:** [Expected improvements]
- **Negative / Trade-offs:** [Accepted costs or complexity]
- **Follow-up Actions:** [Concrete tasks or docs to update]

## 6. Revisit Trigger
[What evidence or future change would justify revisiting this decision?]
```

## Anti-Patterns & Common Mistakes
- **Single-option rubber stamp:** Listing only the chosen path without real alternatives or status quo.
- **Hiding trade-offs:** Writing only pros and omitting maintenance cost, latency, or migration risks.
- **Silent rewrites:** Editing an old Accepted ADR instead of creating a new record that supersedes it.

## Quality Checklist
- [ ] Decision statement is unambiguous.
- [ ] Alternatives include fair pros and cons.
- [ ] Negative trade-offs are acknowledged, not hidden.
- [ ] Status and revisit triggers are clearly recorded.

---

## Skill: `14-templates/documentation-template/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Documentation Template

## Scope & Disambiguation
- **Use this skill for:** Copying a clean fill-in-the-blank documentation template structure.
- **Do not confuse with / See also:** `07-writing/documentation-writing` (clarity/editing craft) or `02-engineering/documentation-and-adrs` (engineering ADRs).

## When to Use
- Creating or updating a `README.md`, user guide, setup guide, or operational runbook.
- Documenting architecture, configuration, or repeatable procedures.
- Ensuring documentation matches the actual repository structure and commands.

## Instructions for AI Assistants
- Verify every path, command, flag, and directory against actual repository files.
- Never include real secrets, tokens, keys, or private credentials in examples (use placeholders like `YOUR_API_KEY`).
- Write copy-pasteable commands with expected outputs where helpful.
- Keep structure scannable with clear headings and concise steps.

## Template

```markdown
# [Project / Tool / Procedure Name]

[1–2 sentence summary of what this is and who it is for.]

## Overview
- **Purpose:** [What it solves]
- **Key Capabilities:** [Bullet list]
- **Status:** [Alpha / Beta / Stable / Deprecated]
- **License:** [License / TBD]

## Prerequisites
- [OS / runtime / tool version]
- [Required accounts or permissions — never include real secrets]

## Quick Start
1. **Install / Clone**
   ```bash
   [exact command]
   ```
2. **Configure**
   ```bash
   [config command or env var names with placeholder values]
   ```
3. **Run / Verify**
   ```bash
   [exact verification command]
   ```
   Expected result: `[brief expected output]`

## Project Structure / Key Components
```text
[actual directory tree or key files]
```

## Usage Examples
### [Common Task]
```bash
[command or snippet]
```
[Brief explanation of behavior and options.]

## Troubleshooting
| Symptom | Likely Cause | Fix |
|---|---|---|
| [Error message] | [Cause] | [Step to resolve] |

## Security Notes
- [Where secrets live (outside repo), permissions, safe defaults]

## Contributing & Maintenance
- [How to validate changes, run tests, and submit updates]
```

## Anti-Patterns & Common Mistakes
- **Placeholder drift:** Publishing unverified paths, invented CLI flags, or commands never run cleanly.
- **Real credentials in examples:** Leaving real keys or emails instead of `YOUR_API_KEY` placeholders.
- **Skipping troubleshooting:** Omitting the top 2–3 real failure symptoms and exact fixes.

## Quality Checklist
- [ ] All paths, names, and commands match real files.
- [ ] Zero real secrets or credentials appear in examples.
- [ ] Setup steps work from a clean environment.
- [ ] Troubleshooting covers the most likely failure modes.

---

## Skill: `14-templates/meeting-notes-template/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Meeting Notes Template

## When to Use
- Preparing an agenda before a meeting or review.
- Turning raw transcripts or rough notes into structured decisions and action items.
- Following up asynchronously with teammates who missed the discussion.

## Instructions for AI Assistants
- Extract **decisions** and **action items** separately from general discussion.
- Never assign an owner or deadline unless stated in the source notes; otherwise write `TBD`.
- Keep summaries neutral, concise, and faithful to what was actually discussed.
- Flag unresolved disagreements or blocked items prominently.

## Template

```markdown
# Meeting Notes: [Meeting Title]

**Date / Time:** [YYYY-MM-DD HH:MM TZ]
**Facilitator:** [Name / TBD]
**Attendees:** [List]
**Goal:** [One-line purpose of the meeting]

## 1. Agenda
1. [Topic 1 — timebox]
2. [Topic 2 — timebox]

## 2. Key Discussion Summary
### [Topic 1]
- [Key points, facts shared, concerns raised]

## 3. Decisions Made
| ID | Decision | Rationale / Context | Owner |
|---|---|---|---|
| D1 | [Exact decision] | [Brief reason] | [Name / TBD] |

## 4. Action Items
- [ ] **[Action]** — Owner: [Name / TBD] — Due: [YYYY-MM-DD / TBD] — Status: [Open]

## 5. Open Questions & Parking Lot
- [Deferred topic or unanswered question — who will follow up]

## 6. Next Meeting
- **Date:** [YYYY-MM-DD / TBD]
- **Carry-over items:** [List]
```

## Anti-Patterns & Common Mistakes
- **Mixing ideas with decisions:** Logging casual brainstorm comments inside the Decisions table.
- **Invented owners/dates:** Guessing a teammate's name or due date instead of writing `TBD`.
- **Transcript dumping:** Copying raw rambling chatter instead of crisp conclusions and action verbs.

## Quality Checklist
- [ ] Decisions are explicitly separated from opinions or brainstorm ideas.
- [ ] Every action item starts with a verb and lists an owner (or `TBD`).
- [ ] Unresolved items are captured in Open Questions.
- [ ] No fabricated owners, dates, or commitments appear.

---

## Skill: `14-templates/project-planning-template/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Project Planning Template

## When to Use
- Starting a new project, feature, campaign, or multi-phase initiative.
- Turning a vague goal into clear milestones, deliverables, and owners.
- Tracking execution status, blockers, and scope changes.

## Instructions for AI Assistants
- Fill only confirmed facts. Mark unknown dates, budgets, or owners as `TBD`.
- Clearly separate in-scope items from out-of-scope items to prevent scope creep.
- Break work into small, verifiable deliverables with explicit "Done when" criteria.
- Keep milestones sequential where dependencies exist.

## Template

```markdown
# Project Plan: [Project Name]

**Owner:** [Name / TBD]
**Date:** [YYYY-MM-DD]
**Status:** [Draft / Planned / Active / Blocked / Complete]
**Target Completion:** [YYYY-MM-DD / TBD]

## 1. Objective & Success Criteria
- **Problem / Opportunity:** [What problem are we solving and why now?]
- **Goal:** [Clear outcome statement]
- **Success Metrics:**
  - [Metric 1 + target]
  - [Metric 2 + target]

## 2. Scope
### In Scope
- [Deliverable or capability]

### Out of Scope
- [Explicitly excluded item]

## 3. Milestones & Phases
| Phase | Milestone | Deliverable | Dependencies | Target Date | Status |
|---|---|---|---|---|---|
| 01 | [Name] | [Output] | [None / Phase XX] | [Date / TBD] | [Not started] |

## 4. Work Breakdown
### Phase 01 — [Name]
- [ ] **Task:** [Actionable description] | **Owner:** [Name / TBD] | **Done when:** [Verifiable condition]

## 5. Risks & Mitigations
| Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|
| [Risk] | [L/M/H] | [L/M/H] | [Preventive/fallback step] | [Name / TBD] |

## 6. Assumptions & Open Questions
- **Assumptions:** [List]
- **Open Questions:** [Question — Owner — Needed by]

## 7. Status Log
- **[YYYY-MM-DD]:** [Completed / Next / Blocked]
```

## Anti-Patterns & Common Mistakes
- **Missing out-of-scope list:** Leaving boundaries unstated so scope quietly doubles mid-phase.
- **Fake precision:** Inventing target dates or budgets instead of marking unknowns `TBD`.
- **Unverifiable tasks:** Writing "work on backend" without an objective "Done when" condition.

## Quality Checklist
- [ ] Objective has measurable or verifiable success criteria.
- [ ] In-scope and out-of-scope items are both listed.
- [ ] Every milestone has a clear deliverable and dependency check.
- [ ] Unknown values are marked `TBD`, not fabricated.

---

## Skill: `14-templates/prompt-workflow-template/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Prompt & AI Workflow Template

## When to Use
- Creating repeatable prompts or multi-step AI workflows for teams or open-source libraries.
- Standardizing inputs, constraints, output formats, and quality checks across different AI models.
- Debugging inconsistent or low-quality model outputs.

## Instructions for AI Assistants
- Keep instructions model-agnostic: avoid proprietary syntax unless explicitly required.
- Specify clear input placeholders, hard constraints, and exact output structure.
- Include explicit grounding rules ("if missing info, ask or mark `TBD`").
- Define objective evaluation criteria so prompt revisions can be compared fairly.

## Template

```markdown
# Prompt Workflow: [Workflow Name]

**Purpose:** [What task this prompt automates or improves]
**Target Assistants:** [Universal / Specific models]
**Version:** [v1.0]

## 1. Required Inputs
- `{{INPUT_1}}`: [Description + example]
- `{{OPTIONAL_INPUT}}`: [Description + default if omitted]

## 2. Prompt
```text
Role: [Relevant expertise and perspective]

Objective: [Exact deliverable to produce]

Context / Inputs:
- [Reference {{INPUT_1}}]
- [Reference {{OPTIONAL_INPUT}}]

Constraints:
- Do not fabricate facts, sources, numbers, or file paths.
- If required information is missing, mark it `TBD` or ask up to [N] clarifying questions.
- [Length, tone, language, or safety rules]

Process:
1. [Step 1]
2. [Step 2]
3. [Self-check against quality criteria]

Output Format:
[Exact Markdown/JSON/table schema expected]
```

## 3. Evaluation Rubric
| Criterion | Pass Condition |
|---|---|
| Accuracy | No fabricated claims; grounded in provided inputs. |
| Completeness | All required output sections present. |
| Format | Matches requested schema cleanly. |
| Usefulness | Immediately actionable without heavy rewriting. |

## 4. Known Failure Modes & Guardrails
- **Failure Mode:** [e.g., Hallucinated citations] -> **Guardrail:** [Require source verification or `Unverified` tag]
```

## Anti-Patterns & Common Mistakes
- **Model-locked syntax:** Relying on undocumented vendor tags when a plain prompt works everywhere.
- **Undefined missing-data rule:** Failing to say "mark `TBD` or ask" (triggers hallucinations).
- **Subjective rubric:** Using "make it great" instead of testable pass/fail criteria.

## Quality Checklist
- [ ] Prompt works cleanly without model-specific tricks.
- [ ] Inputs, constraints, and output format are unambiguous.
- [ ] Missing-data behavior is explicitly defined.
- [ ] Evaluation criteria are testable and objective.

---

## Skill: `14-templates/report-template/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Report Template

## When to Use
- Writing progress, audit, technical, analytical, or business reports.
- Summarizing completed work with exact verification status.
- Communicating findings, trade-offs, and next steps to decision-makers.

## Instructions for AI Assistants
- Lead with the bottom line (summary + status) before supporting detail.
- Report exact results only (Passed / Failed / Skipped / Blocked / Unverified).
- Quantify impact when verified data exists; never fabricate numbers.
- Tailor technical depth to the target reader.

## Template

```markdown
# Report: [Title]

**Date:** [YYYY-MM-DD]
**Author:** [Name / Team]
**Audience:** [Executive / Engineering / Public / Client]
**Period / Scope:** [Dates, version, commit, or component]
**Overall Status:** [On Track / Attention Needed / Blocked / Complete]

## 1. Executive Summary
[3–5 concise sentences covering purpose, key results, main risk, and requested decision.]

## 2. Highlights & Key Metrics
| Metric / Check | Result | Target / Baseline | Status | Notes |
|---|---|---|---|---|
| [Item] | [Exact value] | [Target] | [Pass/Fail/Skipped/Blocked/Unverified] | [Context] |

## 3. Detailed Findings
### Finding 1: [Short Title]
- **Observation:** [What was observed]
- **Evidence:** [Log, output, metric, or reference]
- **Impact:** [Low / Medium / High — why it matters]

## 4. Risks, Issues & Limitations
- **Active Risks:** [Risk + mitigation]
- **Known Limitations:** [What was not tested or remains incomplete]

## 5. Recommendations & Action Plan
| Priority | Action | Owner | Target Date | Expected Outcome |
|---|---|---|---|---|
| P1 | [Action] | [Owner / TBD] | [Date / TBD] | [Outcome] |

## 6. Appendix (Optional)
- [Raw outputs, command list, methodology, or supporting links]
```

## Anti-Patterns & Common Mistakes
- **Burying the headline:** Forcing executives to scroll to section 5 just to find overall status.
- **Blurred check states:** Presenting skipped or unverified checks as Passed or Complete.
- **Unowned action items:** Listing recommendations with no priority, owner, or `TBD`.

## Quality Checklist
- [ ] Summary alone communicates the outcome and required action.
- [ ] No unverified item is presented as passed or complete.
- [ ] Limitations and skipped checks are explicitly disclosed.
- [ ] Recommendations are prioritized with clear owners or `TBD`.

---

## Skill: `14-templates/research-template/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Research Template

## When to Use
- Investigating a topic, tool, market, vulnerability, or technical decision.
- Compiling source-backed answers with transparent confidence levels.
- Fact-checking claims before publishing documentation or making recommendations.

## Instructions for AI Assistants
- Never invent citations, URLs, statistics, or publication dates.
- Separate **verified facts**, **reasonable inferences**, and **open uncertainties**.
- Record source quality (primary vs secondary) and recency.
- Explicitly note conflicting evidence instead of hiding it.

## Template

```markdown
# Research Brief: [Topic]

**Date:** [YYYY-MM-DD]
**Researcher:** [Name / AI Assistant]
**Primary Question:** [Exact question to answer]
**Status:** [In Progress / Draft / Verified]

## 1. Executive Summary
- **Short Answer:** [2–4 sentences]
- **Confidence Level:** [High / Medium / Low — brief reason]
- **Key Caveats:** [Important limits or missing evidence]

## 2. Sub-Questions & Scope
- Q1: [Sub-question]
- Q2: [Sub-question]
- **Out of Scope:** [What was not investigated]

## 3. Methodology & Search Strategy
- **Sources Consulted:** [Official docs, papers, repos, interviews, datasets]
- **Date Range / Version:** [e.g., 2024–2026, v2.x]
- **Selection Criteria:** [Why sources were included or excluded]

## 4. Evidence Log
| Claim / Finding | Source (Title / URL) | Source Type | Date | Status |
|---|---|---|---|---|
| [Claim] | [Citation] | [Primary / Secondary] | [YYYY-MM-DD] | [Verified / Unverified / Disputed] |

## 5. Detailed Findings
### [Theme / Sub-Question 1]
- **Evidence:** [Summary with source tags]
- **Analysis:** [Interpretation clearly labeled as analysis]

## 6. Contradictions & Gaps
- **Conflicting Views:** [Source A vs Source B]
- **Information Gaps:** [What could not be confirmed]

## 7. Conclusions & Recommendations
1. [Actionable conclusion grounded in evidence]
2. [Next research step if gaps remain]
```

## Anti-Patterns & Common Mistakes
- **Fabricated sources:** Inventing URLs, DOIs, stats, or dates instead of tagging `Unverified`.
- **Fact/opinion blending:** Mixing interpretation inside the Evidence Log without labeling analysis.
- **Cherry-picking:** Dropping contradictory studies instead of documenting the conflict.

## Quality Checklist
- [ ] Every factual claim maps to a real, inspected source or is marked `Unverified`.
- [ ] Facts and interpretations are clearly separated.
- [ ] Contradictions and research limits are documented.
- [ ] Citations include dates/versions where freshness matters.
