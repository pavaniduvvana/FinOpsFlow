import duckdb

from src.database.db_manager import analyze_daily_cost


def test_daily_cloud_cost_analysis():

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
            INSERT INTO billing VALUES
            ('2026-12-01', 'EC2', 'ap-south-1', 120, 450),
            ('2026-12-01', 'S3', 'ap-south-1', 500, 150),
            ('2026-12-02', 'RDS', 'ap-south-1', 80, 600)
        """)

        result = analyze_daily_cost(connection)

        assert len(result) == 2
        assert result.iloc[0]["DailyCost"] == 600
        assert result.iloc[1]["DailyCost"] == 600

    finally:
        connection.close()