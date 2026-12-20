
import duckdb
from src.database.db_manager import analyze_region_cost


def test_analyze_region_cost():

    connection = duckdb.connect(":memory:")

    try:
        connection.execute("""
            CREATE TABLE billing (
                RegionName VARCHAR,
                BilledCost DOUBLE
            )
        """)

        connection.execute("""
            INSERT INTO billing VALUES
            ('ap-south-1', 450),
            ('us-east-1', 750),
            ('ap-south-1', 150)
        """)

        result = analyze_region_cost(connection)

        costs = dict(zip(result["RegionName"], result["TotalCost"]))

        assert costs["ap-south-1"] == 600
        assert costs["us-east-1"] == 750

    finally:
        connection.close()
