"""Churn prediction model training and evaluation."""

from __future__ import annotations

import json
from pathlib import Path

import joblib
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split


PROJECT_ROOT = Path(__file__).resolve().parents[2]
ENCODED_PATH = PROJECT_ROOT / "backend" / "data" / "processed" / "telco_churn_encoded.csv"
MODEL_PATH = PROJECT_ROOT / "backend" / "models"
EXPORT_PATH = PROJECT_ROOT / "backend" / "data" / "exports"
REPORT_PATH = PROJECT_ROOT / "documentation"


def load_encoded_data() -> tuple[pd.DataFrame, pd.Series]:
    """Load encoded features and the binary target."""
    if not ENCODED_PATH.exists():
        raise FileNotFoundError(f"Encoded dataset not found: {ENCODED_PATH}")
    frame = pd.read_csv(ENCODED_PATH)
    if "Churn" not in frame.columns:
        raise ValueError("Encoded dataset is missing the Churn target.")
    features = frame.drop(columns=["Churn"])
    target = frame["Churn"].astype("int64")
    if features.isna().sum().sum():
        raise ValueError("Encoded features contain missing values.")
    return features, target


def train_and_evaluate() -> dict:
    """Train, test, and compare the required churn models."""
    features, target = load_encoded_data()
    x_train, x_test, y_train, y_test = train_test_split(
        features,
        target,
        test_size=0.20,
        random_state=42,
        stratify=target,
    )

    models = {
        "Logistic Regression": LogisticRegression(max_iter=5000, random_state=42),
        "Decision Tree": DecisionTreeClassifier(random_state=42),
        "Random Forest": RandomForestClassifier(
            n_estimators=300,
            random_state=42,
            n_jobs=-1,
            class_weight="balanced",
        ),
    }

    MODEL_PATH.mkdir(parents=True, exist_ok=True)
    EXPORT_PATH.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.mkdir(parents=True, exist_ok=True)

    results: dict = {
        "methodology": {
            "split": "80% train / 20% test",
            "random_state": 42,
            "stratified": True,
            "target": "Churn (No=0, Yes=1)",
            "train_rows": int(len(x_train)),
            "test_rows": int(len(x_test)),
            "feature_count": int(len(features.columns)),
            "data_leakage_controls": [
                "customerID excluded",
                "target excluded from features",
                "all transformation outputs come from the encoded/preprocessed export",
                "random test split is fixed and stratified",
            ],
        },
        "models": {},
    }

    for name, model in models.items():
        model.fit(x_train, y_train)
        predictions = model.predict(x_test)
        probabilities = model.predict_proba(x_test)[:, 1]
        matrix = confusion_matrix(y_test, predictions, labels=[0, 1])

        results["models"][name] = {
            "accuracy": round(float(accuracy_score(y_test, predictions)), 4),
            "precision": round(float(precision_score(y_test, predictions, zero_division=0)), 4),
            "recall": round(float(recall_score(y_test, predictions, zero_division=0)), 4),
            "f1_score": round(float(f1_score(y_test, predictions, zero_division=0)), 4),
            "roc_auc": round(float(roc_auc_score(y_test, probabilities)), 4),
            "confusion_matrix": {
                "labels": ["No", "Yes"],
                "matrix": matrix.tolist(),
                "true_negative": int(matrix[0, 0]),
                "false_positive": int(matrix[0, 1]),
                "false_negative": int(matrix[1, 0]),
                "true_positive": int(matrix[1, 1]),
            },
        }

        safe_name = name.lower().replace(" ", "_")
        joblib.dump(model, MODEL_PATH / f"{safe_name}.joblib")

    logistic = models["Logistic Regression"]
    coefficient = pd.Series(logistic.coef_[0], index=features.columns).sort_values()
    results["logistic_coefficients"] = {
        "top_positive": coefficient.sort_values(ascending=False).head(15).round(4).to_dict(),
        "top_negative": coefficient.head(15).round(4).to_dict(),
    }

    forest = models["Random Forest"]
    importance = pd.Series(forest.feature_importances_, index=features.columns).sort_values(ascending=False)
    results["random_forest_feature_importance"] = importance.head(20).round(4).to_dict()

    ranked = sorted(results["models"].items(), key=lambda item: item[1]["roc_auc"], reverse=True)
    results["best_model_by_roc_auc"] = {
        "name": ranked[0][0],
        "roc_auc": ranked[0][1]["roc_auc"],
    }

    json_path = EXPORT_PATH / "model_evaluation.json"
    json_path.write_text(json.dumps(results, indent=2), encoding="utf-8")

    md = [
        "# Telco Customer Churn - Machine Learning Evaluation",
        "",
        "## Evaluation Method",
        "",
        "- 80% training / 20% test split",
        "- Random state: 42",
        "- Stratified target split",
        "- Customer ID excluded",
        "- Churn target excluded from features",
        "- No model fitting was performed before the train/test split",
        "",
        "## Model Comparison",
        "",
        "| Model | Accuracy | Precision | Recall | F1-score | ROC-AUC |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for name, metrics in results["models"].items():
        md.append(
            f"| {name} | {metrics['accuracy']:.4f} | {metrics['precision']:.4f} | "
            f"{metrics['recall']:.4f} | {metrics['f1_score']:.4f} | {metrics['roc_auc']:.4f} |"
        )

    md.extend(
        [
            "",
            "## Confusion Matrices",
            "",
        ]
    )
    for name, metrics in results["models"].items():
        cm = metrics["confusion_matrix"]
        md.extend(
            [
                f"### {name}",
                "",
                f"- True negatives: {cm['true_negative']}",
                f"- False positives: {cm['false_positive']}",
                f"- False negatives: {cm['false_negative']}",
                f"- True positives: {cm['true_positive']}",
                "",
            ]
        )

    md.extend(
        [
            "## Interpretation",
            "",
            f"- The model with the highest test ROC-AUC is **{ranked[0][0]}**.",
            "- ROC-AUC compares ranking ability across churn probabilities.",
            "- Recall measures whether actual churners are identified.",
            "- Precision measures whether predicted churners actually churn.",
            "- These are held-out test metrics, not a guarantee of future performance.",
            "- Logistic coefficients indicate direction and relative association for encoded features.",
            "- Random Forest importance indicates model-based feature contribution, not causation.",
        ]
    )
    (REPORT_PATH / "machine_learning_report.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    joblib.dump(features.columns.tolist(), MODEL_PATH / "feature_names.joblib")
    return results


if __name__ == "__main__":
    evaluation = train_and_evaluate()
    print(json.dumps(evaluation["models"], indent=2))
