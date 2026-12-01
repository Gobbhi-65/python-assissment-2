# Student and Business Data Processing & Analytical Reporting System

## Requirements

Python 3.8 or later, NumPy, and Pandas.

```text
pip install numpy pandas
python main.py
```

## What it does

The program loads CSV data and list-of-dictionary records, reports dataset structure, cleans a copy of dirty data, and saves all analytical outputs in `output/`.

It uses:

- lists, tuples, sets, and dictionaries for collection operations;
- NumPy arrays for vectorised statistical analysis, masks, scaling, ranking, and curved marks;
- Pandas for filtering, sorting, grouping, frequency tables, crosstabs, pivots, joins, dates, and reports.

## Cleaning rules selected

- Missing or invalid numeric values are filled with the column mean.
- Missing text values are filled with `Unknown`.
- Exact duplicate rows and duplicate identifiers retain the first occurrence.
- Marks outside 0-100 and negative quantities are treated as missing before filling.

## Input data

`data/students_clean.csv` and `data/sales_clean.csv` are clean baseline datasets. `data/students_dirty.csv` and `data/sales_dirty.csv` deliberately include duplicates, missing data, invalid values, and inconsistent identifiers. `data/departments.csv` supports the required student-department join.

## Output

Text reports and CSV tables are generated under `output/`. Original input CSVs are never modified.
