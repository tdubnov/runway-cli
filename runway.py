"""Core runway calculations for an early-stage startup."""


def monthly_burn(expenses: dict) -> float:
    """Sum all monthly expense categories into a single burn number."""
    return sum(expenses.values())


def runway_in_months(cash: float, expenses: dict) -> float:
    """How many months of cash do we have left at the current burn rate?"""
    burn = monthly_burn(expenses)
    if burn <= 0:
        return float("inf")
    return cash / burn


def recommendation(months_left: float) -> str:
    """Return a short founder-facing recommendation based on runway."""
    if months_left < 3:
        return "Raise NOW."
    if months_left < 9:
        return "Start the raise process."
    return "Focus on growth, not fundraising."
