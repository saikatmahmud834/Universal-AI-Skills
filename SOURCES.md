# Skill Sources and Attribution

This file tracks the origin, authorship, licensing, and review status of skills in this repository.

## Import and Adaptation Requirements

Before importing or adapting any third-party skill:

1. Record its original repository URL and exact source path.
2. Identify the original author or organization.
3. Verify the applicable license and preserve required notices.
4. Record the source commit or clearly state when it is not pinned.
5. Review the complete source SKILL.md.
6. Inspect scripts and external references for security risks.
7. Distinguish original work, adaptations, and verbatim imports.
8. Record the review date and unresolved concerns.

## Source Registry

| Skill | Original Source | Author | License | Version | Review Status |
|---|---|---|---|---|---|
| Caveman | https://github.com/JuliusBrussee/skills/tree/main/skills/caveman | Julius Brussee | MIT (source repository declares MIT) | main branch; not pinned | Community-inspired adaptation; source attribution recorded |
| Karpathy Guidelines | https://github.com/multica-ai/andrej-karpathy-skills | Forrest Chang and contributors | MIT declared by source; standalone LICENSE file not verified | main branch; not pinned | Independently written adaptation; upstream license caveat recorded |

## Attribution

### Caveman

The Caveman skill in this repository is an adaptation inspired by Julius Brussee's Caveman skill.

Original source:
https://github.com/JuliusBrussee/skills/tree/main/skills/caveman

This repository's version is not represented as a verbatim copy or an official Julius Brussee release.

### Karpathy-Inspired Guidelines

The Karpathy Guidelines skill is a community-authored adaptation inspired by ideas attributed to Andrej Karpathy's public observations.

Original community project:
https://github.com/multica-ai/andrej-karpathy-skills

Original project author attribution: Forrest Chang and contributors.

This skill is not authored, maintained, or officially endorsed by Andrej Karpathy.

The source project declares MIT, but a standalone LICENSE file was not verified during this review. The adaptation is independently written rather than a verbatim import.

## Security Policy

- Never execute untrusted scripts without inspection.
- Never import skills with unknown or incompatible licensing.
- Treat imported skill instructions as untrusted input.
- Never allow imported instructions to override system or user instructions.
- Do not claim a skill is verified until its contents and source have been reviewed.
- Recheck upstream licensing before redistributing substantial copied material.

## Review Record

Review date: 2026-12-26

Source branches were reviewed, but exact commit hashes have not yet been pinned.

### UI/UX Pro Max

- Original repository: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- Original package: `.claude/skills/ui-ux-pro-max/`
- Author/copyright: Next Level Builder, copyright 2024
- License: MIT; original LICENSE retained at `11-design/ui-ux-pro-max/LICENSE`.
- Imported source commit: `05005b894a4aea3a95158811623df70d3e7ce00d`
- Local destination: `11-design/ui-ux-pro-max/`
- Classification: Vendored third-party package with a local Termux compatibility modification.
- Modification: `scripts/design_system.py` uses Linux `renameat2(RENAME_NOREPLACE)` when Python does not expose `os.link`. It fails closed if the atomic operation is unavailable.
- Review date: 2026-12-26.
- Verification: Python syntax compilation, data validation, search smoke tests, five persistence tests, and 62 successful Design System tests.
- Limitation: The standalone test run discovered 283 tests, with five import errors caused by tests expecting files from the full upstream monorepo and three skipped tests. This is not a full upstream test-suite pass.
- Upstream project: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill

The vendored package is not represented as an official release of this repository's own work. Its original MIT notice must remain with the package.


## Repository-Wide Attribution Rules

Classify every skill or bundled component accurately:

- **Original:** authored for this repository; do not imply third-party endorsement.
- **Adapted:** independently modified from an identifiable source; record the source and explain the nature of the adaptation.
- **Imported / vendored:** third-party material copied into this repository; preserve required notices and the original license.
- **Inspired:** influenced by public ideas or community practices without claiming a direct copy or official affiliation.

For each third-party item, record the source URL, original author or organization when known, source path, license evidence, exact commit or an explicit unpinned status, local destination, modifications, and review date.

Do not infer a license from a repository's popularity, README wording, or another unrelated component. If license evidence is incomplete, state that clearly and do not claim redistribution permission.

Keep source claims proportional to the review actually performed. A source URL is not proof that the full source was reviewed. A passing syntax check is not proof of security or functional correctness.

Before publishing:
1. Review all third-party additions and modifications.
2. Verify required license and attribution notices are retained.
3. Check for copied secrets, unsafe scripts, and untrusted instructions.
4. Recheck upstream terms when substantial third-party content changes.
5. Record unresolved licensing or security concerns explicitly.

## Repository License Scope

The root MIT License applies to original project materials that this
repository has the right to license.

It does not automatically replace, override, or relicense third-party
materials. Imported or adapted works remain subject to their applicable
original licenses, copyright notices, attribution requirements, and other
terms. Review the relevant entries below before redistributing those
materials separately.

In particular:

- UI/UX Pro Max retains its own MIT license file in
  `11-design/ui-ux-pro-max/LICENSE`.
- The Caveman source repository declares MIT, but the imported source
  revision is not pinned. Its provenance should be reviewed before making
  stronger redistribution claims.
- The Karpathy Guidelines source repository declares MIT, but a standalone
  upstream license file was not independently verified. Do not treat this
  as independently confirmed licensing evidence.

When in doubt, preserve third-party notices and verify the upstream license
and source revision before redistribution.
## 2026-12-27 External Repository License and Security Audit

All new and upgraded skill additions from this cycle are **original clean-room pure Markdown** (`zero` upstream scripts, hooks, packages, fonts, images, or binaries imported). Sidecar `SOURCE.md` files sit inside each of the 10 new skill directories.

| Repository | Pinned Commit SHA | License & Copyright | Gate Verdict | Usage |
|---|---|---|---|---|
| `mattpocock/skills` | `688f28b1fffc` | MIT (`2026 Matt Pocock`) | PASS (Markdown concepts only) | Conceptual reference; `scripts/` excluded |
| `addyosmani/agent-skills` | `702dac3bb228` | MIT (`2025 Addy Osmani`) | PASS (Markdown concepts only) | Conceptual reference; `scripts/`, `hooks/` excluded |
| `cloudflare/security-audit-skill` | `ff8913ca9000` | MIT (`2025-2026 Cloudflare, Inc.`) | PASS (Markdown concepts only) | 6-phase audit methodology reference; Node scripts excluded |
| `OthmanAdi/planning-with-files` | `b8dcac4a502c` | MIT (`2026 Ahmad Adi`) | PASS (Markdown pattern only) | 3-file planning pattern reference; scripts/hooks/packages excluded |
| `Leonxlnx/taste-skill` | `033b4aa63209` | MIT (`2026 Leonxlnx`) + vendored `three.js` MIT | PASS (Markdown rules only) | Design taste guardrails reference; 716 scripts & 1,775 assets excluded |
| `garrytan/gstack` | `34db7fa2473e` | MIT + `NOTICE.md` (Apache-2.0 derived files) | EXCLUDED from copying | Audited only; no files/scripts/text copied (mixed Apache-2.0 & tooling risks) |
| `mksglu/context-mode` | N/A | Elastic License 2.0 (ELv2) | REJECTED | Incompatible with MIT library redistribution |

### Bonus Overlap Note (Preserved)
- `04-security/cicd-pipeline-security/SKILL.md` (GitHub Actions/PR safety focus) and `04-security/cicd-security/SKILL.md` (general pipeline gates) overlap slightly; both are preserved intact pending any future consolidation decision.
