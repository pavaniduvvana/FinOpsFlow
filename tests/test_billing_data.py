
import pytest
from src.ingestion.load_billing_data import load_billing_data


def test_load_valid_billing_data():
    data = load_billing_data("data/sample/sample_billing.csv")

    assert len(data) == 5
    assert "service" in data.columns
    assert "cost" in data.columns


def test_negative_cost_rejected(tmp_path):
    file_path = tmp_path / "invalid.csv"

    file_path.write_text(
        "usage_date,service,region,usage_amount,cost\n"
        "2026-12-01,EC2,ap-south-1,120,-450\n"
    )

    with pytest.raises(ValueError):
        load_billing_data(file_path)
