---
name: data-visualization
description: "Chart selection, visual hierarchy, honest scales, colorblind-accessible palettes, annotation, and decision-oriented dashboard design."
---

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
