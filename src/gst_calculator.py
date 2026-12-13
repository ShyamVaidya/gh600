"""Calculate Indian Goods and Services Tax (GST) amounts."""

import math
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


_CENT = Decimal("0.01")


def _validate_amount(amount: float) -> Decimal:
    if isinstance(amount, bool):
        raise ValueError("Amount must be finite and nonnegative")
    try:
        if not math.isfinite(amount):
            raise ValueError("Amount must be finite and nonnegative")
    except TypeError as exc:
        raise ValueError("Amount must be finite and nonnegative") from exc
    if amount < 0:
        raise ValueError("Amount must be finite and nonnegative")
    return Decimal(str(amount))


def _validate_rate(gst_rate: float) -> Decimal:
    if isinstance(gst_rate, bool):
        raise ValueError("GST rate must be finite and between 0 and 100")
    try:
        if not math.isfinite(gst_rate):
            raise ValueError("GST rate must be finite and between 0 and 100")
    except TypeError as exc:
        raise ValueError("GST rate must be finite and between 0 and 100") from exc
    if not 0 <= gst_rate <= 100:
        raise ValueError("GST rate must be finite and between 0 and 100")
    return Decimal(str(gst_rate))


def _round_currency(amount: Decimal) -> float:
    return float(amount.quantize(_CENT, rounding=ROUND_HALF_UP))


def calculate_gst(amount: float, gst_rate: float) -> float:
    """Calculate GST on a tax-exclusive amount.

    Args:
        amount: The tax-exclusive amount. It must be finite and nonnegative.
        gst_rate: GST percentage between 0 and 100.

    Returns:
        The GST amount rounded to two decimal places.

    Raises:
        ValueError: If amount or gst_rate is invalid.
    """
    base_amount = _validate_amount(amount)
    rate = _validate_rate(gst_rate)
    return _round_currency(base_amount * rate / Decimal("100"))


def calculate_gst_total(amount: float, gst_rate: float) -> float:
    """Calculate the tax-inclusive total for a tax-exclusive amount.

    Args:
        amount: The tax-exclusive amount. It must be finite and nonnegative.
        gst_rate: GST percentage between 0 and 100.

    Returns:
        The tax-inclusive total rounded to two decimal places.
    """
    base_amount = _validate_amount(amount)
    rate = _validate_rate(gst_rate)
    gst_amount = base_amount * rate / Decimal("100")
    return _round_currency(base_amount + gst_amount)


def calculate_gst_inclusive(inclusive_amount: float, gst_rate: float) -> float:
    """Calculate the GST component of a tax-inclusive amount.

    Args:
        inclusive_amount: The tax-inclusive amount.
        gst_rate: GST percentage between 0 and 100.

    Returns:
        The GST component rounded to two decimal places.
    """
    gross_amount = _validate_amount(inclusive_amount)
    rate = _validate_rate(gst_rate)
    gst_amount = gross_amount * rate / (Decimal("100") + rate)
    return _round_currency(gst_amount)


def calculate_gst_exclusive(inclusive_amount: float, gst_rate: float) -> float:
    """Calculate the pre-tax amount from a tax-inclusive amount.

    Args:
        inclusive_amount: The tax-inclusive amount.
        gst_rate: GST percentage between 0 and 100.

    Returns:
        The tax-exclusive amount rounded to two decimal places.
    """
    gross_amount = _validate_amount(inclusive_amount)
    rate = _validate_rate(gst_rate)
    base_amount = gross_amount * Decimal("100") / (Decimal("100") + rate)
    return _round_currency(base_amount)


def split_gst(amount: float, gst_rate: float) -> tuple[float, float]:
    """Split GST into equal CGST and SGST components.

    Args:
        amount: The tax-exclusive amount.
        gst_rate: GST percentage between 0 and 100.

    Returns:
        A tuple containing (CGST, SGST), each rounded to two decimal places.
    """
    gst_amount = calculate_gst(amount, gst_rate)
    half_gst = Decimal(str(gst_amount)) / Decimal("2")
    rounded_half = _round_currency(half_gst)
    return rounded_half, rounded_half
