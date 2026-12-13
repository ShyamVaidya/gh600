from decimal import localcontext

import pytest

from src.gst_calculator import (
    calculate_gst,
    calculate_gst_exclusive,
    calculate_gst_inclusive,
    calculate_gst_total,
    split_gst,
)

_GST_FUNCTIONS = (
    calculate_gst,
    calculate_gst_total,
    calculate_gst_inclusive,
    calculate_gst_exclusive,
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


def test_split_gst_odd_paisa_assigns_residual_to_cgst() -> None:
    cgst, sgst = split_gst(0.5, 5.0)  # GST rounds to 0.03.

    assert (cgst, sgst) == (0.02, 0.01)
    assert cgst + sgst == calculate_gst(0.5, 5.0)


@pytest.mark.parametrize("amount", [-1.0, float("inf"), float("-inf"), float("nan")])
def test_calculate_gst_invalid_amount_raises(amount: float) -> None:
    with pytest.raises(ValueError, match="Amount"):
        calculate_gst(amount, 18.0)


@pytest.mark.parametrize("rate", [-1.0, 101.0, float("inf"), float("nan"), True])
def test_calculate_gst_invalid_rate_raises(rate: float) -> None:
    with pytest.raises(ValueError, match="GST rate"):
        calculate_gst(100.0, rate)


def test_calculate_gst_boolean_amount_raises_value_error() -> None:
    with pytest.raises(ValueError, match="Amount"):
        calculate_gst(True, 18.0)  # type: ignore[arg-type]


@pytest.mark.parametrize("function", _GST_FUNCTIONS)
def test_public_gst_functions_decimal_overflow_raises_value_error(function) -> None:
    with localcontext() as context:
        context.Emax = 2
        context.Emin = -2
        with pytest.raises(ValueError, match="supported range"):
            function(100.0, 100.0)


@pytest.mark.parametrize("function", _GST_FUNCTIONS)
@pytest.mark.parametrize("amount", [-1.0, float("inf"), float("nan"), True, "1"])
def test_public_gst_functions_reject_invalid_amounts(function, amount) -> None:
    with pytest.raises(ValueError, match="Amount"):
        function(amount, 18.0)


@pytest.mark.parametrize("function", _GST_FUNCTIONS)
@pytest.mark.parametrize("rate", [-1.0, 101.0, float("inf"), float("nan"), True, "18"])
def test_public_gst_functions_reject_invalid_rates(function, rate) -> None:
    with pytest.raises(ValueError, match="GST rate"):
        function(100.0, rate)


@pytest.mark.parametrize(
    ("function", "amount", "rate", "expected"),
    [
        (calculate_gst, 100.0, 0.0, 0.0),
        (calculate_gst_total, 100.0, 0.0, 100.0),
        (calculate_gst_inclusive, 100.0, 0.0, 0.0),
        (calculate_gst_exclusive, 100.0, 0.0, 100.0),
        (split_gst, 100.0, 0.0, (0.0, 0.0)),
        (calculate_gst, 100.0, 100.0, 100.0),
        (calculate_gst_total, 100.0, 100.0, 200.0),
        (calculate_gst_inclusive, 100.0, 100.0, 50.0),
        (calculate_gst_exclusive, 100.0, 100.0, 50.0),
        (split_gst, 100.0, 100.0, (50.0, 50.0)),
        (calculate_gst, 0.5, 5.0, 0.03),
        (calculate_gst, 0.498, 5.0, 0.02),
        (calculate_gst_total, 0.5, 5.0, 0.53),
        (calculate_gst_inclusive, 0.05, 100.0, 0.03),
        (calculate_gst_exclusive, 0.05, 100.0, 0.03),
    ],
)
def test_public_gst_functions_round_currency_half_up_at_boundary(
    function,
    amount: float,
    rate: float,
    expected: float,
) -> None:
    assert function(amount, rate) == pytest.approx(expected)
