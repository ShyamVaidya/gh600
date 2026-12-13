"""Tests for equal bill splitting."""

import pytest

from src.bill_splitter import split_bill


@pytest.mark.parametrize(
    ("total", "people", "expected"),
    [
        (12.0, 3, [4.0, 4.0, 4.0]),
        (10.0, 3, [3.33, 3.33, 3.33]),
        (7.5, 1, [7.5]),
        (2.0, 2.0, [1.0, 1.0]),
    ],
)
def test_split_bill_valid_inputs_returns_equal_shares(
    total: float,
    people: int,
    expected: list[float],
) -> None:
    assert split_bill(total, people) == expected


@pytest.mark.parametrize(
    ("total", "people", "expected"),
    [
        (1.005, 1, [1.01]),
        (2.675, 2, [1.34, 1.34]),
    ],
)
def test_split_bill_half_cent_rounding_uses_half_up(
    total: float,
    people: int,
    expected: list[float],
) -> None:
    assert split_bill(total, people) == expected


@pytest.mark.parametrize(
    "total",
    [0.0, -1.0, float("inf"), float("-inf"), float("nan"), True, "10"],
)
def test_split_bill_invalid_total_raises_value_error(total: object) -> None:
    with pytest.raises(ValueError):
        split_bill(total, 2)  # type: ignore[arg-type]


@pytest.mark.parametrize(
    "people",
    [0, -1, 1.5, float("inf"), float("nan"), True, "2"],
)
def test_split_bill_invalid_people_raises_value_error(people: object) -> None:
    with pytest.raises(ValueError):
        split_bill(10.0, people)  # type: ignore[arg-type]
