"""Command-line entry point for the runway calculator."""

import argparse
import json
import sys

from runway import monthly_burn, recommendation, runway_in_months


def load_expenses(path: str) -> dict:
    with open(path) as f:
        return json.load(f)


def main() -> int:
    parser = argparse.ArgumentParser(description="Compute startup runway.")
    parser.add_argument("--cash", type=float, required=True, help="Cash in bank, USD.")
    parser.add_argument(
        "--expenses",
        type=str,
        default="expenses.json",
        help="Path to JSON file of monthly expenses.",
    )
    args = parser.parse_args()

    expenses = load_expenses(args.expenses)

    burn = monthly_burn(expenses)
    months = runway_in_months(args.cash, expenses)

    print(f"Monthly burn: ${burn:,.0f}")
    print(f"Runway: {months:.1f} months")
    print(recommendation(months))
    return 0


if __name__ == "__main__":
    sys.exit(main())
