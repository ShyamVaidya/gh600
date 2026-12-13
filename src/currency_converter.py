"""Convert USD amounts using caller-provided exchange rates."""

import math


def _convert_usd(usd_amount: float, exchange_rate: float) -> float:
    if not math.isfinite(usd_amount):
        raise ValueError("USD amount must be finite")
    if not math.isfinite(exchange_rate) or exchange_rate <= 0:
        raise ValueError("Exchange rate must be finite and greater than zero")
    return usd_amount * exchange_rate


def usd_to_inr(usd_amount: float, inr_per_usd: float) -> float:
    """Convert a USD amount to INR at the supplied exchange rate.

    Args:
        usd_amount: Amount in US dollars. Negative amounts are supported.
        inr_per_usd: Indian rupees per one US dollar; must be finite and positive.

    Returns:
        The converted amount in Indian rupees.
    """
    return _convert_usd(usd_amount, inr_per_usd)


def usd_to_eur(usd_amount: float, eur_per_usd: float) -> float:
    """Convert a USD amount to EUR at the supplied exchange rate.

    Args:
        usd_amount: Amount in US dollars. Negative amounts are supported.
        eur_per_usd: Euros per one US dollar; must be finite and positive.

    Returns:
        The converted amount in euros.
    """
    return _convert_usd(usd_amount, eur_per_usd)
