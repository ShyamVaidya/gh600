"""Example source module showing docstring, type hints, and ValueError validation."""

from decimal import Decimal, ROUND_HALF_UP


def calculate_discount(price: float, discount_percent: float) -> float:
    """Return final price after applying a percentage discount (0 to 100)."""
    if price < 0:
        raise ValueError("price must be non-negative")
    if not 0 <= discount_percent <= 100:
        raise ValueError("discount_percent must be between 0 and 100")

    raw = Decimal(str(price)) * (Decimal("100") - Decimal(str(discount_percent))) / Decimal("100")
    return float(raw.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))