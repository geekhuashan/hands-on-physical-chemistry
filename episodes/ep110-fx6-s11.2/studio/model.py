"""Expressing rates for EP110 (§11.2, 6th ed. vol. 2, pp. 170-174)."""
from math import pi
NA = 6.02214076e23


def rate(change, coefficient, seconds, litres):
    """r = (1/V) (1/nu) dn/dt with amounts counted as positive."""
    if min(coefficient, seconds, litres) <= 0:
        raise ValueError("Coefficient, time and volume must be positive")
    return change / coefficient / seconds / litres


def bubble(mm):
    """Molecules in a bubble of this diameter at 25 C and 100 kPa."""
    return 1e5 * pi * (mm / 1000) ** 3 / 6 / (8.314462618 * 298.15) * NA


def practice_calc(change, coefficient, seconds, litres):
    """Rate in mol per litre per second."""
    return round(rate(change, coefficient, seconds, litres), 8)


def verify():
    assert rate(4, 2, 1, 1) == rate(2, 1, 1, 1) == 2
    assert 1.2e16 < bubble(1) < 1.4e16
    assert practice_calc(.004, 2, 10, .2) == practice_calc(.002, 1, 10, .2) == .001
    assert rate(40, 1, 10, 2) == 2
    assert practice_calc(.01, .5, 1, 1) == .02


def invalid():
    return rate(1, 1, 1, 0)
