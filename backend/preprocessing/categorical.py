"""Categorical standardization and validation."""

import pandas as pd


def standardize_categorical_values(frame: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, int]]:
    """Trim and standardize whitespace for all text columns."""
    cleaned = frame.copy()
    changed_values = 0
    for column in cleaned.select_dtypes(include=["object", "string"]).columns:
        original = cleaned[column].astype(str)
        standardized = original.str.strip()
        changed_values += int(original.ne(standardized).sum())
        cleaned[column] = standardized
    return cleaned, {"categorical_values_trimmed": changed_values}
