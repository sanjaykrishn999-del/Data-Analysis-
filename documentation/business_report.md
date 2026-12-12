# Telco Customer Churn - Comprehensive Business Analytics Report

## Executive Summary

The dataset contains 7,043 customers; 1,869 churned, representing a 26.54% observed churn rate. Average tenure is 32.37 months and average monthly charges are $64.76. Logistic Regression produced the highest test ROC-AUC (0.8423) among the three required models.

## Business Objectives

Quantify churn, identify measurable associations, segment customers, compare contract and payment patterns, build predictive models, and provide decision support.

## Dataset Overview

The source contains 7,043 rows and 21 columns. It includes demographics, account tenure, service use, contract, payment method, monthly and total charges, and the churn outcome.

## Data Quality Findings

No duplicate rows or standard missing values were detected. Eleven blank TotalCharges strings were identified; all belonged to zero-tenure customers and were processed as 0.0.

## Preprocessing Activities

Duplicate, text, type, numeric-range, outlier, encoding, scaling, and feature-engineering operations were documented and exported to cleaned, encoded, and scaled CSV files.

## Exploratory Analysis

The EDA module generated 20 charts. Contract churn ranged from 2.83% to 42.71% across contract categories.

## Customer Churn Analysis

Contract churn rates: Month-to-month 42.71% , One year 11.27% , Two year 2.83% . Payment churn rates: Bank transfer (automatic) 16.71% , Credit card (automatic) 15.24% , Electronic check 45.29% , Mailed check 19.11% .

## Machine Learning Results

The test set was 20% of 7,043 customers and used a fixed stratified split. Logistic Regression: accuracy 0.7970, precision 0.6477, recall 0.5160, F1 0.5744, ROC-AUC 0.8423.  Decision Tree: accuracy 0.7282, precision 0.4886, recall 0.5160, F1 0.5020, ROC-AUC 0.6602.  Random Forest: accuracy 0.7658, precision 0.5509, recall 0.6364, F1 0.5906, ROC-AUC 0.8215. 

## Important Business Findings

Findings must remain descriptive until validated with controlled retention experiments. Month-to-month contracts, electronic-check payment, short tenure, and the relevant measured segments require further investigation rather than automatic causal interpretation.

## Business Recommendations

Prioritize retention experiments for short-tenure and month-to-month segments, evaluate payment-experience interventions, and use the model as decision support with human review. Track intervention outcomes and retrain only after documented updates.

## Project Limitations

The data are historical and observational. There is no campaign, complaint, service-quality, timing, or external market history. The held-out test provides model evidence but not future performance guarantees.

## Conclusion

The project provides a complete evidence trail from source data to dashboard and model outputs. Its strongest immediate value is prioritizing segments and retention tests, not making individual causal conclusions.

## Calculated Baseline

- Customers: 7,043
- Churned: 1,869
- Retained: 5,174
- Churn rate: 26.54%
- Average tenure: 32.37
- Average monthly charges: $64.76