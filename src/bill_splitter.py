"""Split a bill evenly among a group of people."""

import math
from decimal import Decimal, ROUND_HALF_UP, localcontext


_CENT = Decimal("0.01")


def split_bill(total: float, people: int) -> list[float]:
    """Return one equal, two-decimal share for each person.

    Shares are rounded independently; any rounding remainder is not assigned
    to a particular person.

    Raises:
        ValueError: If total is not finite and positive, or people is not a
            positive integer.
    """
    if isinstance(total, bool):
        raise ValueError("total must be finite and greater than zero")
    try:
        valid_total = math.isfinite(total) and total > 0
    except (TypeError, OverflowError):
        valid_total = False
    if not valid_total:
        raise ValueError("total must be finite and greater than zero")

    if isinstance(people, bool):
        raise ValueError("people must be a positive integer")
    if isinstance(people, int):
        count = people
    elif isinstance(people, float) and math.isfinite(people) and people.is_integer():
        count = int(people)
    else:
        raise ValueError("people must be a positive integer")
    if count <= 0:
        raise ValueError("people must be a positive integer")

    decimal_total = Decimal(str(total))
    precision = max(
        28,
        len(decimal_total.as_tuple().digits)
        + abs(decimal_total.as_tuple().exponent)
        + len(str(count))
        + 10,
    )
    with localcontext() as context:
        context.prec = precision
        share = (decimal_total / Decimal(count)).quantize(
            _CENT,
            rounding=ROUND_HALF_UP,
        )
    return [float(share)] * count
