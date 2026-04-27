"""Tests for the currency module."""

import pytest

from currency import Currency, convert


def test_usd_to_usd_is_identity():
    assert convert(100, "USD", "USD") == 100


def test_usd_to_eur_uses_rate():
    result = convert(108, "USD", "EUR")
    assert round(result, 2) == 100.00


def test_unsupported_currency_raises():
    with pytest.raises(ValueError):
        Currency("XYZ")


def test_convert_none_returns_none():
    assert convert(None, "USD", "EUR") is None


def test_negative_amount_converts():
    # Allowed: negative values represent debt / outflows
    assert convert(-100, "USD", "USD") == -100


def test_zero_amount_converts():
    assert convert(0, "USD", "EUR") == 0


def test_format_rounds_to_whole_units():
    eur = Currency("EUR")
    assert eur.format(1234.567) == "EUR 1,235"
