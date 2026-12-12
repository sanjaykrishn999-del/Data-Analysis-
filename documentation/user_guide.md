# User Guide

## 1. Requirements

- Python 3.11 or later
- Recommended virtual environment
- A modern browser

## 2. Installation

```powershell
cd "C:\Users\Sanjay krishna\Documents\data analyst project\telco-churn-analytics"
python -m pip install -r requirements.txt
```

## 3. Run the Dashboard

```powershell
python backend\app.py
```

Open `http://127.0.0.1:5000/`.

## 4. Generate Analytics

Run the milestones in order:

```powershell
python backend\analysis\data_understanding.py
python backend\preprocessing\pipeline.py
python backend\analysis\eda.py
python backend\models\churn_model.py
```

## 5. Dashboard Pages

- Overview: KPI and distribution summary
- Dataset Explorer: Preview, search, sorting, and pagination
- Data Quality: Missing, duplicate, and invalid data summary
- Preprocessing: Before/after operation summary
- Exploratory Analysis: Chart catalog and observations
- Churn Analysis: Contract and payment churn views
- Machine Learning: Model metrics and prediction form
- Business Insights: Recommendations and decision support
- Documentation: Downloadable project documents
- Project Workspace: Persistent discussions and message history

## 6. API Health Check

Open `http://127.0.0.1:5000/api/health`.

The API also returns JSON for dataset, quality, EDA, model, and conversation routes.
