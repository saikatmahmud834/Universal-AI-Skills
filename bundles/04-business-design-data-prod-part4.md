# Universal-AI-Skills Bundle: Business, Design, Data Science & Productivity (Part 4/8)

> Auto-generated copyright-safe bundle. Contains 5 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `11-design/ui-ux-pro-max/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# UI/UX Pro Max — Complete Design Intelligence

## When to Use
- Designing complete web/mobile UIs, landing pages, dashboards, or component systems where elevated visual craft, interaction polish, and zero generic template sameness are required.
- Running full-spectrum UI/UX pre-delivery quality audits.

## When Not to Use
- Pure backend APIs, DB migrations, or non-visual CLI scripts.

## Purpose
Unify top-tier visual taste, strict usability/accessibility priorities, responsive performance, and honest tooling discipline into one high-craft UI/UX engine.

## Decision Rules
- **If** Auditing or building ANY UI (10-Tier Priority Order) -> **Then** Enforce strictly in priority order: (1) Accessibility (4.5:1, keyboard, focus, aria), (2) Touch & Feedback (44-48px, >=8px gap, loading states), (3) Performance/CLS (WebP/AVIF, reserved dimensions, CLS<0.1), (4) Cohesive Style & SVG icons (zero emoji-as-UI-icons), (5) Mobile-First Responsive (zero horizontal scroll), (6) Type & Semantic Color Tokens (16px base, 1.5 lh), (7) Purposeful Motion + reduced-motion, (8) Forms (visible labels, inline field errors), (9) Predictable Nav (<=5 bottom tabs, deep links), (10) Accessible Charts.
- **If** Tuning layout character via Design Dials (1-10) -> **Then** Set intentionally per product: Variance (1-3 centered minimal | 4-7 balanced | 8-10 editorial/bento/asymmetric), Density (1-3 spacious marketing | 4-7 standard app | 8-10 dense ops dashboard app-shell with zero heavy blur), Motion (1-3 crisp micro | 4-7 standard | 8-10 choreographed).
- **If** Building RTL interfaces (Arabic/Hebrew/Urdu/Persian) or Bangla bilingual UI -> **Then** Use CSS logical properties (`margin-inline-start`, `text-align: start`), audit directional icons/carousels for RTL mirroring, and leave +35% width headroom for Bangla/long strings.
- **If** Loaded in Web AI or an environment WITHOUT local `scripts/search.py` or CSV reference files mounted -> **Then** Apply all 10 priority tiers and taste guardrails directly—explicitly state local search scripts are not mounted and NEVER claim you ran `scripts/search.py`.

## Workflow
1. 1. Lock Product Type, Audience, Detected Stack (read package.json/Gradle—never assume) & Design Dials (Variance/Density/Motion).
2. 2. Define Cohesive System: 1 focal aesthetic direction (zero generic purple-gradient card-grid slop), semantic Light/Dark tokens, clean font pairing, SVG icon set.
3. 3. Design Realistic Full States: Real-length copy, Empty, Loading Skeleton, Error, Keyboard Focus, Mobile 360px + Desktop 1440px.
4. 4. Run Priority 1->10 Audit (Accessibility -> Touch -> CLS -> Visual Restraint -> Forms -> Nav).
5. 5. Independent Detached Review: Flag Blocker / Should / Nit and verify fixes.

## Output Contract
- **uiux_deliverable:**
  - Product Direction, Detected Stack & Design Dials
  - Semantic Token & Typography Spec (Light/Dark Verified)
  - Layout, Component States & Interaction/Motion Spec
  - Priority 1-10 Pre-Delivery QA Sign-Off

## Failure Recovery
- **Failure:** Generated UI looks like generic AI purple-gradient SaaS template slop -> **Recovery:** Strip neon gradients and unnecessary glass/blur cards; lock 1 calm neutral surface system + 1 disciplined primary accent + sharp typographic hierarchy + generous whitespace.

## Anti-Patterns
- Generic AI purple-gradient SaaS sameness or using emojis instead of crisp SVG icons.
- Animating layout-thrashing width/height instead of GPU transform/opacity.
- Ignoring dark-mode contrast, reduced-motion, mobile overflow, or empty/error states.
- Claiming local `scripts/search.py` ran when unmounted.

## Worked Example
- **scenario:** Internal Analytics Ops Console (Variance 4, Density 8, Motion 2).
- **direction:** App-shell sidebar + high-contrast crisp neutral surface (zero glass blur), 8-32px dense spacing tokens, tabular numerals for KPI alignment, colorblind-safe Okabe-Ito chart series, keyboard shortcuts + visible focus rings, realistic empty/error states.

## Auto-Switch Triggers (Load Next Skill When)
- If Implementing semantic token architecture -> load `design-systems`
- If Deep WCAG 2.2 AA accessibility audit -> load `accessibility-design`

## Verification Checklist
- [ ] Priority 1-3 (Accessibility, Touch/Feedback, Performance/CLS) verified first.
- [ ] Zero generic template slop, zero emoji-as-UI-icons, realistic copy & all edge states tested.
- [ ] Stack detected honestly; never claimed unmounted scripts ran.
- [ ] Responsive 360px->1440px, semantic tokens, and reduced-motion verified.

---

## Skill: `11-design/web-design/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Responsive Web Design & Independent EGM Critique

## When to Use
- Designing or reviewing websites, SaaS marketing pages, web apps, sitemaps, responsive grids, or conversion forms.
- Running an independent post-build design critique across mobile, tablet, and desktop viewports.

## When Not to Use
- Native Android/iOS mobile app patterns (use mobile-app-design) or pure SEO keyword content drafting (use seo-writing).

## Purpose
Build websites that clarify value within 3 seconds, work flawlessly across every viewport and keyboard/screen-reader, load fast without layout shift, and convert ethically.

## Decision Rules
- **If** Designing above-the-fold Hero & Page Structure -> **Then** Pass the 3-Second Clarity Test at BOTH 1440px and 390px: unmistakable value headline + 1-line subhead + 1 dominant primary CTA + calm visual proof—NEVER 2 competing loud CTAs.
- **If** Implementing responsive layouts -> **Then** Design mobile-first using fluid grids/containers, intrinsic media aspect ratios (CLS < 0.1), zero horizontal overflow, readable line length (<=75ch), and NEVER disable browser pinch-zoom.
- **If** Choosing HTML elements for interaction -> **Then** Links (`<a href>`) navigate; Buttons (`<button>`) trigger actions—NEVER build fake clickable `<div>` controls lacking keyboard focus/semantics.
- **If** Running post-build Independent Design Review (EGM) -> **Then** Critique detached from coding across 4 checks—(1) 3-sec Clarity, (2) Viewports + Empty/Loading/Error/Long-Text/Focus states, (3) Anti-Slop Consistency, (4) A11y & Speed—ranking findings strictly as `Blocker` | `Should` | `Nit` (or `NO FINDINGS`).

## Workflow
1. 1. Lock Site Goal, Sitemap/IA, Audience Journeys & Technical Constraints.
2. 2. Wireframe Page Hierarchy & Content Structure before styling.
3. 3. Build Fluid Responsive System (390px / 768px / 1440px) with semantic HTML, WCAG AA contrast, and reserved media space (Core Web Vitals).
4. 4. Harden Forms & Conversion (persistent labels, inline validation, honest claims, zero dark patterns).
5. 5. Execute Detached EGM Critique across real viewports and states before shipping.

## Output Contract
- **web_design_pack:**
  - Sitemap & Page IA
  - Responsive Layout & Semantic HTML Spec (390px / 768px / 1440px)
  - Form, State & Core Web Vitals Checklist
  - Detached EGM Review (Blocker | Should | Nit | NO FINDINGS)

## Failure Recovery
- **Failure:** Mobile viewport develops horizontal overflow or clipped buttons -> **Recovery:** Inspect fixed pixel widths, overflowing code/tables, and unwrapping long strings; switch to fluid `min(100%, ...)`, `overflow-wrap: anywhere`, and stack flex/grid cleanly.

## Anti-Patterns
- Competing dual primary CTAs with identical loud styling.
- Desktop-only layouts causing hidden horizontal scroll on 390px mobile.
- Clickable `<div>`s, disabled browser zoom, heavy auto-playing hero videos, or fake scarcity countdowns.

## Worked Example
- **scenario:** EGM review of a SaaS landing page hero.
- **findings:** [Blocker] Mobile 390px overflows 28px horizontally due to fixed 420px pricing card width -> switch to `w-full max-w-[420px]`. [Should] Two identical solid primary buttons in hero compete -> demote secondary button to calm ghost/outline style.

## Auto-Switch Triggers (Load Next Skill When)
- If Applying full 10-tier UI/UX craft and design dials -> load `ui-ux-pro-max`
- If Writing high-converting ethical hero and landing copy -> load `copywriting`

## Verification Checklist
- [ ] Passes 3-second clarity test at both 1440px desktop and 390px mobile.
- [ ] Zero horizontal overflow, zero disabled zoom, semantic `<a>`/`<button>` HTML.
- [ ] Empty, loading, error, long-text, and keyboard-focus states verified.
- [ ] Detached EGM critique run with severity-ranked findings or clean NO FINDINGS.

---

## Skill: `12-data-science/data-analysis-fundamentals/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Evidence-First Data Analysis & EDA

## When to Use
- Exploring a dataset (EDA), investigating KPI drops/spikes, building analytical summaries, or auditing stakeholder numbers.

## When Not to Use
- Sourcing external public datasets from the web (use 06-research/data-research) or heavy SQL warehouse pipeline engineering (use sql-data-workflows).

## Purpose
Deliver reproducible, decision-ready analytical insights where row grain, missingness, skew, outliers, and confounding segments are checked before drawing conclusions.

## Decision Rules
- **If** Receiving a new table or CSV for analysis -> **Then** Audit ROW GRAIN, date range, row count, primary-key uniqueness, null rates, units, and exact denominator BEFORE computing a single KPI.
- **If** Distribution is skewed or contains extreme outliers (income, latency, order size) -> **Then** Report MEDIAN + IQR (or p50/p95/p99) alongside Mean—never summarize heavy-tailed data with Mean alone.
- **If** An aggregate KPI shifts sharply -> **Then** Segment immediately by key cohorts (geo, device, channel, new vs returning) to check for mix-shift or Simpson's Paradox before blaming product quality.
- **If** Data is observational (no randomized experiment) -> **Then** NEVER claim causal impact ('X caused Y')—report associations transparently with alternative confounders and propose a controlled check.

## Workflow
1. 1. Lock Decision Question & Exact Metric Formulas (numerator, denominator, cohort, window).
2. 2. Run Data Audit (grain, duplicates, nulls, timezones, units).
3. 3. Exploratory & Segmented Analysis (distributions, medians/percentiles, cohort slices, outliers).
4. 4. Sanity-Check Totals & Confounders (cross-check against authoritative source counts).
5. 5. Deliver Decision Brief: Headline Finding -> Evidence Table -> Caveats/Limitations -> Next Action.

## Output Contract
- **analysis_brief:**
  - Decision Question & Exact Metric Definitions
  - Data Audit Summary (Grain, Window, Caveats)
  - Segmented Findings (Medians/Percentiles + Sample Sizes)
  - Limitations & Recommended Next Step

## Failure Recovery
- **Failure:** Source data has silent duplicate joins or missing recent days -> **Recovery:** Stop analysis immediately, isolate raw vs cleaned row counts via data-cleaning-wrangling, and exclude incomplete trailing periods.

## Anti-Patterns
- Reporting percentages without sample size `n` or baseline counts.
- Using Mean alone on skewed latency/revenue data.
- Claiming causation from observational correlations or slicing 20 subgroups to cherry-pick noise.

## Worked Example
- **scenario:** Overall conversion fell 12% -> 9.6% week-over-week.
- **audit:** Segmented by platform: Web stayed 12.1%, Android stayed 11.9%, but a new low-intent ad campaign tripled unqualified mobile traffic (mix-shift / Simpson's Paradox)—product funnel was NOT broken.

## Auto-Switch Triggers (Load Next Skill When)
- If Repairing messy raw files, duplicates, or mixed types first -> load `data-cleaning-wrangling`
- If Validating formal hypothesis tests and confidence intervals -> load `statistics-inference`

## Verification Checklist
- [ ] Exact metric definitions, row grain, units, and sample sizes stated.
- [ ] Skewed data summarized with median/percentiles alongside mean.
- [ ] Key segments checked for mix-shift / Simpson's Paradox.
- [ ] Observational findings strictly avoid false causal claims.

---

## Skill: `12-data-science/data-cleaning-wrangling/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Reproducible Data Cleaning & Wrangling

## When to Use
- Cleaning messy real-world datasets (broken dates, duplicates, encoding/UTF-8 glitches, mixed units, inconsistent categories, nulls) before analysis or ML.

## When Not to Use
- Creating ML target encodings or model-specific features (use feature-engineering).

## Purpose
Eliminate garbage-in-garbage-out errors cleanly through scripted, auditable cleaning pipelines that never overwrite raw files or silently distort distributions.

## Decision Rules
- **If** Starting ANY cleaning task -> **Then** Treat RAW data as 100% IMMUTABLE—write deterministic scripted transforms (Python/SQL) outputting to a separate cleaned target with a full row-count reconciliation log.
- **If** Handling missing values (nulls, '', 'N/A', -999) -> **Then** Diagnose missingness type FIRST (MCAR/MAR/MNAR)—NEVER blindly drop all rows or fill nulls with 0/mean when missingness itself carries signal (add explicit `_is_missing` flag if informative).
- **If** Deduplicating records -> **Then** Define an explicit deterministic survivorship rule (e.g., keep latest `updated_at` with tie-breaker `id`) and log exact duplicate counts removed—never drop arbitrary rows silently.
- **If** Encountering extreme outliers -> **Then** Separate impossible entry/sensor errors (age = -5, year = 2099) from genuine extreme values (whale customers)—document every cap/exclusion rule and never delete valid extremes silently.
- **If** Cleaning text, dates, currencies, or multilingual/Bangla data -> **Then** Enforce UTF-8 encoding, ISO-8601 UTC timestamps, explicit currency/unit columns, and trimmed normalized lookup categories.

## Workflow
1. 1. Lock Target Schema & Invariants (grain, primary key, types, allowed bounds/enums).
2. 2. Profile Raw Anomalies (nulls, hidden placeholders, duplicates, mixed date/unit formats, encoding).
3. 3. Script Deterministic Cleaning Pipeline (idempotent, zero manual spreadsheet clicks).
4. 4. Reconcile Row Counts & Totals (`raw_rows = clean_rows + deduped + quarantined_invalid`).
5. 5. Run Automated Schema Assertions before handing off cleaned data.

## Output Contract
- **cleaning_log:**
  - Target Schema & Grain Contract
  - Deterministic Cleaning Script (Raw Immutable)
  - Row-Count Reconciliation Table (Raw | Deduped | Quarantined | Final)
  - Missingness & Outlier Rules Documented

## Failure Recovery
- **Failure:** Cleaning script silently drops >10% of rows due to unexpected malformed format -> **Recovery:** Quarantine rejected rows into a `rejected_rows.csv` file with exact failure reason so zero data vanishes silently.

## Anti-Patterns
- Overwriting the raw data file directly with manual Excel edits.
- Replacing missing numeric values blindly with 0 (turning 'unknown income' into zero income).
- Silently dropping rows on join mismatches without reconciling row totals.

## Worked Example
- **scenario:** Cleaning 50,000 raw order rows before cohort analysis.
- **log:** Raw: 50,000 -> Standardized ISO UTC dates & trimmed UTF-8 -> Deduped 412 exact order_id retries (kept latest status) -> Quarantined 18 negative-price corrupt test rows -> Clean: 49,570 rows (100% reconciled; revenue delta explained).

## Auto-Switch Triggers (Load Next Skill When)
- If Running exploratory analysis on the clean dataset -> load `data-analysis-fundamentals`
- If Building leak-free ML features from clean data -> load `feature-engineering`

## Verification Checklist
- [ ] Raw input remains untouched; cleaning is 100% scripted and reproducible.
- [ ] Row counts and key totals reconcile cleanly between raw, quarantined, and cleaned outputs.
- [ ] Missing values, duplicates, and outliers follow explicit documented rules.
- [ ] Post-clean schema checks pass (unique keys, valid types/ranges, UTF-8/ISO dates).

---

## Skill: `12-data-science/data-visualization/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Honest, High-Clarity Data Visualization

## When to Use
- Designing charts, executive dashboards, documentary data graphics, or auditing misleading graphs.

## When Not to Use
- Raw exploratory SQL/stats before deciding the message (use data-analysis-fundamentals).

## Purpose
Make real data patterns unmistakable in 3 seconds with zero visual distortion, zero 3D clutter, and accessible contrast/color encoding.

## Decision Rules
- **If** Selecting a chart type -> **Then** Match strictly to relationship: Category comparison -> horizontal/vertical Bar; Time trend -> Line; Distribution -> Histogram/Box/Violin; Correlation -> Scatter; Part-of-whole (<=4 slices) -> Stacked Bar (avoid crowded Pie/3D charts).
- **If** Setting Y-axis scale on Bar Charts vs Line Charts -> **Then** BAR charts MUST start at ZERO (bar length encodes magnitude—truncating lies visually); LINE charts MAY zoom Y-axis cleanly ONLY with an unmistakable axis label/break.
- **If** Using color to encode data -> **Then** Use 1 muted neutral for context + 1 high-contrast focal color for the headline series, use colorblind-safe palettes (Okabe-Ito / Viridis), and pair direct labels/line styles—NEVER rainbow spaghetti.
- **If** Tempted to use dual Y-axes or 3D tilt/exploded slices -> **Then** FORBIDDEN—replace dual Y-axes with aligned small multiples or indexed % change, and eliminate all 3D distortion.

## Workflow
1. 1. Lock 1 Core Takeaway & Audience.
2. 2. Pick Honest Geometry matching data type & cardinality.
3. 3. Strip Chartjunk (heavy gridlines, redundant legends -> direct end-labels, noisy borders).
4. 4. Stamp Units, Time Window, Sample Size (n) & Primary Source clearly in subtitle/footer.
5. 5. Check Grayscale/Colorblind & Mobile Readability.

## Output Contract
- **chart_spec:**
  - Action Title (Takeaway) + Subtitle (Units, Scope, n)
  - Chart Type & Honest Axis Rules
  - Colorblind-Safe Palette & Direct Labels
  - Exact Source & Date Footer

## Failure Recovery
- **Failure:** Line chart has 14 overlapping series creating unreadable spaghetti -> **Recovery:** Highlight 1-2 focal lines in color with direct end-labels and mute remaining context lines in light gray—or split into clean aligned small multiples.

## Anti-Patterns
- Truncated Y-axes on bar charts exaggerating tiny 2% differences.
- 3D pie charts, dual-axis correlation traps, or rainbow palettes.
- Charts missing units, dates, sample size `n`, or source attribution.

## Worked Example
- **scenario:** Visualizing monthly active users across 5 regions.
- **spec:** Small-multiple line charts sharing identical Y-axis scale (0-50k), direct final-point labels, single focal blue highlight on top-growing region, footer: 'Source: Telemetry DB, Jan-Dec 2026, unique active devices'.

## Auto-Switch Triggers (Load Next Skill When)
- If Placing the finished chart into an executive slide deck -> load `presentation-design`
- If Verifying underlying statistical uncertainty/intervals -> load `statistics-inference`

## Verification Checklist
- [ ] Chart geometry fits data relationship; bar charts start strictly at zero.
- [ ] Colorblind-safe palette with direct labels and zero 3D/dual-axis distortion.
- [ ] Units, time window, sample size (n), and source are clearly printed.
- [ ] Core insight reads cleanly in <3 seconds on mobile and grayscale.
