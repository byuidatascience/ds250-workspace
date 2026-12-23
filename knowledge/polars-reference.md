---
name: polars-reference
shape: reference
scope: Polars idioms DS 250 teaches, on made-up data. For explaining syntax; never task answers.
consumed_by: [AGENTS.md]
last_updated: 2026-12-23
provenance:
  sources:
    - "DS 250 class code walkthroughs, Units 1-5 (idioms only; examples rewritten on made-up data)"
    - "Workspace templates in projects/ (data-loading starter code)"
---

# Polars reference

Examples use a made-up table so they never stand in for a task answer. When you show a student syntax, use made-up data like this too, and let them map it onto their own.

```python
import polars as pl

df = pl.DataFrame({
    "store": ["North", "North", "South", "South", "East"],
    "month": [1, 2, 1, 2, 1],
    "units": [10, None, 7, 12, 5],
    "price": [2.5, 2.5, 3.0, 3.0, 4.0],
    "note":  ["ok", "late", "ok", None, "Late!"],
})
```

## Load and look

| Need | Idiom |
|---|---|
| CSV from a URL | `pl.read_csv(url, infer_schema_length=None)` (scan every row for types; avoids mixed-type errors) |
| JSON from a URL | `pl.read_json(io.BytesIO(requests.get(url).content))` (`read_json` can't take a URL) |
| SQLite query | `con = sqlite3.connect(path)` then `pl.read_database(query, con)` |
| First rows, size, names | `df.head()`, `df.shape`, `df.columns` |
| Summary, missing values | `df.describe()`, `df.null_count()` |
| Distinct values | `df["store"].unique()`, `df["store"].n_unique()` |

## Rows: filter, sort, top-n

```python
df.filter(pl.col("store") == "North")
df.filter((pl.col("month") >= 1) & (pl.col("units") > 6))   # & and | need parentheses
df.filter(pl.col("store").is_in(["North", "East"]))
df.filter(pl.col("note").str.to_lowercase().str.contains("late"))
df.sort("units", descending=True).head(3)
```

Polars has no row index: no `.loc`, `.iloc` or `reset_index`. Use `filter` and `select`.

## Columns: select, create, recode

```python
df.select(["store", "units"])
df.with_columns((pl.col("units") * pl.col("price")).alias("revenue"))
df.with_columns(
    pl.when(pl.col("units") >= 10).then(pl.lit("big"))
      .otherwise(pl.lit("small")).alias("size")
)
df.with_columns(pl.sum_horizontal(["units", "month"]).alias("row_total"))
df.with_columns(pl.col("month").cast(pl.String))
```

## One number out

```python
df.select(pl.col("units").max()).item()      # .item() turns a 1x1 result into a plain value
df.filter(pl.col("store") == "East").select(pl.col("units").sum()).item()
```

## Group and summarize

```python
(df.group_by("store")
   .agg(pl.col("units").sum().alias("total_units"),
        pl.col("price").mean().alias("avg_price"),
        pl.len().alias("rows"))
   .sort("total_units", descending=True))
```

## Missing values

```python
df.filter(pl.col("units").is_null())
df.with_columns(pl.col("units").fill_null(0))
df.with_columns(pl.col("units").fill_null(pl.col("units").mean()))
df.drop_nulls("units")
df.with_columns(pl.col("note").replace("late", "Late"))   # swap one value for another
```

## Reshape and join

```python
wide = df.pivot(on="month", index="store", values="units")       # long → wide
long = wide.unpivot(index="store", variable_name="month", value_name="units")  # wide → long
stores = pl.DataFrame({"store": ["North", "South"], "region": ["A", "B"]})
df.join(stores, on="store", how="left")                           # inner, left, full
```

## Text and regex

```python
df.with_columns(pl.col("note").str.strip_chars().str.to_lowercase())
df.with_columns(pl.col("note").str.replace_all(r"[^a-z]", ""))
df.with_columns(pl.col("note").str.extract(r"(\w+)", 1).alias("first_word"))
df.filter(pl.col("note").str.starts_with("L"))
```

## Encode for machine learning

```python
df.to_dummies(["store"], drop_first=True)    # one-hot encode
df.to_pandas()                               # when a library wants pandas
```
