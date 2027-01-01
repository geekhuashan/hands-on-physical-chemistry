"""Direction against speed for EP109 (§11.1, 6th ed. vol. 2, pp. 168-170)."""
from math import exp


def green(k1, k2, minutes):
    """Converted fraction of a reversible first-order pair A <-> B."""
    if min(k1, k2) <= 0 or minutes < 0:
        raise ValueError("Rate constants must be positive and time non-negative")
    return k1 / (k1 + k2) * (1 - exp(-(k1 + k2) * minutes))


def practice_calc(k1, k2, minutes):
    """Fraction that has turned green."""
    return round(green(k1, k2, minutes), 4)


def verify():
    assert practice_calc(.03, .01, 5) == .136
    assert practice_calc(.3, .1, 5) == .6485
    assert practice_calc(.03, .01, 1000) == practice_calc(.3, .1, 1000) == .75
    assert 1073 - 273 == 800 and 773 - 273 == 500
    assert 290 < 3e7 / 101325 < 300


def invalid():
    return green(0, 1, 1)
