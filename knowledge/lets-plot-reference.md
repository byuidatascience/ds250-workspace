---
name: lets-plot-reference
shape: reference
scope: lets-plot idioms DS 250 teaches, on made-up data. For explaining syntax; never task answers.
consumed_by: [AGENTS.md]
last_updated: 2026-12-23
provenance:
  sources:
    - "DS 250 class code walkthroughs, Units 1-5 (idioms only; examples rewritten on made-up data)"
    - "Workspace templates in projects/ (setup lines)"
---

# lets-plot reference

lets-plot is ggplot for Python: start with data and aesthetics, then add layers with `+`. It takes Polars DataFrames directly. Examples use made-up data; use made-up data when you show a student syntax too.

```python
import polars as pl
from lets_plot import *
LetsPlot.setup_html(isolated_frame=True)   # every template has this; charts won't show in the HTML without it

sales = pl.DataFrame({
    "year":  [2020, 2021, 2022, 2020, 2021, 2022],
    "store": ["North"] * 3 + ["South"] * 3,
    "units": [10, 14, 9, 7, 12, 15],
})
```

## Chart types

| Chart | Layer |
|---|---|
| Line (trend over time) | `geom_line()` |
| Points (relationship) | `geom_point()` |
| Bars from counted rows | `geom_bar()` |
| Bars from values you computed | `geom_bar(stat="identity")` |
| Distribution | `geom_histogram(binwidth=5)`, `geom_boxplot()` |
| Heat map (e.g. correlations) | `geom_tile()` |

## Build a chart

```python
(ggplot(sales, aes(x="year", y="units", color="store"))   # color= draws one line per group
    + geom_line(size=1.2)
    + labs(title="Units by year", x="Year", y="Units sold", color="Store")
    + scale_x_continuous(format="d"))                    # years without decimals or commas
```

## Common additions

```python
+ geom_vline(xintercept=2021, linetype="dashed", color="red")        # reference line
+ geom_text(x=2021, y=14, label="Promo", color="red", hjust=-0.1)    # label at a point
+ scale_color_manual(values=["#4682B4", "#FF6F61"])                 # pick colors
+ coord_flip()                                                       # horizontal bars
+ ggsize(800, 400)                                                   # width, height in pixels
```

## When a chart looks wrong

- Nothing shows in the rendered HTML: check `LetsPlot.setup_html(isolated_frame=True)` ran before the chart.
- Years print as `2,020` or `2020.5`: add `scale_x_continuous(format="d")`.
- Bars all the same height: `geom_bar()` counts rows; for values you computed use `stat="identity"`.
- Too many lines or wrong groups: check what the `color=` column holds, and filter the data first.
- Charts don't appear in a PDF (`--to typst`): lets-plot draws HTML charts; submit the HTML.
