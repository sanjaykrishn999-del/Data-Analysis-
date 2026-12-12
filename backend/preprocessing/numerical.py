"""Numerical validation and scaling utilities."""

import pandas as pd
from sklearn.preprocessing import StandardScaler


NUMERIC_COLUMNS = ["tenure", "MonthlyCharges", "TotalCharges"]


def validate_numerical_values(frame: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, int]]:
    """Validate required numeric ranges and reject invalid values."""
    cleaned = frame.copy()
    invalid = {
        "negative_tenure": int((cleaned["tenure"] < 0).sum()),
        "tenure_over_72": int((cleaned["tenure"] > 72).sum()),
        "negative_monthly_charges": int((cleaned["MonthlyCharges"] < 0).sum()),
        "negative_total_charges": int((cleaned["TotalCharges"] < 0).sum()),
    }
    if any(invalid.values()):
        raise ValueError(f"Invalid numerical values detected: {invalid}")
    return cleaned, invalid


def scale_numerical_values(frame: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, list[float]]]:
    """Scale continuous numerical fields and expose fitted centers and scales."""
    cleaned = frame.copy()
    scaler = StandardScaler()
    cleaned[NUMERIC_COLUMNS] = scaler.fit_transform(cleaned[NUMERIC_COLUMNS])
    metadata = {
        "columns": NUMERIC_COLUMNS,
        "mean": scaler.mean_.tolist(),
        "scale": scaler.scale_.tolist(),
    }
    return cleaned, metadata
