
import duckdb
import pytest

from src.database.db_manager import analyze_monthly_cloud_budget


@pytest.fixture
def connection():
    conn = duckdb.connect(":memory:")

    conn.execute("""
        CREATE TABLE billing (
            BillingPeriodStart DATE,
            ServiceName VARCHAR,
            RegionName VARCHAR,
            ConsumedQuantity DOUBLE,
            BilledCost DOUBLE
        )
    """)

    conn.execute("""
        INSERT INTO billing VALUES
        ('2026-12-01', 'EC2', 'ap-south-1', 100, 1000),
        ('2026-12-15', 'RDS', 'ap-south-1', 50, 2000),
        ('2027-01-05', 'S3', 'us-east-1', 200, 1500)
    """)

    yield conn
    conn.close()


def test_monthly_budget_calculation(connection):
    result = analyze_monthly_cloud_budget(
        connection,
        monthly_budget=5000,
        year=2026,
        month=12
    )

    assert result.iloc[0]["TotalCost"] == 3000
    assert result.iloc[0]["BudgetUsedPercentage"] == 60
    assert result.iloc[0]["RemainingBudget"] == 2000
    assert result.iloc[0]["Status"] == "Within Budget"


def test_budget_filters_correct_month(connection):
    result = analyze_monthly_cloud_budget(
        connection,
        monthly_budget=2000,
        year=2027,
        month=1
    )

    assert result.iloc[0]["TotalCost"] == 1500
    assert result.iloc[0]["BudgetUsedPercentage"] == 75


def test_budget_with_no_billing_records(connection):
    result = analyze_monthly_cloud_budget(
        connection,
        monthly_budget=5000,
        year=2027,
        month=2
    )

    assert result.iloc[0]["TotalCost"] == 0
    assert result.iloc[0]["RemainingBudget"] == 5000
    assert result.iloc[0]["Status"] == "Within Budget"
