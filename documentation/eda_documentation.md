# Telco Customer Churn - Exploratory Data Analysis

- Dataset rows: 7043
- Overall churn rate: 26.54%
- Charts generated: 20

## Chart Catalog

### 1. Customer Gender Distribution

- Business question: How are customers distributed by gender?
- Chart type: `bar`
- Calculated observation: `{"Female": 3488, "Male": 3555}`

### 2. Senior Citizen Distribution

- Business question: What proportion of customers are senior citizens?
- Chart type: `bar`
- Calculated observation: `{"0": 5901, "1": 1142}`

### 3. Partner Distribution

- Business question: How are customers distributed by partner status?
- Chart type: `bar`
- Calculated observation: `{"No": 3641, "Yes": 3402}`

### 4. Dependents Distribution

- Business question: How are customers distributed by dependent status?
- Chart type: `bar`
- Calculated observation: `{"No": 4933, "Yes": 2110}`

### 5. Customer Tenure Distribution

- Business question: How long do customers remain with the service?
- Chart type: `histogram`
- Calculated observation: `{"mean": 32.37, "median": 29.0, "minimum": 0.0, "maximum": 72.0}`

### 6. Monthly Charges Distribution

- Business question: How are monthly charges distributed?
- Chart type: `histogram`
- Calculated observation: `{"mean": 64.76, "median": 70.35, "minimum": 18.25, "maximum": 118.75}`

### 7. Total Charges Distribution

- Business question: How are cumulative customer charges distributed?
- Chart type: `histogram`
- Calculated observation: `{"mean": 2279.73, "median": 1394.55, "minimum": 0.0, "maximum": 8684.8}`

### 8. Contract Distribution

- Business question: How many customers are on each contract type?
- Chart type: `bar`
- Calculated observation: `{"Month-to-month": 3875, "One year": 1473, "Two year": 1695}`

### 9. Payment Method Distribution

- Business question: How are customers distributed across payment methods?
- Chart type: `bar`
- Calculated observation: `{"Bank transfer (automatic)": 1544, "Credit card (automatic)": 1522, "Electronic check": 2365, "Mailed check": 1612}`

### 10. Internet Service Distribution

- Business question: How many customers use each internet service category?
- Chart type: `bar`
- Calculated observation: `{"DSL": 2421, "Fiber optic": 3096, "No": 1526}`

### 11. Customer Churn Distribution

- Business question: How many customers churned and remained?
- Chart type: `pie`
- Calculated observation: `{"No": 5174, "Yes": 1869}`

### 12. Churn Rate by Contract

- Business question: Does churn differ across contract types?
- Chart type: `bar`
- Calculated observation: `{"Month-to-month": {"churn_rate_percent": 42.71, "customer_count": 3875}, "One year": {"churn_rate_percent": 11.27, "customer_count": 1473}, "Two year": {"churn_rate_percent": 2.83, "customer_count": 1695}}`

### 13. Churn Rate by Payment Method

- Business question: Does churn differ across payment methods?
- Chart type: `bar`
- Calculated observation: `{"Bank transfer (automatic)": {"churn_rate_percent": 16.71, "customer_count": 1544}, "Credit card (automatic)": {"churn_rate_percent": 15.24, "customer_count": 1522}, "Electronic check": {"churn_rate_percent": 45.29, "customer_count": 2365}, "Mailed check": {"churn_rate_percent": 19.11, "customer_count": 1612}}`

### 14. Churn Rate by Tenure Band

- Business question: How does churn vary by customer tenure?
- Chart type: `bar`
- Calculated observation: `{"0-12": {"churn_rate_percent": 47.44, "customer_count": 2186}, "13-24": {"churn_rate_percent": 28.71, "customer_count": 1024}, "25-48": {"churn_rate_percent": 20.39, "customer_count": 1594}, "49-72": {"churn_rate_percent": 9.51, "customer_count": 2239}}`

### 15. Churn Rate by Monthly Charge Band

- Business question: How does churn vary by monthly charge level?
- Chart type: `bar`
- Calculated observation: `{"(18.249, 35.5]": {"churn_rate_percent": 11.24, "customer_count": 1762}, "(35.5, 70.35]": {"churn_rate_percent": 24.58, "customer_count": 1766}, "(70.35, 89.85]": {"churn_rate_percent": 37.51, "customer_count": 1757}, "(89.85, 118.75]": {"churn_rate_percent": 32.88, "customer_count": 1758}}`

### 16. Churn Rate by Internet Service

- Business question: Does churn vary by internet service?
- Chart type: `bar`
- Calculated observation: `{"DSL": {"churn_rate_percent": 18.96, "customer_count": 2421}, "Fiber optic": {"churn_rate_percent": 41.89, "customer_count": 3096}, "No": {"churn_rate_percent": 7.4, "customer_count": 1526}}`

### 17. Churn Rate by Technical Support

- Business question: Is churn associated with technical support?
- Chart type: `bar`
- Calculated observation: `{"No": {"churn_rate_percent": 41.64, "customer_count": 3473}, "No internet service": {"churn_rate_percent": 7.4, "customer_count": 1526}, "Yes": {"churn_rate_percent": 15.17, "customer_count": 2044}}`

### 18. Churn Rate by Online Security

- Business question: Is churn associated with online security?
- Chart type: `bar`
- Calculated observation: `{"No": {"churn_rate_percent": 41.77, "customer_count": 3498}, "No internet service": {"churn_rate_percent": 7.4, "customer_count": 1526}, "Yes": {"churn_rate_percent": 14.61, "customer_count": 2019}}`

### 19. Correlation Analysis

- Business question: Which numerical variables show measurable linear relationships?
- Chart type: `heatmap`
- Calculated observation: `{"tenure": {"tenure": 1.0, "MonthlyCharges": 0.248, "TotalCharges": 0.826, "SeniorCitizen": 0.017, "OptionalServiceCount": 0.494, "ChurnBinary": -0.352}, "MonthlyCharges": {"tenure": 0.248, "MonthlyCharges": 1.0, "TotalCharges": 0.651, "SeniorCitizen": 0.22, "OptionalServiceCount": 0.725, "ChurnBinary": 0.193}, "TotalCharges": {"tenure": 0.826, "MonthlyCharges": 0.651, "TotalCharges": 1.0, "SeniorCitizen": 0.103, "OptionalServiceCount": 0.745, "ChurnBinary": -0.198}, "SeniorCitizen": {"tenure": 0.017, "MonthlyCharges": 0.22, "TotalCharges": 0.103, "SeniorCitizen": 1.0, "OptionalServiceCount": 0.067, "ChurnBinary": 0.151}, "OptionalServiceCount": {"tenure": 0.494, "MonthlyCharges": 0.725, "TotalCharges": 0.745, "SeniorCitizen": 0.067, "OptionalServiceCount": 1.0, "ChurnBinary": -0.088}, "ChurnBinary": {"tenure": -0.352, "MonthlyCharges": 0.193, "TotalCharges": -0.198, "SeniorCitizen": 0.151, "OptionalServiceCount": -0.088, "ChurnBinary": 1.0}}`

### 20. Customer Segmentation by Contract and Tenure

- Business question: Which contract-and-tenure segments have the highest observed churn?
- Chart type: `grouped_bar`
- Calculated observation: `[{"Contract": "Month-to-month", "TenureBand": "0-12", "CustomerCount": 1994, "ChurnRatePercent": 51.35}, {"Contract": "Month-to-month", "TenureBand": "13-24", "CustomerCount": 737, "ChurnRatePercent": 37.72}, {"Contract": "Month-to-month", "TenureBand": "25-48", "CustomerCount": 802, "ChurnRatePercent": 32.92}, {"Contract": "Month-to-month", "TenureBand": "49-72", "CustomerCount": 342, "ChurnRatePercent": 26.02}, {"Contract": "One year", "TenureBand": "0-12", "CustomerCount": 124, "ChurnRatePercent": 10.48}, {"Contract": "One year", "TenureBand": "13-24", "CustomerCount": 197, "ChurnRatePercent": 8.12}, {"Contract": "One year", "TenureBand": "25-48", "CustomerCount": 518, "ChurnRatePercent": 10.62}, {"Contract": "One year", "TenureBand": "49-72", "CustomerCount": 634, "ChurnRatePercent": 12.93}, {"Contract": "Two year", "TenureBand": "0-12", "CustomerCount": 68, "ChurnRatePercent": 0.0}, {"Contract": "Two year", "TenureBand": "13-24", "CustomerCount": 90, "ChurnRatePercent": 0.0}, {"Contract": "Two year", "TenureBand": "25-48", "CustomerCount": 274, "ChurnRatePercent": 2.19}, {"Contract": "Two year", "TenureBand": "49-72", "CustomerCount": 1263, "ChurnRatePercent": 3.33}]`

## Interpretation Rules

- Observations are descriptive and do not establish causation.
- Churn rates are calculated from the processed dataset.
- Recommended actions must be validated by later model and business analysis.
