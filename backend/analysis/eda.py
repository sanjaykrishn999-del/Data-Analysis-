"""Exploratory data analysis and chart generation."""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = PROJECT_ROOT / "backend" / "data" / "processed" / "telco_churn_processed.csv"
CHART_PATH = PROJECT_ROOT / "backend" / "visualization" / "images"
EXPORT_PATH = PROJECT_ROOT / "backend" / "data" / "exports"
REPORT_PATH = PROJECT_ROOT / "documentation"

sns.set_theme(style="whitegrid")


def load_data() -> pd.DataFrame:
    """Load the processed CSV for EDA."""
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Processed dataset not found: {DATA_PATH}")
    frame = pd.read_csv(DATA_PATH)
    frame["ChurnBinary"] = frame["Churn"].map({"No": 0, "Yes": 1})
    return frame


def save_count_chart(frame: pd.DataFrame, column: str, title: str, question: str, filename: str, kind: str = "bar") -> dict:
    """Create a distribution chart and return verified metadata."""
    counts = frame[column].value_counts(dropna=False).sort_index()
    fig, ax = plt.subplots(figsize=(9, 5))
    if kind == "pie":
        ax.pie(counts.values, labels=counts.index.astype(str), autopct="%1.1f%%", startangle=90)
        ax.set_ylabel("")
    else:
        sns.barplot(x=counts.index.astype(str), y=counts.values, ax=ax, color="#36a2eb")
        ax.set_ylabel("Customer count")
        ax.set_xlabel(column)
        ax.tick_params(axis="x", rotation=30)
    ax.set_title(title)
    fig.tight_layout()
    path = CHART_PATH / filename
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    return {
        "title": title,
        "business_question": question,
        "chart_type": kind,
        "file": str(path),
        "observation": {str(key): int(value) for key, value in counts.items()},
    }


def save_churn_by(frame: pd.DataFrame, column: str, title: str, question: str, filename: str) -> dict:
    """Create a grouped churn-rate bar chart."""
    rates = frame.groupby(column, observed=True)["ChurnBinary"].agg(["mean", "count"]).sort_index()
    rates["churn_rate_percent"] = rates["mean"] * 100
    fig, ax = plt.subplots(figsize=(10, 5))
    sns.barplot(
        x=rates.index.astype(str),
        y=rates["churn_rate_percent"],
        ax=ax,
        color="#ef6c00",
    )
    ax.set_xlabel(column)
    ax.set_ylabel("Churn rate (%)")
    ax.set_title(title)
    ax.tick_params(axis="x", rotation=30)
    fig.tight_layout()
    path = CHART_PATH / filename
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    return {
        "title": title,
        "business_question": question,
        "chart_type": "bar",
        "file": str(path),
        "observation": {
            str(key): {
                "churn_rate_percent": round(float(row["churn_rate_percent"]), 2),
                "customer_count": int(row["count"]),
            }
            for key, row in rates.iterrows()
        },
    }


def save_histogram(frame: pd.DataFrame, column: str, title: str, question: str, filename: str) -> dict:
    """Create a histogram for a numerical distribution."""
    fig, ax = plt.subplots(figsize=(9, 5))
    sns.histplot(frame[column], bins=30, kde=True, ax=ax, color="#1f6feb")
    ax.set_title(title)
    ax.set_xlabel(column)
    ax.set_ylabel("Customer count")
    fig.tight_layout()
    path = CHART_PATH / filename
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    return {
        "title": title,
        "business_question": question,
        "chart_type": "histogram",
        "file": str(path),
        "observation": {
            "mean": round(float(frame[column].mean()), 2),
            "median": round(float(frame[column].median()), 2),
            "minimum": round(float(frame[column].min()), 2),
            "maximum": round(float(frame[column].max()), 2),
        },
    }


def run_eda() -> dict:
    """Generate all required Milestone 05 charts and a summary report."""
    frame = load_data()
    CHART_PATH.mkdir(parents=True, exist_ok=True)
    EXPORT_PATH.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.mkdir(parents=True, exist_ok=True)

    charts: list[dict] = []

    charts.append(save_count_chart(frame, "gender", "Customer Gender Distribution", "How are customers distributed by gender?", "01_gender_distribution.png"))
    charts.append(save_count_chart(frame, "SeniorCitizen", "Senior Citizen Distribution", "What proportion of customers are senior citizens?", "02_senior_citizen_distribution.png"))
    charts.append(save_count_chart(frame, "Partner", "Partner Distribution", "How are customers distributed by partner status?", "03_partner_distribution.png"))
    charts.append(save_count_chart(frame, "Dependents", "Dependents Distribution", "How are customers distributed by dependent status?", "04_dependents_distribution.png"))

    charts.append(save_histogram(frame, "tenure", "Customer Tenure Distribution", "How long do customers remain with the service?", "05_tenure_distribution.png"))
    charts.append(save_histogram(frame, "MonthlyCharges", "Monthly Charges Distribution", "How are monthly charges distributed?", "06_monthly_charges_distribution.png"))
    charts.append(save_histogram(frame, "TotalCharges", "Total Charges Distribution", "How are cumulative customer charges distributed?", "07_total_charges_distribution.png"))

    charts.append(save_count_chart(frame, "Contract", "Contract Distribution", "How many customers are on each contract type?", "08_contract_distribution.png"))
    charts.append(save_count_chart(frame, "PaymentMethod", "Payment Method Distribution", "How are customers distributed across payment methods?", "09_payment_method_distribution.png"))
    charts.append(save_count_chart(frame, "InternetService", "Internet Service Distribution", "How many customers use each internet service category?", "10_internet_service_distribution.png"))
    charts.append(save_count_chart(frame, "Churn", "Customer Churn Distribution", "How many customers churned and remained?", "11_churn_distribution.png", kind="pie"))

    charts.append(save_churn_by(frame, "Contract", "Churn Rate by Contract", "Does churn differ across contract types?", "12_churn_by_contract.png"))
    charts.append(save_churn_by(frame, "PaymentMethod", "Churn Rate by Payment Method", "Does churn differ across payment methods?", "13_churn_by_payment_method.png"))

    tenure_bands = pd.cut(frame["tenure"], bins=[-1, 12, 24, 48, 72], labels=["0-12", "13-24", "25-48", "49-72"])
    tenure_frame = frame.assign(TenureBand=tenure_bands)
    charts.append(save_churn_by(tenure_frame, "TenureBand", "Churn Rate by Tenure Band", "How does churn vary by customer tenure?", "14_churn_by_tenure.png"))

    charge_bands = pd.qcut(frame["MonthlyCharges"], q=4, duplicates="drop")
    charge_frame = frame.assign(MonthlyChargeBand=charge_bands.astype(str))
    charts.append(save_churn_by(charge_frame, "MonthlyChargeBand", "Churn Rate by Monthly Charge Band", "How does churn vary by monthly charge level?", "15_churn_by_monthly_charges.png"))

    charts.append(save_churn_by(frame, "InternetService", "Churn Rate by Internet Service", "Does churn vary by internet service?", "16_churn_by_internet_service.png"))
    charts.append(save_churn_by(frame, "TechSupport", "Churn Rate by Technical Support", "Is churn associated with technical support?", "17_churn_by_technical_support.png"))
    charts.append(save_churn_by(frame, "OnlineSecurity", "Churn Rate by Online Security", "Is churn associated with online security?", "18_churn_by_online_security.png"))

    numeric = frame[["tenure", "MonthlyCharges", "TotalCharges", "SeniorCitizen", "OptionalServiceCount", "ChurnBinary"]]
    correlation = numeric.corr()
    fig, ax = plt.subplots(figsize=(10, 7))
    sns.heatmap(correlation, annot=True, fmt=".2f", cmap="RdBu_r", center=0, ax=ax)
    ax.set_title("Correlation Analysis")
    fig.tight_layout()
    correlation_path = CHART_PATH / "19_correlation_heatmap.png"
    fig.savefig(correlation_path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    charts.append({
        "title": "Correlation Analysis",
        "business_question": "Which numerical variables show measurable linear relationships?",
        "chart_type": "heatmap",
        "file": str(correlation_path),
        "observation": correlation.round(3).to_dict(),
    })

    segmentation_frame = frame.assign(TenureBand=tenure_bands)
    segmentation = (
        segmentation_frame.groupby(["Contract", "TenureBand"], observed=True)
        .agg(CustomerCount=("customerID", "size"), ChurnRate=("ChurnBinary", "mean"))
        .reset_index()
    )
    segmentation["ChurnRatePercent"] = segmentation["ChurnRate"] * 100
    fig, ax = plt.subplots(figsize=(11, 6))
    sns.barplot(
        data=segmentation,
        x="Contract",
        y="ChurnRatePercent",
        hue="TenureBand",
        ax=ax,
        palette="viridis",
    )
    ax.set_title("Customer Segmentation by Contract and Tenure")
    ax.set_ylabel("Churn rate (%)")
    ax.set_xlabel("Contract")
    ax.tick_params(axis="x", rotation=20)
    fig.tight_layout()
    segmentation_path = CHART_PATH / "20_customer_segmentation.png"
    fig.savefig(segmentation_path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    charts.append({
        "title": "Customer Segmentation by Contract and Tenure",
        "business_question": "Which contract-and-tenure segments have the highest observed churn?",
        "chart_type": "grouped_bar",
        "file": str(segmentation_path),
        "observation": segmentation[["Contract", "TenureBand", "CustomerCount", "ChurnRatePercent"]].round(2).to_dict(orient="records"),
    })

    summary = {
        "overall_churn_rate_percent": round(float(frame["ChurnBinary"].mean() * 100), 2),
        "chart_count": len(charts),
        "charts": charts,
        "correlation": correlation.round(3).to_dict(),
        "segmentation": segmentation[["Contract", "TenureBand", "CustomerCount", "ChurnRatePercent"]].round(2).to_dict(orient="records"),
    }
    json_path = EXPORT_PATH / "eda_summary.json"
    json_path.write_text(json.dumps(summary, indent=2, default=str), encoding="utf-8")

    md = [
        "# Telco Customer Churn - Exploratory Data Analysis",
        "",
        f"- Dataset rows: {len(frame)}",
        f"- Overall churn rate: {summary['overall_churn_rate_percent']}%",
        f"- Charts generated: {len(charts)}",
        "",
        "## Chart Catalog",
        "",
    ]
    for index, chart in enumerate(charts, start=1):
        md.append(f"### {index}. {chart['title']}")
        md.append("")
        md.append(f"- Business question: {chart['business_question']}")
        md.append(f"- Chart type: `{chart['chart_type']}`")
        md.append(f"- Calculated observation: `{json.dumps(chart['observation'], default=str)}`")
        md.append("")
    md.append("## Interpretation Rules")
    md.append("")
    md.append("- Observations are descriptive and do not establish causation.")
    md.append("- Churn rates are calculated from the processed dataset.")
    md.append("- Recommended actions must be validated by later model and business analysis.")
    (REPORT_PATH / "eda_documentation.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    return summary


if __name__ == "__main__":
    result = run_eda()
    print(json.dumps({"chart_count": result["chart_count"], "overall_churn_rate_percent": result["overall_churn_rate_percent"]}, indent=2))
