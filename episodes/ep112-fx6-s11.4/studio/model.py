"""Simple orders for EP112 (§11.4, 6th ed. vol. 2, pp. 177-197)."""
from math import exp, log, log2


def amount(order, t):
    """Share left at time t when the first half-life is one hour (orders 0, 1, 2)."""
    if order == 0:
        return max(0., 1 - t / 2)
    return 2 ** -t if order == 1 else 1 / (1 + t)


def half_times(order, n=3):
    """Lengths of the first n halvings."""
    return [{0: .5 ** k, 1: 1., 2: 2. ** k}[order] for k in range(n)]


def left(n):
    return .5 ** n


def first_order(days, lost):
    """Rate constant and half-life from the fraction lost in some days."""
    k = -log(1 - lost) / days
    return k, log(2) / k


def practice_calc(half_life, percent):
    """Time until only this percentage is left."""
    if not 0 < percent <= 100 or half_life <= 0:
        raise ValueError("Share must be between 0 and 100")
    return round(half_life * log2(100 / percent), 3)


def verify():
    k, half = first_order(14, .0685)
    assert round(k, 5) == .00507 and round(half) == 137
    assert round(log(10) / .00507) == 454
    assert left(10) == 1 / 1024
    for n in (0, 1, 2):
        t = 0
        for j, h in enumerate(half_times(n)):
            t += h
            assert abs(amount(n, t) - .5 ** (j + 1)) < 1e-9


def invalid():
    return practice_calc(137, 0)
