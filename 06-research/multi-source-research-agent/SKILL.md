---
name: "multi-source-research-agent"
description: "Orchestrate structured multi-source discovery, independent cross-verification, contradiction reconciliation, and traceable claim-to-source ledgers with strict stopping rules."
license: "MIT"
---

# Multi-Source Research & Triangulation Agent

## When to Use
- Running multi-step agentic research pipelines querying diverse source types (official docs, filings, papers, datasets, news).
- Preventing circular-citation echoes, rabbit-hole loops, and uncited synthesis.

## When Not to Use
- Quick single lookups (use web-research) or single-draft audits (use fact-checking).

## Purpose
Convert multi-source search into a disciplined, bounded triangulation pipeline where every major claim links to independent primary origins.

## Decision Rules
- **If** Three articles cite the exact same press release, study, or tweet -> **Then** Collapse them into ONE source chain—never count syndicated rewrites as independent corroboration.
- **If** Sources conflict on numbers or facts -> **Then** Log the conflict explicitly, inspect dates and methodologies, and explain why they diverge.
- **If** 2 consecutive search hops return zero new primary facts -> **Then** Enforce stopping rule immediately—synthesize verified findings and list gaps as [Open Unknowns].
- **If** Using parallel research workers -> **Then** Assign disjoint source types/sub-questions per worker and verify primary URLs before merging.

## Workflow
1. 1. Plan Queries & Hop Cap across >=3 distinct source types.
2. 2. Gather & Deduplicate back to primary origin URLs with publish/access dates.
3. 3. Triangulate Core Claims (>=2 independent sources for high-stakes facts; tag single-source explicitly).
4. 4. Reconcile Disagreements by scope, definition, and recency.
5. 5. Emit Claim-to-Source Ledger with calibrated confidence and explicit unknowns.

## Output Contract
- **research_ledger:**
  - Executive Synthesis & Confidence
  - Claim-to-Source Table (Claim | Independent Count | Primary Origin | Date | Conflicts)
  - Open Unknowns & Stopping Note

## Failure Recovery
- **Failure:** Primary URL is paywalled, 404, or blocked to fetch -> **Recovery:** Log [UNREADABLE: <url>], seek official mirror/archive/alternate filing, and never infer unread content from snippets.

## Anti-Patterns
- Counting 6 SEO rewrites of 1 report as '6 independent sources'.
- Running 20 redundant queries with zero stopping rule.
- Losing claim-to-URL traceability during synthesis or citing unread paywalled links.

## Worked Example
- **scenario:** Triangulating YouTube AI content disclosure enforcement rules.
- **ledger:** Type 1 (Primary): Official YouTube Help policy (dated) | Type 2 (Primary): Creator Insider changelog | Type 3 (Secondary): Verified creator case reports tagged separately from official policy.

## Auto-Switch Triggers (Load Next Skill When)
- If Coordinating parallel read-only sub-agents cleanly -> load `multi-agent-orchestration`
- If Vetting authenticity and bias of a specific publisher -> load `source-verification`

## Verification Checklist
- [ ] Diverse primary source types queried; syndicated copies collapsed.
- [ ] Conflicts, dates, unreadable URLs, and single-source claims tagged transparently.
- [ ] Stopping rule enforced while maintaining strict claim-to-source traceability.
