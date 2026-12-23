---
name: course-map
shape: reference
scope: Every DS 250 unit and task, its AI light, its public task page, its template in this workspace, and the skill it practices. Descriptions only, no solutions.
consumed_by: [AGENTS.md]
last_updated: 2026-12-23
provenance:
  sources:
    - "Task pages on the public course site, https://byuidatascience.github.io/DS250-Course-Polars/ (title, AI Use line, Skills line of each page)"
---

# DS 250 course map

Read the task page itself for the questions; send the student there rather than restating it. The light is the task page's **AI Use** line; if the page and this file disagree, the page wins.

Site: `https://byuidatascience.github.io/DS250-Course-Polars/` (paths below are relative to it).

Each unit has three **Core Tasks** (graded complete/incomplete) and one optional **Stretch Task**. **Competency Quizzes** (🔴) are handwritten in class, test the same skills, and are never worked with AI.

## Unit 0: Testing

| Task | Light | Page | Template | Practices |
|---|---|---|---|---|
| Testing, Testing, 1,2,3 | 🟢 | `Projects/project_0.html` | `projects/project0/P0_template.qmd` | Workspace and Quarto set up; render a report to HTML with a first table and chart. |

## Unit 1: Graphing (baby names)

| Task | Light | Page | Template | Practices |
|---|---|---|---|---|
| Core 1: Baby Names | 🟡 | `Projects/unit1_task1.html` | `projects/unit1/unit1_task1_template.qmd` | `filter`, string filtering, summary stats. |
| Core 2: Famous Names and You | 🟡 | `Projects/unit1_task2.html` | `projects/unit1/unit1_task2_template.qmd` | `filter`, `sort`, ranking by count. |
| Core 3: Creating New Columns | 🟡 | `Projects/unit1_task3.html` | `projects/unit1/unit1_task3_template.qmd` | `with_columns`, derived expressions, conditionals. |
| Stretch: Elliot | 🟢 | `Projects/unit1_task4.html` | none (new file) | Custom filtering and exploratory queries to reproduce a chart. |

## Unit 2: Flights

| Task | Light | Page | Template | Practices |
|---|---|---|---|---|
| Core 1: Column Creation | 🟡 | `Projects/unit2_task1.html` | `projects/unit2/unit2_task1_template.qmd` | `with_columns`, expressions on real columns. |
| Core 2: Aggregation | 🟡 | `Projects/unit2_task2.html` | `projects/unit2/unit2_task2_template.qmd` | `group_by`, `agg`, sorting aggregates. |
| Core 3: Missing Data & JSON | 🟡 | `Projects/unit2_task3.html` | `projects/unit2/unit2_task3_template.qmd` | Null handling, type coercion, JSON in strings. |
| Stretch: Comparing Delay Types | 🟢 | `Projects/unit2_task4.html` | none (new file) | `pivot` / `unpivot`, reshaping for comparisons. |

## Unit 3: Baseball database (SQL)

| Task | Light | Page | Template | Practices |
|---|---|---|---|---|
| Core 1: Baseball Database | 🟡 | `Projects/unit3_task1.html` | `projects/unit3/unit3_task1_template.qmd` | Connect to SQLite, read query results into Polars. |
| Core 2: SQL | 🟡 | `Projects/unit3_task2.html` | `projects/unit3/unit3_task2_template.qmd` | SQL `SELECT`, `WHERE`, filtering, basic joins. |
| Core 3: Joins | 🟡 | `Projects/unit3_task3.html` | `projects/unit3/unit3_task3_template.qmd` | Join types (inner, left, outer), multi-table queries. |
| Stretch: Longevity and Highest Paid Positions | 🟢 | `Projects/unit3_task4.html` | none (new file) | Validation, aggregates over joined tables, ranking. |

## Unit 4: Machine learning

| Task | Light | Page | Template | Practices |
|---|---|---|---|---|
| Core 1: Can You Predict That? | 🟡 | `Projects/unit4_task1.html` | `projects/unit4/unit4_task1_template.qmd` | scikit-learn, train/test split, a first classifier. |
| Core 2: How Good Is It, Really? | 🟡 | `Projects/unit4_task2.html` | `projects/unit4/unit4_task2_template.qmd` | Accuracy, confusion matrix, classification report. |
| Core 3: Show Me | 🟡 | `Projects/unit4_task3.html` | `projects/unit4/unit4_task3_template.qmd` | Comparing models, permutation importance. |
| Stretch: Regression ML | 🟢 | `Projects/unit4_task4.html` | none (new file) | Regression models, metrics beyond accuracy. |

## Unit 5: ML prep (Star Wars survey)

All Unit 5 tasks build one client report in `projects/unit5/unit5_task3_template.qmd`.

| Task | Light | Page | Practices |
|---|---|---|---|
| Core 1: Regex | 🟡 | `Projects/unit5_task1.html` | Regex patterns, `str.extract`, validation. |
| Core 2: Recoding Variables for ML | 🟡 | `Projects/unit5_task2.html` | Ordinal encoding, recoding ranges to numbers. |
| Core 3: Star Wars for Dummies | 🟡 | `Projects/unit5_task3.html` | One-hot encoding, building a target, a full ML pipeline. |
| Stretch: Can You Validate Me? | 🟢 | `Projects/unit5_task4.html` | `pivot` / `unpivot`, chart replication, visual checks. |

## Unit 6: Portfolio

| Task | Light | Page | Template | Practices |
|---|---|---|---|---|
| Git Your DS Portfolio Online | 🟢 | `Projects/unit6.html` | none | Publish a portfolio with GitHub Pages. |
