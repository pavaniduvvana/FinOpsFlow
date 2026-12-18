
import pandas as pd

from src.standardization.standardize_billing_data import (
    standardize_billing_data
)


def test_standardize_billing_data():
    raw_data = pd.DataFrame({
        "usage_date": ["2026-12-01"],
        "service": ["EC2"],
        "region": ["ap-south-1"],
        "usage_amount": [120],
        "cost": [450]
    })

    result = standardize_billing_data(raw_data)

    assert len(result) == 1
    assert "BillingPeriodStart" in result.columns
    assert "ServiceName" in result.columns
    assert "RegionName" in result.columns
    assert "ConsumedQuantity" in result.columns
    assert "BilledCost" in result.columns

    assert result.iloc[0]["ServiceName"] == "EC2"
    assert result.iloc[0]["BilledCost"] == 450
