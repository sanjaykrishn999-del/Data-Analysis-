# Telco Customer Churn - Data Understanding

## Dataset Structure

- Rows: 7043
- Columns: 21
- Source categorical columns: 18
- Source numerical columns: 3
- Intended numerical columns: SeniorCitizen, tenure, MonthlyCharges, TotalCharges
- Memory usage: 7.788 MB

## Data Quality

- Duplicate records: 0
- Standard missing values: 0
- Blank `TotalCharges` strings: 11
- Non-numeric `TotalCharges` values: 11
- Customer IDs are unique: True
- Unexpected categorical values: None
- Values with surrounding whitespace: {'TotalCharges': 11}
- Invalid numeric ranges: {'SeniorCitizen': 0, 'tenure_negative': 0, 'tenure_above_72': 0, 'MonthlyCharges_negative': 0, 'TotalCharges_negative': 0}

## Target Variable

- Target: `Churn`
- Counts: {'No': 5174, 'Yes': 1869}
- Churn rate: 26.54%

## Dataset Usability

The dataset is usable for exploratory analysis and supervised binary classification.
The 11 blank `TotalCharges` strings require a documented preprocessing decision.
No duplicate records or standard missing values were detected.
`customerID` is suitable as an identifier but must be excluded from predictive features.
No data has been modified by this Milestone 03 inspection.

