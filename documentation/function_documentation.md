# Function-Level Documentation

## Data Understanding

### `load_dataset`
- Module: `backend/analysis/data_understanding.py`
- Purpose: Load the immutable raw CSV.
- Input: Optional CSV path.
- Output: Pandas DataFrame.
- Exceptions: `FileNotFoundError`, CSV parser errors.

### `inspect_dataset`
- Module: `backend/analysis/data_understanding.py`
- Purpose: Build dimensions, type, quality, target, and memory report.
- Input: DataFrame.
- Output: JSON-serializable dictionary.

### `build_data_dictionary`
- Module: `backend/analysis/data_understanding.py`
- Purpose: Describe every column and its analysis purpose.
- Input: DataFrame.
- Output: Column-level dictionary list.

## Preprocessing

### `handle_missing_values`
- Module: `backend/preprocessing/missing_values.py`
- Purpose: Fill zero-tenure blank total charges.
- Input: DataFrame.
- Output: Cleaned DataFrame and operation counts.

### `remove_duplicate_records`
- Module: `backend/preprocessing/duplicates.py`
- Purpose: Remove exact duplicate rows.
- Input: DataFrame.
- Output: Deduplicated DataFrame and row counts.

### `correct_data_types`
- Module: `backend/preprocessing/data_types.py`
- Purpose: Convert required fields to numeric types.
- Input: DataFrame.
- Output: Typed DataFrame and type report.

### `standardize_categorical_values`
- Module: `backend/preprocessing/categorical.py`
- Purpose: Trim categorical text fields.
- Input: DataFrame.
- Output: Standardized DataFrame and change count.

### `validate_numerical_values`
- Module: `backend/preprocessing/numerical.py`
- Purpose: Reject invalid numeric ranges.
- Input: DataFrame.
- Output: Validated DataFrame or `ValueError`.

### `scale_numerical_values`
- Module: `backend/preprocessing/numerical.py`
- Purpose: Standardize three continuous fields.
- Input: DataFrame.
- Output: Scaled DataFrame and scaler metadata.

### `detect_outliers`
- Module: `backend/preprocessing/outliers.py`
- Purpose: Count IQR-based outliers without deleting records.
- Input: DataFrame.
- Output: Column-level outlier counts.

### `engineer_features`
- Module: `backend/preprocessing/feature_engineering.py`
- Purpose: Add tenure band, tenure-adjusted charge, and optional-service count.
- Input: DataFrame.
- Output: DataFrame and new-column names.

### `run_preprocessing_pipeline`
- Module: `backend/preprocessing/pipeline.py`
- Purpose: Execute, export, and log preprocessing.
- Input: None.
- Output: Summary dictionary.

## EDA

### `load_data`
- Module: `backend/analysis/eda.py`
- Purpose: Load processed data and add binary churn for calculations.
- Output: Processed DataFrame.

### `save_count_chart`, `save_histogram`, `save_churn_by`
- Module: `backend/analysis/eda.py`
- Purpose: Generate distribution or churn comparison charts.
- Output: Chart files and JSON-compatible observation dictionaries.

### `run_eda`
- Module: `backend/analysis/eda.py`
- Purpose: Generate 20 charts and EDA reports.
- Output: Summary dictionary.

## Machine Learning

### `load_encoded_data`
- Module: `backend/models/churn_model.py`
- Purpose: Load encoded features and target.
- Output: Feature DataFrame and target Series.

### `train_and_evaluate`
- Module: `backend/models/churn_model.py`
- Purpose: Split, train, evaluate, and export three models.
- Output: Metrics, confusion matrices, coefficients, and feature importances.

## API

The Flask endpoints are documented in `FRD.md`. Database operations use SQLite through `sqlite3`.
