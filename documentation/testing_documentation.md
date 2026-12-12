# Testing Documentation

## Test Scope

The test suite validates source data loading, preprocessing exports, chart outputs, API endpoints, prediction validation, report downloads, SQLite conversation persistence, and responsive dashboard assets.

## Test Cases

| ID | Area | Expected Result | Actual Validation |
|---|---|---|---|
| TC-01 | Source loading | 7,043 rows and 21 columns | Automated assertion |
| TC-02 | Target count | 1,869 churned customers | Automated assertion |
| TC-03 | Processed dataset | 7,043 rows and no missing values | Automated assertion |
| TC-04 | TotalCharges fill | 11 zero-tenure values set to zero | Automated assertion |
| TC-05 | Processed exports | Cleaned, encoded, scaled, and summary files exist | Automated assertion |
| TC-06 | Chart rendering | 20 non-empty PNG files exist | Automated assertion |
| TC-07 | API health/data | Status 200 and 7,043-row response | Automated assertion |
| TC-08 | EDA/model APIs | Chart count 20 and three model names | Automated assertion |
| TC-09 | Prediction validation | Invalid numeric input returns 400 | Automated assertion |
| TC-10 | Prediction response | Valid input returns Yes/No and probability | Automated assertion |
| TC-11 | Conversation persistence | Create, message, fetch, and cleanup succeed | Automated assertion |
| TC-12 | Report downloads | PDF, DOCX, and BRD routes return 200 | Automated assertion |
| TC-13 | Dashboard assets | Required workspace and responsive CSS exist | Automated assertion |

## Execution

```powershell
cd "C:\Users\Sanjay krishna\Documents\data analyst project\telco-churn-analytics"
python -m pytest -q
```

## Actual Result

- Test run: 10 passed
- Failures: 0
- Duration: approximately 1.17 seconds
