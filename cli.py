"""Command-line entry point for the runway calculator."""

import argparse
import json
import sys

from currency import Currency, convert
from runway import monthly_burn, recommendation, runway_in_months


def load_expenses(path: str) -> dict:
    with open(path) as f:
        return json.load(f)


def main() -> int:
    parser = argparse.ArgumentParser(description="Compute startup runway.")
    parser.add_argument("--cash", type=float, required=True, help="Cash in bank.")
    parser.add_argument(
        "--expenses",
        type=str,
        default="expenses.json",
        help="Path to JSON file of monthly expenses (assumed to be in --currency).",
    )
    parser.add_argument(
        "--currency",
        type=str,
        default="USD",
        help="Currency code for inputs and outputs (USD, EUR, ILS, GBP).",
    )
    args = parser.parse_args()

    cur = Currency(args.currency)
    expenses = load_expenses(args.expenses)

    # All math happens in USD internally; we convert at the boundary
    cash_usd = cur.to_usd(args.cash)
    expenses_usd = {k: cur.to_usd(v) for k, v in expenses.items()}

    burn_usd = monthly_burn(expenses_usd)
    months = runway_in_months(cash_usd, expenses_usd)

    burn_display = convert(burn_usd, "USD", args.currency)

    print(f"Monthly burn: {cur.format(burn_display)}")
    print(f"Runway: {months:.1f} months")
    print(recommendation(months))
    return 0


if __name__ == "__main__":
    sys.exit(main())
