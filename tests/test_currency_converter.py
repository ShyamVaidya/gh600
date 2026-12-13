import pytest

from src.currency_converter import usd_to_eur, usd_to_inr


@pytest.mark.parametrize(
    ("amount", "rate", "expected"),
    [
        (10.0, 83.5, 835.0),
        (0.0, 83.5, 0.0),
        (-2.0, 83.5, -167.0),
    ],
)
def test_usd_to_inr(amount: float, rate: float, expected: float) -> None:
    assert usd_to_inr(amount, rate) == pytest.approx(expected)


def test_usd_to_eur() -> None:
    assert usd_to_eur(10.0, 0.92) == pytest.approx(9.2)


@pytest.mark.parametrize("rate", [0.0, -1.0, float("inf"), float("nan")])
def test_rejects_invalid_exchange_rate(rate: float) -> None:
    with pytest.raises(ValueError, match="Exchange rate"):
        usd_to_inr(10.0, rate)


@pytest.mark.parametrize("amount", [float("inf"), float("-inf"), float("nan")])
def test_rejects_non_finite_usd_amount(amount: float) -> None:
    with pytest.raises(ValueError, match="USD amount"):
        usd_to_eur(amount, 0.92)
