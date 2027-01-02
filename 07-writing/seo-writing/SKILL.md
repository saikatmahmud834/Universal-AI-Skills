---
name: "seo-writing"
description: "Write helpful, high-ranking articles and landing pages aligned with exact search intent, clean H1/H2/H3 structure, semantic depth, E-E-A-T proof, and crisp metadata—zero keyword stuffing."
license: "MIT"
---

# Search-Intent & People-First SEO Writing

## When to Use
- Writing blog posts, pillar guides, comparison pages, tutorials, or organic landing pages for search engines and AI answers.
- Refreshing underperforming pages for stronger intent match, snippet clarity, and readability.

## When Not to Use
- Internal memos (use business-writing) or pure ad copy with no organic goal (use copywriting).

## Purpose
Win durable organic traffic by answering the searcher's real query faster, clearer, and with more firsthand value than competing pages.

## Decision Rules
- **If** Starting any SEO page -> **Then** Classify EXACT search intent FIRST: Informational, Commercial Investigation (X vs Y), Transactional, or Navigational—match page format strictly.
- **If** Opening the article -> **Then** Deliver a direct concise answer in sentences 1-4 (wins featured snippets, AI answers, and zero bounce)—never bury answers under 400 words of 'What is X?' fluff.
- **If** Placing keywords -> **Then** Put primary topic naturally in Title/H1, opening, 1-2 H2s, slug, and meta description; cover related entities semantically—zero awkward keyword stuffing.
- **If** Writing Title Tag & Meta Description -> **Then** Title <=60 chars (clear benefit + topic); Meta Description <=155 chars (accurate summary + curiosity).

## Workflow
1. 1. Lock Query, Exact Search Intent & Unique Information Gain (real steps, tables, benchmarks, checklists).
2. 2. Build Clean Heading Tree: 1 H1 + logical H2/H3 answering real follow-up questions.
3. 3. Answer Fast & Deeply: Direct upfront answer -> structured steps/tables -> verified sources (E-E-A-T).
4. 4. Package On-Page Metadata: Clean slug, Title (<=60c), Meta (<=155c), internal-link anchors, image alt hints.
5. 5. De-Bloat & Humanize: Cut padded intros and unverified stats.

## Output Contract
- **seo_package:**
  - Query, Search Intent & Info-Gain Angle
  - Slug, Title (<=60c) & Meta (<=155c)
  - Complete Structured Article (H1/H2/H3, fast answer, tables, internal links)

## Failure Recovery
- **Failure:** Request targets 5 unrelated keywords on one page -> **Recovery:** Assign 1 primary intent per URL and propose a Hub-and-Spoke cluster instead of cannibalizing mixed intents.

## Anti-Patterns
- Stuffing awkward exact-match keywords 14 times into prose.
- 500-word filler intros ('Since the dawn of technology...') before answering a simple how-to.
- Thin rewritten summaries of top-10 results with zero original value or fabricated stats.

## Worked Example
- **scenario:** SEO metadata & opening for 'install git python termux'.
- **package:** Intent: Informational | Slug: `/install-git-python-termux` | Title (54c): Install Git and Python on Termux (2027 Step-by-Step) | Meta (142c): Run pkg update and pkg install git python in Termux (F-Droid build) in under 2 minutes with mirror-error fixes.

## Auto-Switch Triggers (Load Next Skill When)
- If Removing AI filler so prose reads naturally -> load `humanizer`
- If Optimizing YouTube titles, descriptions, and thumbnails -> load `video-thumbnail-title-and-metadata`

## Verification Checklist
- [ ] Matches exact search intent and answers query directly in lines 1-4.
- [ ] Clean single-H1 + H2/H3 hierarchy with genuine information gain.
- [ ] Natural keyword usage (zero stuffing); Title <=60c and Meta <=155c.
- [ ] All facts, dates, and steps verified (zero fabricated stats).
