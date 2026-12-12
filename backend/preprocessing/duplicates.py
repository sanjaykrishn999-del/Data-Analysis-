"""Duplicate-record handling."""

import pandas as pd


def remove_duplicate_records(frame: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, int]]:
    """Remove exact duplicate rows and report the operation."""
    before = len(frame)
    cleaned = frame.drop_duplicates().copy()
    return cleaned, {
        "rows_before": before,
        "duplicate_rows_removed": before - len(cleaned),
        "rows_after": len(cleaned),
    }
