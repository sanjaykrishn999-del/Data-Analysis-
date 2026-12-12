"""Flask backend for the Telco Customer Churn Analytics project."""

from __future__ import annotations

import json
import sqlite3
from datetime import datetime
from pathlib import Path

import joblib
import pandas as pd
from flask import Flask, jsonify, request, send_file, send_from_directory


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_PATH = PROJECT_ROOT / "backend" / "data" / "raw" / "WA_Fn-UseC_-Telco-Customer-Churn.csv"
PROCESSED_PATH = PROJECT_ROOT / "backend" / "data" / "processed" / "telco_churn_processed.csv"
EXPORT_PATH = PROJECT_ROOT / "backend" / "data" / "exports"
MODEL_PATH = PROJECT_ROOT / "backend" / "models"
DATABASE_PATH = PROJECT_ROOT / "backend" / "database" / "project.db"
DOCUMENTATION_PATH = PROJECT_ROOT / "documentation"

app = Flask(__name__)


def connect_database() -> sqlite3.Connection:
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database() -> None:
    with connect_database() as connection:
        connection.executescript(
            """
            CREATE TABLE IF NOT EXISTS conversations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                milestone TEXT NOT NULL,
                title TEXT NOT NULL,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                conversation_id INTEGER NOT NULL,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TEXT NOT NULL,
                FOREIGN KEY(conversation_id) REFERENCES conversations(id)
                    ON DELETE CASCADE
            );
            """
        )


def load_processed() -> pd.DataFrame:
    if not PROCESSED_PATH.exists():
        raise FileNotFoundError("Processed dataset is not available.")
    return pd.read_csv(PROCESSED_PATH)


def load_json(name: str) -> dict:
    path = EXPORT_PATH / name
    if not path.exists():
        raise FileNotFoundError(f"{name} is not available.")
    return json.loads(path.read_text(encoding="utf-8"))


@app.errorhandler(ValueError)
def handle_value_error(error: ValueError):
    return jsonify({"error": str(error)}), 400


@app.errorhandler(FileNotFoundError)
def handle_not_found(error: FileNotFoundError):
    return jsonify({"error": str(error)}), 404


@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "service": "telco-churn-api"})


@app.get("/api/dataset/info")
def dataset_info():
    frame = pd.read_csv(RAW_PATH)
    return jsonify({
        "rows": len(frame),
        "columns": len(frame.columns),
        "column_names": frame.columns.tolist(),
        "dtypes": frame.dtypes.astype(str).to_dict(),
        "target": "Churn",
        "target_values": frame["Churn"].value_counts().to_dict(),
    })


@app.get("/api/dataset/preview")
def dataset_preview():
    frame = load_processed()
    limit = request.args.get("limit", 25, type=int)
    page = request.args.get("page", 1, type=int)
    limit = max(1, min(limit, 100))
    page = max(1, page)
    offset = (page - 1) * limit
    subset = frame.iloc[offset:offset + limit].where(pd.notna(frame.iloc[offset:offset + limit]), None)
    return jsonify({
        "page": page,
        "limit": limit,
        "total_rows": len(frame),
        "rows": subset.to_dict(orient="records"),
    })


@app.get("/api/dataset/stats")
def dataset_stats():
    frame = load_processed()
    return jsonify({
        "row_count": len(frame),
        "column_count": len(frame.columns),
        "average_tenure": round(float(frame["tenure"].mean()), 2),
        "average_monthly_charges": round(float(frame["MonthlyCharges"].mean()), 2),
        "average_total_charges": round(float(frame["TotalCharges"].mean()), 2),
        "churn_counts": frame["Churn"].value_counts().to_dict(),
    })


@app.get("/api/data-quality")
def data_quality():
    frame = pd.read_csv(RAW_PATH)
    processed = load_processed()
    return jsonify({
        "source_rows": len(frame),
        "missing_values": frame.isna().sum().to_dict(),
        "duplicate_records": int(frame.duplicated().sum()),
        "blank_total_charges": int(frame["TotalCharges"].astype(str).str.strip().eq("").sum()),
        "processed_rows": len(processed),
        "processed_missing_values": processed.isna().sum().to_dict(),
    })


@app.get("/api/preprocessing")
def preprocessing_summary():
    return jsonify(load_json("preprocessing_summary.json"))


@app.get("/api/distribution/<column>")
def distribution(column: str):
    frame = load_processed()
    if column not in frame.columns:
        return jsonify({"error": f"Unknown column: {column}"}), 400
    counts = frame[column].value_counts(dropna=False)
    return jsonify({
        "column": column,
        "counts": {str(key): int(value) for key, value in counts.items()},
    })


@app.get("/api/churn/stats")
def churn_stats():
    frame = load_processed()
    counts = frame["Churn"].value_counts().to_dict()
    return jsonify({
        "counts": counts,
        "churn_rate_percent": round(float(frame["Churn"].eq("Yes").mean() * 100), 2),
        "by_contract": frame.groupby("Contract")["Churn"].apply(
            lambda values: round(float(values.eq("Yes").mean() * 100), 2)
        ).to_dict(),
        "by_payment_method": frame.groupby("PaymentMethod")["Churn"].apply(
            lambda values: round(float(values.eq("Yes").mean() * 100), 2)
        ).to_dict(),
    })


@app.get("/api/eda")
def eda_summary():
    return jsonify(load_json("eda_summary.json"))


@app.get("/api/model/evaluation")
def model_evaluation():
    return jsonify(load_json("model_evaluation.json"))


@app.post("/api/model/predict")
def predict_churn():
    payload = request.get_json(silent=True) or {}
    features = payload.get("features")
    if not isinstance(features, dict):
        return jsonify({"error": "Provide a JSON object in the 'features' field."}), 400

    model = joblib.load(MODEL_PATH / "logistic_regression.joblib")
    feature_names = joblib.load(MODEL_PATH / "feature_names.joblib")
    row = pd.DataFrame([{name: 0 for name in feature_names}])

    numeric = {
        "tenure": "tenure",
        "MonthlyCharges": "MonthlyCharges",
        "TotalCharges": "TotalCharges",
        "MonthlyChargePerMonth": "MonthlyChargePerMonth",
        "OptionalServiceCount": "OptionalServiceCount",
        "SeniorCitizen": "SeniorCitizen",
    }
    for key, column in numeric.items():
        if key in features:
            try:
                row.loc[0, column] = float(features[key])
            except (TypeError, ValueError):
                return jsonify({"error": f"{key} must be numeric."}), 400

    for key in [
        "gender", "Partner", "Dependents", "PhoneService", "MultipleLines",
        "InternetService", "OnlineSecurity", "OnlineBackup", "DeviceProtection",
        "TechSupport", "StreamingTV", "StreamingMovies", "Contract",
        "PaperlessBilling", "PaymentMethod", "TenureBand",
    ]:
        if key in features:
            column_name = f"{key}_{features[key]}"
            if column_name in row.columns:
                row.loc[0, column_name] = 1

    probability = float(model.predict_proba(row)[0, 1])
    prediction = "Yes" if probability >= 0.5 else "No"
    return jsonify({
        "prediction": prediction,
        "churn_probability": round(probability, 4),
        "threshold": 0.5,
        "model": "Logistic Regression",
    })


@app.get("/api/insights")
def insights():
    eda = load_json("eda_summary.json")
    model = load_json("model_evaluation.json")
    frame = load_processed()
    return jsonify({
        "overall_churn_rate_percent": round(float(frame["Churn"].eq("Yes").mean() * 100), 2),
        "best_model": model["best_model_by_roc_auc"],
        "eda_chart_count": eda["chart_count"],
        "risk_factors": [
            "Month-to-month contract behavior should be investigated",
            "Electronic check customers should be investigated",
            "Short-tenure customers should be investigated",
        ],
        "recommendations": [
            "Use the model for decision support, not automatic customer labeling",
            "Validate high-risk segments before retention spending",
            "Continue to document retained and avoided customers",
        ],
    })


@app.get("/api/report")
def report():
    reports = {
        "markdown": DOCUMENTATION_PATH / "machine_learning_report.md",
        "eda": DOCUMENTATION_PATH / "eda_documentation.md",
        "brd": DOCUMENTATION_PATH / "BRD.md",
        "business": DOCUMENTATION_PATH / "business_report.md",
        "pdf": DOCUMENTATION_PATH / "business_report.pdf",
        "docx": DOCUMENTATION_PATH / "business_report.docx",
    }
    kind = request.args.get("type", "markdown")
    path = reports.get(kind)
    if path is None or not path.exists():
        return jsonify({"error": "Unknown or unavailable report type."}), 400
    return send_file(path, as_attachment=True)


@app.post("/api/conversations")
def create_conversation():
    payload = request.get_json(silent=True) or {}
    milestone = str(payload.get("milestone", "General")).strip()
    title = str(payload.get("title", "New discussion")).strip()
    if not milestone or not title:
        return jsonify({"error": "milestone and title are required."}), 400
    timestamp = datetime.utcnow().isoformat(timespec="seconds")
    with connect_database() as connection:
        cursor = connection.execute(
            "INSERT INTO conversations (milestone, title, created_at, updated_at) VALUES (?, ?, ?, ?)",
            (milestone, title, timestamp, timestamp),
        )
        conversation_id = cursor.lastrowid
    return jsonify({"id": conversation_id, "milestone": milestone, "title": title, "created_at": timestamp}), 201


@app.get("/api/conversations")
def list_conversations():
    search = request.args.get("search", "").strip()
    milestone = request.args.get("milestone", "").strip()
    query = "SELECT * FROM conversations WHERE 1=1"
    parameters: list[str] = []
    if search:
        query += " AND (title LIKE ? OR milestone LIKE ?)"
        parameters.extend([f"%{search}%", f"%{search}%"])
    if milestone:
        query += " AND milestone = ?"
        parameters.append(milestone)
    query += " ORDER BY updated_at DESC"
    with connect_database() as connection:
        rows = connection.execute(query, parameters).fetchall()
    return jsonify([dict(row) for row in rows])


@app.get("/api/conversations/<int:conversation_id>")
def get_conversation(conversation_id: int):
    with connect_database() as connection:
        conversation = connection.execute(
            "SELECT * FROM conversations WHERE id = ?", (conversation_id,)
        ).fetchone()
        messages = connection.execute(
            "SELECT * FROM messages WHERE conversation_id = ? ORDER BY created_at ASC",
            (conversation_id,),
        ).fetchall()
    if conversation is None:
        return jsonify({"error": "Conversation not found."}), 404
    return jsonify({"conversation": dict(conversation), "messages": [dict(row) for row in messages]})


@app.patch("/api/conversations/<int:conversation_id>")
def update_conversation(conversation_id: int):
    payload = request.get_json(silent=True) or {}
    title = str(payload.get("title", "")).strip()
    if not title:
        return jsonify({"error": "title is required."}), 400
    timestamp = datetime.utcnow().isoformat(timespec="seconds")
    with connect_database() as connection:
        cursor = connection.execute(
            "UPDATE conversations SET title = ?, updated_at = ? WHERE id = ?",
            (title, timestamp, conversation_id),
        )
    if cursor.rowcount == 0:
        return jsonify({"error": "Conversation not found."}), 404
    return jsonify({"id": conversation_id, "title": title, "updated_at": timestamp})


@app.post("/api/conversations/<int:conversation_id>/messages")
def add_message(conversation_id: int):
    payload = request.get_json(silent=True) or {}
    role = str(payload.get("role", "")).strip()
    content = str(payload.get("content", "")).strip()
    if role not in {"user", "assistant", "system"}:
        return jsonify({"error": "role must be user, assistant, or system."}), 400
    if not content:
        return jsonify({"error": "content is required."}), 400
    timestamp = datetime.utcnow().isoformat(timespec="seconds")
    with connect_database() as connection:
        conversation = connection.execute(
            "SELECT id FROM conversations WHERE id = ?", (conversation_id,)
        ).fetchone()
        if conversation is None:
            return jsonify({"error": "Conversation not found."}), 404
        cursor = connection.execute(
            "INSERT INTO messages (conversation_id, role, content, created_at) VALUES (?, ?, ?, ?)",
            (conversation_id, role, content, timestamp),
        )
        connection.execute(
            "UPDATE conversations SET updated_at = ? WHERE id = ?",
            (timestamp, conversation_id),
        )
    return jsonify({"id": cursor.lastrowid, "conversation_id": conversation_id, "role": role, "content": content, "created_at": timestamp}), 201


@app.get("/api/conversations/<int:conversation_id>/export")
def export_conversation(conversation_id: int):
    with connect_database() as connection:
        conversation = connection.execute(
            "SELECT * FROM conversations WHERE id = ?", (conversation_id,)
        ).fetchone()
        messages = connection.execute(
            "SELECT * FROM messages WHERE conversation_id = ? ORDER BY created_at ASC",
            (conversation_id,),
        ).fetchall()
    if conversation is None:
        return jsonify({"error": "Conversation not found."}), 404
    export = {
        "conversation": dict(conversation),
        "messages": [dict(row) for row in messages],
    }
    path = EXPORT_PATH / f"conversation_{conversation_id}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(export, indent=2), encoding="utf-8")
    return send_file(path, as_attachment=True)


initialize_database()


@app.get("/")
def dashboard():
    return send_from_directory(PROJECT_ROOT / "frontend", "index.html")


@app.get("/frontend/<path:filename>")
def frontend_assets(filename: str):
    return send_from_directory(PROJECT_ROOT / "frontend", filename)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
