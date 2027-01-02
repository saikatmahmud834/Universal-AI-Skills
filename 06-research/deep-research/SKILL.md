---
name: "deep-research"
description: "Conduct multi-hop investigations on complex topics by decomposing sub-questions, actively hunting disconfirming evidence, triangulating primary sources, and calibrating confidence."
license: "MIT"
---

# Deep Multi-Angle Research & Synthesis

## When to Use
- Complex, high-stakes, or evolving topics needing deeper synthesis than a single quick search.
- Documentary investigations, technology evaluations, strategic briefs, or policy deep-dives.

## When Not to Use
- Quick single-fact lookups (use web-research) or atomic claim audits (use fact-checking).

## Purpose
Move past shallow first-page summaries to deeply verified, counter-evidence-tested synthesis with calibrated confidence and explicit unknowns.

## Decision Rules
- **If** Starting a broad complex topic -> **Then** Split into 3-6 concrete sub-questions (baseline facts, mechanism, recent changes, counter-evidence/criticisms, open uncertainties) plus a clear stopping rule.
- **If** Initial search results all agree smoothly -> **Then** Actively run DISCONFIRMING queries (criticisms, failure reports, retractions, limits) to break confirmation bias.
- **If** Five sites repeat the exact same quote or stat -> **Then** Trace backward to the SINGLE origin—syndicated copies count as ONE source, not five confirmations.
- **If** Evidence stays mixed or incomplete -> **Then** Assign calibrated confidence (High / Medium / Low / Unknown) per finding rather than forcing fake certainty.

## Workflow
1. 1. Frame Sub-Questions & Stopping Rule.
2. 2. Primary-First Discovery: Specs, papers, filings, official docs, repos before blogs.
3. 3. Disconfirming Pass: Actively seek counter-arguments, limitations, and recent updates.
4. 4. Triangulate & Reconcile: Cross-check core claims across >=2 truly independent primary sources.
5. 5. Synthesize Clearly: Executive Answer -> Sub-Question Findings -> Caveats/Counter-Evidence -> Unknowns -> Dated Source Log.

## Output Contract
- **deep_research_report:**
  - Executive Answer & Confidence
  - Sub-Question Findings (dated inline citations)
  - Counter-Evidence & Recent Changes
  - Explicit Unknowns
  - Dated Primary vs Secondary Source Log

## Failure Recovery
- **Failure:** Investigation spirals across tangential rabbit holes -> **Recovery:** Enforce stopping rule: return strictly to core decision question, synthesize verified facts + open gaps, and ask before expanding.

## Anti-Patterns
- Stopping after top 2 SEO blog posts.
- Ignoring counter-evidence or recent breaking changes.
- Counting syndicated rewrites of 1 source as multiple independent confirmations.

## Worked Example
- **scenario:** Deep research on open-weight local AI video models for 16GB GPUs.
- **structure:** Decomposed into (1) Architectures & licenses, (2) Real VRAM/speed benchmarks, (3) Temporal drift limits, (4) Commercial clauses — ran disconfirming search on GitHub OOM issues & non-commercial license clauses.

## Auto-Switch Triggers (Load Next Skill When)
- If Running parallel multi-source triangulation agents -> load `multi-source-research-agent`
- If Auditing every discrete factual claim before publishing -> load `fact-checking`

## Verification Checklist
- [ ] Decomposed into concrete sub-questions with an explicit stopping rule.
- [ ] Primary sources prioritized; syndicated copies collapsed.
- [ ] Disconfirming evidence, caveats, and recent changes actively checked.
- [ ] Findings carry dates, citations, calibrated confidence, and explicit unknowns.
