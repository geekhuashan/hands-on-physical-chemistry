"""Pairing of opposite head groups for EP134 (§13.7, 6th ed. vol. 2, pp. 367-378)."""
from math import sqrt


def paired(k, c0):
    """Share of heads in 1:1 pairs for equal totals c0 (mol/L): a/(1-a)^2 = k c0."""
    if k <= 0 or c0 <= 0:
        raise ValueError("Constant and concentration must be positive")
    y = k * c0
    return ((2 * y + 1) - sqrt(4 * y + 1)) / (2 * y)


def practice_calc(k, mmol):
    """Percent paired, percent free, and percent paired after tenfold dilution."""
    a = paired(k, mmol * 1e-3)
    return round(100 * a), round(100 * (1 - a)), round(100 * paired(k, mmol * 1e-4))


def verify():
    assert practice_calc(1e4, 1) == (73, 27, 38)
    assert practice_calc(1e4, .1) == (38, 62, 8)
    a = paired(1e4, 1e-3)
    assert abs(a / (1 - a) ** 2 - 10) < 1e-9


def invalid():
    return paired(1e4, 0)
