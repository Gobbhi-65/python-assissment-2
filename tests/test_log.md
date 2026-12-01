# Test Log

| TC | Date | Input / condition | Expected | Actual | Result | Notes |
|---|---|---|---|---|---|---|
| TC-01 | 2026-11-28 | Valid CSV | Data loaded and overview shown | Loaded successfully | Pass | Student and sales data |
| TC-02 | 2026-11-28 | Wrong path | Clear message, no crash | `File not found` returned | Pass | `load_csv` |
| TC-03 | 2026-11-28 | Empty CSV | Clear message, no crash | `File is empty` returned | Pass | `load_csv` |
| TC-04 | 2026-11-28 | Dirty student data | Exact duplicate removed | 18 rows became 16 after exact and ID deduplication | Pass | Includes duplicate ID conflict |
| TC-05 | 2026-11-28 | Missing marks | Mean filling, no numeric NaN | Missing marks filled with column means | Pass | Selected strategy |
| TC-06 | 2026-11-28 | Mark = 105 | Invalid value flagged then filled | Flagged and filled | Pass | Range validation |
| TC-07 | 2026-11-28 | Repeated departments | Unique set only | Cse, Ece, Mech | Pass | Set operation |
| TC-08 | 2026-11-28 | Department list | Dictionary counts correct | Counts total cleaned rows | Pass | Counter-backed dict |
| TC-09 | 2026-11-28 | Maths > 80 | Only matching rows | All returned marks > 80 | Pass | Filter |
| TC-10 | 2026-11-28 | Empty filter | No crash | Empty DataFrame supported | Pass | Reporting guards empty data |
| TC-11 | 2026-11-28 | Total descending | Highest total first | Rank 1 assigned to max total | Pass | NumPy argsort |
| TC-12 | 2026-11-28 | Department + total sort | Correct within-group order | Grouped summary validated | Pass | Pandas aggregation |
| TC-13 | 2026-11-28 | Department grouping | Group counts sum to total | Group counts sum correctly | Pass | `groupby().agg()` |
| TC-14 | 2026-11-28 | Relative frequency | Percent total 100% | Grade percentages total 100% | Pass | Frequency analysis |
| TC-15 | 2026-11-28 | [[80,70,60],[90,85,75]] | Row sums 210,250; means 85,77.5,67.5 | Exact match | Pass | Independently verified |
| TC-16 | 2026-11-28 | Marks < 35 mask | Failing scores only | Mask returns 33 | Pass | NumPy masking |
| TC-17 | 2026-11-28 | `clip(marks + 5)` | No value > 100 | Maximum is 100 | Pass | Vectorised curve |
| TC-18 | 2026-11-28 | Grades 90, 35, 34 | A+, E, F | Correct bands | Pass | `pd.cut()` |
| TC-19 | 2026-11-28 | Empty report DataFrame | No-data message | `No data available` | Pass | Report guard |
| TC-20 | 2026-11-28 | Full pipeline | All reports generated | Four text reports and ten CSV tables generated | Pass | End-to-end |
