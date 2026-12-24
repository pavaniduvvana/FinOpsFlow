import duckdb
import pytest

from src.database.db_manager import replace_usage_data_from_csv


def test_usage_data_rollback_on_failure(tmp_path):
    connection = duckdb.connect(":memory:")

    try:
        connection.execute("""
            CREATE TABLE usage (
                UsageDate DATE,
                ActiveUsers INTEGER,
                APICalls INTEGER
            )
        """)

        connection.execute("""
            INSERT INTO usage VALUES
            ('2026-12-01', 100, 5000)
        """)

        invalid_csv = tmp_path / "invalid_usage.csv"

        invalid_csv.write_text(
            "usage_date,active_users,api_calls\n"
            "invalid-date,120,6000\n"
        )

        with pytest.raises(Exception):
            replace_usage_data_from_csv(connection, invalid_csv)

        result = connection.execute("""
            SELECT * FROM usage
        """).fetchall()

        assert len(result) == 1
        assert result[0][1] == 100
        assert result[0][2] == 5000

    finally:
        connection.close()