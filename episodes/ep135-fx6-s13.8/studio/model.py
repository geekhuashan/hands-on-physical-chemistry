"""Counting a monolayer to get surface area for EP135 (§13.8, 6th ed. vol. 2, pp. 379-398)."""

L = 6.022e23


def count(mmol):
    """Molecules in the first layer."""
    return mmol * 1e-3 * L


def surface(mmol, each_nm2, grams):
    """Specific surface in m2 per gram (text p. 389, S = A_m L n)."""
    if grams <= 0 or each_nm2 <= 0:
        raise ValueError("Mass and molecular area must be positive")
    return count(mmol) * each_nm2 * 1e-18 / grams


def one_layer(a, p):
    """Langmuir coverage (text eq. 13.52)."""
    return a * p / (1 + a * p)


def many_layers(c, x):
    """BET volume relative to one full layer (text eq. 13.65)."""
    return c * x / ((1 - x) * (1 + (c - 1) * x))


def practice_calc(mmol, each_nm2, grams):
    """Specific surface, total surface, and basketball courts of 420 m2."""
    s = surface(mmol, each_nm2, grams)
    return round(s), round(s * grams), round(s * grams / 420, 1)


def verify():
    assert practice_calc(10, .162, 1) == (976, 976, 2.3)
    assert practice_calc(10, .162, 2) == (488, 976, 2.3)


def invalid():
    return surface(10, .162, 0)
