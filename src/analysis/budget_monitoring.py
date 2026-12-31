
import pandas as pd


def monitor_cloud_budget(total_cost, monthly_budget):
    """
    Monitor cloud expenditure against a monthly budget.
    """

    if monthly_budget <= 0:
        raise ValueError("Monthly budget must be greater than zero")

    if total_cost < 0:
        raise ValueError("Total cost cannot be negative")

    budget_used = (total_cost / monthly_budget) * 100
    remaining_budget = monthly_budget - total_cost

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
