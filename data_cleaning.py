"""Data-quality checks and configurable cleaning functions."""

import pandas as pd


def missing_report(dataframe: pd.DataFrame) -> pd.Series:
    """Return missing-value counts for every column."""
    return dataframe.isna().sum()


def clean_data(
    dataframe: pd.DataFrame,
    identifier: str,
    numeric_columns: list[str],
    text_columns: list[str],
    numeric_strategy: str = "mean",
    text_strategy: str = "Unknown",
    marks_columns: list[str] | None = None,
    quantity_column: str | None = None,
) -> tuple[pd.DataFrame, dict]:
    """Clean a copy of data and return it with a traceable quality summary."""
    if numeric_strategy not in {"mean", "median", "zero"}:
        raise ValueError("numeric_strategy must be mean, median, or zero")
    cleaned = dataframe.copy()
    rows_before = len(cleaned)
    missing_before = missing_report(cleaned).to_dict()
    exact_duplicates = int(cleaned.duplicated().sum())
    cleaned = cleaned.drop_duplicates(keep="first")
    duplicate_ids = int(cleaned.duplicated(subset=identifier).sum())
    conflicting_ids = cleaned.loc[cleaned.duplicated(subset=identifier, keep=False), identifier].tolist()
    cleaned = cleaned.drop_duplicates(subset=identifier, keep="first")
    invalid_values = 0
    for column in marks_columns or []:
        cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce")
        invalid_mask = cleaned[column].notna() & ~cleaned[column].between(0, 100)
        invalid_values += int(invalid_mask.sum())
        cleaned.loc[invalid_mask, column] = pd.NA
    if quantity_column:
        cleaned[quantity_column] = pd.to_numeric(cleaned[quantity_column], errors="coerce")
        invalid_mask = cleaned[quantity_column].notna() & (cleaned[quantity_column] < 0)
        invalid_values += int(invalid_mask.sum())
        cleaned.loc[invalid_mask, quantity_column] = pd.NA
    for column in numeric_columns:
        cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce")
    numeric_missing = int(cleaned[numeric_columns].isna().sum().sum())
    for column in numeric_columns:
        fill_value = 0 if numeric_strategy == "zero" else getattr(cleaned[column], numeric_strategy)()
        cleaned[column] = cleaned[column].fillna(fill_value)
    text_missing = int(cleaned[text_columns].isna().sum().sum())
    cleaned[text_columns] = cleaned[text_columns].fillna(text_strategy)
    for column in text_columns:
        cleaned[column] = cleaned[column].astype(str).str.strip().str.title()
    summary = {
        "rows_before": rows_before,
        "exact_duplicates_removed": exact_duplicates,
        "duplicate_ids_removed": duplicate_ids,
        "conflicting_ids": sorted(set(conflicting_ids)),
        "missing_before": missing_before,
        "invalid_values_flagged": invalid_values,
        "numeric_values_filled": numeric_missing,
        "numeric_strategy": numeric_strategy,
        "text_values_filled": text_missing,
        "text_strategy": text_strategy,
        "rows_after": len(cleaned),
    }
    return cleaned, summary
