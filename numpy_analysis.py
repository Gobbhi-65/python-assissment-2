"""Vectorised numerical analysis with NumPy."""

import numpy as np
import pandas as pd


def numpy_statistics(dataframe: pd.DataFrame, columns: list[str]) -> tuple[pd.DataFrame, dict]:
    """Calculate required whole-array and row-level statistics."""
    marks = dataframe[columns].to_numpy(dtype=float)
    minimum = marks.min(axis=0)
    maximum = marks.max(axis=0)
    normalised = (marks - minimum) / np.where(maximum - minimum == 0, 1, maximum - minimum)
    curved = np.clip(marks + 5, 0, 100)
    totals = marks.sum(axis=1)
    averages = marks.mean(axis=1)
    results = np.where(marks.min(axis=1) >= 35, "Pass", "Fail")
    ranks = np.empty(len(totals), dtype=int)
    ranks[np.argsort(-totals)] = np.arange(1, len(totals) + 1)
    output = dataframe.copy()
    output["total"] = totals
    output["average"] = averages
    output["result"] = results
    output["rank"] = ranks
    statistics = {
        "shape": marks.shape,
        "dtype": str(marks.dtype),
        "ndim": marks.ndim,
        "size": marks.size,
        "mean": dict(zip(columns, np.mean(marks, axis=0).round(2))),
        "median": dict(zip(columns, np.median(marks, axis=0).round(2))),
        "std": dict(zip(columns, np.std(marks, axis=0).round(2))),
        "variance": dict(zip(columns, np.var(marks, axis=0).round(2))),
        "min": dict(zip(columns, minimum.round(2))),
        "max": dict(zip(columns, maximum.round(2))),
        "percentiles": np.percentile(marks, [25, 50, 75]).round(2).tolist(),
        "subject_averages": dict(zip(columns, np.mean(marks, axis=0).round(2))),
        "failing_scores": marks[marks < 35].round(2).tolist(),
        "normalised_range": [float(normalised.min()), float(normalised.max())],
        "curved_max": float(curved.max()),
    }
    return output, statistics
