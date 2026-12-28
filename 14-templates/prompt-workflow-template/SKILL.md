---
name: prompt-workflow-template
description: "Reusable template for designing, documenting, and evaluating structured AI prompts and multi-step assistant workflows. Use when building repeatable prompts that should work reliably across ChatGPT, Gemini, Claude, DeepSeek, and Kimi."
---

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
