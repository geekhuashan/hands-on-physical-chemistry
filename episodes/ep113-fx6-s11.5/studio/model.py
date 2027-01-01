"""Opposing, parallel and consecutive reactions for EP113 (§11.5, 6th ed. vol. 2, pp. 197-205)."""
from math import exp, log


def opposing(out, back, start=1., t=None):
    """Share of the dark form; out: dark to light, back: light to dark."""
    end = back / (out + back)
    return end if t is None else end + (start - end) * exp(-(out + back) * t)


def parallel(k1, k2, t=1.):
    """Products of two first-order paths from one unit of raw material."""
    done = 1 - exp(-(k1 + k2) * t)
    return done * k1 / (k1 + k2), done * k2 / (k1 + k2)


def chain(k1, k2, t):
    """A, B, C of A -> B -> C starting from one unit of A."""
    a = exp(-k1 * t)
    b = k1 * t * a if abs(k1 - k2) < 1e-9 else k1 / (k2 - k1) * (exp(-k1 * t) - exp(-k2 * t))
    return a, b, 1 - a - b


def peak(k1, k2):
    """Time and height of the intermediate's maximum."""
    if min(k1, k2) <= 0:
        raise ValueError("Rate constants must be positive")
    t = 1 / k1 if abs(k1 - k2) < 1e-9 else log(k2 / k1) / (k2 - k1)
    return t, chain(k1, k2, t)[1]


def practice_calc(k1, k2):
    """Hour of the maximum, percent at the maximum."""
    t, y = peak(k1, k2)
    return round(t, 3), round(100 * y, 2)


def verify():
    assert opposing(1, 3) == opposing(.5, 1.5) == .75
    for t in (.1, 1, 5):
        a, b = parallel(3, 1, t)
        assert abs(a / b - 3) < 1e-9
    assert [round(v, 2) for v in practice_calc(1, .4)] == [1.53, 54.29]
    assert round(practice_calc(1, 2.5)[0], 2) == .61 and round(practice_calc(1, 2.5)[1]) == 22


def invalid():
    return peak(1, 0)
