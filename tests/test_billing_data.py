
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

def test_negative_usage_amount_rejected(tmp_path):
    file_path = tmp_path / "invalid_usage.csv"
    file_path.write_text(
        "usage_date,service,region,usage_amount,cost\n"
        "2026-12-01,EC2,ap-south-1,-120,450\n"
    )

    with pytest.raises(ValueError):
        load_billing_data(file_path)


def test_empty_service_rejected(tmp_path):
    file_path = tmp_path / "empty_service.csv"
    file_path.write_text(
        "usage_date,service,region,usage_amount,cost\n"
        "2026-12-01,,ap-south-1,120,450\n"
    )

    with pytest.raises(ValueError):
        load_billing_data(file_path)


def test_empty_region_rejected(tmp_path):
    file_path = tmp_path / "empty_region.csv"
    file_path.write_text(
        "usage_date,service,region,usage_amount,cost\n"
        "2026-12-01,EC2,,120,450\n"
    )

    with pytest.raises(ValueError):
        load_billing_data(file_path)


def test_invalid_date_rejected(tmp_path):
    file_path = tmp_path / "invalid_date.csv"

    file_path.write_text(
        "usage_date,service,region,usage_amount,cost\n"
        "invalid-date,EC2,ap-south-1,120,450\n"
    )

    with pytest.raises(ValueError):
        load_billing_data(file_path)


def test_missing_required_column_rejected(tmp_path):
    file_path = tmp_path / "missing_column.csv"

    file_path.write_text(
        "usage_date,service,region,usage_amount\n"
        "2026-12-01,EC2,ap-south-1,120\n"
    )

    with pytest.raises(ValueError):
        load_billing_data(file_path)

def test_nan_cost_rejected(tmp_path):
    file_path = tmp_path / "billing.csv"
    file_path.write_text(
        "usage_date,service,region,usage_amount,cost\n"
        "2026-12-01,EC2,ap-south-1,100,NaN\n"
    )

    with pytest.raises(ValueError):
        load_billing_data(file_path)


def test_infinite_cost_rejected(tmp_path):
    file_path = tmp_path / "billing.csv"
    file_path.write_text(
        "usage_date,service,region,usage_amount,cost\n"
        "2026-12-01,EC2,ap-south-1,100,inf\n"
    )

    with pytest.raises(ValueError):
        load_billing_data(file_path)


def test_infinite_usage_rejected(tmp_path):
    file_path = tmp_path / "billing.csv"
    file_path.write_text(
        "usage_date,service,region,usage_amount,cost\n"
        "2026-12-01,EC2,ap-south-1,inf,100\n"
    )

    with pytest.raises(ValueError):
        load_billing_data(file_path)

def test_missing_file_rejected(tmp_path):
    file_path = tmp_path / "missing.csv"

    with pytest.raises(FileNotFoundError):
        load_billing_data(file_path)

def test_whitespace_service_rejected(tmp_path):
    file_path = tmp_path / "whitespace_service.csv"
    file_path.write_text(
        "usage_date,service,region,usage_amount,cost\n"
        "2026-12-01,   ,ap-south-1,120,450\n"
    )

    with pytest.raises(ValueError):
        load_billing_data(file_path)


def test_whitespace_region_rejected(tmp_path):
    file_path = tmp_path / "whitespace_region.csv"
    file_path.write_text(
        "usage_date,service,region,usage_amount,cost\n"
        "2026-12-01,EC2,   ,120,450\n"
    )

    with pytest.raises(ValueError):
        load_billing_data(file_path)