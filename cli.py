"""Command-line entry point for the runway calculator."""

import argparse
import json
import sys

from runway import monthly_burn, project_runway, recommendation, runway_in_months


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
    parser.add_argument(
        "--project",
        action="store_true",
        help="Print a 12-month month-by-month cash projection.",
    )
    args = parser.parse_args()

    expenses = load_expenses(args.expenses)

    burn = monthly_burn(expenses)
    months = runway_in_months(args.cash, expenses)

    print(f"Monthly burn: ${burn:,.0f}")
    print(f"Runway: {months:.1f} months")
    print(recommendation(months))

    if args.project:
        print("\nMonth-by-month projection:")
        for row in project_runway(args.cash, expenses, 12):
            print(f"  Month {row['month']:2d}: ${row['cash_remaining']:>10,.0f}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
