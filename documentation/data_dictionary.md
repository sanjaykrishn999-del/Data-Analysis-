# Telco Customer Churn - Data Dictionary

## Dataset Summary

- Rows: 7043
- Columns: 21
- Duplicate records: 0
- Memory usage: 7.788 MB
- Target variable: `Churn`
- Churned customers: 1869
- Retained customers: 5174
- Churn rate: 26.54%
- Blank `TotalCharges` strings: 11

## Column Definitions

| Column | Data Type | Description | Unique Values | Missing Values | Business Meaning | Analysis Purpose |
|---|---|---|---|---:|---|---|
| `customerID` | `str` | Unique identifier for one customer. | 7043 unique values | 0 | Unique identifier for one customer. | Record identifier and joining key; exclude from predictive features. |
| `gender` | `str` | Customer-reported gender. | 2 unique values | 0 | Customer-reported gender. | Demographic distribution and churn comparison. |
| `SeniorCitizen` | `int64` | Whether the customer is a senior citizen. | 2 unique values | 0 | Whether the customer is a senior citizen. | Senior-customer segment and churn comparison. |
| `Partner` | `str` | Whether the customer has a partner. | 2 unique values | 0 | Whether the customer has a partner. | Household segmentation. |
| `Dependents` | `str` | Whether the customer has dependents. | 2 unique values | 0 | Whether the customer has dependents. | Household segmentation. |
| `tenure` | `int64` | Number of months the customer has stayed. | 73 unique values | 0 | Number of months the customer has stayed. | Retention timing and tenure-band analysis. |
| `PhoneService` | `str` | Whether phone service is active. | 2 unique values | 0 | Whether phone service is active. | Service and churn comparison. |
| `MultipleLines` | `str` | Whether the customer has multiple phone lines. | 3 unique values | 0 | Whether the customer has multiple phone lines. | Phone-service segmentation. |
| `InternetService` | `str` | Primary internet service category. | 3 unique values | 0 | Primary internet service category. | Internet-service and churn comparison. |
| `OnlineSecurity` | `str` | Whether online security service is active. | 3 unique values | 0 | Whether online security service is active. | Service-adoption and retention comparison. |
| `OnlineBackup` | `str` | Whether online backup service is active. | 3 unique values | 0 | Whether online backup service is active. | Service-adoption and retention comparison. |
| `DeviceProtection` | `str` | Whether device protection is active. | 3 unique values | 0 | Whether device protection is active. | Service-adoption and retention comparison. |
| `TechSupport` | `str` | Whether technical support is included. | 3 unique values | 0 | Whether technical support is included. | Support-service and retention comparison. |
| `StreamingTV` | `str` | Whether streaming TV is active. | 3 unique values | 0 | Whether streaming TV is active. | Streaming-adoption and retention comparison. |
| `StreamingMovies` | `str` | Whether streaming movies is active. | 3 unique values | 0 | Whether streaming movies is active. | Streaming-adoption and retention comparison. |
| `Contract` | `str` | Contract duration category. | 3 unique values | 0 | Contract duration category. | Contract and churn comparison. |
| `PaperlessBilling` | `str` | Whether billing is paperless. | 2 unique values | 0 | Whether billing is paperless. | Billing-method and churn comparison. |
| `PaymentMethod` | `str` | Customer payment method. | 4 unique values | 0 | Customer payment method. | Payment-method and churn comparison. |
| `MonthlyCharges` | `float64` | Customer monthly billing amount. | 1585 unique values | 0 | Customer monthly billing amount. | Charge distribution and churn comparison. |
| `TotalCharges` | `str` | Cumulative customer charges; source field is text. | 6531 unique values | 0 | Cumulative customer charges; source field is text. | Lifetime charge calculation and numeric churn analysis. |
| `Churn` | `str` | Whether the customer ended service. | 2 unique values | 0 | Whether the customer ended service. | Target variable for descriptive and predictive analysis. |
