"""Preprocessing pipeline for the Telco Customer Churn dataset."""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

try:
    from .categorical import standardize_categorical_values
    from .data_types import correct_data_types
    from .duplicates import remove_duplicate_records
    from .feature_engineering import engineer_features
    from .missing_values import handle_missing_values
    from .numerical import scale_numerical_values, validate_numerical_values
    from .outliers import detect_outliers
except ImportError:
    from categorical import standardize_categorical_values
    from data_types import correct_data_types
    from duplicates import remove_duplicate_records
    from feature_engineering import engineer_features
    from missing_values import handle_missing_values
    from numerical import scale_numerical_values, validate_numerical_values
    from outliers import detect_outliers


PROJECT_ROOT = Path(__file__).resolve().parents[2]
RAW_PATH = PROJECT_ROOT / "backend" / "data" / "raw" / "WA_Fn-UseC_-Telco-Customer-Churn.csv"
PROCESSED_PATH = PROJECT_ROOT / "backend" / "data" / "processed"
EXPORT_PATH = PROJECT_ROOT / "backend" / "data" / "exports"
DOCUMENTATION_PATH = PROJECT_ROOT / "documentation"


def run_preprocessing_pipeline() -> dict:
    """Execute all preprocessing operations and export reproducible outputs."""
    frame = pd.read_csv(RAW_PATH)
    log: dict = {
        "source_rows": int(len(frame)),
        "source_columns": int(len(frame.columns)),
        "source_sha256": "",
    }

    frame, duplicate_log = remove_duplicate_records(frame)
    log["duplicates"] = duplicate_log

    frame, missing_log = handle_missing_values(frame)
    log["missing_values"] = missing_log

    frame, dtype_log = correct_data_types(frame)
    log["data_types"] = dtype_log

    frame, category_log = standardize_categorical_values(frame)
    log["categorical"] = category_log

    frame, numeric_log = validate_numerical_values(frame)
    log["numerical_validation"] = numeric_log

    log["outliers_iqr"] = detect_outliers(frame)

    frame, engineered_columns = engineer_features(frame)
    log["feature_engineering"] = {
        "added_columns": engineered_columns,
        "TenureBand_values": frame["TenureBand"].astype(str).value_counts(dropna=False).to_dict(),
    }

    PROCESSED_PATH.mkdir(parents=True, exist_ok=True)
    EXPORT_PATH.mkdir(parents=True, exist_ok=True)
    DOCUMENTATION_PATH.mkdir(parents=True, exist_ok=True)

    processed_csv = PROCESSED_PATH / "telco_churn_processed.csv"
    frame.to_csv(processed_csv, index=False)

    encoded = pd.get_dummies(
        frame.drop(columns=["customerID", "Churn"]),
        columns=[
            column
            for column in frame.drop(columns=["customerID", "Churn"]).select_dtypes(
                include=["object", "string", "category"]
            ).columns
        ],
        dtype=int,
    )
    encoded["Churn"] = frame["Churn"].map({"No": 0, "Yes": 1}).astype("int64")
    encoded_csv = PROCESSED_PATH / "telco_churn_encoded.csv"
    encoded.to_csv(encoded_csv, index=False)

    scaled_frame, scaler_metadata = scale_numerical_values(frame)
    scaled_csv = PROCESSED_PATH / "telco_churn_scaled.csv"
    scaled_frame.to_csv(scaled_csv, index=False)

    log["output_rows"] = int(len(frame))
    log["output_columns"] = int(len(frame.columns))
    log["processed_csv"] = str(processed_csv)
    log["encoded_csv"] = str(encoded_csv)
    log["scaled_csv"] = str(scaled_csv)
    log["scaling"] = scaler_metadata

    export_json = EXPORT_PATH / "preprocessing_summary.json"
    export_json.write_text(json.dumps(log, indent=2, default=str), encoding="utf-8")

    return log


if __name__ == "__main__":
    result = run_preprocessing_pipeline()
    print(json.dumps(result, indent=2, default=str))
