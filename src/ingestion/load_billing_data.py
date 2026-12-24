
from pathlib import Path
import numpy as np
import pandas as pd

REQUIRED_COLUMNS = {
    "usage_date",
    "service",
    "region",
    "usage_amount",
    "cost"
}

def load_billing_data(file_path):
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError("Billing CSV file not found")

    df = pd.read_csv(path)

    missing = REQUIRED_COLUMNS - set(df.columns)

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    df["usage_date"] = pd.to_datetime(df["usage_date"], errors="coerce")
    df["usage_amount"] = pd.to_numeric(df["usage_amount"], errors="coerce")
    df["cost"] = pd.to_numeric(df["cost"], errors="coerce")

    if df[["usage_date", "usage_amount", "cost"]].isna().any().any():
        raise ValueError("Invalid date or numeric values found")

    if not np.isfinite(df[["usage_amount", "cost"]].to_numpy()).all():
        raise ValueError("Usage amount and cost must be finite numbers")

    if (df["cost"] < 0).any():
        raise ValueError("Cost cannot be negative")

    if (df["usage_amount"] < 0).any():
        raise ValueError("Usage amount cannot be negative")

    if df["service"].isna().any() or (df["service"].astype(str).str.strip() == "").any():
        raise ValueError("Service name cannot be empty")

    if df["region"].isna().any() or (df["region"].astype(str).str.strip() == "").any():
        raise ValueError("Region cannot be empty")

    return df


if __name__ == "__main__":
    project_root = Path(__file__).resolve().parents[2]

    csv_path = project_root / "data" / "sample" / "sample_billing.csv"

    billing_data = load_billing_data(csv_path)

    print("Billing data loaded successfully!")
    print(billing_data)
