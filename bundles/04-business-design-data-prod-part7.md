# Universal-AI-Skills Bundle: Business, Design, Data Science & Productivity (Part 7/11)

> Auto-generated copyright-safe bundle. Contains 4 verified skill(s).
> For full attribution list, see `NOTICE-BUNDLES.md` and `SOURCES.md`.

---

## Skill: `11-design/web-design/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Web Design

## Purpose
Design web experiences that help visitors understand a product, navigate information, and complete meaningful tasks across devices. Good web design combines content strategy, information architecture, visual design, accessibility, and technical feasibility.

## When to Use
- Designing or redesigning a website.
- Creating landing pages.
- Improving navigation.
- Planning responsive layouts.
- Reviewing website usability.
- Designing conversion journeys.
- Creating content-heavy or transactional websites.

## 1. Discovery
Identify website objectives, audience, user journeys, content inventory, business goals, required pages, search needs, supported browsers and devices, brand rules, and technical constraints. Define measurable outcomes.

## 2. Information Architecture
Organize content around user tasks. Create a sitemap, page hierarchy, navigation model, content categories, internal linking strategy, and search behavior where needed.

Use understandable labels, predictable navigation, limited nesting, clear page titles, and discoverable information.

## 3. Page Structure
For each page define its purpose, audience, primary action, main message, required and supporting content, trust evidence, and error, empty, and success states. Use wireframes before detailed styling when structure is uncertain.

## 4. Responsive Design
Design for available space rather than device names alone. Consider narrow, intermediate, and wide layouts; touch and pointer input; variable text length; dynamic content; and orientation changes.

Use flexible containers, fluid sizing where appropriate, responsive grids, intrinsic image dimensions, and content-driven breakpoints.

Check for horizontal overflow, clipping, unusable navigation, overlapping controls, excessive line length, and unreadable text. Never disable browser zoom.

## 5. Visual Design
Establish content hierarchy, typography scale, semantic color tokens, spacing scale, layout grid, component styles, image direction, iconography, and interaction states. Maintain consistency while respecting page-specific needs.

## 6. Navigation and Interaction
Define link versus button behavior, navigation state, focus behavior, form validation, loading feedback, error recovery, confirmation, and browser history behavior. Prefer native semantic elements. Avoid non-semantic clickable containers when a real link or button is appropriate.

## 7. Forms and Conversion
For forms:
- Provide persistent labels.
- Explain required fields.
- Use appropriate input types.
- Validate at useful moments.
- Preserve valid input after errors.
- Place errors near relevant fields.
- Explain recovery actions.
- Avoid unnecessary fields.

For conversion flows, make the primary action clear, substantiate important claims, explain costs and conditions, and avoid deceptive urgency or consent patterns.

## 8. Accessibility
- Use semantic HTML.
- Support keyboard navigation.
- Preserve visible focus.
- Provide meaningful page titles and heading structure.
- Label form controls.
- Provide alternative text.
- Announce important dynamic updates appropriately.
- Ensure sufficient contrast.
- Respect reduced-motion preferences.
- Test with assistive technologies.

Use WCAG 2.2 AA as a practical target unless the project requires another standard.

## 9. Performance and Technical Collaboration
Coordinate on responsive image delivery, appropriate formats, font loading, lazy loading where appropriate, layout stability, script weight, caching, and Core Web Vitals. Reserve space for media to reduce layout shifts.

Do not sacrifice accessibility or essential functionality for superficial speed metrics.

## 10. SEO and Content Structure
Use descriptive page titles, clear headings, descriptive links, crawlable content, logical internal links, and accurate metadata. Add structured data only when appropriate. Never use hidden or misleading content to manipulate rankings.

## 11. Testing and Review
Test core user journeys, keyboard-only navigation, mobile and desktop layouts, representative browsers, long and short content, form errors and success, loading and empty states, accessibility, performance, and broken links.

Review realistic viewport sizes with realistic content.

## 12. Common Failure Modes
Avoid desktop-only thinking, unclear navigation, generic placeholder content, unlabeled forms, hover-only interactions, excessive animation, unreadable text, layout shifts, fake testimonials, dark patterns, and unnecessarily long forms.

## Deliverables
- Sitemap and user journeys.
- Page requirements and responsive wireframes.
- Visual direction and component specifications.
- Interaction and state descriptions.
- Accessibility checklist.
- Responsive and browser test plan.

## Anti-Patterns & Common Mistakes
- Competing dual CTAs with equal visual weight.
- Hidden mobile horizontal scroll or clipping text.
- Decorative animations blocking readability or speed.

## Worked Example
Hero block: clear value headline + 1-line subhead + 1 primary CTA + calm visual proof above fold at 1440px and 390px.

## Quality Gate
Users must be able to understand the website's purpose, find essential information, complete core tasks, and access content across supported devices and input methods.

## 13. Independent Design Review (EGM)

Run a detached, **Evidence-Grounded** design critique as a separate pass after building (never while actively coding the layout):
1. **First-Impression Clarity:** Within 3 seconds, is it clear what the page is, who it serves, and what the primary action is?
2. **State & Viewport Audit:** Check mobile, tablet, and desktop widths plus empty, loading, error, long-text, and keyboard-focus states.
3. **Visual Consistency & Anti-Slop Check:** Flag inconsistent spacing, weak contrast, redundant boxes/borders, cluttered copy, overcrowded hero sections, or distracting decoration.
4. **Accessibility & Performance Check:** Confirm readable font sizes, tap target spacing, alt/ARIA essentials, and no heavy blocking media that slows mobile users.
5. **Severity-Ranked Output:** Label each finding as `Blocker` (broken/unusable/inaccessible), `Should` (clear UX or visual craft defect), or `Nit` (minor polish). Report exact element/state evidence and concrete fixes—or state `NO FINDINGS` if the design genuinely passes.

---

## Skill: `12-data-science/data-analysis-fundamentals/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Data Analysis Fundamentals

## When to Use
When framing analytical questions, exploring datasets (EDA), checking data quality, and summarizing findings. **When not to use:** Causal A/B tests (`experimentation-ab-testing`) or predictive ML (`machine-learning-workflows`).

Use this skill when exploring an unfamiliar dataset, answering an open-ended analytical question, investigating a metric drop or spike, or turning raw numbers into decision-ready insights.

## Core Principles

- Start with the decision, not the chart: clarify what action depends on the answer.
- Separate **observation** (what changed in the data), **interpretation** (plausible reasons), and **recommendation** (what to do next).
- Always check data quality, denominator definitions, and time windows before interpreting trends.
- Prefer simple, transparent comparisons (baselines, rates, medians, segments) over complex models until complexity is justified.

## Step-by-Step Workflow

### 1. Frame the Question
Define explicitly:
- **Decision/Goal:** What decision or hypothesis is being evaluated?
- **Unit of analysis:** User, session, order, account, day, or transaction?
- **Primary metric & denominator:** Exact formula, numerator, denominator, and filters.
- **Comparison baseline:** Prior period, YoY, target, control group, or benchmark.
- **Time window & granularity:** Date range, timezone, and lag/maturity window (e.g., 7-day conversion).

### 2. Inspect Data Scope & Grain
Before aggregating:
- Confirm row count, unique entity count, and expected grain (e.g., 1 row per order).
- Check date min/max, timezone, missing periods, and late-arriving data.
- Audit null rates, sentinel values (`-1`, `0`, `9999`, `"N/A"`), and obvious duplicates.
- Verify joins do not silently drop rows or multiply counts (fan-out).

### 3. Perform Exploratory Analysis
1. **Univariate checks:** Distribution shape, mean vs median, min/max, percentiles (`p10`, `p50`, `p90`, `p99`), top categories.
2. **Temporal trends:** Trend, seasonality, step changes, weekday/weekend effects, and missingness over time.
3. **Segmentation & mix shift:** Slice by key dimensions (channel, region, device, cohort, plan). Check whether aggregate change is driven by *within-segment change* or *composition/mix shift* (Simpson's paradox).
4. **Cohort & funnel views:** For lifecycle questions, compare aligned cohorts instead of mixing new and mature entities.
5. **Anomaly checks:** Distinguish tracking bugs/outages from real behavioral shifts.

### 4. Validate Findings
- Recompute headline numbers a second way (e.g., sum of segments equals total).
- Check sensitivity to outliers (compare with and without extreme values).
- Explicitly check for survivorship bias, selection bias, censoring, and confounding.
- Quantify uncertainty (sample size, range, or confidence interval) before generalizing.

### 5. Present Decision-Ready Insights
Structure the final output as:
1. **Executive summary:** 2–4 bullets answering the core question with exact numbers and timeframes.
2. **Key drivers & evidence:** Ranked findings backed by baseline comparisons and segment breakdowns.
3. **Caveats & limitations:** Data gaps, assumptions, censoring, or alternative explanations.
4. **Recommended next steps:** Specific, testable actions or follow-up analyses.

## Common Pitfalls

- Comparing an incomplete current period to a full prior period.
- Reporting averages on heavily skewed data without median or percentiles.
- Mistaking correlation or post-hoc patterns for causation.
- Filtering out failed/churned records and accidentally analyzing only survivors.
- Optimizing a vanity metric while ignoring guardrail metrics.

## Worked Example
**Illustrative Example — Metric Slice Check:** Overall conversion rose 12%, but segmenting by device shows mobile dropped 4% while desktop jumped 22% after checkout redesign—always check Simpson's paradox before reporting headline totals.

## Completion Checklist

- [ ] Metric formula, grain, and timeframe are stated explicitly.
- [ ] Data completeness, nulls, duplicates, and join fan-out were checked.
- [ ] Both aggregate and segmented views were reviewed (checked for mix shift).
- [ ] Findings distinguish facts, assumptions, and open uncertainties.
- [ ] Recommendations tie directly to the evidence.

---

## Skill: `12-data-science/data-cleaning-wrangling/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Data Cleaning and Wrangling

## When to Use
When fixing missing values, duplicates, schema mismatches, outliers, encoding, and timezone issues before analysis or modeling. **When not to use:** Selecting final chart types (`data-visualization`).

Use this skill when preparing messy raw datasets for analysis, reporting, SQL modeling, or machine learning, or when building repeatable validation and transformation steps.

## Core Principles

- **Never overwrite raw data:** Keep raw inputs immutable and write cleaned outputs separately.
- **Document every mutation:** Track what rows/values were dropped, imputed, capped, or remapped and why.
- **Validate before and after:** Every transformation step should preserve or intentionally adjust row counts and invariants.
- **Treat missingness as information:** Understand *why* data is missing before filling it.

## Step-by-Step Workflow

### 1. Audit Schema & Raw Quality
Inspect every column for:
- Name consistency, data type, units, and allowed domain/range.
- Null counts, blank strings, whitespace, and disguised nulls (`"null"`, `"none"`, `"-"`, `0`, `1970-01-01`).
- Encoding issues (UTF-8 vs Latin-1, broken characters, mixed line endings).
- Exact duplicate rows and near-duplicate entity keys (e.g., same email with different casing).
- Referential integrity across joined tables (orphan foreign keys).

### 2. Standardize Structure & Types
- Normalize column names consistently (typically `snake_case`).
- Parse dates/timestamps explicitly with timezone handling (store canonical UTC when possible).
- Normalize numeric strings (strip currency symbols, commas, percent signs) and record original unit conversions.
- Trim whitespace and standardize categorical casing/synonyms using an explicit mapping dictionary.
- Reject or quarantine unparseable values rather than silently coercing everything to `NaN` or `0`.

### 3. Handle Duplicates Safely
- Distinguish **true duplicates** (exact retry/ingestion duplicates) from **valid multi-row records** (multiple line items, status history).
- Define a deterministic deduplication key and ordering rule (e.g., latest valid `updated_at`, then tie-breaker `id`).
- Log exact counts removed and verify sample dropped rows.

### 4. Handle Missing Values Deliberately
Classify the mechanism where possible:
- **Structural / Not Applicable:** Use an explicit category (`"not_applicable"`) or preserve null when appropriate.
- **Random / Sparse:** Impute only if downstream consumers require non-null values (median/mode for simple cases, model-based or group-level where justified).
- **Systematic / Informative:** Preserve a binary missingness indicator (`is_<col>_missing`) before imputing, or investigate upstream capture failure.
- **Critical identifier/target missing:** Do not fabricate primary keys or labels; quarantine or drop and report impact.

For machine learning pipelines, fit all imputation parameters strictly on the **training split** to prevent leakage.

### 5. Address Outliers & Invalid Values
Separate:
- **Impossible values** (negative age, end date before start date, probability > 1): fix from source if unambiguous, else null/quarantine.
- **Valid extreme values** (enterprise account revenue, viral spike): keep intact for totals/audits; consider capping (winsorizing), log transforms, or robust statistics (median/IQR) only for specific modeling or visualization steps.

### 6. Add Automated Data Quality Assertions
Enforce explicit checks in code or SQL:
- Uniqueness of primary keys.
- Non-null constraints on required columns.
- Range and enum checks on key fields.
- Row-count reconciliation (`raw_rows = kept_rows + quarantined_rows + deduplicated_rows`).
- Monotonic/logical rules (e.g., `created_at <= updated_at`).

### 7. Deliver a Cleaning Log
Summarize:
- Input and output shapes (rows, columns).
- Exact rules applied per column.
- Counts and percentages modified, imputed, deduplicated, or dropped.
- Any unresolved anomalies requiring domain-owner confirmation.

## Common Pitfalls

- Silently dropping rows with `dropna()` without inspecting how much data or which segments disappeared.
- Imputing before train/test splitting (data leakage).
- Filling missing numeric measurements with `0` when `0` means a real measurement.
- Mixing currencies, timezones, or decimal separators without explicit conversion.
- Using non-reproducible manual spreadsheet edits with no audit trail.

## Worked Example
**Illustrative Example — Clean Audit Log:** Raw rows: 50,000 -> drop exact dupes (49,210) -> flag 140 negative prices for review (never silently zero them) -> coerce UTC timestamps -> save cleaned table separately from raw source.

## Completion Checklist

- [ ] Raw data remains untouched and transformations are reproducible.
- [ ] Row counts reconcile before and after cleaning.
- [ ] Types, units, timezones, and categorical labels are standardized.
- [ ] Duplicates and outliers follow explicit, justified rules.
- [ ] Automated quality assertions and a cleaning summary are included.

---

## Skill: `12-data-science/data-visualization/SKILL.md`
- **License:** `MIT`
- **Attribution:** Copyright (c) 2026 Saikat Mahmud / Universal-AI-Skills (MIT)
- **Source:** https://github.com/saikatmahmud834/Universal-AI-Skills

# Data Visualization

## When to Use
When choosing chart encodings, building dashboards, annotating key takeaways, and eliminating misleading visuals. **When not to use:** Heavy SQL transformation pipelines (`sql-data-workflows`).

Use this skill when designing charts, analytical reports, or dashboards, selecting the right plot type, reviewing misleading visuals, or writing plotting specifications/code (Matplotlib, Seaborn, Plotly, Vega-Lite, BI tools).

## Core Principles

- **One chart, one primary takeaway:** Every visual should answer a specific question immediately.
- **Accuracy before aesthetics:** Visual encodings (length, position, area, color) must represent the underlying numbers honestly.
- **Minimize clutter, maximize signal:** Remove decorative borders, redundant legends, and heavy gridlines; highlight the focal series.
- **Design for all readers:** Ensure readability without relying solely on red/green color distinctions.

## Chart Selection Guide

| Analytical Goal | Best Default Charts | Avoid |
|---|---|---|
| Change over time | Line chart, step chart, slope chart (2 periods) | Pie charts, unsorted bars |
| Category comparison | Horizontal bar chart (sorted), dot plot, lollipop | 3D bars, truncated-axis bars |
| Part-to-whole (<= 5 parts) | Stacked bar, horizontal bar, simple pie/donut (rarely) | Pie charts with > 5 slices |
| Distribution | Histogram, box plot, violin/strip plot, ECDF | Bar chart of means alone |
| Relationship (2 variables) | Scatter plot, hexbin/density (many points) | Dual-axis line charts with arbitrary scales |
| Multi-dimensional matrix | Heatmap with sequential or diverging palette | Rainbow colormaps |
| Composition over time | 100% stacked bar / area chart (few categories) | Unsorted stacked areas with many noisy series |
| Sequential drop-off | Funnel bar chart with step % and cumulative % | Non-proportional decorative funnels |

## Honest Encoding Rules

- **Bar charts MUST start at zero** (bar length encodes value).
- Line charts may use a non-zero baseline *only* when clearly labeled and when subtle changes are genuinely meaningful—never exaggerate noise into a fake crisis.
- Avoid **dual y-axes** whenever possible; prefer small multiples, indexed values (base = 100), or separate aligned panels.
- Encode quantities by **length/position** rather than area or angle whenever precision matters.
- Show sample sizes (`n`), units, timeframes, and data sources directly on the chart.
- Display uncertainty (error bars, shaded CI ribbons) for estimates and forecasts.

## Styling, Color, and Accessibility

- **Colorblind-safe palettes:** Use Okabe-Ito, Viridis, Cividis, or blue-orange diverging scales instead of red-green.
- **Use color with purpose:**
  - *Categorical:* Distinct hues for <= 6 groups; group minor categories into muted "Other".
  - *Sequential:* Light-to-dark single hue for ordered magnitudes.
  - *Diverging:* Neutral midpoint (white/gray) between two meaningful poles (e.g., profit/loss vs 0).
- Maintain sufficient contrast between text, data marks, and background.
- Pair color with secondary cues (markers, line styles, direct labels) for key series.
- Place direct end-labels on lines instead of making readers bounce back and forth to a legend.

## Narrative Polish

- Write **action/insight titles** (e.g., *"Mobile checkout conversion rose 4.2 pp after v3.1 release"*) plus a factual subtitle specifying metric, segment, date range, and unit.
- Annotate key events (launches, outages, policy changes) directly on time axes.
- Sort categorical bars logically (by value descending, or natural order for ordinal/time bins).
- Keep dashboards scannable: KPI summary strip at top (with delta + comparison period), core trend/breakdown in the middle, granular tables/filters below.

## Common Pitfalls

- Rainbow palettes creating fake visual boundaries.
- 3D perspective charts distorting comparisons.
- Overplotted scatter plots with no transparency (`alpha`) or binning.
- Missing axis labels, units, or timezone annotations.
- Packing 12 competing metrics into one crowded figure.

## Worked Example
**Illustrative Example — Chart Match:** Trend over 12 months -> line chart with zero baseline where comparisons require area/height honesty; 4 category totals -> sorted horizontal bar chart (never a 3D pie chart).

## Completion Checklist

- [ ] Chart type matches the analytical relationship.
- [ ] Axes, units, baselines, and timeframes are honest and explicitly labeled.
- [ ] Palette is colorblind-safe with clear focal hierarchy.
- [ ] Title states the takeaway; subtitle states metric scope and source.
- [ ] Uncertainty and sample sizes are visible where relevant.
