
import pytest

from src.analysis.budget_monitoring import monitor_cloud_budget


def test_budget_within_limit():
    result = monitor_cloud_budget(3000, 5000)

    assert result.iloc[0]["BudgetUsedPercentage"] == 60
    assert result.iloc[0]["RemainingBudget"] == 2000
    assert result.iloc[0]["Status"] == "Within Budget"


def test_budget_warning():
    result = monitor_cloud_budget(4200, 5000)

    assert result.iloc[0]["BudgetUsedPercentage"] == 84
    assert result.iloc[0]["RemainingBudget"] == 800
    assert result.iloc[0]["Status"] == "Warning"


def test_budget_exceeded():
    result = monitor_cloud_budget(5500, 5000)

    assert result.iloc[0]["BudgetUsedPercentage"] == pytest.approx(110)
    assert result.iloc[0]["RemainingBudget"] == -500
    assert result.iloc[0]["Status"] == "Budget Exceeded"


def test_zero_budget_rejected():
    with pytest.raises(ValueError):
        monitor_cloud_budget(1000, 0)


def test_negative_budget_rejected():
    with pytest.raises(ValueError):
        monitor_cloud_budget(1000, -500)


def test_negative_cost_rejected():
    with pytest.raises(ValueError):
        monitor_cloud_budget(-100, 5000)


@pytest.mark.parametrize("invalid_cost", [
    "100",
    True,
    float("nan"),
    float("inf"),
    float("-inf")
])
def test_invalid_total_cost_rejected(invalid_cost):
    with pytest.raises(ValueError):
        monitor_cloud_budget(invalid_cost, 5000)


@pytest.mark.parametrize("invalid_budget", [
    "5000",
    True,
    float("nan"),
    float("inf"),
    float("-inf")
])
def test_invalid_monthly_budget_rejected(invalid_budget):
    with pytest.raises(ValueError):
        monitor_cloud_budget(1000, invalid_budget)

