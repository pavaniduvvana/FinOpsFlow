import pandas as pd
import numpy as np


def detect_cost_anomalies(daily_cost, threshold_multiplier=3.5):
    """
    Detect unusually high daily cloud expenditure using MAD.
    """

    if not isinstance(daily_cost, pd.DataFrame):
        raise TypeError("daily_cost must be a pandas DataFrame")

    if "DailyCost" not in daily_cost.columns:
        raise ValueError("DailyCost column is required")

    if isinstance(threshold_multiplier, bool):
        raise ValueError("Threshold multiplier must be positive")

    try:
        threshold_multiplier = float(threshold_multiplier)
    except (TypeError, ValueError):
        raise ValueError("Threshold multiplier must be a positive number")

    if not np.isfinite(threshold_multiplier) or threshold_multiplier <= 0:
        raise ValueError("Threshold multiplier must be positive and finite")

    if daily_cost.empty:
        return daily_cost.copy()

    costs = pd.to_numeric(daily_cost["DailyCost"], errors="coerce")

    if costs.isna().any() or not np.isfinite(costs).all():
        raise ValueError("DailyCost must contain valid finite numbers")

    median_cost = costs.median()

    absolute_deviations = (costs - median_cost).abs()
    mad = absolute_deviations.median()

    threshold = median_cost + (
        threshold_multiplier * 1.4826 * mad
    )

    anomalies = daily_cost[
        costs > threshold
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
