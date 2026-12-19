
import pytest
import duckdb

from src.database.db_manager import calculate_unit_economics


def test_calculate_unit_economics():
    connection = duckdb.connect(":memory:")

    try:
        connection.execute("""
            CREATE TABLE billing (
                BillingPeriodStart DATE,
                ServiceName VARCHAR,
                RegionName VARCHAR,
                ConsumedQuantity DOUBLE,
                BilledCost DOUBLE
            )
        """)

        connection.execute("""
            CREATE TABLE usage (
                UsageDate DATE,
                ActiveUsers INTEGER,
                APICalls INTEGER
            )
        """)

        connection.execute("""
            INSERT INTO billing VALUES
            ('2026-12-01', 'EC2', 'ap-south-1', 120, 450),
            ('2026-12-02', 'S3', 'ap-south-1', 500, 150)
        """)

        connection.execute("""
            INSERT INTO usage VALUES
            ('2026-12-01', 100, 5000),
            ('2026-12-02', 100, 5000)
        """)

        result = calculate_unit_economics(connection)

        assert result.iloc[0]["TotalCloudCost"] == 600
        assert result.iloc[0]["TotalActiveUserDays"] == 200
        assert result.iloc[0]["TotalAPICalls"] == 10000
        assert result.iloc[0]["CostPerActiveUserDay"] == 3
        assert result.iloc[0]["CostPerAPICall"] == 0.06

    finally:
        connection.close()
