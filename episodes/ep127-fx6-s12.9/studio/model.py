"""Catalyst speed-up and unchanged end point for EP127 (§12.9, 6th ed. vol. 2, pp. 304-322)."""
from math import exp, log10


def speedup(bare, catalysed, kelvin):
    """Ratio of rate constants for equal pre-exponential factors; barriers in kJ/mol."""
    if kelvin <= 0 or bare < catalysed or catalysed < 0:
        raise ValueError("Need bare >= catalysed >= 0 and a positive temperature")
    return exp((bare - catalysed) * 1000 / (8.314 * kelvin))


def ammonia(extent, nitrogen=5, hydrogen=15):
    """Mole fraction of ammonia after N2 + 3H2 -> 2NH3 has advanced by extent."""
    return 2 * extent / (nitrogen + hydrogen - 2 * extent)


def approach(time, iron=1, end=2.0):
    """Extent at a given time; twice the iron halves the time, never moves the end."""
    return end * (1 - exp(-iron * time))


def practice_calc(bare, catalysed, kelvin):
    """Barrier removed (kJ/mol), percent removed, log10 of the speed-up."""
    return round(bare - catalysed, 1), round(100 * (bare - catalysed) / bare), round(log10(speedup(bare, catalysed, kelvin)), 2)


def verify():
    assert practice_calc(184.1, 104.6, 503) == (79.5, 43, 8.26)
    assert 1.7e8 < speedup(184.1, 104.6, 503) < 1.9e8
    assert ammonia(2) == .25


def invalid():
    return speedup(100, 50, 0)
