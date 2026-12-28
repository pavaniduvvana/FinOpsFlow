import pandas as pd

from src.analysis.anomaly_detection import detect_cost_anomalies


def test_detect_high_cost_anomaly():
    daily_cost = pd.DataFrame({
        "UsageDate": [
            "2026-12-01",
            "2026-12-02",
            "2026-12-03",
            "2026-12-04",
            "2026-12-05"
        ],
        "DailyCost": [100, 110, 105, 95, 1000]
    })

    result = detect_cost_anomalies(daily_cost)

    assert len(result) == 1
    assert result.iloc[0]["DailyCost"] == 1000


def test_no_anomalies_in_empty_data():
    daily_cost = pd.DataFrame(columns=["UsageDate", "DailyCost"])

    result = detect_cost_anomalies(daily_cost)

    assert result.empty


import pytest


def test_missing_daily_cost_column():
    daily_cost = pd.DataFrame({"UsageDate": ["2026-12-01"]})

    with pytest.raises(ValueError, match="DailyCost column is required"):
        detect_cost_anomalies(daily_cost)


def test_zero_threshold_multiplier():
    daily_cost = pd.DataFrame({"DailyCost": [100, 110, 105]})

    with pytest.raises(ValueError, match="must be positive"):
        detect_cost_anomalies(daily_cost, threshold_multiplier=0)


def test_negative_threshold_multiplier():
    daily_cost = pd.DataFrame({"DailyCost": [100, 110, 105]})

    with pytest.raises(ValueError, match="must be positive"):
        detect_cost_anomalies(daily_cost, threshold_multiplier=-2)


def test_nan_cost_rejected():
    daily_cost = pd.DataFrame({"DailyCost": [100, float("nan"), 105]})

    with pytest.raises(ValueError, match="valid finite numbers"):
        detect_cost_anomalies(daily_cost)


def test_infinite_cost_rejected():
    daily_cost = pd.DataFrame({"DailyCost": [100, float("inf"), 105]})

    with pytest.raises(ValueError, match="valid finite numbers"):
        detect_cost_anomalies(daily_cost)


def test_no_anomaly_in_normal_data():
    daily_cost = pd.DataFrame({"DailyCost": [100, 102, 98, 101, 99]})

    result = detect_cost_anomalies(daily_cost)

    assert result.empty
