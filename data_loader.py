"""Data loading and validation utilities."""

from pathlib import Path

import pandas as pd


def load_csv(path: str | Path, required_columns: list[str] | None = None) -> pd.DataFrame | None:
    """Load a CSV file, validate required columns, and return a DataFrame."""
    try:
        dataframe = pd.read_csv(path)
    except FileNotFoundError:
        print(f"File not found: {path}")
        return None
    except pd.errors.EmptyDataError:
        print(f"File is empty: {path}")
        return None
    except (OSError, pd.errors.ParserError) as error:
        print(f"Could not load {path}: {error}")
        return None
    if dataframe.empty:
        print(f"File is empty: {path}")
        return None
    missing_columns = set(required_columns or []) - set(dataframe.columns)
    if missing_columns:
        print(f"Missing required columns in {path}: {sorted(missing_columns)}")
        return None
    return dataframe


def dataframe_from_records(records: list[dict]) -> pd.DataFrame:
    """Build a DataFrame from a list of record dictionaries."""
    return pd.DataFrame(records)


def overview(dataframe: pd.DataFrame, label: str) -> str:
    """Return a concise dataset overview."""
    return "\n".join(
        [
            f"{label} overview",
            f"Shape: {dataframe.shape}",
            f"Columns: {list(dataframe.columns)}",
            "Data types:",
            dataframe.dtypes.to_string(),
            "First 5 rows:",
            dataframe.head().to_string(index=False),
        ]
    )
