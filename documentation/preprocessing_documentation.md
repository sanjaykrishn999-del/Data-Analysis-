# Telco Customer Churn - Preprocessing Documentation

## 1. Purpose

This milestone creates validated, documented copies of the source dataset. The original CSV remains unchanged.

## 2. Source and Processing Rules

- Source: `backend/data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv`
- Cleaned output: `backend/data/processed/telco_churn_processed.csv`
- Encoded output: `backend/data/processed/telco_churn_encoded.csv`
- Scaled output: `backend/data/processed/telco_churn_scaled.csv`
- Operation log: `backend/data/exports/preprocessing_summary.json`

## 3. Operations

| Activity | Decision | Validation |
|---|---|---|
| Missing values | The 11 blank `TotalCharges` values correspond to tenure 0 and are set to 0.0 | Every remaining `TotalCharges` value must be numeric |
| Duplicate records | Exact duplicate rows are removed | Record count is compared before and after |
| Data types | `TotalCharges`, tenure, senior citizen, and monthly charges are converted to numeric types | Conversion exceptions stop the pipeline |
| Categorical values | Text fields are trimmed | The operation reports changed values |
| Numerical values | Negative or out-of-range values are rejected | No invalid numeric ranges may remain |
| Outliers | IQR-based counts are reported, but valid records are not removed | Counts are documented without unsupported findings |
| Encoding | Categorical fields are one-hot encoded in the encoded export | `customerID` is excluded and `Churn` is mapped to 0/1 |
| Scaling | Tenure, monthly charges, and total charges are standard-scaled in the scaled export | Mean and scale metadata are retained |
| Feature engineering | Adds tenure band, tenure-adjusted charge, and optional-service count | Added columns are listed in the operation log |

## 4. Validation Before Export

1. Source must contain all required columns.
2. Exact duplicates are removed.
3. Blank `TotalCharges` values are accepted only for zero-tenure customers.
4. No non-numeric `TotalCharges` values may remain.
5. `tenure` must be non-negative and not exceed 72.
6. Monthly and total charges must be non-negative.
7. `customerID` is retained in the cleaned export but excluded from model features.
8. The original data is never overwritten.

## 5. Function-Level Overview

- `handle_missing_values`: fills and validates blank total charges
- `remove_duplicate_records`: removes exact duplicate rows
- `correct_data_types`: converts numeric fields
- `standardize_categorical_values`: trims text fields
- `validate_numerical_values`: enforces numeric ranges
- `detect_outliers`: reports IQR outlier counts without deleting records
- `engineer_features`: creates documented derived features
- `run_preprocessing_pipeline`: orchestrates and exports all outputs
