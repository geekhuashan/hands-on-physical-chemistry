"""Occupied sites and rate on a catalyst for EP136 (§13.9, 6th ed. vol. 2, pp. 398-419)."""


def occupied(a, p):
    """Langmuir coverage, which the surface-controlled rate follows (text eq. 13.71)."""
    if a <= 0 or p < 0:
        raise ValueError("The adsorption coefficient must be positive")
    return a * p / (1 + a * p)


def gain(a, p):
    """How many times faster the plate works after the pressure doubles."""
    return occupied(a, 2 * p) / occupied(a, p)


def pair_rate(a, pa, b, pb):
    """Langmuir-Hinshelwood rate without its constant (text eq. 13.79)."""
    return a * pa * b * pb / (1 + a * pa + b * pb) ** 2


def practice_calc(a, p):
    """Coverage before and after doubling, and the ratio of rates."""
    return round(occupied(a, p), 3), round(occupied(a, 2 * p), 3), round(gain(a, p), 2)


def verify():
    assert practice_calc(.1, 1) == (.091, .167, 1.83)
    assert practice_calc(.1, 100) == (.909, .952, 1.05)
    assert round(gain(.1, 5), 2) == 1.5


def invalid():
    return occupied(0, 1)
