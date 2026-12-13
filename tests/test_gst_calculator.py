import pytest

from src.gst_calculator import (
    calculate_gst,
    calculate_gst_exclusive,
    calculate_gst_inclusive,
    calculate_gst_total,
    split_gst,
)


@pytest.mark.parametrize(
    ("amount", "rate", "expected"),
    [
        (1000.0, 18.0, 180.0),
        (0.0, 18.0, 0.0),
        (125.5, 5.0, 6.28),
        (100.0, 0.0, 0.0),
    ],
)
def test_calculate_gst_valid_amount_and_rate_returns_gst(
    amount: float,
    rate: float,
    expected: float,
) -> None:
    assert calculate_gst(amount, rate) == pytest.approx(expected)


@pytest.mark.parametrize(
    ("amount", "rate", "expected"),
    [
        (100.0, 18.0, 118.0),
        (125.5, 5.0, 131.78),
    ],
)
def test_calculate_gst_total_valid_amount_returns_total(
    amount: float,
    rate: float,
    expected: float,
) -> None:
    assert calculate_gst_total(amount, rate) == pytest.approx(expected)


def test_calculate_gst_inclusive_valid_amount_returns_component() -> None:
    assert calculate_gst_inclusive(118.0, 18.0) == pytest.approx(18.0)


def test_calculate_gst_exclusive_valid_amount_returns_base() -> None:
    assert calculate_gst_exclusive(118.0, 18.0) == pytest.approx(100.0)


def test_split_gst_valid_amount_returns_equal_cgst_and_sgst() -> None:
    assert split_gst(100.0, 18.0) == (9.0, 9.0)


@pytest.mark.parametrize("amount", [-1.0, float("inf"), float("-inf"), float("nan")])
def test_calculate_gst_invalid_amount_raises(amount: float) -> None:
    with pytest.raises(ValueError, match="Amount"):
        calculate_gst(amount, 18.0)


@pytest.mark.parametrize("rate", [-1.0, 101.0, float("inf"), float("nan")])
def test_calculate_gst_invalid_rate_raises(rate: float) -> None:
    with pytest.raises(ValueError, match="GST rate"):
        calculate_gst(100.0, rate)
