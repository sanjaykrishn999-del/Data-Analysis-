# Functional Requirements Document

## 1. Scope

The system provides data understanding, preprocessing, exploratory analysis, churn modelling, APIs, dashboard access, report downloads, and persistent project conversations.

## 2. Functional Requirements

| ID | Requirement | Implementation |
|---|---|---|
| FR-01 | Load and preview source data | `/api/dataset/info`, `/api/dataset/preview` |
| FR-02 | Display data quality | `/api/data-quality` |
| FR-03 | Export preprocessing results | `/api/preprocessing`, processed CSV files |
| FR-04 | Provide customer distributions | `/api/distribution/<column>` |
| FR-05 | Provide churn statistics | `/api/churn/stats` |
| FR-06 | Provide EDA chart metadata | `/api/eda` |
| FR-07 | Compare model metrics | `/api/model/evaluation` |
| FR-08 | Predict churn from input features | `/api/model/predict` |
| FR-09 | Provide decision-support findings | `/api/insights` |
| FR-10 | Download reports | `/api/report` |
| FR-11 | Create conversations | `/api/conversations` |
| FR-12 | Store and list messages | Conversation message endpoints |
| FR-13 | Search discussions | `search` query on conversation list |
| FR-14 | Edit conversation title | PATCH conversation endpoint |
| FR-15 | Export conversation history | `/api/conversations/<id>/export` |
| FR-16 | Render responsive dashboard | `frontend/index.html` |

## 3. Input and Validation Rules

- Dataset preview limits are constrained to 1-100 rows.
- Prediction features must be supplied in a JSON object.
- Numeric prediction fields must be numeric.
- Conversation titles and message content must be non-empty.
- Message roles are limited to `user`, `assistant`, and `system`.
- Unknown dataset columns and report types return clear errors.
