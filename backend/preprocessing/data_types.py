"""Data type correction and target encoding."""

import pandas as pd


def correct_data_types(frame: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, str]]:
    """Convert TotalCharges to numeric and keep the original Churn text."""
    cleaned = frame.copy()
    cleaned["TotalCharges"] = pd.to_numeric(cleaned["TotalCharges"], errors="raise")
    cleaned["SeniorCitizen"] = pd.to_numeric(cleaned["SeniorCitizen"], errors="raise").astype("int64")
    cleaned["tenure"] = pd.to_numeric(cleaned["tenure"], errors="raise").astype("int64")
    cleaned["MonthlyCharges"] = pd.to_numeric(cleaned["MonthlyCharges"], errors="raise").astype("float64")
    return cleaned, {
        "TotalCharges": str(cleaned["TotalCharges"].dtype),
        "SeniorCitizen": str(cleaned["SeniorCitizen"].dtype),
        "tenure": str(cleaned["tenure"].dtype),
        "MonthlyCharges": str(cleaned["MonthlyCharges"].dtype),
    }
