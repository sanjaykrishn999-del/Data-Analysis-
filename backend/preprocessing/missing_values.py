"""Missing and blank-value handling."""

from __future__ import annotations

import pandas as pd


def handle_missing_values(frame: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, int]]:
    """Fill blank TotalCharges values for customers with zero tenure."""
    cleaned = frame.copy()
    total = cleaned["TotalCharges"].astype(str).str.strip()
    numeric = pd.to_numeric(total, errors="coerce")
    blank = numeric.isna()
    zero_tenure_blank = blank & cleaned["tenure"].eq(0)

    if not zero_tenure_blank.empty:
        cleaned.loc[zero_tenure_blank, "TotalCharges"] = "0.0"

    remaining = pd.to_numeric(cleaned["TotalCharges"], errors="coerce").isna()
    if remaining.any():
        raise ValueError(f"{int(remaining.sum())} TotalCharges values remain non-numeric.")

    return cleaned, {
        "blank_total_charges_before": int(blank.sum()),
        "filled_zero_tenure_total_charges": int(zero_tenure_blank.sum()),
        "remaining_non_numeric_total_charges": int(remaining.sum()),
    }
