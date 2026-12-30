
import duckdb
import pytest

from src.database.db_manager import analyze_cost_trend


def create_billing_table():
    connection = duckdb.connect(":memory:")

    connection.execute("""
        CREATE TABLE billing (
            BillingPeriodStart DATE,
            ServiceName VARCHAR,
            RegionName VARCHAR,
            ConsumedQuantity DOUBLE,
            BilledCost DOUBLE
        )
    """)

    return connection


def test_analyze_cost_trend():
    connection = create_billing_table()

    connection.execute("""
        INSERT INTO billing VALUES
        ('2026-12-01', 'EC2', 'ap-south-1', 100, 400),
        ('2026-12-01', 'S3', 'ap-south-1', 200, 100),
        ('2026-12-02', 'RDS', 'ap-south-1', 50, 300),
        ('2026-12-03', 'EC2', 'us-east-1', 150, 500)
    """)

    result = analyze_cost_trend(connection)

    assert len(result) == 3
    assert result.iloc[0]["DailyCost"] == 500
    assert result.iloc[1]["DailyCost"] == 300
    assert result.iloc[1]["PreviousDayCost"] == 500
    assert result.iloc[1]["CostChange"] == -200
    assert result.iloc[1]["PercentageChange"] == -40
    assert result.iloc[2]["CostChange"] == 200
    assert result.iloc[2]["PercentageChange"] == pytest.approx(66.666667)

    connection.close()


def test_percentage_change_when_previous_cost_is_zero():
    connection = create_billing_table()

    connection.execute("""
        INSERT INTO billing VALUES
        ('2026-12-01', 'EC2', 'ap-south-1', 100, 0),
        ('2026-12-02', 'EC2', 'ap-south-1', 100, 200)
    """)

    result = analyze_cost_trend(connection)

    assert result.iloc[1]["PreviousDayCost"] == 0
    assert result.iloc[1]["PercentageChange"] is None or \
           result.iloc[1]["PercentageChange"] != result.iloc[1]["PercentageChange"]

    connection.close()
