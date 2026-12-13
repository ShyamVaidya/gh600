"""Example pytest suite covering happy paths, boundaries, and ValueError cases."""

import pytest
from src.module_example import calculate_discount


def test_calculate_discount_standard() -> None:
    assert calculate_discount(200.0, 15.0) == 170.00


@pytest.mark.parametrize(
    ("price", "discount", "expected"),
    [
        (0.0, 50.0, 0.00),
        (100.0, 0.0, 100.00),
        (100.0, 100.0, 0.00),
    ],
)
def test_calculate_discount_boundaries(price: float, discount: float, expected: float) -> None:
    assert calculate_discount(price, discount) == expected


@pytest.mark.parametrize(
    ("price", "discount"),
    [
        (-1.0, 10.0),
        (100.0, -5.0),
        (100.0, 101.0),
    ],
)
def test_calculate_discount_invalid_raises(price: float, discount: float) -> None:
    with pytest.raises(ValueError):
        calculate_discount(price, discount)