"""Focused validation tests for the Telco Customer Churn project."""

from __future__ import annotations

import sqlite3
import sys
from pathlib import Path

import pandas as pd
import pytest


PROJECT_ROOT = Path(__file__).resolve().parents[1]
BACKEND_ROOT = PROJECT_ROOT / "backend"
sys.path.insert(0, str(BACKEND_ROOT))

from app import app, DATABASE_PATH  # noqa: E402


@pytest.fixture()
def client():
    app.config["TESTING"] = True
    with app.test_client() as test_client:
        yield test_client


def test_source_dataset_loading():
    frame = pd.read_csv(BACKEND_ROOT / "data" / "raw" / "WA_Fn-UseC_-Telco-Customer-Churn.csv")
    assert len(frame) == 7043
    assert len(frame.columns) == 21
    assert frame["Churn"].value_counts().to_dict()["Yes"] == 1869


def test_processed_dataset_validation():
    frame = pd.read_csv(BACKEND_ROOT / "data" / "processed" / "telco_churn_processed.csv")
    assert len(frame) == 7043
    assert frame.isna().sum().sum() == 0
    assert int(frame["TotalCharges"].eq(0).sum()) == 11
    assert (frame["tenure"] >= 0).all()
    assert (frame["MonthlyCharges"] >= 0).all()
    assert (frame["TotalCharges"] >= 0).all()


def test_preprocessing_exports_exist():
    processed = BACKEND_ROOT / "data" / "processed"
    exports = BACKEND_ROOT / "data" / "exports"
    assert (processed / "telco_churn_processed.csv").is_file()
    assert (processed / "telco_churn_encoded.csv").is_file()
    assert (processed / "telco_churn_scaled.csv").is_file()
    assert (exports / "preprocessing_summary.json").is_file()


def test_chart_rendering_outputs():
    chart_files = list((BACKEND_ROOT / "visualization" / "images").glob("*.png"))
    assert len(chart_files) == 20
    assert all(path.stat().st_size > 0 for path in chart_files)


def test_api_health_and_dataset(client):
    assert client.get("/api/health").status_code == 200
    response = client.get("/api/dataset/info")
    assert response.status_code == 200
    assert response.json["rows"] == 7043
    assert len(response.json["column_names"]) == 21


def test_api_statistics_and_eda(client):
    quality = client.get("/api/data-quality")
    eda = client.get("/api/eda")
    model = client.get("/api/model/evaluation")
    assert quality.status_code == 200
    assert quality.json["duplicate_records"] == 0
    assert eda.status_code == 200
    assert eda.json["chart_count"] == 20
    assert model.status_code == 200
    assert set(model.json["models"]) == {"Logistic Regression", "Decision Tree", "Random Forest"}


def test_prediction_validation_and_response(client):
    invalid = client.post("/api/model/predict", json={"features": {"tenure": "abc"}})
    assert invalid.status_code == 400
    valid = client.post(
        "/api/model/predict",
        json={
            "features": {
                "tenure": 12,
                "MonthlyCharges": 80,
                "Contract": "Month-to-month",
                "PaymentMethod": "Electronic check",
            }
        },
    )
    assert valid.status_code == 200
    assert valid.json["prediction"] in {"Yes", "No"}
    assert 0 <= valid.json["churn_probability"] <= 1


def test_persistent_conversation_database(client):
    created = client.post(
        "/api/conversations",
        json={"milestone": "Milestone 11 Test", "title": "Test discussion"},
    )
    assert created.status_code == 201
    conversation_id = created.json["id"]
    message = client.post(
        f"/api/conversations/{conversation_id}/messages",
        json={"role": "user", "content": "Persistence test"},
    )
    assert message.status_code == 201
    fetched = client.get(f"/api/conversations/{conversation_id}")
    assert fetched.status_code == 200
    assert len(fetched.json["messages"]) == 1

    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.execute("DELETE FROM messages WHERE conversation_id = ?", (conversation_id,))
        connection.execute("DELETE FROM conversations WHERE id = ?", (conversation_id,))


def test_report_download_routes(client):
    assert client.get("/api/report?type=pdf").status_code == 200
    assert client.get("/api/report?type=docx").status_code == 200
    assert client.get("/api/report?type=brd").status_code == 200


def test_dashboard_responsive_assets():
    html = (PROJECT_ROOT / "frontend" / "index.html").read_text(encoding="utf-8")
    css = (PROJECT_ROOT / "frontend" / "css" / "dashboard.css").read_text(encoding="utf-8")
    javascript = (PROJECT_ROOT / "frontend" / "js" / "dashboard.js").read_text(encoding="utf-8")
    assert "Project Workspace" in html
    assert "@media (max-width:900px)" in css
    assert "/api/conversations" in javascript
