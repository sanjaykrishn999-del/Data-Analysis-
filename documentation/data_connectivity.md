# Data Connectivity Documentation

## 1. CSV Connectivity

- Source: `backend/data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv`
- Reader: Pandas `read_csv`
- Raw CSV is copied once into the project and is never overwritten by application code.

## 2. Processing Connectivity

The preprocessing pipeline reads the raw CSV and writes:

- `backend/data/processed/telco_churn_processed.csv`
- `backend/data/processed/telco_churn_encoded.csv`
- `backend/data/processed/telco_churn_scaled.csv`
- `backend/data/exports/preprocessing_summary.json`

## 3. Analysis Connectivity

- EDA reads `telco_churn_processed.csv`.
- Model training reads `telco_churn_encoded.csv`.
- Chart images are written to `backend/visualization/images`.
- Model evaluation is written to `backend/data/exports/model_evaluation.json`.

## 4. Database Connectivity

- Database: SQLite
- Path: `backend/database/project.db`
- Tables: `conversations`, `messages`
- Driver: Python `sqlite3`
- SQLite foreign-key relationship: messages belong to conversations.

## 5. API Connectivity

Flask serves JSON APIs under `/api/*` and report files under `/api/report`.

The frontend makes same-origin `fetch` calls, so no cross-origin API key or credentials are required.

## 6. Frontend Connectivity

- Entry page: `frontend/index.html`
- Styles: `frontend/css/dashboard.css`
- JavaScript: `frontend/js/dashboard.js`
- Chart.js is loaded from a CDN.
- Flask serves `/` and `/frontend/<path>`.

## 7. Refresh Mechanism

1. Replace or update the raw CSV.
2. Re-run data understanding.
3. Re-run preprocessing.
4. Re-run EDA.
5. Re-train models.
6. Restart Flask if backend modules or model artifacts changed.
7. Refresh the browser to load current exports.
