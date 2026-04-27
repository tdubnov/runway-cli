# runway-cli

A tiny Python CLI for computing startup runway. Given your cash in bank and a JSON file of monthly expenses, it tells you how many months of runway you have and what to do next.

## Usage

```bash
python cli.py --cash 500000 --expenses expenses.json
```

Output:

```
Monthly burn: $40,000
Runway: 12.5 months
Focus on growth, not fundraising.
```

For a month-by-month projection of cash decline, add `--project`:

```bash
python cli.py --cash 500000 --project
```

## Files

- `runway.py` — core calculations (`monthly_burn`, `runway_in_months`, `recommendation`)
- `cli.py` — command-line entry point
- `expenses.json` — sample input

## Used by

This codebase is a teaching artifact for the Reichman University course **Computational Thinking & Programming** (S2 2026), Assignment 1 — Code Review & Analysis.
