---
name: product-management
description: Manage products from discovery through delivery using customer research, prioritization, roadmaps, requirements, and outcome metrics.
---

# Product Management

## When to Use
When defining user problems, PRDs, roadmap prioritization, metrics, and release scope. **When not to use:** Low-level technical system design (`02-engineering/architecture`).

## Purpose
Help product teams identify meaningful customer problems, define product direction, prioritize improvements, coordinate delivery, and measure outcomes throughout the product lifecycle.

## Core Principles
- Start with customer problems, not feature requests.
- Connect product decisions to business objectives.
- Balance customer value, feasibility, cost, and risk.
- Use evidence rather than assumptions.
- Prioritize outcomes over output volume.
- Make trade-offs and dependencies explicit.
- Include accessibility, privacy, security, and reliability in product quality.

## Workflow

### Step 1: Define Product Vision
Describe the target users, problems, intended value, market position, and long-term direction.

### Step 2: Conduct Product Discovery
Use customer interviews, surveys, usage analytics, support feedback, usability testing, and market research to identify unmet needs.

### Step 3: Frame the Problem
Document:
- Target user.
- User context.
- Problem or unmet need.
- Frequency and severity.
- Current workaround.
- Desired outcome.
- Supporting evidence.

Separate customer requests from the underlying problem.

### Step 4: Map the User Experience
Understand the customer journey, major interactions, friction points, accessibility barriers, onboarding, and retention challenges.

### Step 5: Prioritize Opportunities
Evaluate opportunities using relevant factors:
- Customer impact.
- Strategic alignment.
- Confidence in evidence.
- Implementation effort.
- Technical complexity.
- Operational cost.
- Risk and dependencies.

Explain why important work is prioritized or deferred.

### Step 6: Define Requirements
Write clear requirements covering:
- User stories or use cases.
- Expected behavior.
- Acceptance criteria.
- Edge cases and failure states.
- Accessibility requirements.
- Performance and reliability.
- Security and privacy.
- Analytics and measurement.

### Step 7: Coordinate Delivery
Work with design, engineering, research, marketing, operations, and support teams. Clarify ownership, dependencies, decisions, and release readiness.

### Step 8: Plan Releases
Define release scope, rollout strategy, documentation, support readiness, testing, rollback conditions, and stakeholder communication.

### Step 9: Measure Product Outcomes
Track relevant measures such as activation, adoption, task completion, retention, conversion, customer satisfaction, reliability, and support burden.

Define metric formulas, event meanings, cohorts, denominators, and measurement windows.

### Step 10: Learn and Iterate
Compare actual outcomes with expected results. Investigate failures, review customer feedback, and update priorities.

## Roadmap Guidelines
A roadmap should communicate:
- Desired outcomes.
- Strategic themes.
- Major initiatives.
- Dependencies.
- Time horizons.
- Confidence levels.
- Important assumptions.

Avoid presenting uncertain delivery dates as guaranteed commitments.

## Product Metrics
Use metrics that reflect real customer and business outcomes.

Examples:
- Activation rate.
- Feature adoption.
- Task success rate.
- Retention by cohort.
- Conversion rate.
- Repeat usage.
- Customer satisfaction.
- Defect rate.
- Availability and response time.
- Support requests per active customer.

Use guardrail metrics to detect negative effects on privacy, accessibility, reliability, complaints, and refunds.

## Deliverables
1. Product vision and strategy.
2. Customer research summary.
3. Problem statements.
4. User journey maps.
5. Opportunity prioritization.
6. Product requirements.
7. Roadmap and release plan.
8. Acceptance criteria.
9. Product metrics and dashboards specification.
10. Post-release evaluation.

## Worked Example
**Illustrative Example — Prioritization Brief:** Problem: 40% drop-off at invoice tax setup. Hypothesis: auto-default tax by country cuts abandonment. Success metric: +12% completed invoices; Guardrail: support error tickets <= baseline.

## Quality Checklist
- [ ] Product direction supports business goals.
- [ ] Problems are supported by customer evidence.
- [ ] Requirements are testable.
- [ ] Prioritization explains trade-offs.
- [ ] Accessibility and security are considered.
- [ ] Release ownership is clear.
- [ ] Metrics have precise definitions.
- [ ] Customer feedback informs iteration.

## Common Mistakes
- Treating every customer request as a priority.
- Measuring output instead of outcomes.
- Creating roadmaps without strategic reasoning.
- Ignoring edge cases and non-functional requirements.
- Launching without support readiness.
- Using vanity metrics.
- Ignoring negative customer feedback.

## Ethical Requirements
Do not use deceptive interface patterns, manipulate users into unwanted purchases, conceal material limitations, or collect unnecessary personal information. Make cancellation, consent, and important product choices understandable.
