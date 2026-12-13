import pytest

from src.inr_formatter import format_inr


@pytest.mark.parametrize(
    ("amount", "expected"),
    [
        (0, "₹0.00"),
        (-0.0, "₹0.00"),
        (42, "₹42.00"),
        (1234.5, "₹1234.50"),
        (2.345, "₹2.35"),
    ],
)
def test_format_inr_valid_amount_returns_two_decimal_inr(
    amount: float,
    expected: str,
) -> None:
    assert format_inr(amount) == expected


def test_format_inr_zero_returns_zero_rupees() -> None:
    assert format_inr(0.0) == "₹0.00"


@pytest.mark.parametrize(
    ("amount", "expected"),
    [
        (0.004, "₹0.00"),
        (0.005, "₹0.01"),
        (0.009, "₹0.01"),
        (0.014, "₹0.01"),
        (0.015, "₹0.02"),
    ],
)
def test_format_inr_small_decimal_boundaries_rounds_as_expected(
    amount: float,
    expected: str,
) -> None:
    assert format_inr(amount) == expected


@pytest.mark.parametrize("amount", [-0.001, -0.005, -0.01, -1.0])
def test_format_inr_negative_amount_raises_value_error(amount: float) -> None:
    with pytest.raises(ValueError):
        format_inr(amount)


@pytest.mark.parametrize("amount", [float("inf"), float("nan")])
def test_format_inr_non_finite_amount_raises_value_error(amount: float) -> None:
    with pytest.raises(ValueError, match="finite"):
        format_inr(amount)
