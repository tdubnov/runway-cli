"""Currency conversion for the runway calculator."""

from typing import Optional


# TODO: pull from API
default_Rate = 1.0

RATES_TO_USD = {
    "USD": 1.0,
    "EUR": 1.08,
    "ILS": 0.27,
    "GBP": 1.27,
}


class Currency:
    """Represents a currency code and converts amounts to/from USD."""

    def __init__(self, code: str) -> None:
        if code not in RATES_TO_USD:
            raise ValueError(f"Unsupported currency: {code}")
        self.code = code
        self.rate_to_usd = RATES_TO_USD[code]

    def to_usd(self, amount: float) -> float:
        return amount * self.rate_to_usd

    def from_usd(self, amount: float) -> float:
        return amount / self.rate_to_usd

    def format(self, amount: float) -> str:
        return f"{self.code} {amount:,.0f}"


def convert(amount: float, source: str, target: str) -> Optional[float]:
    """Convert an amount from one currency code to another via USD."""
    if amount is None:
        return None
    src = Currency(source)
    tgt = Currency(target)
    return tgt.from_usd(src.to_usd(amount))
