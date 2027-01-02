---
name: "data-visualization"
description: "Design truthful, accessible charts and dashboards by matching chart geometry to data relationship, enforcing honest axes, direct labeling, colorblind-safe palettes, and zero chartjunk."
license: "MIT"
---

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
