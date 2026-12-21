
import duckdb
import pytest

from src.database.db_manager import replace_billing_data_from_csv


def test_failed_billing_import_preserves_existing_records(tmp_path):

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
            ('2026-12-01', 'EC2', 'ap-south-1', 120, 450)
        """)

        invalid_csv = tmp_path / "invalid_billing.csv"

        invalid_csv.write_text(
            "wrong_column\n"
            "invalid_data\n"
        )

        with pytest.raises(duckdb.Error):
            replace_billing_data_from_csv(connection, invalid_csv)

        result = connection.execute(
            "SELECT COUNT(*) FROM billing"
        ).fetchone()[0]

        assert result == 1

    finally:
        connection.close()
