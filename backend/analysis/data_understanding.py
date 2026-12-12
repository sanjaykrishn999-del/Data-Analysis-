"""Data understanding utilities for the Telco Customer Churn dataset.

This module inspects the immutable raw CSV and exports read-only reports.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[2]
RAW_DATA_PATH = PROJECT_ROOT / "backend" / "data" / "raw" / "WA_Fn-UseC_-Telco-Customer-Churn.csv"
EXPORT_PATH = PROJECT_ROOT / "backend" / "data" / "exports"
DOCUMENTATION_PATH = PROJECT_ROOT / "documentation"


def load_dataset(path: Path = RAW_DATA_PATH) -> pd.DataFrame:
    """Load the raw dataset without modifying it.

    Parameters:
        path: Absolute or relative path to the source CSV.

    Returns:
        A Pandas DataFrame.

    Raises:
        FileNotFoundError: If the source CSV is missing.
        pd.errors.ParserError: If the CSV cannot be parsed.
    """
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")
    return pd.read_csv(path)


def classify_columns(frame: pd.DataFrame) -> dict[str, list[str]]:
    """Classify columns into categorical and numerical groups."""
    categorical = frame.select_dtypes(include=["object", "string", "bool", "category"]).columns.tolist()
    numerical = frame.select_dtypes(include=["number"]).columns.tolist()
    return {"categorical": categorical, "numerical": numerical}


def inspect_dataset(frame: pd.DataFrame) -> dict[str, Any]:
    """Build a JSON-serializable data-understanding report."""
    total_charges = frame["TotalCharges"].astype(str).str.strip()
    numeric_total_charges = pd.to_numeric(total_charges, errors="coerce")
    column_types = frame.dtypes.astype(str).to_dict()

    allowed_values = {
        "gender": {"Female", "Male"},
        "Partner": {"Yes", "No"},
        "Dependents": {"Yes", "No"},
        "PhoneService": {"Yes", "No"},
        "MultipleLines": {"Yes", "No", "No phone service"},
        "InternetService": {"DSL", "Fiber optic", "No"},
        "OnlineSecurity": {"Yes", "No", "No internet service"},
        "OnlineBackup": {"Yes", "No", "No internet service"},
        "DeviceProtection": {"Yes", "No", "No internet service"},
        "TechSupport": {"Yes", "No", "No internet service"},
        "StreamingTV": {"Yes", "No", "No internet service"},
        "StreamingMovies": {"Yes", "No", "No internet service"},
        "Contract": {"Month-to-month", "One year", "Two year"},
        "PaperlessBilling": {"Yes", "No"},
        "PaymentMethod": {
            "Electronic check",
            "Mailed check",
            "Bank transfer (automatic)",
            "Credit card (automatic)",
        },
        "Churn": {"Yes", "No"},
    }
    unexpected_categories = {
        column: sorted(set(frame[column].dropna().astype(str).unique()) - allowed)
        for column, allowed in allowed_values.items()
    }
    unexpected_categories = {
        column: values for column, values in unexpected_categories.items() if values
    }

    whitespace_values = {
        column: int(frame[column].astype(str).str.strip().ne(frame[column].astype(str)).sum())
        for column in frame.columns
    }
    whitespace_values = {
        column: count for column, count in whitespace_values.items() if count
    }

    return {
        "row_count": int(len(frame)),
        "column_count": int(len(frame.columns)),
        "columns": frame.columns.tolist(),
        "dtypes": column_types,
        "source_categorical_columns": classify_columns(frame)["categorical"],
        "source_numerical_columns": classify_columns(frame)["numerical"],
        "intended_numerical_columns": ["SeniorCitizen", "tenure", "MonthlyCharges", "TotalCharges"],
        "customer_id_unique": bool(frame["customerID"].is_unique),
        "duplicate_records": int(frame.duplicated().sum()),
        "missing_values": {key: int(value) for key, value in frame.isna().sum().items()},
        "blank_strings": {
            column: int(frame[column].astype(str).str.strip().eq("").sum())
            for column in frame.columns
        },
        "unique_values": {
            column: int(frame[column].nunique(dropna=True))
            for column in frame.columns
        },
        "total_charges_blank_strings": int(total_charges.eq("").sum()),
        "total_charges_non_numeric": int(numeric_total_charges.isna().sum()),
        "unexpected_category_values": unexpected_categories,
        "whitespace_values": whitespace_values,
        "invalid_numeric_ranges": {
            "SeniorCitizen": int((~frame["SeniorCitizen"].isin([0, 1])).sum()),
            "tenure_negative": int((frame["tenure"] < 0).sum()),
            "tenure_above_72": int((frame["tenure"] > 72).sum()),
            "MonthlyCharges_negative": int((frame["MonthlyCharges"] < 0).sum()),
            "TotalCharges_negative": int((numeric_total_charges < 0).sum()),
        },
        "target_variable": "Churn",
        "target_counts": frame["Churn"].value_counts(dropna=False).to_dict(),
        "target_churn_rate_percent": round(float(frame["Churn"].eq("Yes").mean() * 100), 2),
        "memory_usage_mb": round(float(frame.memory_usage(deep=True).sum() / 1024 / 1024), 3),
    }


def build_data_dictionary(frame: pd.DataFrame) -> list[dict[str, Any]]:
    """Build a column-level data dictionary."""
    descriptions = {
        "customerID": "Unique identifier for one customer.",
        "gender": "Customer-reported gender.",
        "SeniorCitizen": "Whether the customer is a senior citizen.",
        "Partner": "Whether the customer has a partner.",
        "Dependents": "Whether the customer has dependents.",
        "tenure": "Number of months the customer has stayed.",
        "PhoneService": "Whether phone service is active.",
        "MultipleLines": "Whether the customer has multiple phone lines.",
        "InternetService": "Primary internet service category.",
        "OnlineSecurity": "Whether online security service is active.",
        "OnlineBackup": "Whether online backup service is active.",
        "DeviceProtection": "Whether device protection is active.",
        "TechSupport": "Whether technical support is included.",
        "StreamingTV": "Whether streaming TV is active.",
        "StreamingMovies": "Whether streaming movies is active.",
        "Contract": "Contract duration category.",
        "PaperlessBilling": "Whether billing is paperless.",
        "PaymentMethod": "Customer payment method.",
        "MonthlyCharges": "Customer monthly billing amount.",
        "TotalCharges": "Cumulative customer charges; source field is text.",
        "Churn": "Whether the customer ended service.",
    }

    purposes = {
        "customerID": "Record identifier and joining key; exclude from predictive features.",
        "gender": "Demographic distribution and churn comparison.",
        "SeniorCitizen": "Senior-customer segment and churn comparison.",
        "Partner": "Household segmentation.",
        "Dependents": "Household segmentation.",
        "tenure": "Retention timing and tenure-band analysis.",
        "PhoneService": "Service and churn comparison.",
        "MultipleLines": "Phone-service segmentation.",
        "InternetService": "Internet-service and churn comparison.",
        "OnlineSecurity": "Service-adoption and retention comparison.",
        "OnlineBackup": "Service-adoption and retention comparison.",
        "DeviceProtection": "Service-adoption and retention comparison.",
        "TechSupport": "Support-service and retention comparison.",
        "StreamingTV": "Streaming-adoption and retention comparison.",
        "StreamingMovies": "Streaming-adoption and retention comparison.",
        "Contract": "Contract and churn comparison.",
        "PaperlessBilling": "Billing-method and churn comparison.",
        "PaymentMethod": "Payment-method and churn comparison.",
        "MonthlyCharges": "Charge distribution and churn comparison.",
        "TotalCharges": "Lifetime charge calculation and numeric churn analysis.",
        "Churn": "Target variable for descriptive and predictive analysis.",
    }

    rows: list[dict[str, Any]] = []
    for column in frame.columns:
        values = frame[column].dropna()
        if len(values) <= 12:
            unique_values: Any = values.unique().tolist()
        else:
            unique_values = f"{frame[column].nunique(dropna=True)} unique values"

        rows.append(
            {
                "column": column,
                "dtype": str(frame[column].dtype),
                "description": descriptions[column],
                "unique_values": unique_values,
                "missing_values": int(frame[column].isna().sum()),
                "business_meaning": descriptions[column],
                "analysis_purpose": purposes[column],
            }
        )
    return rows


def export_reports(frame: pd.DataFrame) -> tuple[Path, Path]:
    """Export JSON and Markdown data-understanding reports."""
    EXPORT_PATH.mkdir(parents=True, exist_ok=True)
    DOCUMENTATION_PATH.mkdir(parents=True, exist_ok=True)

    report = inspect_dataset(frame)
    report["data_dictionary"] = build_data_dictionary(frame)

    json_path = EXPORT_PATH / "data_understanding.json"
    json_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

    markdown_path = DOCUMENTATION_PATH / "data_dictionary.md"
    lines = [
        "# Telco Customer Churn - Data Dictionary",
        "",
        "## Dataset Summary",
        "",
        f"- Rows: {report['row_count']}",
        f"- Columns: {report['column_count']}",
        f"- Duplicate records: {report['duplicate_records']}",
        f"- Memory usage: {report['memory_usage_mb']} MB",
        f"- Target variable: `{report['target_variable']}`",
        f"- Churned customers: {report['target_counts'].get('Yes', 0)}",
        f"- Retained customers: {report['target_counts'].get('No', 0)}",
        f"- Churn rate: {report['target_churn_rate_percent']}%",
        f"- Blank `TotalCharges` strings: {report['total_charges_blank_strings']}",
        "",
        "## Column Definitions",
        "",
        "| Column | Data Type | Description | Unique Values | Missing Values | Business Meaning | Analysis Purpose |",
        "|---|---|---|---|---:|---|---|",
    ]

    for item in report["data_dictionary"]:
        unique = item["unique_values"]
        if isinstance(unique, list):
            unique_text = ", ".join(f"`{value}`" for value in unique)
        else:
            unique_text = str(unique)
        unique_text = unique_text.replace("|", "\\|")
        lines.append(
            f"| `{item['column']}` | `{item['dtype']}` | {item['description']} | "
            f"{unique_text} | {item['missing_values']} | {item['business_meaning']} | "
            f"{item['analysis_purpose']} |"
        )

    markdown_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    summary_path = DOCUMENTATION_PATH / "data_understanding.md"
    summary_lines = [
        "# Telco Customer Churn - Data Understanding",
        "",
        "## Dataset Structure",
        "",
        f"- Rows: {report['row_count']}",
        f"- Columns: {report['column_count']}",
        f"- Source categorical columns: {len(report['source_categorical_columns'])}",
        f"- Source numerical columns: {len(report['source_numerical_columns'])}",
        f"- Intended numerical columns: {', '.join(report['intended_numerical_columns'])}",
        f"- Memory usage: {report['memory_usage_mb']} MB",
        "",
        "## Data Quality",
        "",
        f"- Duplicate records: {report['duplicate_records']}",
        f"- Standard missing values: {sum(report['missing_values'].values())}",
        f"- Blank `TotalCharges` strings: {report['total_charges_blank_strings']}",
        f"- Non-numeric `TotalCharges` values: {report['total_charges_non_numeric']}",
        f"- Customer IDs are unique: {report['customer_id_unique']}",
        f"- Unexpected categorical values: {report['unexpected_category_values'] or 'None'}",
        f"- Values with surrounding whitespace: {report['whitespace_values'] or 'None'}",
        f"- Invalid numeric ranges: {report['invalid_numeric_ranges']}",
        "",
        "## Target Variable",
        "",
        f"- Target: `{report['target_variable']}`",
        f"- Counts: {report['target_counts']}",
        f"- Churn rate: {report['target_churn_rate_percent']}%",
        "",
        "## Dataset Usability",
        "",
        "The dataset is usable for exploratory analysis and supervised binary classification.",
        "The 11 blank `TotalCharges` strings require a documented preprocessing decision.",
        "No duplicate records or standard missing values were detected.",
        "`customerID` is suitable as an identifier but must be excluded from predictive features.",
        "No data has been modified by this Milestone 03 inspection.",
        "",
    ]
    summary_path.write_text("\n".join(summary_lines) + "\n", encoding="utf-8")
    return json_path, markdown_path


def main() -> None:
    """Run Milestone 03 data-understanding reports."""
    frame = load_dataset()
    json_path, markdown_path = export_reports(frame)
    print(f"JSON report: {json_path}")
    print(f"Data dictionary: {markdown_path}")


if __name__ == "__main__":
    main()
