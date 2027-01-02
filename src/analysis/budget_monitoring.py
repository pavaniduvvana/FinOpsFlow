
import pandas as pd
import math


def monitor_cloud_budget(total_cost, monthly_budget):
    """
    Monitor cloud expenditure against a monthly budget.
    """

    # Validate input types
    if (
        isinstance(total_cost, bool)
        or not isinstance(total_cost, (int, float))
    ):
        raise ValueError("Total cost must be a valid number")

    if (
        isinstance(monthly_budget, bool)
        or not isinstance(monthly_budget, (int, float))
    ):
        raise ValueError("Monthly budget must be a valid number")

    # Validate finite values
    if not math.isfinite(total_cost):
        raise ValueError("Total cost must be finite")

    if not math.isfinite(monthly_budget):
        raise ValueError("Monthly budget must be finite")

    # Validate positive budget
    if monthly_budget <= 0:
        raise ValueError("Monthly budget must be greater than zero")

    # Validate non-negative cost
    if total_cost < 0:
        raise ValueError("Total cost cannot be negative")

    # Calculate budget usage
    budget_used = (total_cost / monthly_budget) * 100
    remaining_budget = monthly_budget - total_cost

    # Determine budget status
    if budget_used >= 100:
        status = "Budget Exceeded"
    elif budget_used >= 80:
        status = "Warning"
    else:
        status = "Within Budget"

    result = pd.DataFrame([{
        "TotalCost": total_cost,
        "MonthlyBudget": monthly_budget,
        "BudgetUsedPercentage": budget_used,
        "RemainingBudget": remaining_budget,
        "Status": status
    }])

    return result
