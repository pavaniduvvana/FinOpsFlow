

def detect_cost_anomalies(daily_cost, threshold_multiplier=3.5):
    """
    Detect unusually high daily cloud expenditure using MAD.
    """

    if daily_cost.empty:
        return daily_cost.copy()

    median_cost = daily_cost["DailyCost"].median()

    absolute_deviations = (
        daily_cost["DailyCost"] - median_cost
    ).abs()

    mad = absolute_deviations.median()

    threshold = median_cost + (
        threshold_multiplier * 1.4826 * mad
    )

    anomalies = daily_cost[
        daily_cost["DailyCost"] > threshold
    ].copy()

    anomalies["MedianCost"] = median_cost
    anomalies["AnomalyThreshold"] = threshold

    return anomalies


def analyze_cost_anomalies(connection, threshold_multiplier=2):
    """
    Fetch daily cloud costs from DuckDB and detect anomalies.
    """

    daily_cost = connection.execute("""
        SELECT
            BillingPeriodStart AS UsageDate,
            SUM(BilledCost) AS DailyCost
        FROM billing
        GROUP BY BillingPeriodStart
        ORDER BY BillingPeriodStart
    """).fetchdf()

    anomalies = detect_cost_anomalies(
        daily_cost,
        threshold_multiplier
    )

    print("\nCloud Cost Anomalies:")
    print(anomalies)

    return anomalies
