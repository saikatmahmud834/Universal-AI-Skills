---
name: "web-research"
description: "Retrieve accurate, current facts from the live web rapidly using targeted search operators, primary-source prioritization, date checks, and strict anti-hallucination citation hygiene."
license: "MIT"
---

# Fast Precision Web Research

## When to Use
- Looking up current facts, recent releases, live pricing/quotas, news updates, official docs, or time-sensitive questions.
- Whenever training knowledge may be stale or exact current figures/dates are required.

## When Not to Use
- Complex multi-angle investigations (use deep-research) or formal peer-reviewed reviews (use scientific-literature-review).

## Purpose
Deliver verified, current, primary-backed web answers rapidly while filtering SEO spam, outdated posts, and snippet-only misreadings.

## Decision Rules
- **If** Query involves 'latest', 'current', pricing, versions, laws, or recent events -> **Then** ALWAYS search live primary sources first—never answer time-sensitive facts from stale memory.
- **If** Search returns SEO listicles alongside an official doc/gov/vendor page -> **Then** Open and cite the official primary page directly—skip ad-heavy aggregator blogs.
- **If** Only a snippet is visible and the page has NOT been opened -> **Then** Open the page before citing caveats/details; if fetch fails, tag explicitly as [Snippet-Only / Page Unread].
- **If** First query misses authoritative sources -> **Then** Refine using targeted operators (`site:docs.*`, exact quotes, year, official entity name) instead of repeating vague queries.

## Workflow
1. 1. Craft Targeted Query with exact entities, official site filters, and year where recency matters.
2. 2. Filter for Primary Sources (official docs, institutional portals, filings, original reporting).
3. 3. Verify Date & Context by opening key pages to inspect footnotes and exact numbers.
4. 4. Synthesize Tightly with exact as-of dates, clean links, and honest note of any unreadable URLs.

## Output Contract
- **web_answer:**
  - Direct Answer with As-Of Date
  - Verified Key Facts + Primary Links
  - Caveats / Unread URLs (if any)

## Failure Recovery
- **Failure:** No live web search/browse tool exists in current environment -> **Recovery:** State clearly 'Live web access unavailable'—never pretend to have searched or invent live URLs.

## Anti-Patterns
- Citing search snippets out of context without reading the underlying page.
- Trusting top SEO spam blogs for current pricing, legal rules, or medical facts.
- Fabricating plausible URLs or hiding failed fetches.
- Omitting exact dates on fast-changing figures or software releases.

## Worked Example
- **scenario:** Checking current YouTube Shorts max length and aspect ratio.
- **execution:** Query `site:support.google.com/youtube shorts maximum length` -> open official YouTube Help doc -> verify updated policy date and 9:16/square specs -> report with exact date and official link.

## Auto-Switch Triggers (Load Next Skill When)
- If Query expands into multi-hop deep investigation -> load `deep-research`
- If Need to audit publisher authenticity or trace viral claims -> load `source-verification`

## Verification Checklist
- [ ] Time-sensitive claims verified live with exact dates (or explicitly flagged if offline).
- [ ] Official/primary sources prioritized over SEO aggregators.
- [ ] Key pages read in context rather than guessed from snippets.
- [ ] Zero fabricated URLs or hidden fetch errors.
