"""Focused tests for invoice and receipt generation."""

import pytest

from src.invoice_generator import Invoice, generate_invoice


@pytest.mark.parametrize(
    ("items", "expected_subtotal"),
    [
        ([{"description": "Coffee", "quantity": 1, "unit_price": 100}], 100.0),
        ([{"description": "Tea", "quantity": 2, "unit_price": 12.5}], 25.0),
        (
            [
                {"description": "Notebook", "quantity": 2, "unit_price": 24.5},
                {"description": "Pen", "quantity": 3, "unit_price": 5},
            ],
            64.0,
        ),
    ],
)
def test_generate_invoice_valid_items_returns_subtotal(
    items: list[dict[str, object]],
    expected_subtotal: float,
) -> None:
    invoice = generate_invoice(items, gst_rate=18)

    assert invoice.subtotal == expected_subtotal
    assert isinstance(invoice, Invoice)


def test_generate_invoice_gst_and_format_returns_taxed_total() -> None:
    invoice = generate_invoice(
        [{"description": "Service", "quantity": 1, "unit_price": 100}],
        gst_rate=18,
    )

    assert invoice.tax == 18.0
    assert invoice.tax_breakdown == {"cgst": 9.0, "sgst": 9.0}
    assert invoice.grand_total == 118.0
    assert invoice.formatted_total == "₹118.00"


def test_generate_invoice_odd_cent_tax_returns_reconciled_breakdown() -> None:
    invoice = generate_invoice(
        [{"description": "Small item", "quantity": 1, "unit_price": 0.03}],
        gst_rate=18,
    )

    assert invoice.tax == 0.01
    assert invoice.tax_breakdown == {"cgst": 0.01, "sgst": 0.0}
    assert sum(invoice.tax_breakdown.values()) == invoice.tax


@pytest.mark.parametrize(
    ("unit_price", "expected_line_total"),
    [(0.004, 0.0), (0.005, 0.01), (1.005, 1.01)],
)
def test_generate_invoice_line_total_rounding_is_half_up(
    unit_price: float,
    expected_line_total: float,
) -> None:
    invoice = generate_invoice(
        [{"description": "Rounded item", "quantity": 1, "unit_price": unit_price}],
        gst_rate=0,
    )

    assert invoice.line_items[0].line_total == expected_line_total


def test_generate_invoice_usd_items_returns_converted_inr() -> None:
    invoice = generate_invoice(
        [{"description": "Design", "quantity": 2, "unit_price": 10}],
        gst_rate=0,
        currency="USD",
        exchange_rate=83.5,
    )

    assert invoice.line_items[0].unit_price == 835.0
    assert invoice.line_items[0].line_total == 1670.0
    assert invoice.subtotal == 1670.0
    assert invoice.grand_total == 1670.0


def test_generate_invoice_split_requested_returns_equal_shares() -> None:
    invoice = generate_invoice(
        [{"description": "Meal", "quantity": 1, "unit_price": 100}],
        gst_rate=0,
        split_people=3,
    )

    assert invoice.per_person_split == (33.33, 33.33, 33.33)


def test_generate_invoice_zero_amount_split_returns_zero_shares() -> None:
    invoice = generate_invoice(
        [{"description": "Sample", "quantity": 1, "unit_price": 0}],
        gst_rate=0,
        split_people=2,
    )

    assert invoice.subtotal == 0.0
    assert invoice.formatted_total == "₹0.00"
    assert invoice.per_person_split == (0.0, 0.0)


@pytest.mark.parametrize(
    "items",
    [
        [],
        [{"description": " ", "quantity": 1, "unit_price": 1}],
        [{"description": "Item", "quantity": 0, "unit_price": 1}],
        [{"description": "Item", "quantity": -1, "unit_price": 1}],
        [{"description": "Item", "quantity": 1, "unit_price": -0.01}],
        [{"description": "Item", "quantity": 1, "unit_price": float("nan")}],
        [{"description": "Item", "quantity": 1, "unit_price": float("inf")}],
        [{"description": "Item", "quantity": 1, "unit_price": True}],
        [{"description": "Item", "quantity": True, "unit_price": 1}],
        [{"description": "Item", "quantity": 1}],
        [None],
        ["not an item"],
        [[{"description": "Item", "quantity": 1, "unit_price": 1}]],
    ],
)
def test_generate_invoice_invalid_items_raises_value_error(
    items: list[object],
) -> None:
    with pytest.raises(ValueError):
        generate_invoice(items, gst_rate=18)  # type: ignore[arg-type]


@pytest.mark.parametrize("rate", [-1, 101, float("nan"), float("inf"), True])
def test_generate_invoice_invalid_gst_rate_raises_value_error(rate: float) -> None:
    with pytest.raises(ValueError):
        generate_invoice(
            [{"description": "Item", "quantity": 1, "unit_price": 10}],
            gst_rate=rate,
        )


@pytest.mark.parametrize(
    ("currency", "exchange_rate"),
    [
        ("EUR", None),
        ("USD", None),
        ("USD", 0),
        ("USD", -1),
        ("USD", float("inf")),
        ("USD", float("nan")),
        ("INR", 80),
    ],
)
def test_generate_invoice_invalid_currency_settings_raise_value_error(
    currency: str,
    exchange_rate: float | None,
) -> None:
    with pytest.raises(ValueError):
        generate_invoice(
            [{"description": "Item", "quantity": 1, "unit_price": 10}],
            gst_rate=0,
            currency=currency,
            exchange_rate=exchange_rate,
        )


@pytest.mark.parametrize("people", [0, -1, 1.5, 1.0, True])
def test_generate_invoice_invalid_split_count_raises_value_error(people: object) -> None:
    with pytest.raises(ValueError):
        generate_invoice(
            [{"description": "Item", "quantity": 1, "unit_price": 10}],
            gst_rate=0,
            split_people=people,  # type: ignore[arg-type]
        )


def test_generate_invoice_split_count_one_returns_one_share() -> None:
    invoice = generate_invoice(
        [{"description": "Item", "quantity": 1, "unit_price": 10}],
        gst_rate=0,
        split_people=1,
    )

    assert invoice.per_person_split == (10.0,)


def test_generate_invoice_decimal_quantize_overflow_raises_value_error() -> None:
    with pytest.raises(ValueError):
        generate_invoice(
            [
                {
                    "description": "Large item",
                    "quantity": 1,
                    "unit_price": float("1.7976931348623157e308"),
                }
            ],
            gst_rate=0,
        )
