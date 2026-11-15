"""Monetary helpers.

Financial values are always Decimal (ADR-014). Binary floating point is never
used for an authoritative financial representation.
"""

from decimal import ROUND_HALF_UP, Decimal

MONEY_PLACES = Decimal("0.01")
QUANTITY_PLACES = Decimal("0.001")
ZERO = Decimal("0.00")


def money(value) -> Decimal:
    """Quantise a value to two decimal places using half-up rounding."""
    if value is None:
        return ZERO
    if isinstance(value, float):
        raise TypeError("Floats are not permitted for monetary values; pass str or Decimal.")
    return Decimal(str(value)).quantize(MONEY_PLACES, rounding=ROUND_HALF_UP)


def quantity(value) -> Decimal:
    if value is None:
        return Decimal("0.000")
    if isinstance(value, float):
        raise TypeError("Floats are not permitted for quantities; pass str or Decimal.")
    return Decimal(str(value)).quantize(QUANTITY_PLACES, rounding=ROUND_HALF_UP)


def as_str(value: Decimal) -> str:
    """Serialise a Decimal without scientific notation or float loss."""
    return format(value, "f")
