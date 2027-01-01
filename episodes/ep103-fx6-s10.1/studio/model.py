"""Decomposition voltage for EP103 (§10.1, 6th ed. vol. 2, pp. 126-128)."""
from math import log
F, R, T = 96485.332, 8.314462618, 298.15


def floor(pressure=1., gibbs=237.1e3):
    """Least voltage that splits water, both gases held at this pressure in bar."""
    if pressure <= 0:
        raise ValueError("The gas pressure must be positive")
    return gibbs / (2 * F) + .75 * R * T / F * log(pressure)


def current(volts, ohms, threshold=1.7):
    """Amperes once the back voltage has reached its ceiling."""
    if volts < 0 or ohms <= 0:
        raise ValueError("Voltage must not be negative and resistance must be positive")
    return max(0., volts - threshold) / ohms


def practice_calc(volts, ohms):
    """Amperes."""
    return round(current(volts, ohms), 4)


def verify():
    assert round(floor(), 2) == 1.23
    assert .04 < floor(10) - floor(1) < .045
    assert practice_calc(3, 10) == .13 and practice_calc(2.2, 10) == .05
    assert practice_calc(1.5, 10) == 0


def invalid():
    return current(3, 0)
