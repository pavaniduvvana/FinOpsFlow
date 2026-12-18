
import pandas as pd


def standardize_billing_data(df):
    """
    Convert raw billing data into a common project structure.
    """

    standardized_df = pd.DataFrame()

    standardized_df["BillingPeriodStart"] = df["usage_date"]
    standardized_df["ServiceName"] = df["service"]
    standardized_df["RegionName"] = df["region"]
    standardized_df["ConsumedQuantity"] = df["usage_amount"]
    standardized_df["BilledCost"] = df["cost"]

    return standardized_df


if __name__ == "__main__":
    from pathlib import Path
    from src.ingestion.load_billing_data import load_billing_data

    project_root = Path(__file__).resolve().parents[2]

    csv_path = project_root / "data" / "sample" / "sample_billing.csv"

    raw_data = load_billing_data(csv_path)

    standardized_data = standardize_billing_data(raw_data)

    output_path = project_root / "data" / "sample" / "standardized_billing.csv"

    standardized_data.to_csv(output_path, index=False)

    print("Billing data standardized successfully!")
    print(standardized_data)
    print(f"\nSaved to: {output_path}")
