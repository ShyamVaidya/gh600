"""Formatting helpers for Indian rupee amounts."""

import math
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


def format_inr(amount: float) -> str:
    """Format a nonnegative amount as Indian rupees with two decimal places.

    Args:
        amount: A finite, nonnegative numeric amount.

    Returns:
        The amount formatted as an INR string, for example ``₹123.45``.

    Raises:
        ValueError: If the amount is negative or not finite.
    """
    if isinstance(amount, bool):
        raise ValueError("Amount must be finite and nonnegative")

    try:
        if not math.isfinite(amount):
            raise ValueError("Amount must be finite and nonnegative")
    except (TypeError, ValueError) as exc:
        if isinstance(exc, ValueError):
            raise
        raise ValueError("Amount must be finite and nonnegative") from exc

    if amount < 0:
        raise ValueError("Amount must be nonnegative")

    if amount == 0:
        amount = 0.0

    try:
        rounded = Decimal(str(amount)).quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP,
        )
    except (InvalidOperation, ValueError) as exc:
        raise ValueError("Amount must be finite and nonnegative") from exc

    return f"₹{rounded:.2f}"
