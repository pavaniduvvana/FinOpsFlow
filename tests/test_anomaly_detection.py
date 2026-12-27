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