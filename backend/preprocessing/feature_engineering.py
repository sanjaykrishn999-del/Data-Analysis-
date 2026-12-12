"""Feature engineering for later analysis and modelling."""

import pandas as pd


def engineer_features(frame: pd.DataFrame) -> tuple[pd.DataFrame, list[str]]:
    """Add transparent tenure, charge, and service-adoption features."""
    cleaned = frame.copy()
    bins = [-1, 12, 24, 48, 72]
    labels = ["0-12", "13-24", "25-48", "49-72"]
    cleaned["TenureBand"] = pd.cut(cleaned["tenure"], bins=bins, labels=labels)

    cleaned["MonthlyChargePerMonth"] = cleaned["MonthlyCharges"]
    cleaned.loc[cleaned["tenure"] > 0, "MonthlyChargePerMonth"] = (
        cleaned["TotalCharges"] / cleaned["tenure"]
    ).where(cleaned["tenure"] > 0)

    optional_columns = [
        "OnlineSecurity",
        "OnlineBackup",
        "DeviceProtection",
        "TechSupport",
        "StreamingTV",
        "StreamingMovies",
    ]
    cleaned["OptionalServiceCount"] = cleaned[optional_columns].apply(
        lambda row: sum(str(value).strip() == "Yes" for value in row),
        axis=1,
    )
    return cleaned, ["TenureBand", "MonthlyChargePerMonth", "OptionalServiceCount"]
