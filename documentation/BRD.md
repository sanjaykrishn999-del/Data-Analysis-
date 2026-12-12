# Business Requirements Document

# TELCO CUSTOMER CHURN - BUSINESS DATA ANALYTICS & INTERACTIVE DASHBOARD

**Document status:** Draft for approval  
**Milestone:** 01 - Business Requirements Document  
**Audience:** Academic submission and business stakeholders  
**Dataset:** `WA_Fn-UseC_-Telco-Customer-Churn.csv`  
**Churn definition:** The existing `Churn` column only; `Yes` means churned and `No` means retained

---

## 1. Project Introduction

This project develops a reusable business data analytics solution for understanding and predicting customer churn in a telecommunications business. It combines data-quality assessment, exploratory analysis, predictive modelling, reporting, and an interactive dashboard.

The solution is academic in purpose and must remain grounded in values calculated from the supplied dataset. It does not assume causes of churn before statistical evidence is produced.

## 2. Business Background

A telecommunications provider loses recurring revenue and incurs acquisition and onboarding costs when customers terminate service. Management needs evidence to identify customer segments at elevated risk, understand service and contract patterns, and prioritize retention actions.

The supplied dataset contains customer demographic, account, service, billing, and churn information. It is suitable for descriptive analysis and supervised machine-learning experimentation.

## 3. Business Objectives

1. Quantify customer retention and churn.
2. Identify measurable relationships between churn and customer attributes.
3. Compare factors associated with month-to-month, one-year, and two-year contracts.
4. Identify high-risk customer segments for retention campaigns.
5. Build and evaluate churn prediction models using reproducible methodology.
6. Present verified findings through a professional, interactive dashboard.
7. Preserve a clear record of requirements, decisions, project discussions, and progress.

## 4. Problem Statement

The business does not yet have a single, data-supported view of customer churn, churn drivers, or customers who may require proactive retention. This project will determine what can be concluded from the available 7,043-customer record set and how that evidence can support operational decisions.

## 5. Business Requirements

BR-01: Load the original CSV without modifying or overwriting it.

BR-02: Produce data-quality and preprocessing reports.

BR-03: Analyze churn across customer, contract, service, tenure, and billing dimensions.

BR-04: Build interpretable and reproducible churn classification models.

BR-05: Compare model performance using held-out test data and appropriate classification metrics.

BR-06: Make dashboard values originate from the actual dataset and backend APIs.

BR-07: Support customer filtering and explainable data visualizations.

BR-08: Generate downloadable business reports and exported datasets.

BR-09: Persist project conversations, milestone decisions, errors, and pending tasks.

BR-10: Document assumptions, limitations, and data provenance.

## 6. Functional Requirements

FR-01: Display dataset dimensions, schema, preview, quality, and descriptive statistics.

FR-02: Validate and preprocess `TotalCharges`, categorical fields, duplicate rows, and numeric ranges.

FR-03: Generate distribution, relationship, correlation, and segmentation analyses.

FR-04: Train Logistic Regression, Decision Tree, and Random Forest candidates.

FR-05: Report accuracy, precision, recall, F1-score, ROC-AUC, confusion matrix, and model comparison.

FR-06: Accept customer attributes and produce a model-based churn prediction.

FR-07: Provide search, filtering, sorting, pagination, charts, and theme selection in the dashboard.

FR-08: Store and retrieve project conversations by milestone and topic.

FR-09: Export report content and analytical results in requested formats.

FR-10: Return clear validation and error responses from APIs.

## 7. Non-Functional Requirements

NFR-01: Use modular, documented Python code.

NFR-02: Use a responsive, accessible web interface.

NFR-03: Keep the original dataset immutable.

NFR-04: Use SQLite initially for local persistence.

NFR-05: Prevent API keys or secrets from being placed in frontend code.

NFR-06: Reproduce analysis and model results from documented commands and versions.

NFR-07: Separate raw, processed, exported, reporting, and database artifacts.

NFR-08: Log preprocessing operations and application errors.

NFR-09: Ensure dashboards have loading, empty, and error states.

NFR-10: Follow milestone sequencing and require approval before advancing milestones.

## 8. Stakeholder Requirements

| Stakeholder | Requirement |
|---|---|
| Academic evaluator | Evidence of methodology, reproducibility, tested implementation, and complete documentation |
| Business leadership | Concise metrics, risks, recommendations, and decision support |
| Retention team | Customer segments and explainable churn indicators |
| Data analyst | Clean, traceable data and reusable analysis modules |
| Software developer | Clear APIs, folder structure, validation, tests, and logs |
| Project owner | Progress, decisions, milestones, and conversation history |

## 9. Dataset Description

The dataset is a CSV table containing 7,043 rows and 21 columns.

| Dataset fact | Verified result |
|---|---:|
| Row count | 7,043 |
| Column count | 21 |
| Duplicate records | 0 |
| Standard null values | 0 in every column |
| Churned customers (`Churn = Yes`) | 1,869 |
| Retained customers (`Churn = No`) | 5,174 |
| Observed churn rate | 26.54% |
| Blank `TotalCharges` strings | 11 |
| Senior citizens | 16.21% |
| Mean tenure | 32.37 months |
| Mean monthly charges | 64.76 |
| Mean valid total charges | 2,283.30 |

The initial column types include 17 string columns, 2 integer columns, and 2 floating-point columns. `TotalCharges` is physically stored as text in the source file but contains numeric values plus 11 blank strings. This is a data-preprocessing issue, not a confirmed missing-value condition until reviewed through the original field behavior.

### Target Variable

- Target: `Churn`
- Classes: `Yes` and `No`
- Learning task: Binary classification
- Model target convention: `Yes = 1`, `No = 0` during model encoding

### Core Dataset Fields

The dataset contains:

- Customer identifier: `customerID`
- Demographics: `gender`, `SeniorCitizen`, `Partner`, `Dependents`
- Account tenure: `tenure`
- Phone and internet services: `PhoneService`, `MultipleLines`, `InternetService`, `OnlineSecurity`, `OnlineBackup`, `DeviceProtection`, `TechSupport`, `StreamingTV`, `StreamingMovies`
- Commercial terms: `Contract`, `PaperlessBilling`, `PaymentMethod`
- Charges: `MonthlyCharges`, `TotalCharges`
- Outcome: `Churn`

## 10. Project Scope

### In Scope

- Dataset loading and data-quality validation
- Missing/invalid value treatment and categorical standardization
- Exploratory visualizations and segmentation
- Logistic Regression, Decision Tree, and Random Forest models
- Model evaluation and interpretation
- Flask or FastAPI APIs
- SQLite persistence
- Responsive HTML, CSS, JavaScript dashboard
- Project conversation storage
- Markdown, HTML, PDF, and DOCX reporting as implemented in later milestones
- Testing and final technical documentation

### Out of Scope

- Real-time customer events or streaming data
- External customer or account systems
- Causal claims beyond association in observational data
- Guaranteed individual prediction accuracy
- Live marketing-channel integration
- External AI API integration unless the user approves it later
- Production security, infrastructure, and SLA engineering

## 11. Project Limitations

1. The dataset is historical and observational, so associations do not prove causation.
2. The dataset does not include demographics beyond the supplied fields.
3. It does not provide local market, campaign, service-quality, or customer-complaint variables.
4. The 11 blank `TotalCharges` records require a documented preprocessing decision.
5. A random train-test split may not reflect future time-based customer behavior if temporal fields exist or can be derived.
6. The target is moderately imbalanced: 26.54% churned in the supplied data.
7. Customer-level generalization cannot be certified outside the source population.
8. Feature importance or coefficients may vary by encoding and model configuration.
9. Dashboard assumptions, thresholds, and model details must remain visible to prevent misleading interpretation.

## 12. Investigable Business Problems

No findings are presented for these questions before the analysis milestone. The following items define the analysis requirements and expected decision support.

### P01 - Overall Churn Level

- Business question: What proportion of customers churned?
- Why it matters: Provides the baseline loss level and portfolio risk.
- Required columns: `Churn`
- Proposed analysis: Frequency counts and churn percentage.
- Expected output: Retained/churned counts and percentage chart.
- Business decision supported: Define reporting baseline and retention priority.

### P02 - Churn by Contract

- Business question: Does churn differ across contract types?
- Why it matters: Contract type may indicate commitment and retention opportunity.
- Required columns: `Contract`, `Churn`
- Proposed analysis: Crosstab, row percentages, and grouped bar chart.
- Expected output: Churn rate for month-to-month, one-year, and two-year contracts.
- Business decision supported: Prioritize contract conversion and renewal programs.

### P03 - Churn by Payment Method

- Business question: Which payment methods have the highest observed churn rates?
- Why it matters: Payment experience or customer lifecycle patterns may be associated with retention.
- Required columns: `PaymentMethod`, `Churn`
- Proposed analysis: Crosstab and churn-rate comparison.
- Expected output: Ranked payment-method churn rates.
- Business decision supported: Select payment-process or communication interventions for testing.

### P04 - Churn by Tenure

- Business question: At what tenure periods is churn most concentrated?
- Why it matters: Early-tenure customers may require onboarding and proactive support.
- Required columns: `tenure`, `Churn`
- Proposed analysis: Tenure distributions, binned tenure rates, and box plot.
- Expected output: Churn rate and distribution by tenure band.
- Business decision supported: Allocate lifecycle support and renewal outreach.

### P05 - Churn by Monthly Charges

- Business question: Is monthly charge level associated with churn?
- Why it matters: High charges may create price sensitivity or appear in risk segments.
- Required columns: `MonthlyCharges`, `Churn`
- Proposed analysis: Distribution comparison and charge-binned churn rates.
- Expected output: Histograms, box plot, and charge-band churn rates.
- Business decision supported: Evaluate offers, pricing reviews, or plan matching.

### P06 - Churn by Internet Service

- Business question: How does churn vary by internet service type?
- Why it matters: Service type may reflect technology, service quality, or price differences.
- Required columns: `InternetService`, `Churn`
- Proposed analysis: Crosstab and grouped churn rates.
- Expected output: Churn rate by DSL, fiber optic, and no internet service.
- Business decision supported: Identify which service segments need operational or commercial review.

### P07 - Churn by Technical Support

- Business question: Is technical support availability associated with churn?
- Why it matters: Support experience may indicate service quality or retention effectiveness.
- Required columns: `TechSupport`, `Churn`
- Proposed analysis: Crosstab and churn-rate chart.
- Expected output: Churn rates for customers with and without technical support.
- Business decision supported: Evaluate support bundle and proactive support programs.

### P08 - Churn by Online Security

- Business question: Is online security availability associated with churn?
- Why it matters: Security add-ons may affect perceived value and retention.
- Required columns: `OnlineSecurity`, `Churn`
- Proposed analysis: Crosstab and churn-rate chart.
- Expected output: Churn rates across service states.
- Business decision supported: Review security bundle positioning and adoption.

### P09 - Churn by Household Status

- Business question: Do partner or dependent status relate to observed churn?
- Why it matters: Household context may affect plan needs and switching behavior.
- Required columns: `Partner`, `Dependents`, `Churn`
- Proposed analysis: Individual and combined crosstabs.
- Expected output: Churn rates for household categories.
- Business decision supported: Evaluate household and family plan targeting.

### P10 - Churn by Senior Citizen Status

- Business question: Does senior citizen status relate to churn?
- Why it matters: The segment may require distinct communication or support.
- Required columns: `SeniorCitizen`, `Churn`
- Proposed analysis: Crosstab and churn-rate comparison.
- Expected output: Churn rate for senior and non-senior customers.
- Business decision supported: Consider segment-specific service and retention options.

### P11 - Churn by Streaming and Backup Services

- Business question: Do optional digital services distinguish retained and churned customers?
- Why it matters: Service breadth may indicate engagement and perceived value.
- Required columns: `OnlineBackup`, `StreamingTV`, `StreamingMovies`, `DeviceProtection`, `Churn`
- Proposed analysis: Crosstabs and aggregate service-adoption indicators.
- Expected output: Churn rates by optional service usage.
- Business decision supported: Prioritize bundle, adoption, and engagement initiatives.

### P12 - Customer Segmentation

- Business question: Which combinations of tenure, contract, service, and charges define meaningful risk segments?
- Why it matters: Combined attributes may reveal actionable groups not visible in single-factor analysis.
- Required columns: `tenure`, `Contract`, `InternetService`, `MonthlyCharges`, `Churn`
- Proposed analysis: Rule-based or clustering-based segmentation and segment-level churn rates.
- Expected output: Named segments with customer counts and churn rates.
- Business decision supported: Allocate retention budgets and campaign intensity.

### P13 - Churn Prediction

- Business question: Can customer attributes predict churn on unseen customers?
- Why it matters: Predictive screening can support earlier intervention.
- Required columns: All usable demographic, account, service, and billing features; `Churn`
- Proposed analysis: Leakage-free train-test split, encoding, model training, and metric comparison.
- Expected output: Model metrics, confusion matrix, ROC-AUC, and feature importance or coefficients.
- Business decision supported: Determine whether a model is suitable for a decision-support workflow.

### P14 - Data Quality and Usability

- Business question: What data-quality issues may affect analysis and model reliability?
- Why it matters: Invalid or inconsistent fields can produce misleading results.
- Required columns: All 21 columns
- Proposed analysis: Missing value, duplicate, text consistency, type, range, and uniqueness checks.
- Expected output: Data-quality report and treatment log.
- Business decision supported: Approve preprocessing rules and document excluded records.

## 13. Success Criteria

SC-01: All deliverables for Milestone 01 are complete and internally consistent.

SC-02: The BRD distinguishes actual dataset facts from proposed analyses.

SC-03: Every investigable business problem includes all required BRD fields.

SC-04: `TotalCharges`, duplicate, missing, target, and row-count facts match the source dataset.

SC-05: Academic and business stakeholder requirements are represented.

SC-06: Scope, limitations, assumptions, and success criteria are explicit.

SC-07: The Markdown and HTML versions contain equivalent approved content.

## 14. Expected Deliverables for This Milestone

1. This Markdown BRD.
2. A web-ready HTML representation of the BRD.
3. A verified dataset fact summary.
4. A problem register based on available dataset fields.
5. Explicit assumptions and limitations.

## 15. Approval Record

| Item | Response |
|---|---|
| Primary audience | Academic submission |
| BRD format | Markdown plus website-ready HTML |
| Churn definition | Use the existing `Churn` column only |

**Approval status:** Pending user review  
**Next milestone:** Not started; Milestone 02 will begin only after explicit approval of Milestone 01.
