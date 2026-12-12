# Project Architecture

## 1. Architecture Overview

The project uses a modular backend and a separate browser frontend.

```text
CSV Dataset
    -> Backend data loading
    -> Validation and preprocessing
    -> Exploratory analysis
    -> Machine-learning pipeline
    -> Service and API layer
    -> HTML/CSS/JavaScript dashboard
    -> Business decisions
```

## 2. Folder Responsibilities

| Folder | Responsibility |
|---|---|
| `backend/config` | Environment and application configuration |
| `backend/data/raw` | Immutable source dataset |
| `backend/data/processed` | Validated and transformed dataset |
| `backend/data/exports` | Downloadable analytical exports |
| `backend/preprocessing` | Validation, cleaning, encoding, scaling, and feature engineering |
| `backend/analysis` | Dataset summaries and exploratory analysis |
| `backend/visualization` | Chart generation and chart-data preparation |
| `backend/models` | Training, evaluation, prediction, and model artifacts |
| `backend/database` | SQLite models, repositories, and migrations |
| `backend/services` | Business and orchestration logic |
| `backend/routes` | HTTP endpoints |
| `backend/reports` | PDF, DOCX, and text report generation |
| `backend/utils` | Shared helpers and common exceptions |
| `frontend/index.html` | Dashboard entry page |
| `frontend/pages` | Dashboard page markup |
| `frontend/css` | Layout and theme styles |
| `frontend/js` | Chart, filtering, API, and interaction logic |
| `frontend/assets` | Images and static resources |
| `documentation` | Requirements, technical records, and reports |
| `notebooks` | Investigation and experimentation |
| `tests` | Unit, integration, API, persistence, and UI checks |

## 3. Backend Module Boundaries

- `app.py` owns application startup only.
- `config/` owns configuration values.
- `preprocessing/` owns transformations and preprocessing logs.
- `analysis/` owns calculations and EDA observations.
- `visualization/` owns chart artifacts and chart data.
- `models/` owns training and inference.
- `database/` owns persistence implementation.
- `services/` owns workflow coordination.
- `routes/` owns HTTP request and response handling.
- `reports/` owns report generation.
- `utils/` owns reusable cross-module helpers.

## 4. Planned Data Flow

1. Read the CSV from `backend/data/raw`.
2. Load it into a Pandas DataFrame.
3. Validate types, missing values, duplicates, ranges, and text consistency.
4. Write cleaned data to `backend/data/processed`.
5. Perform EDA and generate chart data.
6. Train and evaluate classification models.
7. Store relevant summaries and conversation history in SQLite.
8. Expose calculations through backend APIs.
9. Render the dashboard using HTML, CSS, JavaScript, and Chart.js.
10. Export report and project artifacts.

## 5. Technology Decisions

- Backend: Python with Flask initially
- Data processing: Pandas and NumPy
- Statistical visualization: Matplotlib and Seaborn
- Machine learning: Scikit-learn
- Database: SQLite with SQLAlchemy where database persistence requires it
- Frontend: HTML5, CSS3, JavaScript, and Chart.js

No external AI API is configured. An API key is not required for the core implementation.

## 6. Milestone Boundary

Milestone 02 defines only structure and architecture. Dataset understanding, preprocessing, API implementation, dashboard implementation, and testing begin in their specified later milestones.
