"""Outlier detection."""

import pandas as pd


def detect_outliers(frame: pd.DataFrame) -> dict[str, int]:
    """Detect IQR-based outliers without removing valid customer records."""
    report: dict[str, int] = {}
    for column in ["tenure", "MonthlyCharges", "TotalCharges"]:
        q1 = frame[column].quantile(0.25)
        q3 = frame[column].quantile(0.75)
        iqr = q3 - q1
        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr
        report[column] = int(((frame[column] < lower) | (frame[column] > upper)).sum())
    return report
