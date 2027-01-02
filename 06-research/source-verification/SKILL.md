---
name: "source-verification"
description: "Audit source authority, primary-vs-secondary lineage, recency/version, conflicts of interest, retractions, and manipulated media signals before trusting any citation."
license: "MIT"
---

# Source Credibility & Provenance Verification

## When to Use
- Evaluating whether a site, report, study, video, quote, or dataset is trustworthy enough to cite or act on.
- Tracing viral stats, screenshots, or blog summaries back to their true primary origin.

## When Not to Use
- Reading your own local repo source files directly (the repo is ground truth).

## Purpose
Stop misinformation, outdated specs, vendor bias, and circular reporting at the gate by grading source provenance rigorously.

## Decision Rules
- **If** A blog, news piece, or social post cites 'a study' or 'official data' -> **Then** Trace upstream to the PRIMARY origin (official doc, paper, law, dataset, transcript)—grade credibility on the primary source.
- **If** Auditing source authority (SIFT / Lateral Reading) -> **Then** Check 4 pillars: (1) Publisher & exact domain legitimacy, (2) Primary vs secondary lineage, (3) Date/version & retraction/deprecation status, (4) Financial/vendor/ideological conflicts of interest.
- **If** Source is vendor marketing, SEO farm, anonymous social post, or AI summary -> **Then** Grade Low Trust / Secondary—NEVER rely on it alone for high-stakes technical, medical, legal, or documentary claims.
- **If** Source link is dead or unreadable -> **Then** Flag [UNVERIFIED SOURCE] explicitly and seek an official archive or alternate primary authority.

## Workflow
1. 1. Audit Publisher & Domain (spoof check, editorial standards, funding).
2. 2. Trace Primary Origin vs Secondary commentary.
3. 3. Check Recency, Version & Retractions/Deprecations.
4. 4. Corroborate Laterally across >=1 independent authority.
5. 5. Assign Trust Tier: Tier 1 (Primary Authority) | Tier 2 (Corroborated Secondary) | Tier 3 (Biased/Caution) | Reject.

## Output Contract
- **source_audit_row:**
  - Source & Domain
  - Primary vs Secondary Lineage
  - Date/Version & Retraction Check
  - Bias/Conflict Note
  - Trust Tier + Safe Usage Rule

## Failure Recovery
- **Failure:** Only a single vendor blog exists for a brand-new launch -> **Recovery:** Cite transparently as [Vendor Claim / Unverified Independently] with exact date rather than neutral consensus.

## Anti-Patterns
- Trusting a site because it ranks #1 on search or looks polished.
- Citing Wikipedia or AI summaries directly instead of inspecting underlying primary citations.
- Ignoring dates on fast-changing APIs, laws, or AI model pricing.

## Worked Example
- **scenario:** Vetting a blog claiming 'Android EncryptedSharedPreferences is the 2026 standard'.
- **audit:** Official Android Developers / Jetpack Security release notes confirm EncryptedSharedPreferences is deprecated -> Blog graded [OUTDATED / REJECT]; cite official docs recommending Keystore + Tink / encrypted DataStore.

## Auto-Switch Triggers (Load Next Skill When)
- If Grading every atomic claim across a full draft -> load `fact-checking`
- If Corroborating domains, archives, or public registries -> load `osint-research`

## Verification Checklist
- [ ] Secondary claims traced back to primary origins.
- [ ] Domain legitimacy, publication date, version, and conflicts audited.
- [ ] Vendor claims tagged transparently rather than treated as neutral proof.
- [ ] Unreadable or dead links flagged honestly.
