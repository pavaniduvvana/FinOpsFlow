
from pathlib import Path
import duckdb

from src.analysis.anomaly_detection import analyze_cost_anomalies
from src.analysis.budget_monitoring import monitor_cloud_budget


# 1. Connect to DuckDB database
def get_database_connection():
    project_root = Path(__file__).resolve().parents[2]
    db_path = project_root / "data" / "finopsflow.duckdb"

    connection = duckdb.connect(str(db_path))
    return connection


# 2. Create billing table
def create_billing_table(connection):
    connection.execute("""
        CREATE TABLE IF NOT EXISTS billing (
            BillingPeriodStart DATE,
            ServiceName VARCHAR,
            RegionName VARCHAR,
            ConsumedQuantity DOUBLE,
            BilledCost DOUBLE
        )
    """)

    print("Billing table created successfully!")


# 3. Create usage table
def create_usage_table(connection):
    connection.execute("""
        CREATE TABLE IF NOT EXISTS usage (
            UsageDate DATE,
            ActiveUsers INTEGER,
            APICalls INTEGER
        )
    """)

    print("Usage table created successfully!")


# 4. Replace billing data safely
def replace_billing_data_from_csv(connection, csv_path):
    try:
        connection.execute("BEGIN TRANSACTION")
        connection.execute("DELETE FROM billing")

        connection.execute("""
            INSERT INTO billing (
                BillingPeriodStart,
                ServiceName,
                RegionName,
                ConsumedQuantity,
                BilledCost
            )
            SELECT
                BillingPeriodStart,
                ServiceName,
                RegionName,
                ConsumedQuantity,
                BilledCost
            FROM read_csv_auto(?)
        """, [str(csv_path)])

        connection.execute("COMMIT")

    except Exception:
        connection.execute("ROLLBACK")
        raise


# 5. Load standardized billing data
def load_billing_data_to_db(connection):
    project_root = Path(__file__).resolve().parents[2]
    csv_path = (
        project_root / "data" / "sample" / "standardized_billing.csv"
    )

    if not csv_path.exists():
        raise FileNotFoundError("Standardized billing CSV not found")

    replace_billing_data_from_csv(connection, csv_path)
    print("Billing data inserted successfully!")


# 6. Replace usage data safely
def replace_usage_data_from_csv(connection, csv_path):
    try:
        connection.execute("BEGIN TRANSACTION")
        connection.execute("DELETE FROM usage")

        connection.execute("""
            INSERT INTO usage (
                UsageDate,
                ActiveUsers,
                APICalls
            )
            SELECT
                CAST(usage_date AS DATE),
                active_users,
                api_calls
            FROM read_csv_auto(?)
        """, [str(csv_path)])

        connection.execute("COMMIT")

    except Exception:
        connection.execute("ROLLBACK")
        raise


# 7. Load usage data
def load_usage_data_to_db(connection):
    project_root = Path(__file__).resolve().parents[2]
    csv_path = project_root / "data" / "sample" / "sample_usage.csv"

    if not csv_path.exists():
        raise FileNotFoundError("Sample usage CSV not found")

    replace_usage_data_from_csv(connection, csv_path)
    print("Usage data inserted successfully!")


# 8. Display billing records
def display_billing_data(connection):
    result = connection.execute("""
        SELECT * FROM billing
    """).fetchdf()

    print("\nBilling Records:")
    print(result)


# 9. Analyze total and service-wise expenditure
def analyze_cloud_cost(connection):
    total_cost = connection.execute("""
        SELECT SUM(BilledCost)
        FROM billing
    """).fetchone()[0]

    print("\nTotal Cloud Expenditure:", total_cost)

    service_cost = connection.execute("""
        SELECT
            ServiceName,
            SUM(BilledCost) AS TotalCost
        FROM billing
        GROUP BY ServiceName
        ORDER BY TotalCost DESC
    """).fetchdf()

    print("\nService-wise Cloud Expenditure:")
    print(service_cost)


# 10. Analyze region-wise expenditure
def analyze_region_cost(connection):
    region_cost = connection.execute("""
        SELECT
            RegionName,
            SUM(BilledCost) AS TotalCost
        FROM billing
        GROUP BY RegionName
        ORDER BY TotalCost DESC
    """).fetchdf()

    print("\nRegion-wise Cloud Expenditure:")
    print(region_cost)

    return region_cost


# 11. Analyze daily expenditure
def analyze_daily_cost(connection):
    daily_cost = connection.execute("""
        SELECT
            BillingPeriodStart AS UsageDate,
            SUM(BilledCost) AS DailyCost
        FROM billing
        GROUP BY BillingPeriodStart
        ORDER BY BillingPeriodStart
    """).fetchdf()

    print("\nDaily Cloud Expenditure:")
    print(daily_cost)

    return daily_cost


# 12. Analyze cost trend and percentage change
def analyze_cost_trend(connection):
    cost_trend = connection.execute("""
        WITH daily_costs AS (
            SELECT
                BillingPeriodStart AS UsageDate,
                SUM(BilledCost) AS DailyCost
            FROM billing
            GROUP BY BillingPeriodStart
        ),
        cost_changes AS (
            SELECT
                UsageDate,
                DailyCost,
                LAG(DailyCost) OVER (
                    ORDER BY UsageDate
                ) AS PreviousDayCost
            FROM daily_costs
        )
        SELECT
            UsageDate,
            DailyCost,
            PreviousDayCost,
            DailyCost - PreviousDayCost AS CostChange,
            CASE
                WHEN PreviousDayCost IS NULL
                     OR PreviousDayCost = 0
                THEN NULL
                ELSE (
                    (DailyCost - PreviousDayCost)
                    / PreviousDayCost
                ) * 100
            END AS PercentageChange
        FROM cost_changes
        ORDER BY UsageDate
    """).fetchdf()

    print("\nCloud Cost Trend:")
    print(cost_trend)

    return cost_trend


# 13. Calculate unit economics
def calculate_unit_economics(connection):
    result = connection.execute("""
        WITH daily_cost AS (
            SELECT
                BillingPeriodStart AS UsageDate,
                SUM(BilledCost) AS DailyCost
            FROM billing
            GROUP BY BillingPeriodStart
        ),
        daily_usage AS (
            SELECT
                UsageDate,
                SUM(ActiveUsers) AS ActiveUsers,
                SUM(APICalls) AS APICalls
            FROM usage
            GROUP BY UsageDate
        )
        SELECT
            SUM(c.DailyCost) AS TotalCloudCost,
            SUM(u.ActiveUsers) AS TotalActiveUserDays,
            SUM(u.APICalls) AS TotalAPICalls,
            SUM(c.DailyCost) /
                NULLIF(SUM(u.ActiveUsers), 0)
                AS CostPerActiveUserDay,
            SUM(c.DailyCost) /
                NULLIF(SUM(u.APICalls), 0)
                AS CostPerAPICall
        FROM daily_cost c
        JOIN daily_usage u
        USING (UsageDate)
    """).fetchdf()

    print("\nUnit Economics Analysis:")
    print(result)

    return result


# 14. Monitor monthly cloud budget
def analyze_monthly_cloud_budget(connection, monthly_budget, year, month):
    total_cost = connection.execute("""
        SELECT COALESCE(SUM(BilledCost), 0)
        FROM billing
        WHERE EXTRACT(YEAR FROM BillingPeriodStart) = ?
          AND EXTRACT(MONTH FROM BillingPeriodStart) = ?
    """, [year, month]).fetchone()[0]

    budget_result = monitor_cloud_budget(
        total_cost,
        monthly_budget
    )

    print(f"\nCloud Budget Monitoring ({year}-{month:02d}):")
    print(budget_result)

    return budget_result


# 15. Main execution
if __name__ == "__main__":
    connection = get_database_connection()

    try:
        print("DuckDB connected successfully!")

        create_billing_table(connection)
        load_billing_data_to_db(connection)

        create_usage_table(connection)
        load_usage_data_to_db(connection)

        display_billing_data(connection)

        analyze_cloud_cost(connection)
        analyze_region_cost(connection)
        analyze_daily_cost(connection)
        analyze_cost_trend(connection)
        analyze_cost_anomalies(connection)

        calculate_unit_economics(connection)

        analyze_monthly_cloud_budget(
            connection,
            monthly_budget=5000,
            year=2026,
            month=12
        )

    finally:
        connection.close()
