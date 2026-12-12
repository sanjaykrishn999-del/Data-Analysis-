"""Generate the Milestone 10 business analytics report."""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
from docx import Document
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer


PROJECT_ROOT = Path(__file__).resolve().parents[2]
PROCESSED = PROJECT_ROOT / "backend" / "data" / "processed" / "telco_churn_processed.csv"
EXPORTS = PROJECT_ROOT / "backend" / "data" / "exports"
DOCS = PROJECT_ROOT / "documentation"


def generate_report() -> dict:
    """Create Markdown, DOCX, and PDF business reports."""
    frame = pd.read_csv(PROCESSED)
    eda = json.loads((EXPORTS / "eda_summary.json").read_text(encoding="utf-8"))
    model = json.loads((EXPORTS / "model_evaluation.json").read_text(encoding="utf-8"))

    row_count = len(frame)
    churn_yes = int(frame["Churn"].eq("Yes").sum())
    churn_rate = round(churn_yes / row_count * 100, 2)
    avg_monthly = round(float(frame["MonthlyCharges"].mean()), 2)
    avg_tenure = round(float(frame["tenure"].mean()), 2)
    contract_rates = frame.groupby("Contract")["Churn"].apply(lambda x: round(float(x.eq("Yes").mean() * 100), 2)).to_dict()
    payment_rates = frame.groupby("PaymentMethod")["Churn"].apply(lambda x: round(float(x.eq("Yes").mean() * 100), 2)).to_dict()
    best = model["best_model_by_roc_auc"]

    sections = [
        ("Executive Summary",
         f"The dataset contains {row_count:,} customers; {churn_yes:,} churned, representing a {churn_rate}% observed churn rate. "
         f"Average tenure is {avg_tenure} months and average monthly charges are ${avg_monthly:.2f}. "
         f"{best['name']} produced the highest test ROC-AUC ({best['roc_auc']:.4f}) among the three required models."),
        ("Business Objectives",
         "Quantify churn, identify measurable associations, segment customers, compare contract and payment patterns, "
         "build predictive models, and provide decision support."),
        ("Dataset Overview",
         "The source contains 7,043 rows and 21 columns. It includes demographics, account tenure, service use, contract, "
         "payment method, monthly and total charges, and the churn outcome."),
        ("Data Quality Findings",
         "No duplicate rows or standard missing values were detected. Eleven blank TotalCharges strings were identified; "
         "all belonged to zero-tenure customers and were processed as 0.0."),
        ("Preprocessing Activities",
         "Duplicate, text, type, numeric-range, outlier, encoding, scaling, and feature-engineering operations were documented "
         "and exported to cleaned, encoded, and scaled CSV files."),
        ("Exploratory Analysis",
         f"The EDA module generated {eda['chart_count']} charts. Contract churn ranged from "
         f"{min(contract_rates.values())}% to {max(contract_rates.values())}% across contract categories."),
        ("Customer Churn Analysis",
         "Contract churn rates: " + ", ".join(f"{key} {value}% " for key, value in contract_rates.items()) + ". "
         "Payment churn rates: " + ", ".join(f"{key} {value}% " for key, value in payment_rates.items()) + "."),
        ("Machine Learning Results",
         "The test set was 20% of 7,043 customers and used a fixed stratified split. "
         + " ".join(
             f"{name}: accuracy {metrics['accuracy']:.4f}, precision {metrics['precision']:.4f}, "
             f"recall {metrics['recall']:.4f}, F1 {metrics['f1_score']:.4f}, ROC-AUC {metrics['roc_auc']:.4f}. "
             for name, metrics in model["models"].items()
         )),
        ("Important Business Findings",
         "Findings must remain descriptive until validated with controlled retention experiments. "
         "Month-to-month contracts, electronic-check payment, short tenure, and the relevant measured segments "
         "require further investigation rather than automatic causal interpretation."),
        ("Business Recommendations",
         "Prioritize retention experiments for short-tenure and month-to-month segments, evaluate payment-experience interventions, "
         "and use the model as decision support with human review. Track intervention outcomes and retrain only after documented updates."),
        ("Project Limitations",
         "The data are historical and observational. There is no campaign, complaint, service-quality, timing, or external market history. "
         "The held-out test provides model evidence but not future performance guarantees."),
        ("Conclusion",
         "The project provides a complete evidence trail from source data to dashboard and model outputs. "
         "Its strongest immediate value is prioritizing segments and retention tests, not making individual causal conclusions."),
    ]

    md = ["# Telco Customer Churn - Comprehensive Business Analytics Report", ""]
    for title, text in sections:
        md.extend([f"## {title}", "", text, ""])
    md.extend([
        "## Calculated Baseline",
        "",
        f"- Customers: {row_count:,}",
        f"- Churned: {churn_yes:,}",
        f"- Retained: {row_count - churn_yes:,}",
        f"- Churn rate: {churn_rate}%",
        f"- Average tenure: {avg_tenure}",
        f"- Average monthly charges: ${avg_monthly:.2f}",
    ])
    DOCS.mkdir(parents=True, exist_ok=True)
    md_path = DOCS / "business_report.md"
    md_path.write_text("\n".join(md), encoding="utf-8")

    doc = Document()
    doc.add_heading("Telco Customer Churn - Business Analytics Report", 0)
    doc.add_paragraph("Comprehensive business analytics report")
    for title, text in sections:
        doc.add_heading(title, level=1)
        doc.add_paragraph(text)
    docx_path = DOCS / "business_report.docx"
    doc.save(docx_path)

    pdf_path = DOCS / "business_report.pdf"
    stylesheet = getSampleStyleSheet()
    pdf = SimpleDocTemplate(str(pdf_path), pagesize=A4)
    story = [
        Paragraph("Telco Customer Churn - Business Analytics Report", stylesheet["Title"]),
        Spacer(1, 12),
    ]
    for title, text in sections:
        story.append(Paragraph(title, stylesheet["Heading1"]))
        story.append(Paragraph(text, stylesheet["BodyText"]))
        story.append(Spacer(1, 8))
    pdf.build(story)

    return {
        "markdown": str(md_path),
        "docx": str(docx_path),
        "pdf": str(pdf_path),
        "churn_rate_percent": churn_rate,
        "best_model": best,
    }


if __name__ == "__main__":
    print(json.dumps(generate_report(), indent=2))
