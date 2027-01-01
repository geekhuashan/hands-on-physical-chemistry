"""Missed beginnings and relaxation for EP124 (§12.6, 6th ed. vol. 2, pp. 283-287)."""
from math import exp, log


def left(k, delay):
    """Share of the colour left when the first reading comes after a delay (s)."""
    if k <= 0 or delay < 0:
        raise ValueError("Need k > 0 and delay >= 0")
    return exp(-k * delay)


def relaxation(forward, backward):
    """Relaxation time (s) of a first-order reversible step."""
    return 1 / (forward + backward)


def water():
    """Forward and backward constants of water from tau = 3.6e-5 s at 298 K (Example 12.2)."""
    ratio, ion = 1e-14 / 55.5, 1e-7
    back = 1 / (3.6e-5 * (ratio + 2 * ion))
    return ratio * back, back


def wait_hours():
    """Mean time before one water molecule comes apart."""
    return 1 / water()[0] / 3600


def practice_calc(k, delay):
    """Percent left, percent missed, half-life (s)."""
    share = left(k, delay)
    return round(100 * share, 2), round(100 * (1 - share), 2), round(log(2) / k, 4)


def verify():
    assert practice_calc(.8, .5)[0] == 67.03
    assert practice_calc(.8, 1)[0] == 44.93
    assert 1.3e11 < water()[1] < 1.45e11
    assert 10.5 < wait_hours() < 11.5


def invalid():
    return left(0, 1)
