"""Generate deterministic INR invoices and receipts for small businesses."""

import math
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal, DecimalException

from src.bill_splitter import split_bill
from src.gst_calculator import calculate_gst, calculate_gst_total, split_gst
from src.inr_formatter import format_inr

_CENT = Decimal("0.01")


@dataclass(frozen=True)
class InvoiceLineItem:
    """A normalized invoice line; monetary output values are in INR."""

    description: str
    quantity: int
    unit_price: float
    line_total: float


@dataclass(frozen=True)
class Invoice:
    """Calculated invoice summary and its optional equal-share breakdown."""

    line_items: tuple[InvoiceLineItem, ...]
    subtotal: float
    tax: float
    tax_breakdown: dict[str, float]
    grand_total: float
    formatted_total: str
    per_person_split: tuple[float, ...] | None


def _validate_amount(value: object, field: str) -> float:
    if isinstance(value, bool) or not isinstance(value, int | float):
        raise ValueError(f"{field} must be a finite, nonnegative number")
    try:
        if not math.isfinite(value) or value < 0:
            raise ValueError(f"{field} must be a finite, nonnegative number")
    except (OverflowError, TypeError) as exc:
        raise ValueError(f"{field} must be a finite, nonnegative number") from exc
    return float(value)


def _round_amount(amount: Decimal) -> Decimal:
    try:
        return amount.quantize(_CENT, rounding=ROUND_HALF_UP)
    except DecimalException as exc:
        raise ValueError("Invoice amount is outside the supported range") from exc


def generate_invoice(
    items: Sequence[Mapping[str, object]],
    gst_rate: float,
    currency: str = "INR",
    exchange_rate: float | None = None,
    split_people: int | None = None,
) -> Invoice:
    """Build an INR invoice from line items and calculate GST.

    Each item must contain ``description``, ``quantity`` (a positive integer),
    and ``unit_price`` (a finite, nonnegative number). ``currency`` accepts
    ``"INR"`` or ``"USD"``; USD prices require ``exchange_rate`` in INR per USD.
    All returned monetary values are rounded to two decimal places. When
    ``split_people`` is supplied, the grand total is divided into equal shares.

    Raises:
        ValueError: If an item, tax rate, currency, exchange rate, or split
            count is invalid.
    """
    if (
        not isinstance(items, Sequence)
        or isinstance(items, str | bytes)
        or not items
    ):
        raise ValueError("items must be a non-empty sequence")

    if not isinstance(currency, str):
        raise ValueError("currency must be INR or USD")
    normalized_currency = currency.upper()
    if normalized_currency not in {"INR", "USD"}:
        raise ValueError("currency must be INR or USD")
    if normalized_currency == "INR" and exchange_rate is not None:
        raise ValueError("exchange_rate is only valid when currency is USD")
    if normalized_currency == "USD" and exchange_rate is None:
        raise ValueError("exchange_rate is required when currency is USD")
    if exchange_rate is not None:
        exchange_rate = _validate_amount(exchange_rate, "exchange_rate")
        if exchange_rate == 0:
            raise ValueError("exchange_rate must be greater than zero")

    if split_people is not None and (
        isinstance(split_people, bool)
        or not isinstance(split_people, int)
        or split_people < 1
    ):
        raise ValueError("split_people must be a positive integer")

    normalized_items: list[InvoiceLineItem] = []
    subtotal_decimal = Decimal("0")
    for item in items:
        if not isinstance(item, Mapping):
            raise ValueError("each item must be a mapping")
        description = item.get("description")
        if not isinstance(description, str) or not description.strip():
            raise ValueError("item description must be a non-empty string")

        quantity = item.get("quantity")
        if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity <= 0:
            raise ValueError("item quantity must be a positive integer")
        unit_price = _validate_amount(item.get("unit_price"), "unit_price")

        unit_price_inr = unit_price
        try:
            extended_price = Decimal(str(unit_price)) * quantity
            if normalized_currency == "USD":
                rate = Decimal(str(exchange_rate))
                unit_price_inr = float(_round_amount(Decimal(str(unit_price)) * rate))
                extended_price *= rate
            rounded_line_total = _round_amount(extended_price)
            subtotal_decimal += rounded_line_total
        except (DecimalException, OverflowError) as exc:
            raise ValueError("Invoice amount is outside the supported range") from exc

        line_total = float(rounded_line_total)
        normalized_items.append(
            InvoiceLineItem(
                description=description.strip(),
                quantity=quantity,
                unit_price=unit_price_inr,
                line_total=line_total,
            )
        )

    subtotal_decimal = _round_amount(subtotal_decimal)
    subtotal = float(subtotal_decimal)
    tax = calculate_gst(subtotal, gst_rate)
    grand_total = calculate_gst_total(subtotal, gst_rate)
    cgst, sgst = split_gst(subtotal, gst_rate)
    if cgst + sgst != tax:
        sgst = round(tax - cgst, 2)
    formatted_total = format_inr(grand_total)

    per_person_split = None
    if split_people is not None:
        if grand_total == 0:
            per_person_split = (0.0,) * split_people
        else:
            per_person_split = tuple(split_bill(grand_total, split_people))

    return Invoice(
        line_items=tuple(normalized_items),
        subtotal=subtotal,
        tax=tax,
        tax_breakdown={"cgst": cgst, "sgst": sgst},
        grand_total=grand_total,
        formatted_total=formatted_total,
        per_person_split=per_person_split,
    )
