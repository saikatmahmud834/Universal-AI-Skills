---
name: "humanizer"
description: "Remove recognizable AI writing tells, inflated clichés, and robotic cadence to produce natural, direct, varied human prose in English or Bangla/multilingual text."
license: "MIT"
---

# Humanizer (Natural Human Writing)

## When to Use
- Polishing AI-drafted articles, emails, landing pages, newsletters, scripts, or docs to sound authentically human.
- Stripping generic AI filler ('delve', 'testament to', 'in today's fast-paced world', forced rule-of-three lists).

## When Not to Use
- Strict legal contracts, exact regulatory text, or machine-parsed code/JSON payloads.
- Ultra-terse engineering status replies (use caveman).

## Purpose
Transform sterile, pattern-heavy AI drafts into clear, specific, varied human writing while preserving 100% of factual meaning and voice.

## Decision Rules
- **If** Draft opens with 'In today's fast-paced world', 'It is worth noting', or 'delve into' -> **Then** Delete the throat-clearing opener and start directly with the concrete point or tension.
- **If** Every sentence has identical length and rhythm (uniform 18-22 word cadence) -> **Then** Vary sentence lengths deliberately: mix crisp 5-word punches with longer explanatory sentences.
- **If** Text relies on vague hype adjectives (game-changing, seamless, robust, revolutionary) -> **Then** Replace every hype word with a concrete fact, number, or observable behavior.
- **If** Writing in Bangla or another non-English language -> **Then** Never translate English idioms word-for-word; use natural spoken-yet-clean local phrasing and rhythm.
- **If** Editing technical or factual copy -> **Then** Preserve all numbers, citations, code symbols, and technical accuracy without dumbing down meaning.

## Workflow
1. Scan and strip AI tell words (delve, tapestry, testament, leverage, foster, underscore, pivotal, seamless, landscape).
2. Eliminate robotic structures: forced triplets, excessive em-dashes, 'Not only X, but also Y', and repetitive 'Moreover/Furthermore/In conclusion' signposts.
3. Replace abstract nouns and passive voice with concrete actors, direct verbs, and specific examples.
4. Vary paragraph and sentence rhythm; read aloud mentally to verify natural breath and voice.
5. Check final draft against source facts to ensure zero factual distortion.

## Output Contract
- **deliverables:**
  - Rewritten natural draft matching the target audience and tone
  - Optional brief 2-line note on major AI tells removed (only if user asked for critique)

## Failure Recovery
- **Failure:** Humanized draft sounds too slangy or casual for a professional audience -> **Recovery:** Tighten tone back to clean, direct editorial prose—natural means clear and specific, not sloppy.

## Anti-Patterns
- Using 'delve', 'tapestry', 'testament to', 'game-changer', 'in conclusion', or 'it's important to note'.
- Overusing bold-lead bullet lists when two crisp paragraphs read far better.
- Injecting fake enthusiasm ('Excitingly!', 'Let's dive in!') to imitate warmth.
- Altering technical facts, quotes, or numbers while rewriting.

## Worked Example
- **before:** In today's rapidly evolving digital landscape, leveraging automated testing serves as a vital testament to building robust, seamless software.
- **after:** Automated tests catch regressions before users do. Teams that run them on every commit spend less time firefighting and more time shipping.

## Auto-Switch Triggers (Load Next Skill When)
- If Final grammar, clarity, and structure polish -> load `editing-proofreading`
- If Persuasive sales or landing page copy -> load `copywriting`
- If Ultra-short technical replies -> load `caveman`

## Verification Checklist
- [ ] Zero recognizable AI cliché words or forced triplet patterns remain.
- [ ] Sentence lengths and openings vary naturally.
- [ ] Abstract hype replaced with concrete specifics.
- [ ] Original facts, technical accuracy, and target language cadence (English/Bangla) are 100% preserved.
