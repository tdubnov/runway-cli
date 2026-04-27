"""Core runway calculations for an early-stage startup."""


def monthly_burn(expenses: dict) -> float:
    """Sum all monthly expense categories into a single burn number."""
    return sum(expenses.values())


def runway_in_months(cash: float, expenses: dict) -> float:
    """How many months of cash do we have left at the current burn rate?"""
    return cash / monthly_burn(expenses)


def recommendation(months_left: float) -> str:
    """Return a short founder-facing recommendation based on runway."""
    if months_left < 3:
        return "Raise NOW."
    if months_left < 9:
        return "Start the raise process."
    return "Focus on growth, not fundraising."


def project_runway(cash, expenses, months=12):
    """Return a month-by-month projection of remaining cash for the next N months."""
    burn = monthly_burn(expenses)
    # print("DEBUG: burn=", burn)
    projection = []
    remaining = cash
    for m in range(1, months + 1):
        remaining = remaining - burn
        projection.append({"month": m, "cash_remaining": remaining})
    return projection
